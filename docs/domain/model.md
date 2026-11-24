# Domain model and invariants

Status: proposed contract. Reviewed: 2026-11-24.

| Entity | Meaning | Identity |
| --- | --- | --- |
| WorkflowDefinition | Declared DAG before execution | Name and definition digest |
| TaskDefinition | Importable callable, version, IO schema, execution policy | Task identity and explicit version |
| Node | One task invocation in a graph | Unique node_id within definition |
| Run | Execution of a frozen plan | UUID; never substitute content digest |
| TaskRun | Logical work of a node within a run | run_id and node_id |
| Attempt | One execution attempt | task_run_id and attempt number |
| Artifact | Immutable bytes with format/schema metadata | Content digest; interpretation metadata retained on references |
| DatasetSnapshot | Manifest of samples and content digests | Snapshot digest |
| EvaluationSpec | Dataset, evaluator, aggregation, thresholds | Canonical versioned specification digest |
| EvaluationResult | Measurements, per-item results, evidence | Artifact bound to producing attempt |
| Experiment | Runs answering one declared question | UUID and declared comparison dimensions |

One definition may appear in many nodes. A TaskRun has append-only attempt history and at most one committed effective result. Equivalent bytes can share storage while references declare different interpretation metadata.

## Invariants

| ID | Rule |
| --- | --- |
| INV-01 | Reject cycles, duplicate node IDs, and unbound required inputs. |
| INV-02 | Submitted plans are immutable; graph/config changes create new runs. |
| INV-03 | Dependents only read committed successful outputs. |
| INV-04 | Published artifact bytes are immutable and verified on read. |
| INV-05 | Failed/cancelled attempts never publish successful output bindings. |
| INV-06 | Measurements identify evaluator version, dataset, unit, direction, and counts. |
| INV-07 | Resume uses the same frozen plan; cross-run reuse is separate. |
| INV-08 | Missing Git/environment information is explicitly unknown, never fabricated. |
| INV-09 | Cache hits retain origin and do not invent worker execution attempts. |

## Lifecycle

```mermaid
stateDiagram-v2
    [*] --> pending
    pending --> ready: dependencies committed
    pending --> blocked: upstream failed
    ready --> running: start attempt
    ready --> cancelled: explicit cancellation
    running --> succeeded: outputs committed
    running --> failed: execution or validation error
    running --> cancelled: termination confirmed
    failed --> ready: opt-in retry, new attempt
```

This is a target lifecycle across milestones. Retry preserves earlier attempts. M2 cache hits transition ready to succeeded with `reused_from`, without spawning a worker. Pending nodes can be cancelled with their run. M0 must finalize detailed transition tables before the corresponding implementation.

Run lifecycle: created → running → succeeded, failed, or cancelled. M2 recovery may classify a stopped run left running as interrupted; explicit resume can return it to running. A run succeeds only if all required nodes succeed. No optional nodes or continue-on-error policy initially.

An evaluator can succeed computationally while its quality gate fails. Preserve EvaluationResult, fail the run with `failure_kind=quality_gate`, and distinguish this from evaluator execution failure. Stop scheduling dependent work after a failed gate; retain the report.
