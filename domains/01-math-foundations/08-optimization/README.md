---
kind: lesson
id: "01.08"
title: Optimization with gradient descent
lang: en
status: ready
description: Compare repeated gradient steps against a direct least-squares fit and diagnose the effect of step size and feature scale.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "01.04"
    min_depth: L3
  - lesson_id: "01.17"
    min_depth: L3
tags: [gradient-descent, optimization, feature-scaling]
---

# Optimization with gradient descent

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Derive both gradient components of the mean squared loss and compute one full-batch update.
- Verify convergence to the direct fit on the shared dataset.
- Explain how rescaling a feature changes curvature and compare an unstable step size with a stable one.

## Read and run

Review [01.04 Calculus](../04-calculus-for-ml/README.md) and the [direct solution in 01.17](../17-linear-systems/README.md). Use the [worked article](docs/en.md) to predict the first update. Run the three comparisons from the repository root.

```shell
uv run --locked python domains/01-math-foundations/08-optimization/code/line_descent.py
uv run --locked python domains/01-math-foundations/08-optimization/code/line_descent.py --feature-scale 10 --steps 6
uv run --locked python domains/01-math-foundations/08-optimization/code/line_descent.py --feature-scale 10 --rate 0.005 --steps 800
uv run --locked python -m pytest domains/01-math-foundations/08-optimization/code/test_line_descent.py -q
```

On the original feature, the loss falls from `8.25` to `1.05` after one step and approaches `0.375`. Rescaling by 10 makes the same learning rate diverge. With rate `0.005`, the scaled run approaches the same fit in the original units.

## Reference output

See the [optimization trace](outputs/descent-comparison.md). All runs read the [same observations](../17-linear-systems/code/regression-points.csv).

## Completion evidence

1. Starting at zero, calculate the first gradient and update at rate `0.2`. Evaluate the resulting loss by hand.
2. Record initial, first-step, and final losses from both feature scales at rate `0.2`. Explain why the rescaled run diverges even though it can represent the same lines.
3. Run the rescaled problem at rate `0.005`. Convert its slope back to the original units and compare it with the fit from 01.17.

Continue with [02.01 What is machine learning](../../02-ml-fundamentals/01-what-is-machine-learning/README.md) to build a baseline and evaluate later observations.
