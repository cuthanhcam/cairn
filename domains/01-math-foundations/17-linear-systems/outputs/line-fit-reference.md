---
kind: reference
id: four-point-linear-fit
title: Reference line fit and residual checks
lang: en
status: ready
description: Show the normal-equation fit and residual checks for four fixed observations.
derived_from: ["lesson:01.17"]
publish: false
---

# Reference line fit and residual checks

In [lesson 01.17](../README.md), the [input](../code/regression-points.csv) gives intercept $b=1.5$ and slope $w=1.5$. The residual is observed minus fitted value.

| Feature | Target | Fitted value | Residual |
| ---: | ---: | ---: | ---: |
| -1 | 0 | 0 | 0 |
| 0 | 2 | 1.5 | 0.5 |
| 1 | 2 | 3 | -1 |
| 2 | 5 | 4.5 | 0.5 |

The intercept column and the feature column both have zero dot product with the residual. Its squared norm is $1.5$, giving mean squared loss $0.375$ across four points. Run the command on the lesson page to check the fit against Python's standard-library regression.
