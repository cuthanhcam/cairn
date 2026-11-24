"""Local publication and transaction failure boundaries, independent of an executor."""

import sqlite3
from dataclasses import replace
from pathlib import Path
from uuid import uuid4

import pytest

from cairn import InputRef, Node, WorkflowDefinition, plan_workflow
from cairn.domain.artifacts import ArtifactRef, StorageError
from cairn.runtime.context import TaskContext
from cairn.storage.artifacts import FileArtifactStore
from cairn.storage.metadata import SQLiteMetadataStore


def graph(outputs: tuple[str, ...] = ("result",)) -> WorkflowDefinition:
    return WorkflowDefinition(
        "demo",
        (
            Node("first", "m:first", "1", outputs=outputs),
            Node("second", "m:second", "1", (("value", InputRef(outputs[0], "first")),)),
        ),
    )


@pytest.fixture
def stores(tmp_path: Path):
    artifacts = FileArtifactStore(tmp_path / ".cairn")
    metadata = SQLiteMetadataStore(artifacts.root, artifacts)
    try:
        yield artifacts, metadata
    finally:
        metadata.close()


def test_staging_never_makes_bytes_readable_as_published(stores) -> None:
    artifacts, _ = stores
    staged = artifacts.stage(str(uuid4()), b"hello")
    with pytest.raises(StorageError, match="unavailable"):
        artifacts.read(staged.reference)
    assert artifacts.read(artifacts.publish(staged)) == b"hello"


def test_identical_bytes_are_deduplicated_without_changing_metadata(stores) -> None:
    artifacts, _ = stores
    left = artifacts.publish(artifacts.stage(str(uuid4()), b"x", "text/plain"))
    right = artifacts.publish(artifacts.stage(str(uuid4()), b"x", "application/json"))
    assert left.digest == right.digest
    assert left.media_type != right.media_type
    assert len(list(artifacts.content.iterdir())) == 1


def test_corrupt_staging_is_never_published(stores) -> None:
    artifacts, _ = stores
    staged = artifacts.stage(str(uuid4()), b"original")
    (artifacts.staging / staged.attempt_id / staged.token).write_bytes(b"bad")
    with pytest.raises(StorageError, match="integrity"):
        artifacts.publish(staged)
    assert not list(artifacts.content.iterdir())


def test_corrupt_published_content_is_not_overwritten(stores) -> None:
    artifacts, _ = stores
    reference = artifacts.publish(artifacts.stage(str(uuid4()), b"original"))
    (artifacts.content / reference.digest).write_bytes(b"corrupt")
    staged = artifacts.stage(str(uuid4()), b"original")
    with pytest.raises(StorageError, match="integrity"):
        artifacts.publish(staged)
    assert (artifacts.content / reference.digest).read_bytes() == b"corrupt"


@pytest.mark.parametrize("identity", ["../outside", "/tmp/path", "", "not-a-uuid"])
def test_staging_rejects_paths(stores, identity: str) -> None:
    artifacts, _ = stores
    with pytest.raises(StorageError, match="UUID"):
        artifacts.stage(identity, b"x")


def test_task_context_only_stages_declared_outputs(stores) -> None:
    artifacts, _ = stores
    source = artifacts.publish(artifacts.stage(str(uuid4()), b"input"))
    context = TaskContext(str(uuid4()), {"source": source}, ("result",), artifacts)
    assert context.read_input("source") == b"input"
    with pytest.raises(StorageError, match="Undeclared"):
        context.read_input("other")
    context.write_output("result", b"output")
    with pytest.raises(StorageError):
        context.write_output("result", b"overwrite")
    with pytest.raises(StorageError):
        artifacts.read(context.outputs["result"].reference)
    with pytest.raises(TypeError):
        context.outputs["other"] = context.outputs["result"]


def test_publication_before_commit_does_not_release_downstream(stores) -> None:
    artifacts, metadata = stores
    run_id = metadata.create_run(plan_workflow(graph(), {}))
    attempt = metadata.start_attempt(run_id, "first")
    published = artifacts.publish(artifacts.stage(attempt, b"result"))
    with pytest.raises(StorageError):
        metadata.start_attempt(run_id, "second")
    assert metadata.inspect_run(run_id)["state"] == "running"
    metadata.commit_outputs(attempt, {"result": published})
    assert metadata.get_output(run_id, "first", "result") == published
    second = metadata.start_attempt(run_id, "second")
    metadata.commit_outputs(second, {"result": published})
    assert metadata.inspect_run(run_id)["state"] == "succeeded"
    with pytest.raises(StorageError):
        metadata.commit_outputs(second, {"result": published})


def test_missing_artifact_keeps_attempt_running_without_bindings(stores) -> None:
    _, metadata = stores
    run_id = metadata.create_run(plan_workflow(graph(), {}))
    attempt = metadata.start_attempt(run_id, "first")
    with pytest.raises(StorageError):
        metadata.commit_outputs(attempt, {"result": ArtifactRef("0" * 64, 1)})
    assert metadata.connection.execute("SELECT count(*) FROM artifact_links").fetchone()[0] == 0
    assert metadata.inspect_run(run_id)["attempts"][0]["state"] == "running"


