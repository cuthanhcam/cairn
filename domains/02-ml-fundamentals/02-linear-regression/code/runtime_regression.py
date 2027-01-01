"""Fit a one-feature line on earlier jobs and compare it on a fixed holdout."""

from csv import DictReader
from math import fsum, sqrt
from pathlib import Path
from statistics import linear_regression, mean
from typing import NamedTuple

FIXTURES = Path(__file__).resolve().parents[2] / "01-what-is-machine-learning" / "code" / "fixtures"


class Job(NamedTuple):
    job_id: int
    files_changed: float
    runtime: float


def read_jobs(path: Path) -> list[Job]:
    with path.open(encoding="utf-8", newline="") as source:
        return [
            Job(int(row["job_id"]), float(row["files_changed"]), float(row["runtime_seconds"]))
            for row in DictReader(source)
        ]


def fit_simple_line(x: tuple[float, ...], y: tuple[float, ...]) -> tuple[float, float]:
    """Fit a line by centering the feature and target, then recovering the intercept."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("regression requires at least two matching observations")
    center_x, center_y = mean(x), mean(y)
    x_spread = fsum((value - center_x) ** 2 for value in x)
    if x_spread == 0:
        raise ValueError("slope requires a varying feature")
    cross = fsum(
        (feature - center_x) * (target - center_y) for feature, target in zip(x, y, strict=True)
    )
    slope = cross / x_spread
    intercept = center_y - slope * center_x
    return intercept, slope


def error_metrics(actual: tuple[float, ...], predicted: tuple[float, ...]) -> tuple[float, float]:
    residuals = tuple(y - estimate for y, estimate in zip(actual, predicted, strict=True))
    return mean(abs(error) for error in residuals), sqrt(mean(error**2 for error in residuals))


def main() -> None:
    train = read_jobs(FIXTURES / "runtime-train.csv")
    x = tuple(job.files_changed for job in train)
    y = tuple(job.runtime for job in train)
    intercept, slope = fit_simple_line(x, y)
    reference = linear_regression(x, y)
    baseline = mean(y)

    held_out = read_jobs(FIXTURES / "runtime-held-out.csv")
    if not held_out or max(job.job_id for job in train) >= min(job.job_id for job in held_out):
        raise ValueError("training jobs must precede a nonempty held-out partition")
    observed = tuple(job.runtime for job in held_out)
    predictions = tuple(intercept + slope * job.files_changed for job in held_out)
    baseline_mae, baseline_rmse = error_metrics(observed, (baseline,) * len(held_out))
    line_mae, line_rmse = error_metrics(observed, predictions)

    print(f"fit: intercept={intercept:.6f} s, slope={slope:.6f} s/file")
    print(f"library check: intercept={reference.intercept:.6f}, slope={reference.slope:.6f}")
    print("job  files  observed  fitted   residual")
    for job, estimate in zip(held_out, predictions, strict=True):
        print(
            f"{job.job_id:>3}  {job.files_changed:>5g}  {job.runtime:>8.3f}"
            f"  {estimate:>6.3f}  {job.runtime - estimate:>9.3f}"
        )
    print(f"baseline: MAE={baseline_mae:.4f} s, RMSE={baseline_rmse:.4f} s")
    print(f"line:     MAE={line_mae:.4f} s, RMSE={line_rmse:.4f} s")


if __name__ == "__main__":
    main()
