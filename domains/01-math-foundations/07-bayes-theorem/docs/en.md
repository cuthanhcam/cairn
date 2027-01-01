---
kind: article
id: bayes-theorem-and-the-base-rate
title: What a quality alert tells you about a defect
lang: en
status: ready
description: Derive Bayes' theorem from a joint event and use a population table to see how the base rate changes the meaning of an alert.
derived_from: ["lesson:01.07"]
tags: [bayes-theorem, conditional-probability, base-rate]
publish: false
publication:
  slug: bayes-theorem-and-the-base-rate
  subtitle: Use natural frequencies to check a posterior probability
---

# What a quality alert tells you about a defect

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md) · [Python implementation](../code/bayes_alert.py)

<!-- /cairn:repo-only -->

## Question and takeaway

A sensor flags 90% of defective items. It also flags 8% of sound items. When 2% of items are defective, what fraction of alerts are real defects? Work through the alert population to see which denominator the question requires.

## Concepts and notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $D$, $D^{c}$, $A$ | D, complement of D, A | An item is defective, an item is sound, and the sensor issues an alert. |
| $P(D)$ | probability of D | The prior or base rate of defects in the relevant population. |
| $P(A\mid D)$, $P(A\mid D^{c})$ | probability of A given D, or given its complement | The conditional alert rates for defective and sound items. |
| $P(D\cap A)$ | probability of D and A | The joint probability of a defect together with an alert. |
| $P(A)$, $P(D\mid A)$ | probability of A, probability of D given A | The marginal probability of an alert and the updated defect probability after seeing one. |

Conditioning restricts the population. Among alerted items, the fraction that are defective is $P(D\cap A)/P(A)$. Among defective items, the fraction that trigger alerts is $P(D\cap A)/P(D)$. The numerators describe the same joint event. The denominators answer different questions.

## Derive the update

Multiply $P(A\mid D)$ by $P(D)$ to obtain $P(D\cap A)$. Divide by the probability of seeing an alert to get Bayes' theorem. Since the defect and sound groups partition the population, their two contributions give the total alert probability.

$$
P(D\mid A)=\frac{P(A\mid D)P(D)}{P(A)},
\qquad
P(A)=P(A\mid D)P(D)+P(A\mid D^{c})P(D^{c}).
$$

$P(A\mid D)$ is the likelihood of this evidence under the defect hypothesis. $P(A)$ normalizes the update. The same formula also gives the probability of a sound item after an alert, and the two posterior probabilities sum to 1. If the alert rates are equal across groups and positive, an alert leaves the prior unchanged. In that case, the alert is independent of defect status.

## Worked example and verification

Use a hypothetical population of 10,000 items. At a 2% defect rate, 200 are defective and 9,800 are sound. Applying the two alert rates gives 180 defective alerts and 784 sound alerts. The overall alert probability is $964/10000=0.0964$. Of the alerts, $180/964$ are genuine defects, about 18.67%.

Raise the defect rate to 10% while holding the alert rates fixed. There are now 900 defective alerts and 720 sound alerts, so the updated probability is $900/1620$, about 55.56%. Check both cases in Python using the formula. Check two boundaries as well. If the sound group never alerts and an alert can still occur, every alert is a defect under the model. If the total alert probability is zero, the conditional probability is undefined.

## Interpretation and limits

An alert changes the defect probability because its rates differ across groups. Its meaning also depends on the base rate. Moving a detector between lines can change both the base rate and the conditional alert rates, so check which inputs still apply. For a second signal, the relevant likelihood conditions on the evidence you already saw. Multiplying the two likelihoods, each conditioned only on the group, requires conditional independence given that group. This distinction matters for classifiers that combine several features.
