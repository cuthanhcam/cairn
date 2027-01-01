---
kind: lesson
id: "01.05"
title: Chain rule and automatic differentiation
lang: en
status: ready
description: Trace a shared computation graph by hand, implement scalar reverse-mode differentiation, and verify its gradients with finite differences.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "01.04"
    min_depth: L3
tags: [calculus, autodiff, computation-graphs]
---

# Chain rule and automatic differentiation

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Multiply local derivatives along each route in a computation graph and add contributions where paths meet.
- Explain the difference between forward and reverse propagation of derivative information.
- Implement reverse-mode differentiation for scalar addition and multiplication and check it with finite differences.

## Read and run

Review the numerical gradient in [01.04](../04-calculus-for-ml/README.md). In the [worked article](docs/en.md), predict the contribution of each route from `x` to the output before inspecting the code.

```shell
uv run --locked python domains/01-math-foundations/05-chain-rule-and-autodiff/code/autodiff.py
uv run --locked python -m pytest domains/01-math-foundations/05-chain-rule-and-autodiff/code/test_autodiff.py -q
```

## Reference output

Use the [forward and backward trace](outputs/backward-trace.md) once you have calculated the gradient by hand.

## Completion evidence

1. Show why the backward pass for `s * s` adds two contributions to `s`, and why both routes to `x` contribute.
2. Change `y` from `3` to `-1`, predict the new output and gradients, then run the example. Explain the result.
3. Compare reverse-mode derivatives with central differences at a nonzero point. Explain why floating-point results should be compared with a tolerance.

Continue with [01.06 Probability and distributions](../06-probability-and-distributions/README.md).
