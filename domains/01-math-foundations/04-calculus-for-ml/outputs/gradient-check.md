---
kind: reference
id: gradient-check
title: Reference trace for derivative checking
lang: en
status: ready
description: Compare central differences with analytic derivatives and measure how two learning rates change the same regression loss.
derived_from: ["lesson:01.04"]
publish: false
---

# Reference trace for derivative checking

Use this trace after predicting the values for [lesson 01.04](../README.md). For
$f(x)=x^3$ at $x=2$, the analytic derivative is $12$.

| Central step | Estimated derivative | Error in exact arithmetic |
| --- | --- | --- |
| `0.1` | `12.010000` | `0.01` |
| `0.01` | `12.000100` | `0.0001` |
| `0.001` | `12.000001` | `0.000001` |

For inputs `(0, 1, 2)`, targets `(1, 3, 5)`, and initial `(w, b) = (1, 0)`,
both the analytic and numerical gradients round to `(-5.333333, -4.000000)`.
Here `w` is the slope, `b` the intercept, and the gradient is reported in that
order. Both learning-rate experiments start from the same parameters.

| State | Mean squared loss |
| --- | --- |
| Initial | `4.666667` |
| After one step at rate `0.1` | `1.282963` |
| After one step at rate `1.0` | `66.296296` |

The large step follows the downhill direction at the starting point, then moves far
enough to increase the loss. Reproduce the table from the repository root.

```shell
uv run --locked python domains/01-math-foundations/04-calculus-for-ml/code/calculus.py
```
