---
kind: lesson
id: "01.04"
title: Calculus for machine learning
lang: en
status: ready
description: Derive the gradient of a squared-error loss, check it with central differences, and measure how step size changes a gradient update.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "01.02"
    min_depth: L2
tags: [calculus, gradients, finite-differences]
---

# Calculus for machine learning

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Explain a derivative as a local rate of change and a partial derivative as a change with the other inputs fixed.
- Derive the weight and bias gradients of a line fitted by mean squared error.
- Check the gradient numerically and explain why a larger gradient step may increase loss.

## Read and run

Review the weighted sum and bias in [01.02](../02-vectors-matrices-operations/README.md). Then work through the [calculus article](docs/en.md) and predict the signs of both gradient components at `(w, b) = (1, 0)`.

Run from the repository root:

```shell
uv run --locked python domains/01-math-foundations/04-calculus-for-ml/code/calculus.py
uv run --locked python -m pytest domains/01-math-foundations/04-calculus-for-ml/code/test_calculus.py -q
```

## Reference output

Compare your predictions with the [derivative and update trace](outputs/gradient-check.md).

## Completion evidence

1. Derive both components of the gradient from the individual residuals. Use central differences to check them at a second parameter setting.
2. Explain why shrinking the finite-difference step first improves the cubic example and can eventually make subtraction unreliable in floating point.
3. Record the loss before an update and after updates with learning rates `0.1` and `1.0`. Explain the difference using the direction and the distance moved.

Continue with [01.05 Chain rule and automatic differentiation](../05-chain-rule-and-autodiff/README.md).
