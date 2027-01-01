---
kind: lesson
id: "01.06"
title: Probability and distributions
lang: en
status: ready
description: Calculate discrete probabilities and use repeated simulations to explain sampling variation.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "00.01"
    min_depth: L3
tags: [probability, binomial-distribution, simulation]
---

# Probability and distributions

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Explain how events and random variables turn ordered outcomes into counts.
- Derive binomial probabilities, expectation, and variance under independent trials.
- Simulate batches and compare their distribution and mean with theory.

## Read and run

Verify the [development environment](../../00-setup-and-tooling/01-dev-environment/README.md). Read the [worked article](docs/en.md) and calculate the probability of at least two flags before running the lab from the repository root.

```shell
uv run --locked python domains/01-math-foundations/06-probability-and-distributions/code/binomial_lab.py
uv run --locked python domains/01-math-foundations/06-probability-and-distributions/code/binomial_lab.py --batches 100
uv run --locked python domains/01-math-foundations/06-probability-and-distributions/code/binomial_lab.py --seed 2028
uv run --locked python -m pytest domains/01-math-foundations/06-probability-and-distributions/code/test_binomial_lab.py -q
```

The model mean is `1.0` and its variance is `0.75`. The default simulation uses 10,000 batches and seed `2027`. Compare it with 100 batches and with seed `2028`. The lab uses Python's standard library.

## Reference output

Compare your results with the [counts and variation reference](outputs/binomial-counts.md).

## Completion evidence

1. Calculate the probability of at least two flags for four trials at `p=0.25`. Show which PMF entries you added.
2. Run two batch counts and at least two seeds. Record the means and explain how the model standard error depends on the batch count.
3. Change `p` to `0` and `1`. Predict the histograms before running the simulation. Explain what changes if the trials share a common cause.

Continue with [01.07 Bayes' theorem](../07-bayes-theorem/README.md).
