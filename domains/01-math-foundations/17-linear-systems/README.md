---
kind: lesson
id: "01.17"
title: Linear systems and least squares
lang: en
status: ready
description: Use Gaussian elimination to solve a two-variable system and verify a least-squares fit through its residual.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "01.01"
    min_depth: L2
  - lesson_id: "01.02"
    min_depth: L2
tags: [linear-systems, least-squares, projections]
---

# Linear systems and least squares

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Use row operations and a pivot to solve a two-variable system.
- Derive the normal equations from residual orthogonality.
- Fit a line, compare it with a library result, and explain the singular case.

## Read and run

Review [01.01 projection](../01-linear-algebra-intuition/README.md) and [01.02 matrix operations](../02-vectors-matrices-operations/README.md). Read the [worked article](docs/en.md) and predict the fitted values for the four input points. Run the lab from the repository root.

```shell
uv run --locked python domains/01-math-foundations/17-linear-systems/code/linear_fit.py
uv run --locked python -m pytest domains/01-math-foundations/17-linear-systems/code/test_linear_fit.py -q
```

Both solvers give `intercept=1.5`, `slope=1.5`, and mean squared loss `0.375`. The residual sums to zero and has zero dot product with the feature column.

## Reference output

See the [fit and residual reference](outputs/line-fit-reference.md) and the [shared input data](code/regression-points.csv).

## Completion evidence

1. Derive the two equations from the four observations and solve them by hand. Verify both residual dot products.
2. Solve the system with rows `(0, 2)` and `(1, 3)` and right-hand side `(4, 8)`. Explain the row swap.
3. Replace the feature values with a constant. Explain which combination of the coefficients can still be identified and reproduce the singular-system result.

Continue with [01.08 Optimization with gradient descent](../08-optimization/README.md) and use the direct fit as a reference.
