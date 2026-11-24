"""SQLite lifecycle records for one local coordinator, before executor integration."""

import json
import sqlite3
from collections.abc import Mapping
from datetime import UTC, datetime
from pathlib import Path
from typing import cast
from uuid import uuid4

from cairn.domain.artifacts import ArtifactRef, StorageError
from cairn.planning.planner import FrozenPlan
from cairn.storage.artifacts import FileArtifactStore

SCHEMA = (
    "CREATE TABLE runs (id TEXT PRIMARY KEY, plan BLOB NOT NULL, digest TEXT NOT NULL, "
    "state TEXT NOT NULL, created_at TEXT NOT NULL)",
    "CREATE TABLE task_runs (run_id TEXT NOT NULL REFERENCES runs(id), node_id TEXT NOT NULL, "
    "state TEXT NOT NULL, PRIMARY KEY(run_id,node_id))",
    "CREATE TABLE attempts (id TEXT PRIMARY KEY, run_id TEXT NOT NULL, node_id TEXT NOT NULL, "
    "number INTEGER NOT NULL CHECK(number=1), state TEXT NOT NULL, error TEXT, "
    "started_at TEXT NOT NULL, finished_at TEXT, UNIQUE(run_id,node_id,number), "
    "FOREIGN KEY(run_id,node_id) REFERENCES task_runs(run_id,node_id))",
    "CREATE TABLE artifacts (digest TEXT PRIMARY KEY, size INTEGER NOT NULL)",
    "CREATE TABLE artifact_links (attempt_id TEXT NOT NULL REFERENCES attempts(id), "
    "port TEXT NOT NULL, digest TEXT NOT NULL REFERENCES artifacts(digest), "
    "media_type TEXT NOT NULL, schema_version INTEGER NOT NULL, PRIMARY KEY(attempt_id,port))",
)


def _now() -> str:
    return datetime.now(UTC).isoformat()


