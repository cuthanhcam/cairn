from math import fsum

import pytest
from binomial_lab import binomial_pmf, simulate_counts


def test_binomial_probabilities_match_hand_counts():
    masses = binomial_pmf(4, 0.25)
    assert masses == pytest.approx([81 / 256, 108 / 256, 54 / 256, 12 / 256, 1 / 256])
    assert fsum(masses) == pytest.approx(1.0)
    assert fsum(count * mass for count, mass in enumerate(masses)) == pytest.approx(1.0)


@pytest.mark.parametrize(
    ("trials", "probability", "certain_count"), [(4, 0.0, 0), (4, 1.0, 4), (0, 0.25, 0)]
)
def test_deterministic_boundaries(trials, probability, certain_count):
    assert binomial_pmf(trials, probability)[certain_count] == 1.0
    histogram = simulate_counts(trials, probability, 20, seed=1)
    assert sum(histogram) == histogram[certain_count] == 20


def test_simulated_histogram_is_reproducible_and_has_expected_center():
    batches = 10000
    histogram = simulate_counts(4, 0.25, batches, seed=2027)
    assert histogram == simulate_counts(4, 0.25, batches, seed=2027)
    assert sum(histogram) == batches
    observed_mean = fsum(count * frequency for count, frequency in enumerate(histogram)) / batches
    assert observed_mean == pytest.approx(1.0, abs=0.04)


@pytest.mark.parametrize("probability", [-0.1, 1.1, float("nan")])
def test_rejects_invalid_probability(probability):
    with pytest.raises(ValueError, match="probability"):
        binomial_pmf(4, probability)
    with pytest.raises(ValueError, match="probability"):
        simulate_counts(4, probability, 10, seed=1)


def test_rejects_empty_experiment():
    with pytest.raises(ValueError, match="batches"):
        simulate_counts(4, 0.25, 0, seed=1)
