---
kind: article
id: from-prediction-task-to-baseline
title: Start a machine learning task with a baseline
lang: en
status: ready
description: Frame a job-duration prediction task and measure a training-only baseline on later jobs.
derived_from: ["lesson:02.01"]
tags: [machine-learning, baselines, data-leakage]
publish: false
publication:
  slug: from-prediction-task-to-baseline
  subtitle: Define the target, prediction time, split, and metric before fitting a model
---

# Start a machine learning task with a baseline

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md) · [Python implementation](../code/runtime_baseline.py)

<!-- /cairn:repo-only -->

## Task and baseline

Before a build job starts, estimate how many seconds it will run so a queue can schedule work. Start with a simple prediction for every job, the average duration of earlier jobs. This baseline is a measured point of comparison for models that use more information.

## Data, target, and notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $x_i$, $y_i$ | x sub i, y sub i | Files changed and observed runtime in seconds for job $i$. |
| $\hat y_i$, $\bar y_{\mathrm{train}}$ | y hat sub i, training y bar | Predicted duration and mean duration of the training jobs. |
| $e_i=y_i-\hat y_i$ | error for job i | Seconds by which the observation exceeds the prediction. A positive error means the prediction was too small. |
| $m$ | m | Number of held-out jobs. |

The number of changed files is available when the job is queued. Runtime becomes available when the job finishes. Each row connects a possible feature with a label for supervised learning. Predicting duration is regression. Predicting a category such as whether a job will exceed a predeclared time budget is classification. Unsupervised learning can find structure in unlabeled job profiles, and reinforcement learning uses feedback from a sequence of scheduling decisions. The lab focuses on supervised regression.

## Fit on the past, evaluate on the future

A model learns its parameters from data. For the constant baseline, fitting means taking $\bar y_{\mathrm{train}}$. Learning a constant already creates a separation between fitting and evaluation. Use jobs 1–8 for fitting and jobs 9–12 for final evaluation. IDs stand for chronology in this synthetic dataset. That order matches the intended use on later jobs.

Inspect feature availability at prediction time. An end time recorded after a job finishes would reveal information about the answer. This is target leakage. Training on labels from jobs 9–12 would also contaminate the evaluation. In a larger project, choose models or settings using separate validation data, then use the final held-out data for an independent comparison.

## Evaluate the held-out errors

The first eight durations sum to 189 seconds, so the prediction is $189/8=23.625$ seconds for each later job. Compare it with the observed times 17, 29, 38, and 28. The first absolute error is $\lvert17-23.625\rvert=6.625$ seconds. Compute the mean absolute error (MAE) and root mean squared error (RMSE) on the four held-out rows.

$$
\operatorname{MAE}=\frac{1}{m}\sum_{i=1}^{m}\lvert e_i\rvert,
\qquad
\operatorname{RMSE}=\sqrt{\frac{1}{m}\sum_{i=1}^{m} e_i^2}.
$$

The lab gives MAE 7.6875 s and RMSE about 8.6395 s. Both metrics use seconds. Squaring before averaging makes RMSE particularly sensitive to larger errors. Job 11 has the largest absolute error here at 14.375 s. Keep these four rows and both metrics fixed for the first model comparison.

## Interpretation and limits

A model has a reason to use a feature when it improves on the baseline under the same evaluation design. A single four-job example only shows how that comparison works. In practice, inspect errors by time and workload, define the cost of over- and underestimating, and collect enough later jobs to assess how consistent the improvement is. A reliable scheduling rule can also serve as a baseline when one already exists.