def test_second_invalid_output_rolls_back_first_output_binding(stores) -> None:
    artifacts, metadata = stores
    run_id = metadata.create_run(plan_workflow(graph(("a", "b")), {}))
    attempt = metadata.start_attempt(run_id, "first")
    good = artifacts.publish(artifacts.stage(attempt, b"good"))
    with pytest.raises(StorageError):
        metadata.commit_outputs(attempt, {"a": good, "b": ArtifactRef("0" * 64, 1)})
    assert metadata.connection.execute("SELECT count(*) FROM artifacts").fetchone()[0] == 0
    assert metadata.connection.execute("SELECT count(*) FROM artifact_links").fetchone()[0] == 0
    assert artifacts.read(good) == b"good"  # Orphan bytes are safe; no false success.


def test_sql_failure_rolls_back_outputs_and_success(stores) -> None:
    artifacts, metadata = stores
    run_id = metadata.create_run(plan_workflow(graph(), {}))
    attempt = metadata.start_attempt(run_id, "first")
    good = artifacts.publish(artifacts.stage(attempt, b"good"))
    metadata.connection.execute(
        "CREATE TRIGGER fail_commit BEFORE UPDATE ON attempts "
        "BEGIN SELECT RAISE(ABORT,'injected commit failure'); END"
    )
    with pytest.raises(sqlite3.IntegrityError, match="injected"):
        metadata.commit_outputs(attempt, {"result": good})
    assert metadata.connection.execute("SELECT count(*) FROM artifact_links").fetchone()[0] == 0
    assert metadata.inspect_run(run_id)["attempts"][0]["state"] == "running"


def test_failure_history_and_blocked_descendants_survive_reopen(stores) -> None:
    artifacts, metadata = stores
    run_id = metadata.create_run(plan_workflow(graph(), {}))
    attempt = metadata.start_attempt(run_id, "first")
    metadata.fail_attempt(attempt, "example failure")
    with pytest.raises(StorageError):
        metadata.fail_attempt(attempt, "rewrite history")
    reopened = SQLiteMetadataStore(artifacts.root, artifacts)
    try:
        result = reopened.inspect_run(run_id)
        assert result["state"] == "failed"
        assert result["tasks"] == [
            {"node_id": "first", "state": "failed"},
            {"node_id": "second", "state": "blocked"},
        ]
        assert result["attempts"][0]["error"] == "example failure"
    finally:
        reopened.close()


def test_unknown_database_version_is_preserved(tmp_path: Path) -> None:
    artifacts = FileArtifactStore(tmp_path)
    with sqlite3.connect(tmp_path / "metadata.sqlite") as db:
        db.execute("PRAGMA user_version=99")
    with pytest.raises(StorageError, match="Unsupported"):
        SQLiteMetadataStore(tmp_path, artifacts)
    with sqlite3.connect(tmp_path / "metadata.sqlite") as db:
        assert db.execute("PRAGMA user_version").fetchone()[0] == 99


def test_corruption_after_commit_prevents_downstream_start(stores) -> None:
    artifacts, metadata = stores
    run_id = metadata.create_run(plan_workflow(graph(), {}))
    attempt = metadata.start_attempt(run_id, "first")
    output = artifacts.publish(artifacts.stage(attempt, b"result"))
    metadata.commit_outputs(attempt, {"result": output})
    (artifacts.content / output.digest).unlink()
    with pytest.raises(StorageError):
        metadata.start_attempt(run_id, "second")


def test_output_ports_must_match_exactly(stores) -> None:
    artifacts, metadata = stores
    run_id = metadata.create_run(plan_workflow(graph(), {}))
    attempt = metadata.start_attempt(run_id, "first")
    output = artifacts.publish(artifacts.stage(attempt, b"result"))
    with pytest.raises(StorageError, match="exactly"):
        metadata.commit_outputs(attempt, {"wrong": output})


def test_tampered_staging_token_is_rejected(stores) -> None:
    artifacts, _ = stores
    staged = artifacts.stage(str(uuid4()), b"x")
    with pytest.raises(StorageError):
        artifacts.publish(replace(staged, token="../../outside"))


def test_interrupted_migration_rolls_back_schema(tmp_path: Path, monkeypatch) -> None:
    from cairn.storage import metadata as module

    artifacts = FileArtifactStore(tmp_path)
    original = module.SCHEMA
    monkeypatch.setattr(module, "SCHEMA", (original[0], "INVALID SQL"))
    with pytest.raises(sqlite3.OperationalError):
        SQLiteMetadataStore(tmp_path, artifacts)
    with sqlite3.connect(tmp_path / "metadata.sqlite") as db:
        assert db.execute("PRAGMA user_version").fetchone()[0] == 0
        assert not db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    monkeypatch.setattr(module, "SCHEMA", original)
    metadata = SQLiteMetadataStore(tmp_path, artifacts)
    metadata.close()


def test_failed_attempt_cannot_bind_orphan_bytes(stores) -> None:
    artifacts, metadata = stores
    run_id = metadata.create_run(plan_workflow(graph(), {}))
    attempt = metadata.start_attempt(run_id, "first")
    output = artifacts.publish(artifacts.stage(attempt, b"orphan"))
    metadata.fail_attempt(attempt, "failure before commit")
    with pytest.raises(StorageError):
        metadata.commit_outputs(attempt, {"result": output})
    with pytest.raises(StorageError):
        metadata.get_output(run_id, "first", "result")


def test_sequential_run_rejects_another_active_attempt(stores) -> None:
    _, metadata = stores
    definition = WorkflowDefinition("independent", (Node("a", "m:a", "1"), Node("b", "m:b", "1")))
    run_id = metadata.create_run(plan_workflow(definition, {}))
    metadata.start_attempt(run_id, "a")
    with pytest.raises(StorageError, match="one active"):
        metadata.start_attempt(run_id, "b")
