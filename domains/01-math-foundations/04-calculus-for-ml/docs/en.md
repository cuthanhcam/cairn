---
kind: article
id: calculus-from-slopes-to-gradients
title: From local slopes to a gradient update
lang: en
status: ready
description: Derive the gradient of one regression example and see how a finite-difference check and a step-size experiment answer different questions.
derived_from: ["lesson:01.04"]
tags: [calculus, gradients, regression]
publish: false
publication:
  slug: local-slopes-to-gradient-updates
  subtitle: Check a gradient by hand, then use it to move a regression line
---

# From local slopes to a gradient update

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson](../README.md) · [Python lab](../code/calculus.py)

<!-- /cairn:repo-only -->

Suppose a fitted line consistently predicts values that are too small. The derivative tells you how the loss changes if you adjust one parameter a little. The gradient collects those rates so you can decide how to adjust all parameters together.

## Notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $f(x)$, $h$ | f of x, h | Function value at $x$ and a small, nonzero input step. Central differences sample at $x+h$ and $x-h$. |
| $\hat y$, $w$, $b$ | y hat, w, b | Predicted target, slope, and intercept of the line $\hat y=wx+b$. |
| $x_i$, $y_i$, $r_i$, $n$ | x sub i, y sub i, r sub i, n | Input, target, and residual for sample $i$, with $n$ samples total. |
| $L$, $\sum_i$ | loss L, sum over i | Mean squared loss and summation over all samples. |
| $\partial L/\partial w$, $\nabla L$ | partial derivative of L with respect to w, gradient of L | The first varies $w$ while holding $b$ fixed. The second collects the partial derivatives in parameter order $(w,b)$. |
| $\theta$, $\eta$, $\Delta$ | theta, eta, capital delta | Greek letters for the parameter vector $(w,b)$, the learning rate, and the parameter displacement. The finite-difference step $h$ is used to estimate a derivative. |
| $\approx$, $\lVert\nabla L\rVert$ | approximately equal, norm of the gradient | An approximation and the Euclidean length of the gradient vector. |

## 1. From a secant to a local slope

The quotient $(f(x+h)-f(x))/h$ is the slope between two points. The derivative is its limit as $h$ tends to zero when that limit exists. For $f(x)=x^3$, the derivative at $x=2$ is $12$. The central difference samples on both sides:

$$
\frac{f(x+h)-f(x-h)}{2h}=3x^2+h^2.
$$

For this cubic, reducing $h$ by ten reduces the exact-arithmetic error by one hundred. Floating-point subtraction can lose useful digits when the function values are very close, so a smaller step eventually stops helping. Use finite differences to check a derivative at a point.

## 2. Hold one parameter fixed

For a line $\hat y=wx+b$, define the residual $r_i=wx_i+b-y_i$ and the mean squared loss $L=\frac{1}{n}\sum_i r_i^2$. When $w$ changes, residual $r_i$ changes at rate $x_i$. When $b$ changes, it changes at rate 1. The derivative of a squared residual is its local rate multiplied by $2r_i$:

$$
\frac{\partial L}{\partial w}=\frac{2}{n}\sum_i r_i x_i,
\qquad
\frac{\partial L}{\partial b}=\frac{2}{n}\sum_i r_i.
$$

With samples $(0,1), (1,3), (2,5)$ and parameters $(1,0)$, the residuals are $(-1,-2,-3)$. The gradient in parameter order $(w,b)$ is $(-16/3,-4)$. A numerical check varies one coordinate at a time and keeps the other fixed.

## 3. Use the gradient and choose a step size

Gradient descent subtracts $\eta\nabla L$ from the parameter vector. For a small displacement $\Delta$, the first-order Taylor approximation is $L(\theta+\Delta)\approx L(\theta)+\nabla L(\theta)\cdot\Delta$. Thus $\Delta=-\eta\nabla L$ predicts a local decrease of $\eta\lVert\nabla L\rVert^2$ when the gradient is nonzero and the step is sufficiently small.

Here a learning rate of 0.1 reduces loss from about 4.67 to 1.28. A rate of 1.0 sends the parameters far enough that the loss rises to about 66.30. Both steps start in the same direction. Curvature explains why their final results differ. The Hessian of this loss has rows $(10/3,2)$ and $(2,2)$, recording how quickly the gradient components change. A quadratic Taylor approximation accounts for that curvature.

For several outputs, collect their partial derivatives in a Jacobian with one row per output and one column per input. Integration addresses accumulation instead of local sensitivity. In probability, for example, integrating a density over an interval gives the probability of that interval. The next lesson will use the chain rule to compute derivatives across a sequence of operations.
