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

Next is `01.06 Probability and distributions`. Later work draws on domain 20 for small data checks and domain 02 for regression and classification baselines.

The first checkpoint combines a correct derivation, a tested implementation, and an evaluation on held-out data with an explanation of uncertainty.