class SQLiteMetadataStore:
    """Single-thread/single-coordinator adapter; callers must close it explicitly."""

    def __init__(self, root: Path, artifacts: FileArtifactStore) -> None:
        root.mkdir(parents=True, exist_ok=True)
        if root.resolve() != artifacts.root:
            raise StorageError("Metadata and artifacts must share the same local root")
        self.artifacts = artifacts
        self.connection = sqlite3.connect(root / "metadata.sqlite")
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys=ON")
        version = self.connection.execute("PRAGMA user_version").fetchone()[0]
        if version not in (0, 1):
            self.close()
            raise StorageError(f"Unsupported metadata schema version: {version}")
        if version == 0:
            try:
                with self.connection:
                    self.connection.execute("BEGIN IMMEDIATE")
                    for statement in SCHEMA:
                        self.connection.execute(statement)
                    self.connection.execute("PRAGMA user_version=1")
            except BaseException:
                self.close()
                raise

    def close(self) -> None:
        self.connection.close()

    def create_run(self, plan: FrozenPlan) -> str:
        manifest = json.loads(plan.canonical_bytes)
        run_id = str(uuid4())
        with self.connection:
            self.connection.execute(
                "INSERT INTO runs VALUES (?,?,?,?,?)",
                (run_id, plan.canonical_bytes, plan.digest, "running", _now()),
            )
            self.connection.executemany(
                "INSERT INTO task_runs VALUES (?,?,?)",
                [(run_id, node["id"], "pending") for node in manifest["nodes"]],
            )
        return run_id

    def inspect_run(self, run_id: str) -> dict[str, object]:
        run = self.connection.execute("SELECT * FROM runs WHERE id=?", (run_id,)).fetchone()
        if run is None:
            raise StorageError("Unknown run")
        return {
            "id": run["id"],
            "state": run["state"],
            "digest": run["digest"],
            "tasks": [
                dict(row)
                for row in self.connection.execute(
                    "SELECT node_id,state FROM task_runs WHERE run_id=? ORDER BY node_id", (run_id,)
                )
            ],
            "attempts": [
                dict(row)
                for row in self.connection.execute(
                    "SELECT * FROM attempts WHERE run_id=? ORDER BY started_at,id", (run_id,)
                )
            ],
        }

    def start_attempt(self, run_id: str, node_id: str) -> str:
        with self.connection:
            run = self.connection.execute("SELECT * FROM runs WHERE id=?", (run_id,)).fetchone()
            if run is None or run["state"] != "running":
                raise StorageError("Run is not running")
            if self.connection.execute(
                "SELECT 1 FROM attempts WHERE run_id=? AND state='running'", (run_id,)
            ).fetchone():
                raise StorageError("Sequential runs allow only one active attempt")
            manifest = json.loads(run["plan"])
            node = next((n for n in manifest["nodes"] if n["id"] == node_id), None)
            if node is None:
                raise StorageError("Unknown node")
            for binding in node["inputs"].values():
                if binding["node"] is not None:
                    upstream = self.connection.execute(
                        "SELECT state FROM task_runs WHERE run_id=? AND node_id=?",
                        (run_id, binding["node"]),
                    ).fetchone()
                    if upstream["state"] != "succeeded":
                        raise StorageError("Upstream output is not committed")
                    self.get_output(run_id, binding["node"], binding["name"])
            changed = self.connection.execute(
                "UPDATE task_runs SET state='running' "
                "WHERE run_id=? AND node_id=? AND state='pending'",
                (run_id, node_id),
            ).rowcount
            if changed != 1:
                raise StorageError("Node is not pending; retries are not implemented")
            attempt_id = str(uuid4())
            self.connection.execute(
                "INSERT INTO attempts VALUES (?,?,?,?,?,?,?,?)",
                (attempt_id, run_id, node_id, 1, "running", None, _now(), None),
            )
        return attempt_id

    def get_output(self, run_id: str, node_id: str, port: str) -> ArtifactRef:
        row = self.connection.execute(
            "SELECT l.*,a.size FROM artifact_links l JOIN artifacts a ON a.digest=l.digest "
            "JOIN attempts t ON t.id=l.attempt_id WHERE t.run_id=? AND t.node_id=? "
            "AND t.state='succeeded' AND l.port=?",
            (run_id, node_id, port),
        ).fetchone()
        if row is None:
            raise StorageError("No committed output for this port")
        reference = ArtifactRef(
            row["digest"], row["size"], row["media_type"], row["schema_version"]
        )
        self.artifacts.verify(reference)
        return reference

    def _running_attempt(self, attempt_id: str) -> sqlite3.Row:
        row = self.connection.execute(
            "SELECT a.* FROM attempts a JOIN runs r ON a.run_id=r.id "
            "WHERE a.id=? AND a.state='running' AND r.state='running'",
            (attempt_id,),
        ).fetchone()
        if row is None:
            raise StorageError("Attempt is not running")
        return cast(sqlite3.Row, row)

    def commit_outputs(self, attempt_id: str, outputs: Mapping[str, ArtifactRef]) -> None:
        """Verify already published bytes, then bind all outputs and success atomically."""
        with self.connection:
            attempt = self._running_attempt(attempt_id)
            run_id, node_id = attempt["run_id"], attempt["node_id"]
            plan = self.connection.execute("SELECT plan FROM runs WHERE id=?", (run_id,)).fetchone()
            node = next(n for n in json.loads(plan[0])["nodes"] if n["id"] == node_id)
            if set(outputs) != set(node["outputs"]):
                raise StorageError("Outputs must exactly match declared ports")
            for port, reference in outputs.items():
                self.artifacts.verify(reference)
                self.connection.execute(
                    "INSERT OR IGNORE INTO artifacts VALUES (?,?)",
                    (reference.digest, reference.size),
                )
                self.connection.execute(
                    "INSERT INTO artifact_links VALUES (?,?,?,?,?)",
                    (
                        attempt_id,
                        port,
                        reference.digest,
                        reference.media_type,
                        reference.schema_version,
                    ),
                )
            self.connection.execute(
                "UPDATE attempts SET state='succeeded',finished_at=? WHERE id=?",
                (_now(), attempt_id),
            )
            self.connection.execute(
                "UPDATE task_runs SET state='succeeded' WHERE run_id=? AND node_id=?",
                (run_id, node_id),
            )
            remaining = self.connection.execute(
                "SELECT 1 FROM task_runs WHERE run_id=? AND state!='succeeded'", (run_id,)
            ).fetchone()
            if remaining is None:
                self.connection.execute("UPDATE runs SET state='succeeded' WHERE id=?", (run_id,))

    def fail_attempt(self, attempt_id: str, error: str) -> None:
        with self.connection:
            attempt = self._running_attempt(attempt_id)
            run_id, node_id = attempt["run_id"], attempt["node_id"]
            self.connection.execute(
                "UPDATE attempts SET state='failed',error=?,finished_at=? WHERE id=?",
                (error, _now(), attempt_id),
            )
            self.connection.execute(
                "UPDATE task_runs SET state='failed' WHERE run_id=? AND node_id=?",
                (run_id, node_id),
            )
            plan = self.connection.execute("SELECT plan FROM runs WHERE id=?", (run_id,)).fetchone()
            blocked = {node_id}
            # Frozen manifests are topologically ordered, so one pass finds descendants.
            for node in json.loads(plan[0])["nodes"]:
                if any(ref["node"] in blocked for ref in node["inputs"].values()):
                    blocked.add(node["id"])
                    self.connection.execute(
                        "UPDATE task_runs SET state='blocked' "
                        "WHERE run_id=? AND node_id=? AND state='pending'",
                        (run_id, node["id"]),
                    )
            self.connection.execute("UPDATE runs SET state='failed' WHERE id=?", (run_id,))
