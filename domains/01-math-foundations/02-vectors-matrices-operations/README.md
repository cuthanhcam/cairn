---
kind: lesson
id: "01.02"
title: Vectors, matrices, and operations
lang: en
status: ready
description: Track matrix shapes, distinguish elementwise products from matrix multiplication, and build a dense layer with bias broadcasting.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "01.01"
    min_depth: L2
tags: [linear-algebra, matrix-multiplication, broadcasting]
---

# Vectors, matrices, and operations

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Predict shapes for elementwise operations, transpose, multiplication, and batched layer outputs.
- Implement matrix multiplication and add one bias per output feature across a batch.
- Use the determinant and inverse of a simple 2 × 2 matrix to explain when a transformation can be undone.

## Read and run

Review the dot product and matrix–vector example from [01.01](../01-linear-algebra-intuition/README.md). Then work through [the article and examples](docs/en.md), predicting each shape before running the lab.

From the repository root:

```shell
uv run --locked python domains/01-math-foundations/02-vectors-matrices-operations/code/matrices.py
uv run --locked python -m pytest domains/01-math-foundations/02-vectors-matrices-operations/code/test_matrices.py -q
uv run --no-project --python 3.15 --with numpy==2.5.5 python domains/01-math-foundations/02-vectors-matrices-operations/code/compare_numpy.py
```

The dense-layer demo produces `((2.0, 0.0), (1.0, 1.0))` with shape `(2, 2)`. The core lab uses the standard library. The last command runs the library comparison separately.

## Reference output

Use the [dense layer trace](outputs/dense-layer-trace.md) to check the intermediate arrays after computing one row yourself.

## Completion evidence

1. Compute one entry of the elementwise product and the corresponding entry of the matrix product by hand. Explain the difference.
2. Derive the dense layer's output shape and compute its first output row. Change the second bias from `-5` to `-3`, predict which outputs change, and verify your prediction.
3. Create a matrix with proportional rows. Explain why the inverse fails and compare that failure with the result for the invertible example.

Record your predicted shapes, commands, observed results, and one explanation of a mismatch or rejected input. Continue with [01.03 Matrix transformations](../03-matrix-transformations/README.md).
