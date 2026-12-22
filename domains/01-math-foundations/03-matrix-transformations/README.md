---
kind: lesson
id: "01.03"
title: Matrix transformations
lang: en
status: ready
description: Predict how matrices reshape space, compose transformations, and connect determinants and eigenpairs to geometry.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "01.02"
    min_depth: L2
tags: [linear-algebra, transformations, eigenvalues]
---

# Matrix transformations

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Read a 2D transformation from the images of the basis vectors and apply rotation, scaling, shear, and reflection.
- Predict composition order and use the determinant to describe area, orientation, and collapse.
- Derive the eigenvalues of a small matrix, verify its eigenvectors, and explain when an eigenbasis exists.

## Read and run

Review matrix multiplication and the determinant from [01.02](../02-vectors-matrices-operations/README.md). Then read the [worked article](docs/en.md) and predict where each transformation sends `(2, 1)`.

From the repository root:

```shell
uv run --locked python domains/01-math-foundations/03-matrix-transformations/code/transformations.py
uv run --locked python -m pytest domains/01-math-foundations/03-matrix-transformations/code/test_transformations.py -q
uv run --no-project --python 3.15 --with numpy==2.5.5 python domains/01-math-foundations/03-matrix-transformations/code/compare_numpy.py
```

The lab scales `(2, 1)` by 3 along x and 2 along y and rotates it 90° counterclockwise. Scaling first gives approximately `(-2, 6)`. Rotating first gives approximately `(-3, 4)`. The composed transform has determinant `6`. The comparison checks transforms and eigenvalues with NumPy in an isolated environment.

## Reference output

After making your prediction, compare it with the [unit-square reference output](outputs/transformed-unit-square.md).

## Completion evidence

1. Draw or list the images of both standard basis vectors under scaling followed by rotation. Reconstruct the matrix from those columns and use it to predict the image of `(2, 1)`.
2. Explain the different results when reversing the order. Calculate the area and orientation of the transformed unit square. Predict what changes when the x scaling factor becomes zero.
3. For the triangular matrix in the article, derive its two eigenvalues and verify one nonzero eigenvector for each using `Av = λv`. Explain what happens when a real plane is rotated by 90° and you look for real eigenvectors.

Record the predictions, commands, and results. Continue with [01.04 Calculus for machine learning](../04-calculus-for-ml/README.md).
