---
kind: reference
id: feature-scaling-descent-comparison
title: Reference gradient descent trace across feature scales
lang: en
status: ready
description: Compare stable and divergent gradient steps on the shared four-point regression problem.
derived_from: ["lesson:01.08"]
publish: false
---

# Reference gradient descent trace across feature scales

Run the three commands in [lesson 01.08](../README.md). Each run starts with intercept and slope zero and uses the [observations from 01.17](../../17-linear-systems/code/regression-points.csv). Mean squared loss starts at 8.25. The direct fit has loss 0.375.

| Feature scale | Learning rate | Steps | Loss after step 1 | Loss after step 5 | Final loss |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0.2 | 80 | 1.05 | 0.38148 | 0.375 |
| 10 | 0.2 | 6 | 20993.01 | 3.1104 × 10¹⁸ | 1.0852 × 10²² |
| 10 | 0.005 | 800 | 3.71675625 | 2.09034366 | 0.375002889 |

For feature scale 10 and learning rate 0.005, the final intercept is about 1.49814 and the slope reported in the original units is about 1.50062. Converting the scaled slope to the original units gives a direct comparison with the target coefficients (1.5, 1.5).
