"""Compare a finite binomial model with repeated Bernoulli experiments."""

import argparse
from math import comb, fsum, sqrt
from random import Random


def validate_model(trials: int, probability: float) -> None:
    if trials < 0:
        raise ValueError("trials must be nonnegative")
    if not 0.0 <= probability <= 1.0:
        raise ValueError("probability must lie between 0 and 1")


def binomial_pmf(trials: int, probability: float) -> tuple[float, ...]:
    """Return the probability of each count from zero through trials."""
    validate_model(trials, probability)
    return tuple(
        comb(trials, count) * probability**count * (1.0 - probability) ** (trials - count)
        for count in range(trials + 1)
    )


def simulate_counts(trials: int, probability: float, batches: int, seed: int) -> tuple[int, ...]:
    """Count how often each outcome occurs across independent simulated batches."""
    validate_model(trials, probability)
    if batches < 1:
        raise ValueError("batches must be positive")
    rng = Random(seed)
    histogram = [0] * (trials + 1)
    for _ in range(batches):
        count = sum(rng.random() < probability for _ in range(trials))
        histogram[count] += 1
    return tuple(histogram)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=4)
    parser.add_argument("--probability", type=float, default=0.25)
    parser.add_argument("--batches", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args()
    n, p = args.trials, args.probability
    try:
        exact = binomial_pmf(n, p)
        histogram = simulate_counts(n, p, args.batches, args.seed)
    except ValueError as error:
        parser.error(str(error))

    observed = tuple(count / args.batches for count in histogram)
    mean = fsum(value * fraction for value, fraction in enumerate(observed))
    variance = fsum((value - mean) ** 2 * fraction for value, fraction in enumerate(observed))
    model_variance = n * p * (1.0 - p)
    print(f"trials={n}, probability={p:g}, batches={args.batches}, seed={args.seed}")
    print("k  theoretical  simulated")
    for value, (mass, frequency) in enumerate(zip(exact, observed, strict=True)):
        print(f"{value:>1}  {mass:>11.6f}  {frequency:>9.6f}")
    print(f"mean: theoretical={n * p:.6f}, simulated={mean:.6f}")
    print(f"variance: theoretical={model_variance:.6f}, simulated={variance:.6f}")
    print(f"model standard error of the sample mean: {sqrt(model_variance / args.batches):.6f}")


if __name__ == "__main__":
    main()
