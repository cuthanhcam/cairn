---
kind: article
id: matrix-shapes-and-dense-layers
title: How matrix shapes explain a dense layer
lang: en
status: ready
description: Follow a matrix calculation from individual entries to a batched dense layer, then use a 2 × 2 inverse to understand information loss.
derived_from: ["lesson:01.02"]
tags: [linear-algebra, matrix-multiplication, broadcasting]
publish: false
publication:
  slug: matrix-shapes-and-dense-layers
  subtitle: A shape-first walkthrough with a hand calculation and Python lab
---

# How matrix shapes explain a dense layer

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md) · [Python implementation](../code/matrices.py) · [NumPy comparison](../code/compare_numpy.py) · [Previous lesson](../../01-linear-algebra-intuition/README.md)

<!-- /cairn:repo-only -->

A dense layer compresses several operations into `relu(X @ W + b)`. The shapes tell you which values interact, how many outputs you get, and where a dimension error originated. Write them down before evaluating a single number.

## Notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| `X`, `W`, `b` | X, W, b | Batch of samples, weight matrix, and bias vector. Each row of `X` is one sample and each column of `W` produces one output feature. |
| `m`, `n`, `p` | m, n, p | Sizes of the row, shared, and output column axes in the product shape rule. |
| `X[i, j]` | X at row i, column j | An entry of a NumPy array, with indices starting at zero. The lab's nested tuples use `X[i][j]`. |
| $A$, $B$ and $a,b,c,d$ | capital A and B, lowercase a through d | Example matrices and the four entries of a generic 2 × 2 matrix in row order. The lowercase $b$ in the inverse formula is a matrix entry. |
| $A\odot B$, $AB$ | elementwise product, matrix product | NumPy writes these as `A * B` and `A @ B`, respectively. |
| $A^{-1}$, $I$ | inverse of A, identity matrix | When the inverse exists, $AA^{-1}=I$. The identity matrix leaves a vector unchanged. |
| $\max(0,z)$ | maximum of zero and z | ReLU applied to one pre-activation value $z$. |

## 1. Give every axis a meaning

A vector such as `(1, 2, -1)` can represent three features of one sample. A batch puts one sample on each row. In a batch with two rows and three columns, `X[1, 2]` is the third feature of the second sample. Transposing a matrix of shape `(m, n)` swaps the axes and gives shape `(n, m)`.

| Operation | Shape rule in this lab | What happens |
| --- | --- | --- |
| Addition or elementwise multiplication | Equal shapes → same shape | Combine entries with the same row and column. |
| Transpose | `(m, n) → (n, m)` | Row `i`, column `j` becomes row `j`, column `i`. |
| Matrix multiplication | `(m, n) @ (n, p) → (m, p)` | Pair each left row with each right column and compute a dot product. |
| Add a feature bias | `(m, p) + (p,) → (m, p)` | Add the same `p` offsets to every sample. |

## 2. Compute one entry before the whole matrix

Take $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$ and $B=\begin{bmatrix}2&0\\1&3\end{bmatrix}$. At the top-left entry, the elementwise product gives $1\cdot2=2$. The matrix product gives $1\cdot2+2\cdot1=4$, the dot product of the first row and first column. The full products are

$$
A\odot B=\begin{bmatrix}2&0\\3&12\end{bmatrix},
\qquad
AB=\begin{bmatrix}4&6\\10&12\end{bmatrix}.
$$

Matching output shapes can still produce different answers. In NumPy, `*` acts elementwise on arrays and `@` performs matrix multiplication. The Python lab uses an equal-shape helper for elementwise operations so the distinction is visible.

## 3. Follow a sample through the layer

Let `X` have shape `(2, 3)`, `W` shape `(3, 2)`, and `b` shape `(2,)`. The shared dimension 3 counts input features. The two columns of `W` contain the weights for the two output features. The lab uses:

```text
X = [[ 1, 2, -1],       W = [[2, -1],      b = [1, -5]
     [-1, 1,  2]]            [0,  3],
                             [1,  1]]
```

- Matrix multiplication gives rows `(1, 4)` and `(0, 6)`.
- Bias addition gives `(2, -1)` and `(1, 1)`. Broadcasting applies `(1, -5)` to each row. The trailing dimensions share length 2, and the implicit leading bias dimension has length 1, so it can be repeated across the batch.
- ReLU, defined by $\max(0,z)$, gives `(2, 0)` and `(1, 1)`.

With single-sample column-vector input, weights can be stored as one row per output. Here, samples are rows and weights for each output are columns. Transposing the weight representation connects the two layouts.

## 4. Ask whether the transformation can be undone

For a 2 × 2 matrix with rows $(a,b)$ and $(c,d)$, the determinant is $ad-bc$. When it is nonzero, the inverse is

$$
A^{-1}=\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}.
$$

The example $A$ has determinant $-2$. Verify $AA^{-1}=I$ by multiplying. A matrix with rows $(1,2)$ and $(2,4)$ has determinant zero. It sends both $(0,0)$ and $(2,-1)$ to $(0,0)$, so the original input cannot be recovered uniquely. This is why the lab checks for singularity.

The formula is for small examples. Nearly dependent rows can amplify rounding errors. For real linear systems, prefer a numerical solver and inspect conditioning where it matters. The NumPy comparison checks the small inverse and batched layer against library operations.
