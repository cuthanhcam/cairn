# Canonical backlog

Status: initial planner implementation underway; local storage adapters implemented; execution/evaluation runtime not delivered. Owner: cuthanhcam. Reviewed: 2026-11-24.

| ID | Priority / phase | Work and completion evidence | Depends on |
| --- | --- | --- | --- |
| B-01 | P0 discovery | Record user pain, current workflow, alternative trial, adoption observations | None |
| B-02 | P0 discovery | Review charter, business, scope, PD-01/02/03/05; record decisions/revisit triggers | B-01 |
| B-03 | P0 M0 | Review ADR-0001; spike Python versions, uv, CLI/schema libraries, Windows/Linux packaging | B-02 |
| B-04 | P0 M0 | Define TaskContext, ArtifactRef, manifest v1, canonical numbers, importability, golden fixtures | B-03 |
| B-05 | P0 M0 | Scaffold package and lint/type/test CI; implement DAG validation and SC-01/10 | B-04 |
| B-06 | P1 M1 | SQLite migration v1, append-only attempts and run transitions | B-05 |
| B-07 | P1 M1 | File staging, safe paths, publish/verify, crash-boundary fixtures | B-04 |
| B-08 | P1 M1 | Importable subprocess entrypoint and sequential coordinator with blocked dependents | B-06/07 |
| B-09 | P1 M1 | Evaluation schema, exact-match fixture, gates, compatible comparisons | B-08 |
| B-10 | P1 M1 | CLI run/inspect/compare/export, redaction, synthetic acceptance journey | B-09 |
| B-11 | P1 publication gate | License/dependency obligations and package/import naming resolved before public code distribution | PD-07/08/09 |
| B-12 | P2 M2 | Frozen resume and corrupt-artifact rejection | B-10 |
| B-13 | P2 M2 | Retry/cancel, process-tree tests, side-effect policy | B-12 |
| B-14 | P2 M2 | Pure-task cache, invalidation fixtures, reuse provenance | B-12 |
| B-15 | P2 M2 | Bounded concurrency after verified single-writer/failure semantics | B-13/14 |
| B-16 | P2 M3 | Retrieval fixture, parameter matrix, benchmark protocol/raw evidence | M2 gate |
| B-17 | Conditional | Validate remote demand and operating model before implementation | PD-10 |

Progress on 2026-11-24: B-03 is In progress (Python/tooling implemented and locally checked; review remains open); B-04 is In progress (frozen plan and binding contracts implemented, TaskContext/artifact byte IO implemented, worker serialization and typed IO pending); B-05 is In progress (scaffold, graph validation, tests and CI added; Windows/Linux hosted matrix passed; see the [planning review](m0-planning-review.md)). B-06 and B-07 have an implemented local adapter baseline (schema v1, transactions, staging/publication/integrity); executor integration and process-crash recovery evidence are still pending. B-08 onward remain Open. See the [local storage guide](../development/local-storage.md). The maintainer authorized beginning implementation while product discovery continues.

Use the [discovery protocol](../research/product-discovery.md) for B-01. Start implementation at B-03/B-04 after discovery review, rather than building a remote platform. Update status and evidence here; other pages describe outcomes rather than competing task lists.
