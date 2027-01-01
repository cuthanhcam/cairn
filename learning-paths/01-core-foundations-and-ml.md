---
kind: learning-path
id: core-foundations-and-ml
title: Core foundations and machine learning
lang: en
status: draft
---

# Core foundations and machine learning

[Tiếng Việt](01-core-foundations-and-ml.vi.md)

Use the [roadmap](../ROADMAP.md#first-learning-path) for dependencies and checkpoint criteria. Begin with these available lessons:

1. [00.01 Development environment](../domains/00-setup-and-tooling/01-dev-environment/README.md). Verify Git, uv, and the project's Python interpreter. Use NumPy when a lab requires it.
2. [01.01 Linear algebra intuition](../domains/01-math-foundations/01-linear-algebra-intuition/README.md). Derive projection, implement it, and check the residual.

3. [01.02 Vectors, matrices, and operations](../domains/01-math-foundations/02-vectors-matrices-operations/README.md). Predict shapes and verify one dense layer across a batch.

4. [01.03 Matrix transformations](../domains/01-math-foundations/03-matrix-transformations/README.md). Predict transformed points, verify the order, and connect determinants to area.

5. [01.04 Calculus for machine learning](../domains/01-math-foundations/04-calculus-for-ml/README.md). Check a regression gradient and compare two learning rates.

6. [01.05 Chain rule and automatic differentiation](../domains/01-math-foundations/05-chain-rule-and-autodiff/README.md). Build and check a backward pass for a shared computation.

7. [01.06 Probability and distributions](../domains/01-math-foundations/06-probability-and-distributions/README.md). Compare exact binomial probabilities and moments with repeated simulation.

8. [01.07 Bayes' theorem](../domains/01-math-foundations/07-bayes-theorem/README.md). Compute a posterior using the sensor's alert rates and the population's defect rate.

9. [01.15 Statistics for machine learning](../domains/01-math-foundations/15-statistics-for-ml/README.md). Compare confidence interval width and coverage under a known sampling model.

10. [01.17 Linear systems and least squares](../domains/01-math-foundations/17-linear-systems/README.md). Fit a line using elimination and verify its residual is orthogonal to both design columns.

11. [01.08 Optimization with gradient descent](../domains/01-math-foundations/08-optimization/README.md). Compare repeated updates against the direct fit and verify how feature rescaling changes the stable learning rate.

12. [02.01 What is machine learning](../domains/02-ml-fundamentals/01-what-is-machine-learning/README.md). Fit a constant baseline and score it on later jobs.

13. [02.02 Linear regression](../domains/02-ml-fundamentals/02-linear-regression/README.md). Fit a line on the same training data, check it with a library, and compare both models on the holdout.

Next is `02.03 Logistic regression`. Use domain 20 for small data checks alongside the first domain 02 labs, and bring in [additional math topics](../domains/01-math-foundations/README.md#planned-lessons-for-the-first-path) as needed.

## Mathematics checkpoint

Complete the [domain 01 checkpoint](../domains/01-math-foundations/README.md#mathematics-checkpoint). Bring a derivation, a numerical check, and simulations that explain sampling variation and confidence interval coverage.

## Classical ML checkpoint

1. Fit a constant baseline and a regression model. Verify the regression coefficients with a library on the same training data.
2. Justify the data split and metric. Report errors on held-out data and explain what the evaluation supports about generalization and uncertainty.
3. Save the runnable comparison, tests, and evaluation summary as [learning evidence](../progress/README.md).
