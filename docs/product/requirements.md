# Product requirements

Status: proposed acceptance contracts. Reviewed: 2026-11-24. All runtime evidence: pending.

| ID | Actor / trigger | Observable behavior | Milestone / acceptance |
| --- | --- | --- | --- |
| FR-01 | Developer submits graph | Reject cycles, duplicate IDs, unbound inputs, unsupported schemas before execution | M0 / SC-01 |
| FR-02 | Developer starts run | Freeze plan/config, snapshot inputs, create unique run and task-run identities | M1 / SC-02 |
| FR-03 | Coordinator receives output | Validate/publish bytes before committing success and releasing dependents | M1 / SC-03 |
| FR-04 | Task fails | Preserve error/logs, block downstream, nonzero outcome | M1 / SC-04 |
| FR-05 | Developer inspects/exports | Show inputs/outputs, attempts, versions, redacted config, environment and unknowns | M1 / SC-02 |
| FR-06 | Evaluator completes | Save versioned metrics, counts, evidence, and gate outcome | M1 / SC-05 |
| FR-07 | Developer compares | Require explicit baseline/candidate and compatible dataset/evaluator/samples/protocol | M1 / SC-06 |
| FR-08 | Developer resumes | Require same frozen plan, stopped prior workers, verified committed artifacts | M2 / SC-07 |
| FR-09 | Developer enables pure-task reuse | Key on declared code/inputs/config/environment/schema/external revisions; retain origin | M2 / SC-08 |
| FR-10 | Developer enables retry/cancel | Immutable attempts, no default side-effect replay, confirmed termination outcome | M2 / SC-09 |
| QR-01 | Developer uses core | No server, container engine, provider credential, or ML framework required | M1 / SC-02 |
| QR-02 | Maintainer claims OS support | Demonstrate process/filesystem semantics on Windows and Linux | M1 basic; M2 cleanup / SC-09 |
| QR-03 | Schema changes | Version contracts and reject unsupported forms explicitly | M0 onward / SC-10 |
| QR-04 | Developer supplies secrets | Exclude declared secrets from framework config/report capture and raw tokens from cache keys | M1 / SC-11 |

FR-03 depends on FR-02 and publication semantics; FR-06 on FR-03; FR-07 on FR-06; FR-08/09 on verified artifact integrity. Cache reuse never substitutes for a fresh benchmark measurement.

[Validation](../delivery/validation.md) defines acceptance IDs and evidence. The [domain model](../domain/model.md) owns identities and invariants. These requirements do not claim implemented functionality.
