---
kind: article
id: sampling-variation-and-confidence-intervals
title: How repeated samples give meaning to a confidence interval
lang: en
status: ready
description: Derive a confidence interval for a normal mean and compare interval width and coverage over repeated samples.
derived_from: ["lesson:01.15"]
tags: [statistics, sampling-variation, confidence-intervals]
publish: false
publication:
  slug: sampling-variation-and-confidence-intervals
  subtitle: Check a 95 percent interval under a model with known population variation
---

# How repeated samples give meaning to a confidence interval

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md) · [Python implementation](../code/mean_coverage.py)

<!-- /cairn:repo-only -->

## Question and takeaway

Suppose you estimate the average duration of a simulated job from ten runs. One sample gives one mean, and another can give a different mean. How much would the estimate vary if you sampled again? Build an interval for the average and measure how often the procedure covers the true mean in repeated experiments.

## Concepts and notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $\mu$, $\sigma$ | mu, sigma | Population mean and population standard deviation. Both use the units of the original measurement. |
| $X_i$, $n$, $\bar X$ | X sub i, n, X bar | Duration of run $i$, number of runs in one sample, and the sample mean. |
| $\sigma/\sqrt n$ | sigma over the square root of n | Standard error of the sample mean for independent observations with a shared variance. |
| $\alpha$, $z_{1-\alpha/2}$ | alpha, z at one minus alpha over two | Total probability outside the central region and the corresponding upper cutoff of the standard normal distribution. |

The sample mean describes the observed runs. It also estimates the population mean, which is the average across the process that generated the runs. The population standard deviation describes the spread of individual durations. The standard error describes the spread of sample means if we collect many independent samples of the same size. With independent runs of the same variance, averaging divides the variance by $n$, so taking the square root gives $\sigma/\sqrt n$.

## Derive an interval for the mean

Assume independent normal observations with known $\sigma$. Under that model, $(\bar X-\mu)/(\sigma/\sqrt n)$ follows the standard normal distribution. For a 95% interval, put 2.5% in each tail, so $\alpha=0.05$ and $z_{1-\alpha/2}\approx1.96$. Rearranging the central range for the standardized mean gives the interval

$$
\bar X\ \pm\ z_{1-\alpha/2}\frac{\sigma}{\sqrt n}.
$$

Before drawing each sample, the interval endpoints vary. Across repeated samples, 95% of intervals constructed this way contain the same fixed $\mu$ under the model. For an observed interval, coverage is a single yes-or-no outcome. An interval for a future individual run answers a different question.

## Worked example and verification

Simulate job durations with $\mu=50$ ms and $\sigma=10$ ms. With $n=10$, the half-width is $1.96(10/\sqrt{10})\approx6.20$ ms. The first sample for seed 2027 has mean 51.6436 ms. Its interval is about [45.4457, 57.8416] ms. It covers 50 ms.

The lab builds 2,000 intervals for each setting. With seed 2027, 1,901 intervals cover 50 ms at $n=10$, while 1,892 cover it at $n=100$. These estimates fluctuate around 95%. Increasing $n$ from 10 to 100 reduces the width from about 12.40 ms to 3.92 ms. The target coverage stays at 95% because the narrower interval reflects the smaller spread of the sample mean.

## Interpretation and limits

The simulation checks the procedure under a known model. In real measurements, $\sigma$ is usually estimated, and runs may be correlated by shared hardware or caching. The interval above relies on its model and sampling assumptions. A narrow interval around a biased estimate can still miss the target. When comparing ML models evaluated on the same examples, use their paired differences and account for how examples were selected. Report the size of an effect and whether it matters in practice alongside its uncertainty.
