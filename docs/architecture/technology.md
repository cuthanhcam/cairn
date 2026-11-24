# Technology direction

Status: proposed, pending M0 spike and ADR review. Reviewed: 2026-11-24.

| Component | Initial direction | Expansion trigger |
| --- | --- | --- |
| SDK/domain/planner/coordinator | One Python package | Preserve research API as contracts mature |
| Executor | Sequential subprocess | Verified failure semantics before bounded parallelism |
| Metadata/artifacts | stdlib sqlite3, filesystem, SHA-256 | Shared runs justify PostgreSQL/object storage |
| IO | Versioned JSON and file refs | Explicit Arrow/NumPy/tensor adapters when needed |
| Packaging | pyproject.toml, uv, committed lockfile | Pin supported versions during scaffold |
| CLI/schema | Typer/Pydantic candidates | Dependency/API spike before adoption |
| Checks | pytest, Ruff, type checker candidates | Configure with actual code and fixtures |
| Remote | Optional ASP.NET Core and HTTP | Validated ownership/operating requirements |
| Dashboard | CLI/JSON first; Blazor possible later | Evidence that CLI is insufficient |
| Native work | Optional Rust via PyO3/maturin or executable | Profiled hotspot and measurable target |
| Telemetry | Structured logs and run/attempt IDs | OpenTelemetry adapter when needed |

Python keeps tasks and evaluation in one ecosystem and reduces early deployment boundaries. Its overhead, isolation costs, and CPU limits need measurement. A .NET coordinator now creates a bridge before semantics stabilize; Rust adds FFI, packaging, and debugging cost without a measured bottleneck. Neither automatically improves remote API or GPU latency.

[uv's project guide](https://docs.astral.sh/uv/guides/projects/) informs lockfile/project workflow. [Python subprocess documentation](https://docs.python.org/3/library/subprocess.html) informs process execution; whole-process-tree cleanup remains OS-specific Cairn work. Reviewed 2026-11-24; supported runtime versions remain PD-09.
