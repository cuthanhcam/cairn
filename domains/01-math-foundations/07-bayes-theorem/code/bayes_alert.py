"""Update the probability of a defect after a quality alert."""

import argparse


def update_after_alert(
    prior: float, true_positive_rate: float, false_positive_rate: float
) -> tuple[float, float]:
    """Return the model probability of an alert and the posterior defect probability."""
    if not all(0.0 <= value <= 1.0 for value in (prior, true_positive_rate, false_positive_rate)):
        raise ValueError("probabilities must lie between 0 and 1")
    defective_and_alert = prior * true_positive_rate
    sound_and_alert = (1.0 - prior) * false_positive_rate
    evidence = defective_and_alert + sound_and_alert
    if evidence == 0.0:
        raise ValueError("conditional probability requires a positive alert probability")
    return evidence, defective_and_alert / evidence


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prior", type=float, default=0.02)
    parser.add_argument("--true-positive-rate", type=float, default=0.9)
    parser.add_argument("--false-positive-rate", type=float, default=0.08)
    args = parser.parse_args()
    try:
        evidence, posterior = update_after_alert(
            args.prior, args.true_positive_rate, args.false_positive_rate
        )
    except ValueError as error:
        parser.error(str(error))

    print(f"P(defect) = {args.prior:.6f}")
    print(f"P(alert | defect) = {args.true_positive_rate:.6f}")
    print(f"P(alert | sound) = {args.false_positive_rate:.6f}")
    print(f"P(alert) = {evidence:.6f}")
    print(f"P(defect | alert) = {posterior:.6f}")


if __name__ == "__main__":
    main()
