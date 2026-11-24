# Planning example

Status: runnable planner example; tasks are illustrative identities, not implemented computations.

From the repository root after syncing the environment:

```sh
python -m uv run cairn plan examples/planning/workflow.json
```

Expected order: normalize, evaluate. Expected digest: `6ff6cff36326a35a24ff818e63ad4d307df9295a3cafe6b9df809b2f03d62282`.

The planner deliberately does not import demo.tasks. It validates declared dependencies and freezes values. To inspect canonical bytes, supply `--output temp/plan.json` after creating temp/. Output parent directories must already exist. No .cairn runtime data is created.

Schema 1 rejects floating-point values and accepts safe integers only; see [the foundation ADR](../../docs/architecture/decisions/0002-python-project-foundation.md). This example does not execute normalization or evaluation.
