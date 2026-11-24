# Acceptance and validation

Status: planned runtime evidence, not executed tests. Reviewed: 2026-11-24.

| ID | Scenario | Expected evidence |
| --- | --- | --- |
| SC-01 | Valid branching graph; cycle; duplicate node; missing input/schema | Valid plan or precise rejection before workers execute |
| SC-02 | Synthetic transform/evaluate twice with one config change | Unique runs, frozen plans, refs, provenance/unknowns, inspect/export; no service/ML dependency |
| SC-03 | Fault before publication, before/after metadata commit | No partial output as success; dependents never see uncommitted output; identifiable orphan |
| SC-04 | Upstream exception | Preserved traceback/attempt, blocked dependents, nonzero failed run |
| SC-05 | Hand-calculated metrics, missing sample, evaluator crash, failed gate | Correct denominator/counts, distinct failure kinds, retained evidence |
| SC-06 | Compatible runs, then different dataset/evaluator/protocol | Explicit deltas or incompatibility, never unsupported winner |
| SC-07 | Interrupt, stop workers, resume; corrupt/remove output | Same plan and verified refs only; refuse uncertain ownership |
| SC-08 | Independently change input/config/version/code/environment/schema/external revision | Correct misses; hits retain origin without fake executions |
| SC-09 | Retry, long-running cancel, child process, parallel commits | Immutable attempts, no default effect replay, confirmed Windows/Linux cleanup and ownership |
| SC-10 | Canonical plans in two processes; unsupported schema | Identical bytes/digests under defined rules; explicit rejection |
| SC-11 | Declared secret fields and sentinel credentials | Framework capture excludes sentinels; arbitrary task-output limits documented |

Evidence records command, revision/dirty state, environment, expected/observed behavior, artifacts, and limitations. M1 covers basic Windows/Linux spawning; M2 covers recovery/cancel. Documentation checks alone establish no runtime platform support.

Overhead benchmarks need empty/branching graphs, small/large artifacts, warm/cold store, raw samples, and declared measurement boundaries. A single script does not demonstrate scaling. Prefer invariant/fault-boundary coverage over arbitrary percentage targets.

## Current repository checks

Run `python ops/scripts/check_docs.py` and `git diff --check`. The checker validates maintained text encoding/newlines/whitespace, local Markdown file links, and fence balance. It does not validate anchors, external links, Mermaid rendering, product demand, or runtime behavior. Review those separately.
