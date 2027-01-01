---
kind: domain
id: "01"
title: Mathematical foundations
lang: en
status: draft
knowledge_area: foundations
---

# Mathematical foundations

[Tiếng Việt](README.vi.md)

Develop the mathematics needed to explain, implement, and evaluate machine learning methods. The planned scope includes linear algebra, calculus, probability, statistics, optimization, and numerical methods. See the [learning overview](../../docs/learning-overview.md#01-mathematical-foundations) for the map.

## Available lessons

| ID | Lesson | Outcome |
| --- | --- | --- |
| 01.01 | [Linear algebra intuition](01-linear-algebra-intuition/README.md) | Derive and implement a projection, verify the residual, and interpret a matrix–vector transformation. |
| 01.02 | [Vectors, matrices, and operations](02-vectors-matrices-operations/README.md) | Predict shapes and implement a batched dense layer with bias broadcasting. |
| 01.03 | [Matrix transformations](03-matrix-transformations/README.md) | Compose transformations and explain area, orientation, and eigenvectors. |
| 01.04 | [Calculus for machine learning](04-calculus-for-ml/README.md) | Derive and check a regression gradient, then verify the effect of step size. |
| 01.05 | [Chain rule and automatic differentiation](05-chain-rule-and-autodiff/README.md) | Trace shared gradient paths and implement a scalar backward pass. |
| 01.06 | [Probability and distributions](06-probability-and-distributions/README.md) | Derive a binomial distribution and use repeated runs to explain sampling variation. |
| 01.07 | [Bayes' theorem](07-bayes-theorem/README.md) | Derive a posterior and verify how the base rate changes its value. |
| 01.08 | [Optimization with gradient descent](08-optimization/README.md) | Compare iterative and direct fits and explain the effect of rescaling on step size. |
| 01.15 | [Statistics for machine learning](15-statistics-for-ml/README.md) | Measure sampling variation and explain the coverage of a confidence interval for a mean. |
| 01.17 | [Linear systems and least squares](17-linear-systems/README.md) | Fit a line by elimination and verify that its residual is orthogonal to the design columns. |

Start with a working [development environment](../00-setup-and-tooling/01-dev-environment/README.md).

## Planned lessons for the first path

Use the [first learning path](../../learning-paths/01-core-foundations-and-ml.md) for the move into classical ML. Bring in the following foundation topics when the relevant labs need them. Lesson IDs stay fixed when the order changes.

| When | Lesson IDs and topics | Intended capability |
| --- | --- | --- |
| When a later lab needs them | 01.16 Sampling methods, 01.13 Numerical stability, 01.09 Information theory, 01.10 Dimensionality reduction, 01.11 Singular value decomposition | Extend the core with Monte Carlo methods, diagnose numerical errors, interpret cross-entropy, or explain PCA and low-rank approximations. |

## Mathematics checkpoint

1. Derive an orthogonal projection for a new vector pair and verify that the residual is perpendicular to the direction.
2. Derive a regression gradient, check it numerically at a new parameter setting, and compare the iterative fit with the direct solution. Explain the effect of step size under feature rescaling.
3. Compare repeated samples from a discrete probability model with its theoretical expectation. Report the assumptions, sample sizes, seeds, and observed variation.
4. Compare the width and coverage of confidence intervals at two sample sizes. Explain what the coverage rate describes.

Record the derivations and checks as [learning evidence](../../progress/README.md). The [classical ML checkpoint](../../learning-paths/01-core-foundations-and-ml.md#classical-ml-checkpoint) uses these foundations in a held-out evaluation.
