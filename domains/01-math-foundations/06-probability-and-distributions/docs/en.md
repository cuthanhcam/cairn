---
kind: article
id: counting-events-with-probability-distributions
title: From individual outcomes to a probability distribution
lang: en
status: ready
description: Derive probabilities for the count of successes in four trials and use repeated simulation to check its expectation and variation.
derived_from: ["lesson:01.06"]
tags: [probability, binomial-distribution, simulation]
publish: false
publication:
  slug: counting-events-with-probability-distributions
  subtitle: Build a binomial model and check it with repeated samples
---

# From individual outcomes to a probability distribution

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md) · [Python implementation](../code/binomial_lab.py)

<!-- /cairn:repo-only -->

## Question and takeaway

A quality check runs on four independently generated items. Each check flags an item with probability 0.25. How often should a batch have at least two flags? Derive that probability first. Then repeat the batch to see why a sample average fluctuates even while the model stays fixed.

## Concepts and notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $\Omega$, $A$ | capital omega, A | The sample space of all outcomes and an event, which is a subset of that space. |
| $X$, $k$, $P(X=k)$ | X, k, probability that X equals k | The random count of flags, one possible count, and the probability of that count. |
| $n$, $p$, $\binom{n}{k}$ | n, p, n choose k | Trials in a batch, probability of a flag per trial, and number of ways to place $k$ flags among $n$ positions. |
| $E[X]$, $\operatorname{Var}(X)$ | expectation and variance of X | Model mean of a batch count and its expected squared deviation from that mean. |
| $m$, $\bar X$ | m, X bar | Number of simulated batches and the mean of their counts. |

An outcome in $\Omega$ records each trial in order. For example, `1010` and `0011` are different outcomes. The random variable $X$ assigns both outcomes the same count, 2. The event $A$ of at least two flags collects all outcomes with $X\ge2$. For a discrete variable, its probability mass function (PMF) gives a probability for each value. The masses add to 1. Summing the masses at 2, 3, and 4 gives $P(A)$.

## How the count distribution works

A single flag indicator is **Bernoulli**. It is 1 with probability $p$ and 0 with probability $1-p$. When the trials are independent and share the same $p$, their sum is **binomial**. Each ordered pattern with $k$ flags has probability $p^k(1-p)^{n-k}$. There are $\binom{n}{k}$ such patterns because choosing the flag positions fixes the outcome. Therefore

$$
P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}.
$$

One flag indicator has mean $p$ and variance $p(1-p)$. Adding means gives $E[X]=np$. Independence makes the pairwise covariances zero, so the count variance is $\operatorname{Var}(X)=np(1-p)$. Here the mean is 1 and the variance is 0.75 flags squared.

## Worked example and verification

For exactly two flags, choose two of the four positions in six ways. Each pattern has probability $(1/4)^2(3/4)^2$. This gives $P(X=2)=54/256$. Add $12/256$ for three flags and $1/256$ for four flags to get $P(A)=67/256$, about 26.17%.

The simulation counts uniform draws less than $p$ in each batch, then tallies a histogram across batches. With seed `2027`, the sample mean is `0.8900` over 100 batches and `1.0155` over 10,000 batches. The model standard error of the sample mean is $\sqrt{\operatorname{Var}(X)/m}$ for independent batches. It drops from about `0.0866` to `0.0087` here. A larger experiment typically estimates the mean more closely. Any particular run can deviate, so compare several seeds. At $p=0$ or $p=1$, every batch has a fixed count and the variance is zero. Those cases give exact checks for the implementation.

## Interpretation and limits

The binomial model requires a fixed trial count, constant flag probability, and independence. A shared machine fault could make flags arrive together, changing the count distribution. Choose a distribution from the measurement process. A **Poisson** model can describe counts in a fixed window under a constant rate and independent increments. A **normal** model can describe some continuous measurements. For a continuous variable, the probability density function (PDF) gives probabilities through area over an interval. The cumulative distribution function (CDF) gives $P(X\le x)$ for either kind of variable, by summing masses or integrating density.

The direct formula here is meant for small $n$. With larger values or extreme probabilities, use a tested statistical routine that handles very small probabilities. When a second check provides new evidence, conditional probability lets you update the initial assessment.
