# Proposed developer experience

Status: planning CLI implemented; runtime API below remains a non-runnable sketch. Reviewed: 2026-11-24.

The current command is `cairn plan <definition.json> [--output <path>]`; see the [runnable example](../../examples/planning/README.md).

The intended loop is declare, validate, run, inspect, compare. Declaration builds a graph without executing user functions. MVP considers top-level importable functions only; TaskContext/artifact IO is PD-06 and must be resolved in M0.

```python
# Illustrative future API: these runtime symbols do not exist yet.
from cairn import Workflow, task, LocalRunner

@task(version="1", cache=False)
def normalize(source):
    ...  # Artifact IO contract pending.

@task(version="1", kind="evaluation", cache=False)
def evaluate(candidate, reference):
    ...  # Return versioned EvaluationResult.

with Workflow("demo") as workflow:
    normalized = normalize(source=dataset_ref)
    report = evaluate(candidate=normalized, reference=labels_ref)

result = LocalRunner(root=".cairn").run(workflow)
```

`dataset_ref` and `labels_ref` are undefined placeholders. This is neither a runnable tutorial nor a compatibility commitment. Exclude transported closures/lambdas and arbitrary Python objects.

Proposed CLI:

```text
cairn run examples/demo.py:workflow
cairn inspect <run-id>
cairn compare <baseline-id> <candidate-id>
cairn export <run-id> --format json
```

Evaluation runs as a workflow task; a standalone evaluate command is not required for v0.1. Resume/cancel/cache belong to M2. Failures, failed gates, and incompatible comparisons return nonzero; exact exit codes need a pre-release contract.

Reports answer what ran, what changed, what failed, why a comparison is compatible, and which evidence supports a metric. Internal storage choices should not burden routine product use.
