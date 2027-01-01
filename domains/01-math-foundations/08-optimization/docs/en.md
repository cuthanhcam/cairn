---
kind: article
id: gradient-descent-and-feature-scale
title: Why feature scale changes gradient descent
lang: en
status: ready
description: Follow full-batch gradient descent on a fitted line and use curvature to explain why rescaling changes the stable learning rate.
derived_from: ["lesson:01.08"]
tags: [optimization, gradient-descent, feature-scaling]
publish: false
publication:
  slug: gradient-descent-and-feature-scale
  subtitle: Compare repeated gradient updates with a direct least-squares solution
---

# Why feature scale changes gradient descent

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson and lab](../README.md) · [Python implementation](../code/line_descent.py)

<!-- /cairn:repo-only -->

## Question and takeaway

We already have a direct fit for four observations, with intercept and slope 1.5 and mean squared loss 0.375. Can repeated gradient steps reach the same fit? Re-express the feature in units that make its numerical values ten times larger and test the same learning rate again. The line in the original units stays the same, but the path toward that line changes.

## Concepts and notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $\theta=(b,w)$, $\theta_t$ | theta, b and w, theta at step t | Intercept and slope, and their values after $t$ updates. |
| $x_i$, $y_i$, $e_i$ | x sub i, y sub i, e sub i | Feature, target, and signed error $e_i=b+wx_i-y_i$ for row $i$. The earlier projection residual was $-e_i$. |
| $n$, $L(\theta)$, $\nabla L$ | n, loss at theta, gradient of L | Number of rows, mean squared loss, and its vector of partial derivatives. |
| $\eta$, $H$, $\lambda_{\max}(H)$ | eta, H, largest eigenvalue of H | Learning rate, Hessian or curvature matrix, and the largest curvature of the quadratic. |

The objective is $L(\theta)=\sum_i e_i^2/n$. An optimizer specifies how to change the parameters. Full-batch gradient descent computes each update from all observations. Stochastic gradient descent uses one observation per update, or a small batch in its mini-batch form. Here, the fixed batch lets us compare curvature and step size directly.

## How the gradient step works

Changing $b$ changes every error at rate 1. Changing $w$ changes error $i$ at rate $x_i$. The two derivatives are therefore

$$
\nabla L=\left(\frac{2}{n}\sum_i e_i,\ \frac{2}{n}\sum_i x_i e_i\right),
\qquad
\theta_{t+1}=\theta_t-\eta\nabla L(\theta_t).
$$

Both coordinates use the gradient evaluated at the same old point. For this positive-definite quadratic, the gradient is the Hessian times the difference from the exact solution. Along an eigenvector of $H$ with eigenvalue $\lambda$, each update therefore multiplies the coefficient error by $1-\eta\lambda$. All such errors shrink if $0<\eta<2/\lambda_{\max}(H)$. A step beyond that range can overshoot, while a learning rate chosen for the highest curvature may make progress slow in low-curvature directions.

## Worked example and verification

At $(b,w)=(0,0)$, the gradient on the original feature is $(-4.5,-6)$ and the loss is 8.25. With $\eta=0.2$, the first step lands at $(0.9,1.2)$ and the loss falls to 1.05. After 80 steps, the lab reaches the direct fit to the reported precision.

The original Hessian has rows $(2,1)$ and $(1,3)$. After multiplying the feature by 10, its rows are $(2,10)$ and $(10,300)$. The largest eigenvalue increases from about 3.62 to 300.34. The former learning rate of 0.2 now overshoots, raising the loss above 20,000 in one step. A rate of 0.005 stays within the new bound and approaches the same fitted line. To report that line in the original feature units, multiply the slope learned on the scaled feature by 10.

## Interpretation and limits

Feature rescaling changes the geometry seen by the optimizer. The class of lines that the model can express is the same under an invertible rescaling. A training trace can show divergence, slow convergence, or agreement with an independent solution. The precise step bound above applies to this fixed quadratic and full gradient. For nonconvex models or noisy mini-batch updates, inspect the training trace and evaluate the result on held-out data.
