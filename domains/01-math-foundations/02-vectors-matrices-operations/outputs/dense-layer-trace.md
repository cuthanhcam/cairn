---
kind: reference
id: dense-layer-trace
title: Dense layer reference trace
lang: en
status: ready
description: Trace a batch through matrix multiplication, bias broadcasting, and ReLU, then check the effect of changing one bias.
derived_from: ["lesson:01.02"]
publish: false
---

# Dense layer reference trace

This trace records the intermediate arrays that the [lab](../README.md) uses to
explain bias broadcasting and ReLU. The input is a batch of two samples with
three features. The weight matrix has three input rows and two output columns.
In the trace, `X` is the batch, `W` the weight matrix, `b` the bias vector,
and `@` the Python matrix multiplication operator. ReLU replaces negative
entries with zero.

```text
X = ((1, 2, -1), (-1, 1, 2))
W = ((2, -1), (0, 3), (1, 1))
b = (1, -5)
```

| Stage | Shape | First sample | Second sample |
| --- | --- | --- | --- |
| Matrix product `X @ W` | `(2, 2)` | `(1, 4)` | `(0, 6)` |
| Add `b` to each row | `(2, 2)` | `(2, -1)` | `(1, 1)` |
| Apply ReLU | `(2, 2)` | `(2, 0)` | `(1, 1)` |
| Apply ReLU using bias `(1, -3)` | `(2, 2)` | `(2, 1)` | `(1, 3)` |

The bias change shifts the second output feature of both samples before activation.
The first sample's second value goes from `-1` to `1` before ReLU, so its reported
output changes from `0` to `1`. The first output feature of each sample stays unchanged.

Run from the directory containing [matrices.py](../code/matrices.py).

```shell
uv run --locked python -c "from matrices import dense_relu, matmul; x=((1,2,-1),(-1,1,2)); w=((2,-1),(0,3),(1,1)); rows=matmul(x,w); print(rows); print(tuple((a+1,b-5) for a,b in rows)); print(dense_relu(x,w,(1,-5))); print(dense_relu(x,w,(1,-3)))"
```
