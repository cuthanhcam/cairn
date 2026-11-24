# Product decision register

Status: working direction from the foundation and current brief. Owner: cuthanhcam. Reviewed: 2026-11-24.

A working baseline permits discovery; it does not imply recorded maintainer approval of every design choice. ADRs remain proposed until reviewed. Implementation status is separate from decision status.

| ID | Decision | Current direction | Evidence / gate |
| --- | --- | --- | --- |
| PD-01 | Product | Working baseline: local computational workflow framework with provenance and evaluation | User evidence and independent trials before v0.1 scope freeze |
| PD-02 | Initial user | Working baseline: Python-capable developer/research engineer on one workstation | Recurring pain and alternatives study |
| PD-03 | First workload | Working baseline: synthetic JSON transform and exact-match evaluation | Hand-calculated fixture and M1 journey |
| PD-04 | Architecture | Proposed: Python, sequential local coordinator, SQLite/files | M0 compatibility spike and ADR-0001 review |
| PD-05 | Differentiation | Hypothesis: connected graph, provenance, and comparison reduce reconstruction | Same journey against scripts and an existing tool |
| PD-06 | Task IO | Partial baseline: TaskContext byte IO, ArtifactRef and safe-integer canonical encoding implemented; worker serialization/typed IO remain open | Fixtures before executor implementation |
| PD-07 | Distribution identity | Open: package/import name and branding availability | Research before publication |
| PD-08 | License | Open; no license grant selected | Maintainer decision and dependency/upstream review before public code release |
| PD-09 | Python/dependencies | Implemented development baseline: Python 3.15.2, 3.12 compatibility, uv/Hatchling/pytest/Ruff/mypy; stdlib runtime | [ADR-0002](../architecture/decisions/0002-python-project-foundation.md); Windows/Linux checks pass on 3.12 and 3.15.2 |
| PD-10 | Remote product | Deferred; .NET control plane is one option | Shared-run demand, ownership, auth, leases, retention, and costs before M4 |
| PD-11 | Rust | Deferred optimization | Profiled bottleneck, baseline/target, packaging cost |
| PD-12 | Commercial model | Open; framework/research project first | Validated buyer and willingness to pay |
| PD-13 | Retention/export | Open beyond basic JSON reports | Portability and retention contract before remote rollout; no automatic deletion in MVP |

## Immediate decision agenda

Validate PD-01/02/05 through the [discovery protocol](../research/product-discovery.md), review scope and ADR-0001, then resolve PD-06/09 in M0. Naming/licensing precede public distribution. A server is unnecessary to learn these answers.

For each reviewed outcome record date, decision maker, evidence link, rejected alternatives, and revisit trigger. Keep unanswered questions visible instead of converting assumptions into verified claims.
