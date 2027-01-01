---
kind: lesson
id: "02.01"
title: What is machine learning
lang: en
status: ready
description: Frame a supervised prediction task and measure a training-only baseline on later observations.
domain_id: "02"
target_depth: L3
prerequisites:
  - lesson_id: "00.01"
    min_depth: L3
tags: [machine-learning, baselines, evaluation]
---

# What is machine learning

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Define the prediction time, one available feature, and the label.
- Justify a chronological holdout and recognize a leakage source.
- Fit a constant baseline and calculate errors on the held-out jobs.

## Read and run

Check the [development environment](../../00-setup-and-tooling/01-dev-environment/README.md). Read the [worked example](docs/en.md) and find the training mean before running the lab from the repository root.

```shell
uv run --locked python domains/02-ml-fundamentals/01-what-is-machine-learning/code/runtime_baseline.py
uv run --locked python -m pytest domains/02-ml-fundamentals/01-what-is-machine-learning/code/test_runtime_baseline.py -q
```

The experiment fits eight synthetic jobs and evaluates four later jobs. Expected results are a constant prediction of `23.625` s, MAE `7.6875` s, and RMSE `8.6395` s.

## Reference output

Use the [held-out error table](outputs/runtime-baseline.md) to check your calculation. The fixed splits are in [training data](code/fixtures/runtime-train.csv) and [held-out data](code/fixtures/runtime-held-out.csv).

## Completion evidence

1. State what is known when a job is queued and what becomes the label after it finishes. Name one field that would leak the answer.
2. Calculate the training mean and the absolute error for job 9 by hand. Explain why the baseline stays fixed when a held-out observation changes.
3. Run the baseline, find the job with the largest absolute error, and explain why chronological evaluation matches the task.

Continue with [02.02 Linear regression](../02-linear-regression/README.md) on the same data split.
