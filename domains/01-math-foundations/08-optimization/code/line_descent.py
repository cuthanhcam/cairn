"""Compare gradient descent and an exact regression fit under feature rescaling."""

import argparse
from csv import DictReader
from math import fsum, isfinite
from pathlib import Path
from statistics import linear_regression
from typing import NamedTuple

DATA = Path(__file__).resolve().parents[2] / "17-linear-systems" / "code" / "regression-points.csv"


class Iteration(NamedTuple):
    intercept: float
    slope: float
    loss: float


def descend(x: tuple[float, ...], y: tuple[float, ...], rate: float, steps: int) -> list[Iteration]:
    """Return the initial state and each full-batch gradient descent update."""
    if len(x) != len(y) or not x:
        raise ValueError("descent requires matching, nonempty observations")
    if not isfinite(rate) or rate <= 0:
        raise ValueError("learning rate must be positive and finite")
    if steps < 0:
        raise ValueError("steps must be nonnegative")

    intercept = slope = 0.0
    history = []
    for step in range(steps + 1):
        errors = tuple(
            intercept + slope * feature - target for feature, target in zip(x, y, strict=True)
        )
        loss = fsum(error * error / len(x) for error in errors)
        if not isfinite(loss):
            raise ValueError("loss is nonfinite at this learning rate")
        history.append(Iteration(intercept, slope, loss))
        if step < steps:
            gradient_scale = 2.0 / len(x)
            feature_dot_error = fsum(
                feature * error for feature, error in zip(x, errors, strict=True)
            )
            intercept -= rate * gradient_scale * fsum(errors)
            slope -= rate * gradient_scale * feature_dot_error
    return history


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rate", type=float, default=0.2)
    parser.add_argument("--steps", type=int, default=80)
    parser.add_argument("--feature-scale", type=float, default=1.0)
    args = parser.parse_args()
    scale = args.feature_scale
    if not isfinite(scale) or scale <= 0:
        parser.error("feature scale must be positive and finite")

    with DATA.open(encoding="utf-8", newline="") as data:
        rows = [(float(row["x"]), float(row["y"])) for row in DictReader(data)]
    original_x, y = zip(*rows, strict=True)
    try:
        history = descend(tuple(scale * value for value in original_x), y, args.rate, args.steps)
    except (ValueError, OverflowError) as error:
        parser.error(str(error))

    baseline = linear_regression(original_x, y)
    baseline_loss = fsum(
        (baseline.intercept + baseline.slope * feature - target) ** 2 / len(y)
        for feature, target in zip(original_x, y, strict=True)
    )
    print(f"rate={args.rate:g}, feature_scale={scale:g}, steps={args.steps}")
    print("step  mean squared loss")
    for step in sorted({0, min(1, args.steps), min(5, args.steps), args.steps}):
        print(f"{step:>4}  {history[step].loss:.9g}")
    final = history[-1]
    print(f"final intercept={final.intercept:.6g}, slope on original x={final.slope * scale:.6g}")
    print(
        f"direct fit: intercept={baseline.intercept:.6g}, "
        f"slope={baseline.slope:.6g}, loss={baseline_loss:.6g}"
    )


if __name__ == "__main__":
    main()
