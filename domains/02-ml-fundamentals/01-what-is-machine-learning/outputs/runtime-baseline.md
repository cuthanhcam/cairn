---
kind: reference
id: chronological-runtime-baseline
title: Reference runtime baseline and held-out errors
lang: en
status: ready
description: Check the constant fitted on eight earlier jobs and its errors on four later jobs.
derived_from: ["lesson:02.01"]
publish: false
---

# Reference runtime baseline and held-out errors

In [lesson 02.01](../README.md), the total duration of jobs 1–8 is 189 seconds. Use the training mean of 23.625 seconds to predict every later job. Signed error is observed minus predicted.

| Held-out job | Observed (s) | Predicted (s) | Signed error (s) |
| ---: | ---: | ---: | ---: |
| 9 | 17 | 23.625 | -6.625 |
| 10 | 29 | 23.625 | 5.375 |
| 11 | 38 | 23.625 | 14.375 |
| 12 | 28 | 23.625 | 4.375 |

Run the command on the lesson page to reproduce MAE 7.6875 s and RMSE 8.6395 s. The fitted constant uses the training durations. The held-out durations provide the four errors.
