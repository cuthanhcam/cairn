---
kind: article
id: autodiff-through-shared-computations
title: How gradients flow through shared computations
lang: en
status: ready
description: Follow the chain rule along two paths to one input and build a small reverse-mode differentiation engine.
derived_from: ["lesson:01.05"]
tags: [calculus, autodiff, computation-graphs]
publish: false
publication:
  slug: gradients-through-shared-computations
  subtitle: Trace the backward pass one local derivative at a time
---

# How gradients flow through shared computations

<!-- cairn:repo-only -->

[Tiếng Việt](vi.md) · [Lesson](../README.md) · [Python lab](../code/autodiff.py)

<!-- /cairn:repo-only -->

You can differentiate a single operation on paper. A model is a chain of operations, and the same input can be used more than once. Automatic differentiation records how each step was computed and combines its local derivatives.

## Notation

| Symbol | How to read it | Meaning here |
| --- | --- | --- |
| $x,y,m,s,L$ | x, y, m, s, L | Inputs $x,y$, intermediate product $m$ and sum $s$, and scalar output $L$. |
| $\partial L/\partial x$ | partial derivative of L with respect to x | Sensitivity of the output to $x$ with $y$ held fixed. |
| $\bar{s}$ | s bar | In reverse mode, the accumulated sensitivity of $L$ to $s$, equal to $\partial L/\partial s$. |
| $\dot{x}$, $\dot{s}$ | x dot, s dot | In forward mode, the tangent on $x$ and the tangent propagated to $s$. The input seed $(\dot{x},\dot{y})=(1,0)$ measures change along $x$ while $y$ stays fixed. |
| $xy$, $s\cdot s$ | x times y, s times s | Multiplication of scalars. The lab writes the second as `s * s` with two operand edges to the same node. |

## 1. Break a function into operations

Take $m=xy$, $s=m+x$, and $L=s^2$. At $(x,y)=(2,3)$, the forward values are $m=6$, $s=8$, and $L=64$. Think of the graph as the list of operations and the links to their inputs.

The chain rule multiplies derivatives along a path. With $\bar{s}=\partial L/\partial s=2s=16$, the direct route from $s$ to $x$ contributes $16\cdot 1=16$. The route through $m$ contributes $16\cdot 1\cdot y=48$. Adding gives $\partial L/\partial x=64$. The only route from $s$ to $y$ goes through $m$ and contributes $16\cdot 1\cdot x=32$.

## 2. Walk the graph backwards

Seed the output derivative at 1 because $\partial L/\partial L=1$. Visit operations after collecting all their downstream contributions. For each input edge, multiply the accumulated derivative of the result by that edge's local derivative, then add it to the derivative of the input.

In the lab, $s^2$ is expressed as `s * s`. Multiplication has one incoming edge for each operand. Each edge contributes 8 to the same $s$ node, giving $16$ in total. Traversing the node once and retaining both operand edges accounts for their separate contributions.

## 3. Choose a direction for propagation

Forward mode propagates a tangent with the value. Seed $(\dot{x},\dot{y})=(1,0)$ to measure sensitivity along the x direction. Then $\dot{m}=y\dot{x}+x\dot{y}=3$, $\dot{s}=4$, and $\dot{L}=2s\dot{s}=64$. A separate seed $(0,1)$ gives the y derivative.

Reverse mode starts at a chosen output and delivers both input derivatives in one backward pass over this graph. This makes it useful for a scalar loss with many parameters. Forward mode can be useful when the number of input directions of interest is small. Both use the chain rule and evaluate arithmetic at finite precision.

## 4. Check with a different method

The algebraic expression $[x(y+1)]^2$ is easy to evaluate without the graph. Perturb each input separately and compare the central differences with the graph derivatives. This checks the arithmetic and the handling of shared inputs. The lab supports scalar addition and multiplication. Larger systems generalize the same accumulation rule to tensor operations and keep track of how their shapes change.
