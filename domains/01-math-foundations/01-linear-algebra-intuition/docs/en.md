---
kind: article
id: linear-algebra-intuition-and-projections
title: Linear algebra intuition
lang: en
status: ready
description: Use vector geometry to derive an orthogonal projection, then verify the result with a dot product and a least-squares check.
derived_from: ["lesson:01.01"]
tags: [linear-algebra, vectors, orthogonal-projection]
publish: false
publication:
  slug: linear-algebra-intuition-and-projections
  subtitle: From vector lengths and dot products to an orthogonal projection
---

# Linear algebra intuition

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md)

<!-- /cairn:repo-only -->

## Notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $v$, $u$ | v, u | Input vector and direction vector. The direction must satisfy $u\ne0$ so it spans a line. |
| $t$, $p$, $r$ | t, p, r | Scalar coefficient along $u$, projected vector $p=tu$, and residual vector $r=v-p$. |
| $u\cdot v$ | u dot v | Dot product, the sum of products of corresponding coordinates. |
| $\lVert v\rVert$ | norm of v | Euclidean length, the square root of the sum of squared coordinates. |
| $\Longrightarrow$ | implies | The condition on the left gives the conclusion on the right. |

## Coordinates, norm, and direction

A vector is an ordered set of coordinates. The order fixes the meaning of each component. For example, an input `(3, 4)` could represent two features with three and four units in their respective coordinates. Interpreted geometrically, its Euclidean norm is $\sqrt{3^2 + 4^2}=5$. Dividing by its norm gives the unit vector $(3/5, 4/5)$ in the same direction.

For Euclidean coordinates, the dot product sums componentwise products. Nonzero vectors are orthogonal when that sum is zero. The dot product also depends on length. Dividing it by the product of the vector norms gives the cosine of their angle.

## Derive a projection

Given an input vector $v$ and nonzero direction $u$, the closest point on the line spanned by $u$ has the form $p=tu$. At that point the residual $r=v-tu$ is perpendicular to the line. Otherwise a small move along the line in the direction of the residual's along-line component would reduce the squared distance. Therefore

$$
u\cdot(v-tu)=u\cdot v-t(u\cdot u)=0
\qquad\Longrightarrow\qquad
t=\frac{u\cdot v}{u\cdot u}.
$$

The denominator is positive for any nonzero $u$. Equivalently, expanding $\lVert v-tu\rVert^2$ gives a quadratic in $t$ with positive leading coefficient $u\cdot u$, so the stationary point is its unique minimum.

For $v=(3,4)$ and $u=(2,1)$, the numerator is $10$ and the denominator is $5$. Thus $t=2$, $p=(4,2)$, and $r=(-1,2)$. Two independent checks are $p+r=v$ and $r\cdot u=-2+2=0$. Rescaling the direction changes the coefficient $t$ but leaves the line and the projected point unchanged.

Projection is a building block for removing the part of one vector that points along another. For example, subtracting the projection of $v$ onto $u$ leaves an orthogonal candidate for a second basis vector. A zero residual in exact arithmetic means $v$ already lies on the span of $u$. This is the two-vector idea behind Gram–Schmidt.

## Connect it to an ML layer

For $v=(3,4)$, use a matrix with rows $(1,2)$ and $(-1,1)$. The output is $(11,1)$, since the first row computes $1(3)+2(4)$ and the second computes $-1(3)+1(4)$. A dense layer with column-vector input applies this operation with one row of weights per output unit. It can then add a bias and apply an activation.

## Check the implementation

<!-- cairn:repo-only -->

Read [the source](../code/projections.py), then run the commands on the lesson page.

<!-- /cairn:repo-only -->

The NumPy comparison solves the one-column least-squares problem independently of the hand-written coefficient. Use an absolute tolerance near zero because floating-point residuals can be slightly nonzero. The demo is sized for finite, moderate-magnitude inputs with matching dimensions.
