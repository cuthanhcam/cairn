---
kind: lesson
id: "02.02"
title: Linear regression
lang: en
status: ready
description: Fit a line from training jobs and use the fixed holdout to compare it with the constant baseline.
domain_id: "02"
target_depth: L3
prerequisites:
  - lesson_id: "02.01"
    min_depth: L3
  - lesson_id: "01.17"
    min_depth: L3
tags: [linear-regression, least-squares, evaluation]
---

# Linear regression

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Derive the intercept and slope by centering the training feature and target.
- Check a from-scratch fit against Python's standard-library regression.
- Compare held-out MAE and RMSE, inspect a residual, and identify an extrapolation.

## Read and run

Review the [evaluation split in 02.01](../01-what-is-machine-learning/README.md) and the [normal equations in 01.17](../../01-math-foundations/17-linear-systems/README.md). Read the [worked article](docs/en.md) and predict job 9's duration from the coefficients before running the lab from the repository root.

```shell
uv run --locked python domains/02-ml-fundamentals/02-linear-regression/code/runtime_regression.py
uv run --locked python -m pytest domains/02-ml-fundamentals/02-linear-regression/code/test_runtime_regression.py -q
```

The line gives held-out MAE `2.5011` s and RMSE `2.6919` s. The baseline on the same rows gives `7.6875` s and `8.6395` s, respectively.

## Reference output

See the [held-out model comparison](outputs/held-out-regression.md). Both models use the [same training jobs](../01-what-is-machine-learning/code/fixtures/runtime-train.csv) and the [same later jobs](../01-what-is-machine-learning/code/fixtures/runtime-held-out.csv).

## Completion evidence

1. Recover intercept `b` and slope `w` from the training means and centered sums. Verify both against the library, then calculate the prediction for job 9 by hand.
2. Compare both models on the fixed holdout. Explain why job 11 is an extrapolation and compare its residual with job 12's.
3. Explain what the four jobs demonstrate and propose one way to collect stronger evaluation evidence without using these held-out labels for fitting.

The next planned lesson is `02.03 Logistic regression`.
