---
kind: lesson
id: "01.15"
title: Statistics for machine learning
lang: en
status: ready
description: Build and test a confidence interval for a population mean, then explain sampling variability and coverage.
domain_id: "01"
target_depth: L3
prerequisites:
  - lesson_id: "01.06"
    min_depth: L3
tags: [statistics, sampling-variation, confidence-intervals]
---

# Statistics for machine learning

[Tiếng Việt](README.vi.md)

## Learning outcomes

- Distinguish a population parameter, sample estimate, standard deviation, and standard error.
- Derive a two-sided interval for a normal mean when the population deviation is known.
- Measure coverage under repeated sampling and explain what the result supports.

## Read and run

Review sampling variation in [01.06](../06-probability-and-distributions/README.md). Read the [worked article](docs/en.md), predict the ratio of the two interval widths, and run the lab from the repository root.

```shell
uv run --locked python domains/01-math-foundations/15-statistics-for-ml/code/mean_coverage.py
uv run --locked python domains/01-math-foundations/15-statistics-for-ml/code/mean_coverage.py --sample-size 100
uv run --locked python domains/01-math-foundations/15-statistics-for-ml/code/mean_coverage.py --seed 2028
uv run --locked python -m pytest domains/01-math-foundations/15-statistics-for-ml/code/test_mean_coverage.py -q
```

The seed-2027 runs report widths of about `12.3959` and `3.9199` ms. The 95% procedure covers the model mean in `1901/2000` and `1892/2000` trials, respectively.

## Reference output

Compare the runs with the [confidence interval coverage table](outputs/mean-interval-coverage.md).

## Completion evidence

1. Calculate the interval for a mean of `52` ms from `25` observations with population deviation `10` ms and confidence level `0.95`. Show the standard error and margin.
2. Repeat the lab at two sample sizes and a second seed. Compare width and coverage separately. Explain what can fluctuate when the model and confidence level are fixed.
3. Explain why correlated runs would affect the standard error and name one practical assumption to verify before interpreting an ML evaluation.

Continue with [01.17 Linear systems and least squares](../17-linear-systems/README.md).
