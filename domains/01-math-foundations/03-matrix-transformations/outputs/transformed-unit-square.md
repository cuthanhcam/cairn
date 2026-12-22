---
kind: reference
id: transformed-unit-square
title: Reference output for the transformed unit square
lang: en
status: ready
description: Compare unit-square vertices and signed areas after composing transformations in different orders and applying a reflection.
derived_from: ["lesson:01.03"]
publish: false
---

# Reference output for the transformed unit square

This is a worked reference for [lesson 01.03](../README.md). Send the unit square's
vertices through three transformations and keep the vertices in their original order.
Use $R$ for a 90° counterclockwise rotation, $S$ for scaling by $(3,2)$, and $F$ for
reflection across the x-axis.

| Transform and order | Image of `(0,0)` | Image of `(1,0)` | Image of `(1,1)` | Image of `(0,1)` | Signed area |
| --- | --- | --- | --- | --- | --- |
| $RS$, scale then rotate | `(0,0)` | `(0,3)` | `(-2,3)` | `(-2,0)` | `+6` |
| $SR$, rotate then scale | `(0,0)` | `(0,2)` | `(-3,2)` | `(-3,0)` | `+6` |
| $F$, reflect across x | `(0,0)` | `(1,0)` | `(1,-1)` | `(0,-1)` | `-1` |

The first two results have the same area and different vertices. The reflected
square still has area 1, and its vertex order is clockwise instead of counterclockwise.
This shows what the determinant reveals about area and orientation and why the full
matrix is needed to predict vertex locations.

## Reproduce the table

Run from the directory containing [transformations.py](../code/transformations.py).

```shell
uv run --locked python -c "from transformations import REFLECT_X_AXIS, apply, compose, determinant, rotation, scaling; square=((0,0),(1,0),(1,1),(0,1)); r=rotation(90); s=scaling(3,2); print([(tuple(tuple(round(z, 12) for z in apply(m,p)) for p in square), determinant(m)) for m in (compose(r,s), compose(s,r), REFLECT_X_AXIS)])"
```

Coordinates are rounded for display because the computed cosine of 90° can be a
small nonzero value. Since the original square has area 1 and counterclockwise
vertex order, each signed area is the determinant.
