---
kind: reference
id: quality-alert-posterior-table
title: Reference table for a quality alert
lang: en
status: ready
description: Compare the defect probability after an alert in two populations with different base rates.
derived_from: ["lesson:01.07"]
publish: false
---

# Reference table for a quality alert

In [lesson 01.07](../README.md), compare 10,000 hypothetical items at each defect rate. A defective item triggers an alert with probability 0.90 and a sound item triggers one with probability 0.08. The table shows expected counts under those assumptions.

| Prior defect rate | Defective and alerted | Defective and quiet | Sound and alerted | Sound and quiet | Defective among alerts |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2% | 180 | 20 | 784 | 9016 | 180 / 964 ≈ 18.67% |
| 10% | 900 | 100 | 720 | 8280 | 900 / 1620 ≈ 55.56% |

Divide genuine alerts by all alerts within each row to reproduce the posterior. The two runs on the lesson page reproduce the same fractions using probabilities. The sensor rates are fixed in this example, so the change comes from the different mix of defective and sound items.
