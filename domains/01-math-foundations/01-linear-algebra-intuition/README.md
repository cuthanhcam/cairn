---
kind: lesson
id: "01.01"
title: Linear algebra intuition
lang: en
status: ready
description: Derive an orthogonal projection, implement it in Python, and check the geometry of the residual.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "00.01"
    min_depth: L3
tags: [linear-algebra, projections]
---

# Linear algebra intuition

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Explain vector norm, unit direction, dot product, and orthogonality in two dimensions.
- Derive and implement the projection of a vector onto a line through the origin.
- Interpret a matrix–vector product as several weighted sums of the same input features.

## Study and run

Verify [00.01 Development environment](../../00-setup-and-tooling/01-dev-environment/README.md), then read the [explanation and worked example](docs/en.md). Predict the projection and residual before running the code.

From the repository root:

```shell
uv run --locked python domains/01-math-foundations/01-linear-algebra-intuition/code/projections.py
uv run --locked python -m pytest domains/01-math-foundations/01-linear-algebra-intuition/code/test_projections.py -q
```

For input vector `(3, 4)` and direction `(2, 1)`, expect projection `(4.0, 2.0)`, residual `(-1.0, 2.0)`, residual dot direction `0.0`, and matrix output `(11.0, 1.0)`. The implementation uses the standard library.

For an independent library comparison, use an isolated run with the NumPy version used to verify this lesson:

```shell
uv run --no-project --python 3.15 --with numpy==2.5.5 python domains/01-math-foundations/01-linear-algebra-intuition/code/compare_numpy.py
```

## Reference output

After predicting the results, compare them with the [projection reference checks](outputs/projection-reference.md).

## Completion evidence

1. Derive the coefficient from the orthogonality of the residual. Explain why a zero direction has no usable coefficient.
2. Predict the result for `--vector 1 4 --onto 2 1`. Pass those arguments to the first command, then record whether the prediction matched and check the residual dot product.
3. Predict what happens if `--onto 2 1` becomes `--onto -4 -2`. Explain why rescaling a nonzero direction leaves the projected vector unchanged.
4. Use the matrix example to explain how one row produces one weighted sum. Record the command, observed output, and your explanation.

Continue with [01.02 Vectors, matrices, and operations](../02-vectors-matrices-operations/README.md).
