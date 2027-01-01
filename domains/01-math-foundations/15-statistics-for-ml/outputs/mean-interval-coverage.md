---
kind: reference
id: normal-mean-interval-coverage
title: Reference result for normal-mean interval coverage
lang: en
status: ready
description: Compare the interval width and observed coverage in repeatable simulations of a normal mean.
derived_from: ["lesson:01.15"]
publish: false
---

# Reference result for normal-mean interval coverage

In [lesson 01.15](../README.md), draw independent normal durations with a mean of 50 ms and a known standard deviation of 10 ms. Build a two-sided 95% interval for each sample and count the intervals that contain 50 ms.

| Sample size | Seed | Intervals | Width (ms) | Covered |
| ---: | ---: | ---: | ---: | ---: |
| 10 | 2027 | 2000 | 12.3959 | 1901 / 2000 = 0.9505 |
| 100 | 2027 | 2000 | 3.9199 | 1892 / 2000 = 0.9460 |
| 10 | 2028 | 2000 | 12.3959 | 1909 / 2000 = 0.9545 |

Run the three simulations on the lesson page from the repository root. At a fixed confidence level and known deviation, interval width is proportional to the inverse square root of the sample size. The observed coverage proportions vary around 0.95 because each replicate can cover or miss the mean. The model standard error of a coverage proportion over 2,000 independent replicates is about 0.0049.
