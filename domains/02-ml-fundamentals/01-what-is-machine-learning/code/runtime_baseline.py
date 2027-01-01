"""Estimate job duration with a constant fitted on earlier jobs."""

from csv import DictReader
from math import isfinite, sqrt
from pathlib import Path
from statistics import mean

FIXTURES = Path(__file__).with_name("fixtures")


def read_durations(path: Path) -> dict[int, float]:
    """Read one recorded duration per job ID."""
    durations = {}
    with path.open(encoding="utf-8", newline="") as source:
        for row in DictReader(source):
            job_id = int(row["job_id"])
            duration = float(row["runtime_seconds"])
            if job_id in durations:
                raise ValueError(f"duplicate job ID: {job_id}")
            if not isfinite(duration) or duration < 0:
                raise ValueError(f"invalid duration for job {job_id}")
            durations[job_id] = duration
    return durations


def score_constant(
    train: dict[int, float], held_out: dict[int, float]
) -> tuple[float, float, float]:
    """Return the training mean, held-out MAE, and held-out RMSE."""
    if not train or not held_out:
        raise ValueError("training and held-out partitions must both contain jobs")
    if max(train) >= min(held_out):
        raise ValueError("every training job must precede every held-out job")
    prediction = mean(train.values())
    errors = tuple(duration - prediction for duration in held_out.values())
    mae = mean(abs(error) for error in errors)
    rmse = sqrt(mean(error**2 for error in errors))
    return prediction, mae, rmse


def main() -> None:
    train = read_durations(FIXTURES / "runtime-train.csv")
    held_out = read_durations(FIXTURES / "runtime-held-out.csv")
    prediction, mae, rmse = score_constant(train, held_out)
    print(f"fit: {len(train)} jobs (IDs {min(train)}–{max(train)})")
    print(f"evaluate: {len(held_out)} jobs (IDs {min(held_out)}–{max(held_out)})")
    print(f"constant prediction: {prediction:.3f} s")
    print(f"held-out MAE: {mae:.4f} s")
    print(f"held-out RMSE: {rmse:.4f} s")


if __name__ == "__main__":
    main()
