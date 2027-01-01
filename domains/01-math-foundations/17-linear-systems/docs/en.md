---
kind: article
id: linear-systems-and-least-squares
title: From solving two equations to fitting a line
lang: en
status: ready
description: Use elimination to solve a small system and relate the least-squares normal equations to an orthogonal residual.
derived_from: ["lesson:01.17"]
tags: [linear-algebra, linear-systems, least-squares]
publish: false
publication:
  slug: linear-systems-and-least-squares
  subtitle: Use the geometry of projection to explain a regression fit
---

# From solving two equations to fitting a line

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md) · [Python implementation](../code/linear_fit.py)

<!-- /cairn:repo-only -->

## Question and takeaway

Try to fit a single line through the four points $(-1,0)$, $(0,2)$, $(1,2)$, and $(2,5)$. Each point imposes one equation on the same intercept and slope. The first two points force a line that would predict 4 at input 1. The actual target there is 2. Least squares finds the closest attainable prediction vector by projecting the targets onto the design columns.

## Concepts and notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $M\theta=q$ | M times theta equals q | A square system with coefficient matrix $M$, unknown vector $\theta$, and right-hand side $q$. |
| $\theta=(b,w)$ | theta, b and w | Greek theta names the parameter vector. Latin $b$ is the intercept and $w$ is the slope. |
| $X$, $X^\top$ | X, X transpose | The design matrix with one observation per row, and its transpose. Each row is $(1,x_i)$. |
| $x_i$, $y_i$, $y$, $\hat y$ | x sub i, y sub i, y, y hat | Feature and target of row $i$, the vector of observed targets, and the fitted vector $X\theta$. |
| $r=y-\hat y$, $\lVert r\rVert^2$ | residual r, squared norm of r | Observed minus fitted values, and the sum of their squared differences. |

Each row of a linear system gives a constraint. Each column gives a direction that the coefficients combine. For fitting, the columns of $X$ are the constant-one vector and the observed feature vector. Their span contains all attainable predictions. If the feature is constant, both columns point in the same direction and the data cannot distinguish both coefficients.

## Eliminate a variable, then apply the same idea to least squares

To solve a two-row system, subtract a multiple of the first row from the second. Apply the same subtraction to the right-hand side. This leaves a second equation with one unknown. Solve it and substitute into the first. Choosing the larger available pivot in the first column by swapping rows can avoid division by zero and limit the initial elimination multiplier.

In a least-squares fit, the best prediction is the one whose residual is orthogonal to both design columns. Otherwise, moving the prediction slightly along a component of the residual in their span would decrease the squared distance. Orthogonality gives $X^\top(y-X\theta)=0$, which we can rearrange as

$$
(X^\top X)\theta=X^\top y.
$$

These are the normal equations. They produce a square system in the coefficients even when the original data provide more rows than unknowns. If the columns are independent, the normal equations have a unique solution.

## Worked example and verification

For the four observations, the feature sum is 2, the sum of squared features is 6, the target sum is 9, and the sum of feature-target products is 12. This gives

$$
\begin{bmatrix}4&2\\2&6\end{bmatrix}
\begin{bmatrix}b\\w\end{bmatrix}
=\begin{bmatrix}9\\12\end{bmatrix}.
$$

Subtract half of the first equation from the second. The result is $5w=7.5$, and substitution gives $b=w=1.5$. The fitted values are $(0,1.5,3,4.5)$, with residual $(0,0.5,-1,0.5)$. The residual sums to zero and its dot product with the feature column is $-1+1=0$. The standard-library regression returns the same coefficients. Its residual and the mean squared loss of 0.375 provide a reference for checking a gradient-based solver.

## Interpretation and limits

The lab uses normal equations and direct elimination for a small, well-scaled problem. Forming $X^\top X$ amplifies numerical sensitivity when columns are nearly dependent. Established least-squares routines can solve using a QR decomposition or singular values and diagnose the rank when coefficients are ambiguous. A small training residual establishes fit on these observations. Evaluating how the line predicts new data requires a separate held-out check.
