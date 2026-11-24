# Execution, storage, reuse, and provenance

Status: local artifact/metadata adapters implemented; executor and v0.2 behaviors remain proposed. Reviewed: 2026-11-24. [Scope](../product/scope.md) owns delivery boundaries.

## Local storage

Target project data root: `.cairn/`, containing `metadata.sqlite`, `artifacts/sha256/<digest>`, `runs/<run_id>/manifest.json`, and `staging/<attempt_id>/`. Store-generated paths prevent user filenames from determining physical paths. Only the coordinator writes SQLite. The current adapter persists plans in SQLite; separate runs/<run_id>/manifest.json files and executor integration are not implemented. See the [API guide](../development/local-storage.md).

Initial tables: runs, task_runs, attempts, artifacts, artifact_links. Add cache_entries in M2. Dataset/evaluation manifests are versioned JSON artifacts; specialized indexes follow demonstrated queries. Version migrations and never silently perform destructive downgrades.

## Publication and crashes

```mermaid
sequenceDiagram
    participant W as Worker
    participant C as Coordinator
    participant A as Artifact store
    participant M as SQLite
    W->>A: Write attempt staging bytes
    W->>C: Outcome and staged references
    C->>A: Validate schema/digest and publish bytes
    C->>M: Commit attempt and output bindings in transaction
    C->>C: Release dependents after commit
```

The implemented adapter publishes by atomic hard-link creation on the same local filesystem after validation, then removes staging. This refines the earlier rename proposal; see [ADR-0003](decisions/0003-local-storage.md). A crash before publication leaves staging. A crash after publication but before metadata commit leaves an orphan, not a successful task. Metadata must never reference unpublished bytes. Verify an existing digest path before deduplicating.

SQLite transactions do not include artifact files. Rename alone is not a power-loss durability guarantee. File/directory flushing, database settings, filesystem semantics, and OS failures need verification before such a claim. [SQLite's atomic commit discussion](https://www.sqlite.org/atomiccommit.html) informs the assumptions; this two-store protocol is Cairn's design.

v0.1 retains evidence without promising crash resume. M2 checks artifact existence/digest and requires prior workers to have stopped; refuse resume when ownership is uncertain. Remote leases/fencing are deferred.

## Retry, cancellation, and effects: M2

Retries default off. Opt-in needs exception allowlist, attempt limit, and backoff. A crash can follow an external request but precede commit; there is no exactly-once guarantee. Side-effect tasks need destination-specific idempotency or transactions; automatic retry/reuse/resume default off.

Timeout/cancellation requires subprocess ownership, termination, escalation, and OS-specific child cleanup. A cancellation request is not proof execution stopped. Test Windows/Linux child-process behavior before promising guarantees. GPU resources may need adapter-specific cleanup.

## Pure-task cache: M2

Resume continues a frozen run; cache reuses across runs. Pure tasks opt in explicitly. Key reuse by SHA-256 of a canonical versioned manifest including task import identity, explicit implementation version, code/build digest, input digests, config, serializer/schema version, environment fingerprint, and declared external revisions.

Canonicalization requires sorted keys, UTF-8, explicit numeric rules, no NaN/Infinity, and distinct missing/null. Numeric encoding is an M0 decision; never hash repr or addresses. Source hashes miss imported code and external state. Include Python/platform/lockfile digest and declare every relevant file/model/resource. Undeclared dependencies defeat correctness assurances.

Stochastic and LLM tasks default cache off; seeds do not ensure determinism. Replaying a saved response is historical reuse, not a new measurement. Benchmark repeats execute real work. Record hits/misses and reuse origin.

## Provenance and data

Record Git commit, dirty state/patch digest when available, input digests, task versions, redacted config, dependency lock digest, OS/architecture, Python, UTC timestamps, seeds, and executor settings. GPU adapters may add device/driver/runtime/model revisions. Unknown fields remain explicitly unknown.

Traceability explains how a result arose. Repeatability reruns the same setup. Reproducibility attempts to recreate conditions and results. Metadata supports these efforts without promising bit-identical output.

Exclude credentials from framework manifests and captured config/logs where controllable. Arbitrary task code may print secrets, so redaction is no universal prevention guarantee. Credential-dependent data needs a declared non-secret scope discriminator; never hash raw tokens into cache identity. Artifacts may contain sensitive data and inherit workstation access controls.

No automatic artifact deletion in MVP. Later mark-and-sweep should use committed refs, run without active writers, default to dry-run, and require retention/export acceptance before enabling deletion.
