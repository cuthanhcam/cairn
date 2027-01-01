"""Measure coverage of a normal-mean interval with known population deviation."""

import argparse
from math import isfinite, sqrt
from random import Random
from statistics import NormalDist, mean

STANDARD_NORMAL = NormalDist()


def mean_interval(
    sample_mean: float, population_sd: float, sample_size: int, level: float = 0.95
) -> tuple[float, float]:
    """Return a two-sided interval for a normal mean with known deviation."""
    if not isfinite(sample_mean):
        raise ValueError("sample mean must be finite")
    if sample_size < 1:
        raise ValueError("sample size must be positive")
    if not isfinite(population_sd) or population_sd <= 0:
        raise ValueError("population deviation must be positive and finite")
    if not 0 < level < 1:
        raise ValueError("confidence level must lie strictly between 0 and 1")
    critical_value = -STANDARD_NORMAL.inv_cdf((1.0 - level) / 2.0)
    margin = critical_value * (population_sd / sqrt(sample_size))
    return sample_mean - margin, sample_mean + margin


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample-size", type=int, default=10)
    parser.add_argument("--repetitions", type=int, default=2000)
    parser.add_argument("--level", type=float, default=0.95)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    if args.repetitions < 1:
        parser.error("repetitions must be positive")

    population_mean, population_sd = 50.0, 10.0
    try:
        lower, upper = mean_interval(0.0, population_sd, args.sample_size, args.level)
    except ValueError as error:
        parser.error(str(error))

    rng = Random(args.seed)
    covered = 0
    print(f"size={args.sample_size}, repetitions={args.repetitions}, seed={args.seed}")
    for repetition in range(args.repetitions):
        estimate = mean(rng.gauss(population_mean, population_sd) for _ in range(args.sample_size))
        start, end = estimate + lower, estimate + upper
        covered += start <= population_mean <= end
        if repetition == 0:
            print(f"first mean: {estimate:.4f}, first interval: [{start:.4f}, {end:.4f}]")

    print(f"interval width: {upper - lower:.4f}")
    print(f"coverage: {covered}/{args.repetitions} = {covered / args.repetitions:.4f}")
    print(f"target coverage: {args.level:.4f}")


if __name__ == "__main__":
    main()
