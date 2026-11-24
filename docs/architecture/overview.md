# Architecture overview

Status: proposed MVP architecture. Reviewed: 2026-11-24.

```mermaid
flowchart TD
    SDK[Python SDK and CLI] --> Planner[Planner and validator]
    Planner --> Coordinator[Local coordinator]
    Coordinator --> Worker[Task subprocess]
    Worker --> Staging[Staged bytes]
    Coordinator --> Metadata[(SQLite metadata)]
    Staging --> Store[Filesystem artifact store]
    Coordinator --> Store
    Metadata --> Report[Inspect and export]
    Store --> Report
```

## Responsibilities

The SDK declares definitions without executing computation. The planner validates and freezes a versioned plan. A single coordinator owns scheduling, state transitions, publication, and metadata writes. Workers execute invocations and return outcomes plus staged references; they do not schedule dependencies or mutate SQLite.

ArtifactStore owns bytes, safe paths, and integrity. MetadataStore owns identities, state, lineage, and indexes. Evaluation shares task execution while specializing result validation, gates, and comparison.

| Boundary | Contract sketch | Authority |
| --- | --- | --- |
| Planner | definition → frozen manifest or error | Validity and plan identity |
| Executor | execute(invocation) → outcome | Worker execution only |
| ArtifactStore | put / get / verify | Immutable bytes and integrity |
| MetadataStore | create_run / record_attempt / commit_output | Metadata transitions |
| Serializer | encode / decode with media_type and schema_version | Value interpretation |

These are responsibilities, not stable signatures. Initially only JSON-compatible values and file references cross process boundaries. Exclude arbitrary object transport and untrusted pickle. Use top-level importable task entrypoints, not transported closures.

## Flow and growth

Freeze plan → snapshot inputs → persist run → select ready node → stage invocation → execute → validate output → publish bytes → commit metadata → release dependents → report. [Execution and storage](execution-and-storage.md) defines failure boundaries.

If remote execution is justified, its control plane becomes sole authority for remote run state. Local runs retain their coordinator. Never let two schedulers own one run. A versioned JSON protocol carries importable entrypoints and artifact refs; leases/fencing must reject stale commits.

ASP.NET Core, PostgreSQL, object storage, and HTTP are remote candidates, not current dependencies. Authentication, quotas, retention, deployment, and trust boundaries need separate designs. gRPC requires measured need. Rust requires profiling and contract fixtures; avoid competing schedulers.
