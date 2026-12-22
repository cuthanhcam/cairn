---
kind: reference
id: projection-reference
title: Projection reference checks
lang: en
status: ready
description: Check an orthogonal projection with oblique, rescaled, and orthogonal inputs and verify the residual.
derived_from: ["lesson:01.01"]
publish: false
---

# Projection reference checks

Use this table after predicting the projection of each input onto the line spanned by
its direction. An implementation should reconstruct the input from the projection and
residual and give a residual orthogonal to the direction.

| Case | Input | Direction | Projection | Residual |
| --- | --- | --- | --- | --- |
| Oblique input | `(3, 4)` | `(2, 1)` | `(4, 2)` | `(-1, 2)` |
| Reversed and rescaled direction | `(3, 4)` | `(-4, -2)` | `(4, 2)` | `(-1, 2)` |
| Input orthogonal to the line | `(1, -2)` | `(2, 1)` | `(0, 0)` | `(1, -2)` |

In the first case, the coefficient is `10 / 5 = 2`. In the second, the direction
represents the same line and the coefficient becomes `-1`, producing the same
projection. In the third, the numerator is zero, so the entire input remains in
the residual.

Run from the directory containing [projections.py](../code/projections.py).

```shell
uv run --locked python projections.py --vector 3 4 --onto 2 1
uv run --locked python projections.py --vector 3 4 --onto -4 -2
uv run --locked python projections.py --vector 1 -2 --onto 2 1
```

The reported residual dot product is zero for these inputs.
