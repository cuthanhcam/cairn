# Record learning evidence

Use the [ledger](ledger.md) to resume learning and see what you have demonstrated. The [knowledge depth model](../instruction.md#5-knowledge-depth-model) and the lesson's completion criteria guide the assessment.

1. Save a reviewed derivation, lab result, or short assessment note under `progress/evidence/<lesson-id>/`. Copy the [evidence template](../templates/learning-evidence.md) to a name such as `YYYY-MM-DD-projection-check.md`. A report or implementation elsewhere in the repository can serve as evidence if it already captures the result.
2. When the evidence supports a depth, add or update the entry for that lesson and date in [ledger.yaml](ledger.yaml). Use the lesson's stable ID and repository-relative paths. Keep multiple artifacts for the same lesson and date in one entry.
3. Run the commands below from the repository root. Review the generated link and the depth recorded in [ledger.md](ledger.md).

```shell
uv run --locked python -m scripts.build_ledger
uv run --locked python -m scripts.validate_repo
```

Example entry. Substitute the actual date, demonstrated depth, and a file the learner produced.

```yaml
- lesson_id: "01.01"
  recorded_on: "2026-01-01"
  achieved_depth: L3
  evidence:
    - label: Projection derivation and residual check
      path: progress/evidence/01.01/2026-01-01-projection-check.md
```

Keep worked reference answers in the lesson's `outputs/` and raw attempts or logs in `temp/`. For milestone reviews, use [snapshots](snapshots/README.md) to summarize the evidence and the next decision.
