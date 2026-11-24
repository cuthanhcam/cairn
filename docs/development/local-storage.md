# Local storage and task IO

Status: implemented adapter slice, 2026-11-24. Executor, worker protocol and public SDK compatibility remain pending.

## Responsibilities and API

| Component | Implemented responsibility |
| --- | --- |
| domain.artifacts.ArtifactRef | Frozen SHA-256, byte size, media type and schema version 1 |
| domain.artifacts.StagedArtifact | Frozen attempt UUID, staging UUID and expected byte reference |
| runtime.context.TaskContext | Read declared artifact inputs; stage each declared output once; expose a read-only staged-output snapshot |
| storage.artifacts.FileArtifactStore | stage, publish, read and verify bytes |
| storage.metadata.SQLiteMetadataStore | create_run, start_attempt, commit_outputs, fail_attempt, get_output, inspect_run, close |

TaskContext depends on an IO protocol, not SQLite or a concrete store. It cannot publish through its supported interface. This is a trusted-code API boundary, not a security sandbox. Close SQLiteMetadataStore in a finally block; worker processes must not receive this adapter.

Call create_run with a planner-produced FrozenPlan. Persisted canonical bytes are authoritative for node/output contracts. A run begins running, nodes pending. start_attempt verifies dependencies and integrity, then atomically records a running node/attempt. Only one attempt per node and one active attempt per run are supported. Readiness is checked during pending-to-running transition; no ready event history is implemented yet.

Publication belongs to the coordinator. commit_outputs requires exact declared output ports and already published, verified artifacts, then binds all outputs and success in one SQLite transaction. The last required success completes the run. fail_attempt preserves an error string, fails the run and blocks pending descendants. Unrelated pending nodes retain their state, but the failed run cannot start more work. Terminal attempts cannot be rewritten through these APIs.

get_output returns only committed successful output refs and verifies bytes again. inspect_run returns state, tasks and attempts; it does not claim complete provenance/export, log redaction, or execution reporting. Error strings are trusted diagnostic input and may contain sensitive data; do not pass credentials.

## Storage and limits

Metadata and artifacts share one local root. SQLite schema version 1 uses foreign keys and transactionally initializes its tables; unsupported versions are rejected without downgrade. Bytes are staged beneath UUID paths and content-addressed by SHA-256. No caller-provided filenames become storage paths.

Publication uses atomic hard-link creation and removes the staging name afterward. The filesystem must support hard links; failure is explicit with no partial content-copy fallback. Reads verify size and SHA-256. Equivalent bytes can have multiple media-type links without duplicate content files.

Use one trusted coordinator and local storage on NTFS/ext4-like filesystems. Multi-process ownership, hostile symlink protection, network filesystems, hard cancellation, power-loss durability, retries/resume, schema downgrade, artifact garbage collection, streaming of very large artifacts and full input provenance are not implemented. Current byte IO reads whole artifacts into memory.

Run the [demonstration](../../examples/storage/README.md). Acceptance tests in tests/integration/test_storage.py cover staged invisibility, corrupt bytes, deduplication, rejected paths, binding atomicity, SQL aborts, preserved failed history, downstream integrity and schema rejection. These simulate logical fault boundaries; they are not OS crash/power-loss tests.
