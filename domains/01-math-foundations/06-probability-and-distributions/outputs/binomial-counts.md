---
kind: reference
id: binomial-counts-and-variation
title: Reference result for binomial counts and variation
lang: en
status: ready
description: Compare the exact flag probabilities and mean with fixed-seed simulations at two sample sizes.
derived_from: ["lesson:01.06"]
publish: false
---

# Reference result for binomial counts and variation

For [lesson 01.06](../README.md), each batch contains four independent trials with a flag probability of 0.25. The theoretical masses for counts 0 through 4 are `(81, 108, 54, 12, 1) / 256`. The population mean is 1 and the variance is 0.75.

| Batches | Seed | Counts for 0, 1, 2, 3, and 4 flags | Sample mean | Model standard error |
| ---: | ---: | --- | ---: | ---: |
| 100 | 2027 | 38, 40, 17, 5, 0 | 0.8900 | 0.086603 |
| 10000 | 2027 | 3066, 4292, 2102, 501, 39 | 1.0155 | 0.008660 |
| 10000 | 2028 | 3122, 4260, 2094, 490, 34 | 1.0054 | 0.008660 |

Run the three simulation commands on the lesson page from the repository root. The standard error is the model's standard deviation of the sample mean across repeated runs. A tenfold reduction follows from a hundredfold increase in batch count. The two 10,000-batch runs still have different means. The zero count for four flags in the small run follows from having few opportunities to see an event with probability 1/256.
