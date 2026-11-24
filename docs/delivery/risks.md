# Risks and controls

Status: design risks. Owner: cuthanhcam. Reviewed: 2026-11-24; revisit at milestone gates.

| Risk | Consequence | Control / gate |
| --- | --- | --- |
| No recurring user pain | Maintenance exceeds benefit | Alternative trial/adoption evidence before expansion |
| Early services/multiple languages | Slow discovery and packaging complexity | ADR-0001; demand/profiling gates |
| Hidden external dependencies | Incorrect reuse | Explicit revisions, cache off by default, SC-08 |
| Effect replay after crash | Duplicate external effects | No exactly-once claim; destination idempotency |
| Split artifact/DB commit | False success or orphan bytes | Publish before metadata, digest verification, SC-03 |
| Worker survives cleanup | Concurrent ownership/resource leak | Refuse uncertain resume; OS process-tree tests |
| Trusted code mistaken for isolation | Host data exposure | Explicit trust boundary; remote threat model |
| Private data/secrets leak | Accidental disclosure | Redaction, synthetic/public fixtures, retention/access review |
| Misleading scores/timing | False improvement claims | Compatibility, missing policy, raw samples, judge calibration |
| License/name assumptions | Distribution conflict | PD-07/08 before public code release |
| Storage grows indefinitely | Disk exhaustion | Measure bytes/run; explicit retention/export before collection |

[Decisions](../product/decisions.md) owns unresolved choices and [backlog](backlog.md) owns corrective work. This register records consequences and controls.
