---
kind: article
id: first-held-out-linear-regression
title: Fit a line and test it on later jobs
lang: en
status: ready
description: Derive a simple linear regression fit and compare its held-out errors with a constant baseline.
derived_from: ["lesson:02.02"]
tags: [linear-regression, least-squares, held-out-evaluation]
publish: false
publication:
  slug: first-held-out-linear-regression
  subtitle: Turn a least-squares solution into a fair model comparison
---

# Fit a line and test it on later jobs

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md) · [Python implementation](../code/runtime_regression.py)

<!-- /cairn:repo-only -->

## Task and baseline

The constant baseline predicts 23.625 seconds for every build job. Can the number of changed files improve that prediction? Fit a line on jobs 1–8, then compare both models on jobs 9–12 with the same MAE and RMSE. Preserve the prediction-time rules from the baseline. The feature is available when a job is queued, and the runtime is observed after it finishes.

## Data, target, and notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $x_i$, $y_i$, $\hat y_i$ | x sub i, y sub i, y hat sub i | Files changed, observed runtime in seconds, and predicted runtime for job $i$. |
| $b$, $w$ | b, w | Intercept in seconds and slope in seconds per file. |
| $\bar x$, $\bar y$ | x bar, y bar | Feature and target means calculated using only training jobs. |
| $r_i=y_i-\hat y_i$ | residual for job i | Observed minus predicted duration. |

## Fit a line through centered quantities

The fitted line is $\hat y_i=b+wx_i$. Least squares minimizes the sum of squared training residuals. Setting the sum of residuals to zero gives $b=\bar y-w\bar x$. Substitute this expression into each residual, then set the dot product of the centered feature and the residual to zero. The result is

$$
w=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},
\qquad
b=\bar y-w\bar x.
$$

These are the same least-squares conditions as the two-column normal equations. Centering makes the role of feature variation explicit. If all feature values are equal, the denominator is zero and the data identify a constant prediction only. An iterative optimizer can fit the same objective. Here the direct calculation makes a useful independent reference.

## Evaluate the same rows

For the eight training jobs, $\bar x=3.875$ files and $\bar y=23.625$ s. The centered cross product is 82.625, and the centered sum of squares is 28.875. This gives $w\approx2.861472$ seconds per file and $b\approx12.536797$ seconds. Python's standard-library regression agrees with both coefficients. Job 9 has two changed files, so its prediction is about 18.260 s. The observed 17 s gives a residual near −1.260 s.

| Model | Held-out MAE (s) | Held-out RMSE (s) |
| --- | ---: | ---: |
| Training-mean baseline | 7.6875 | 8.6395 |
| Fitted line | 2.5011 | 2.6919 |

## Inspect the residuals and limits

The line improves both observed scores on this synthetic holdout. Job 11 has eight changed files, beyond the training maximum of seven, so its prediction extrapolates. Job 12 has four files, within the training range, yet has the largest absolute residual. Inspect workload and queue conditions as potential explanations before adding features. The slope summarizes an association under the fitted model. Estimating the causal effect of changing one more file would require a separate design.

The four held-out rows illustrate the comparison. More later observations and an evaluation that accounts for repeated jobs or shared workloads would be needed to estimate how reliably the gain generalizes. Additional features would extend the design matrix. As the model gets more flexible, model selection and regularization become part of the evaluation plan.
