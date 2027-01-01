---
kind: reference
id: held-out-runtime-regression
title: Reference comparison for held-out job durations
lang: en
status: ready
description: Compare the constant baseline, fitted regression, and individual residuals on four later jobs.
derived_from: ["lesson:02.02"]
publish: false
---

# Reference comparison for held-out job durations

In [lesson 02.02](../README.md), the fitted intercept is 12.536797 seconds and the slope is 2.861472 seconds per changed file. The fit and baseline use jobs 1–8. Run the command on the lesson page to compare both models on jobs 9–12. Values in the row table are rounded for display.

| Job | Files | Observed (s) | Fitted (s) | Observed minus fitted (s) |
| ---: | ---: | ---: | ---: | ---: |
| 9 | 2 | 17.000 | 18.260 | -1.260 |
| 10 | 5 | 29.000 | 26.844 | 2.156 |
| 11 | 8 | 38.000 | 35.429 | 2.571 |
| 12 | 4 | 28.000 | 23.983 | 4.017 |

| Model | MAE (s) | RMSE (s) |
| --- | ---: | ---: |
| Training-mean baseline | 7.6875 | 8.6395 |
| Linear regression | 2.5011 | 2.6919 |

The line improves the observed scores on this small synthetic comparison. Job 11 falls outside the training feature range, and job 12 has the largest absolute residual. These checks suggest distinct questions about feature range and missing information.
