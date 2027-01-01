"""Fit a line by solving a small system and inspect the residual."""

from csv import DictReader
from math import fsum
from pathlib import Path
from statistics import linear_regression

type Matrix2 = tuple[tuple[float, float], tuple[float, float]]


def solve_2x2(matrix: Matrix2, rhs: tuple[float, float]) -> tuple[float, float]:
    """Solve a small square system by eliminating one variable."""
    (a, b), (c, d) = matrix
    u, v = rhs
    if abs(c) > abs(a):
        a, b, c, d = c, d, a, b
        u, v = v, u
    if a == 0.0:
        raise ValueError("singular system")
    multiplier = c / a
    pivot = d - multiplier * b
    if pivot == 0.0:
        raise ValueError("singular system")
    second = (v - multiplier * u) / pivot
    first = (u - b * second) / a
    return first, second


def fit_line(features: tuple[float, ...], targets: tuple[float, ...]) -> tuple[float, float]:
    """Return (intercept, slope) for a line with a free intercept."""
    if len(features) != len(targets) or len(features) < 2:
        raise ValueError("fit requires at least two matching observations")
    sum_x = fsum(features)
    sum_x_squared = fsum(x * x for x in features)
    sum_xy = fsum(x * y for x, y in zip(features, targets, strict=True))
    return solve_2x2(
        ((float(len(features)), sum_x), (sum_x, sum_x_squared)),
        (fsum(targets), sum_xy),
    )


def main() -> None:
    source = Path(__file__).with_name("regression-points.csv")
    with source.open(encoding="utf-8", newline="") as data:
        rows = [(float(row["x"]), float(row["y"])) for row in DictReader(data)]
    features, targets = zip(*rows, strict=True)
    intercept, slope = fit_line(features, targets)
    predictions = tuple(intercept + slope * value for value in features)
    residual = tuple(target - fit for target, fit in zip(targets, predictions, strict=True))
    feature_dot_residual = fsum(x * error for x, error in zip(features, residual, strict=True))
    library_fit = linear_regression(features, targets)

    print(f"intercept={intercept:.6f}, slope={slope:.6f}")
    print(f"predictions: {predictions}")
    print(f"residuals (observed - fitted): {residual}")
    print(f"sum of residuals: {fsum(residual):.6f}")
    print(f"feature dot residual: {feature_dot_residual:.6f}")
    print(f"squared loss (mean): {fsum(r * r for r in residual) / len(residual):.6f}")
    print(f"library fit: intercept={library_fit.intercept:.6f}, slope={library_fit.slope:.6f}")


if __name__ == "__main__":
    main()
