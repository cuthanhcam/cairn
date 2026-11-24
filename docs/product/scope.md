# MVP scope: v0.1 local evidence loop

Status: working scope baseline, unimplemented. Reviewed: 2026-11-24.

## Acceptance journey

A developer uses a synthetic JSON dataset and a Python-defined static DAG. The workflow transforms data, evaluates exact-match results, persists artifacts and provenance, and exports a report. The developer changes one declared configuration value, runs again, and compares both runs on the same dataset and evaluator.

A deliberate upstream error preserves the failed attempt and blocks dependents. A valid evaluation below its threshold preserves the report and fails the run as a quality-gate failure. Changing dataset or evaluator makes a direct comparison incompatible rather than producing a winner.

## Included

| Capability | v0.1 boundary |
| --- | --- |
| Definition | Static DAG, unique node IDs, explicit bindings and versions |
| IO | JSON-compatible values and immutable file artifacts; versioned serializers |
| Execution | One local coordinator and sequential importable Python task subprocesses |
| Storage | SQLite metadata, SHA-256 filesystem artifacts, staged publication |
| Inspection | Run/attempt history, logs, redacted config, provenance, JSON export |
| Evaluation | Hand-calculated exact-match/accuracy, per-item evidence, denominator, gate |
| Comparison | Explicit baseline/candidate, compatible dataset/evaluator/protocol, deltas |

## Deferred and excluded

v0.2 adds explicit frozen-plan resume, opt-in retry, pure-task caching, timeout/cancellation, and bounded concurrency after failure tests pass. v0.3 adds parameter matrices, retrieval fixtures, and benchmark protocols. Versions express intent, not release dates.

Remote workers, .NET control plane, PostgreSQL, object storage, dashboards, and Rust acceleration require separate evidence gates. Streaming, durable business transactions, untrusted-code execution, production multi-tenancy, feature stores, full model registries, AutoML, notebook replacement, visual workflow editing, and Kubernetes scheduling are excluded from initial delivery.

No v0.1 crash resume, automatic retries/cache, exactly-once effects, hard cancellation, or universal bit-identical reproducibility is promised. Subprocesses execute trusted code and are not security sandboxes.

## Scope changes

An addition must name a blocked user job, explain why existing capability or an adapter is insufficient, define acceptance, and state displaced work. Update the [decision register](decisions.md), with an ADR for architectural semantics. [Requirements](requirements.md) and [validation](../delivery/validation.md) own the detailed acceptance contracts.
