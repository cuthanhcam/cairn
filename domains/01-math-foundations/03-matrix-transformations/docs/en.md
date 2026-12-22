---
kind: article
id: matrix-transformations-and-eigenvectors
title: What a matrix does to space
lang: en
status: ready
description: Follow basis vectors through rotation, scaling, shear, and reflection, then read area and invariant directions from the same matrix.
derived_from: ["lesson:01.03"]
tags: [linear-algebra, transformations, eigenvalues]
publish: false
publication:
  slug: what-a-matrix-does-to-space
  subtitle: From the columns of a matrix to area, orientation, and eigenvectors
---

# What a matrix does to space

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md) · [Python implementation](../code/transformations.py) · [NumPy check](../code/compare_numpy.py)

<!-- /cairn:repo-only -->

A 2D matrix describes where a whole plane goes. To see how, start with the two coordinate axes. Then ask which directions survive the transformation and whether the transformed shape can be mapped back.

## Notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $A$, $v$, $Av$ | A, v, A times v | Transformation matrix, input column vector, and its image. The letters $x,y,z$ denote coordinates. |
| $e_1$, $e_2$ | e sub one, e sub two | Standard basis vectors along the x- and y-axes. |
| $R$, $S$, $RS$ | R, S, R times S | Rotation, scaling, and their composition with scaling applied first. |
| $\theta$ | theta | Greek letter for the rotation angle. The lab takes angles in degrees. |
| $\det(A)$ | determinant of A | In two dimensions its magnitude scales area and its sign tracks orientation when the determinant is nonzero. |
| $\lambda$, $I$ | lambda, identity matrix | Greek letter for an eigenvalue and the matrix that leaves every input unchanged. |
| $P$, $\operatorname{diag}(2,1)$ | P, diagonal matrix with entries two and one | $P$ collects the eigenvectors as columns. The diagonal matrix stores their corresponding eigenvalues in the same order. |
| $i$ | imaginary unit | The complex number satisfying $i^2=-1$. |

## 1. Read the columns as images of the basis

Use column vectors. Let $e_1=(1,0)$ and $e_2=(0,1)$. For any $(x,y)$,

$$
A(xe_1+ye_2)=xAe_1+yAe_2.
$$

The first column of $A$ is $Ae_1$, and the second is $Ae_2$. Once you know where those basis vectors go, any input follows as a weighted sum of the two columns. For example, an x-shear sends $e_1$ to $(1,0)$ and $e_2$ to $(1,1)$, so it sends $(2,1)$ to $2(1,0)+(1,1)=(3,1)$.

| Transformation | Matrix rows | Image of `(2, 1)` | Geometric effect |
| --- | --- | --- | --- |
| Scale x by 3 and y by 2 | `(3, 0), (0, 2)` | `(6, 2)` | Stretch each coordinate independently. |
| Rotate 90° counterclockwise | `(0, -1), (1, 0)` | `(-1, 2)` | Preserve distances and angles. |
| Shear along x | `(1, 1), (0, 1)` | `(3, 1)` | Shift x by y and preserve area. |
| Reflect across the x-axis | `(1, 0), (0, -1)` | `(2, -1)` | Preserve distances and reverse orientation. |

For an arbitrary angle $\theta$, the rotated first basis vector is $(\cos\theta,\sin\theta)$ and the second is $(-\sin\theta,\cos\theta)$. These two columns give the usual rotation matrix. A rotation about the z-axis in 3D uses the same operation on $(x,y)$ and keeps $z$ fixed. At 90°, it takes $(2,1,3)$ to $(-1,2,3)$.

## 2. Apply the matrix closest to the vector first

Let $S$ scale by $(3,2)$ and $R$ rotate by 90° counterclockwise. Scaling first means $R(Sv)=(RS)v$. For $v=(2,1)$, the intermediate point is $(6,2)$ and the final point is $(-2,6)$. Reversing the order gives $S(Rv)$, which goes through $(-1,2)$ and ends at $(-3,4)$.

To get the columns of $RS$ by hand, follow the basis vectors through both steps. The first goes from $(1,0)$ to $(3,0)$ to $(0,3)$. The second goes from $(0,1)$ to $(0,2)$ to $(-2,0)$. Applying the resulting matrix to $(2,1)$ gives $2(0,3)+(-2,0)=(-2,6)$.

## 3. Use the determinant to predict area and orientation

The images of the two basis vectors form the edges of the transformed unit square. If those columns are $(a,c)$ and $(b,d)$, their signed area is $ad-bc$. For $RS$, this is $0\cdot0-(-2)\cdot3=6$.

- The absolute value gives the area scale. A determinant of 6 means six times the original area.
- The sign tells you whether orientation is preserved or reversed. Reflection across the x-axis has determinant $-1$.
- A zero determinant means the columns span fewer than two dimensions. For example, scaling x by zero sends $(2,1)$ and $(8,1)$ to the same point, so the transform loses the original x coordinate.

## 4. Find the directions that stay on their lines

A nonzero vector $v$ is an eigenvector if $Av=\lambda v$. The eigenvalue $\lambda$ gives the signed scale along the line spanned by $v$. When $\lambda=0$, the transform collapses that line to the origin. To find the possible values of $\lambda$, solve $\det(A-\lambda I)=0$ so that $(A-\lambda I)v=0$ can have a nonzero solution.

For $A=\begin{bmatrix}2&1\\0&1\end{bmatrix}$, the characteristic equation is $(2-\lambda)(1-\lambda)=0$. At $\lambda=2$, use $v=(1,0)$. At $\lambda=1$, use $v=(-1,1)$. Multiplying confirms $A(1,0)=(2,0)$ and $A(-1,1)=(-1,1)$. These independent eigenvectors form a basis. With those vectors as columns of $P$, the matrix can be written as $P\operatorname{diag}(2,1)P^{-1}$.

Two contrasting shapes clarify when this description applies. The x-shear has a repeated eigenvalue 1 and only one independent eigenvector direction. A quarter turn has eigenvalues $i$ and $-i$ over the complex numbers. In the real plane, it turns every nonzero line by 90°, so there is no real eigenvector.

For PCA, this viewpoint is applied to a covariance matrix. Its eigenvectors give principal directions, and the corresponding eigenvalues give the variance along those directions. The lab computes roots of the 2 × 2 characteristic polynomial for small examples and checks them with NumPy. Use established numerical routines for larger or poorly scaled problems.
