---
kind: lesson
id: "01.07"
title: Bayes' theorem
lang: en
status: ready
description: Calculate a posterior from a base rate and two conditional alert rates, then verify it with a population table.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "01.06"
    min_depth: L2
tags: [bayes-theorem, conditional-probability, base-rate]
---

# Bayes' theorem

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Derive the Bayes update from the two forms of the joint probability.
- Use a population table to distinguish the probability of an alert given a defect from the probability of a defect given an alert.
- Implement the update and verify how changes to the base rate affect the posterior.

## Read and run

Review the event and probability model in [01.06](../06-probability-and-distributions/README.md). Read the [worked article](docs/en.md) and draw a two-by-two table for 10,000 items before running the lab from the repository root.

```shell
uv run --locked python domains/01-math-foundations/07-bayes-theorem/code/bayes_alert.py
uv run --locked python domains/01-math-foundations/07-bayes-theorem/code/bayes_alert.py --prior 0.10
uv run --locked python -m pytest domains/01-math-foundations/07-bayes-theorem/code/test_bayes_alert.py -q
```

The two runs give posterior probabilities of about `0.186722` and `0.555556`. The sensor's conditional alert rates stay at `0.90` and `0.08`.

## Reference output

Compare your derivation with the [quality alert reference table](outputs/alert-posterior.md).

## Completion evidence

1. Derive the total probability of an alert by summing the defective and sound contributions. Compute the posterior in the 2% case.
2. Change the base rate to 10%, predict the result using counts, and verify it against Python. Explain why alert rates alone leave the posterior undetermined.
3. Set both alert rates to `0.35`, then set both to `0`. Explain the meaning of the result or error in each case.

Continue with [01.15 Statistics for machine learning](../15-statistics-for-ml/README.md) in the first path.
