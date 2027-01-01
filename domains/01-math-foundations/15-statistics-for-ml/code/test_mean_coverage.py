import pytest
from mean_coverage import mean_interval


def test_95_percent_interval_matches_normal_cutoff():
    low, high = mean_interval(50.0, 10.0, 100)
    assert low == pytest.approx(48.040036)
    assert high == pytest.approx(51.959964)


def test_quadrupling_sample_size_halves_interval_width():
    low, high = mean_interval(44.0, 10.0, 25)
    low_larger, high_larger = mean_interval(44.0, 10.0, 100)
    assert high_larger - low_larger == pytest.approx((high - low) / 2.0)


@pytest.mark.parametrize(
    ("deviation", "size", "level", "message"),
    [
        (0.0, 10, 0.95, "deviation"),
        (float("inf"), 10, 0.95, "deviation"),
        (10.0, 0, 0.95, "sample size"),
        (10.0, 10, 1.0, "confidence level"),
    ],
)
def test_rejects_invalid_interval_inputs(deviation, size, level, message):
    with pytest.raises(ValueError, match=message):
        mean_interval(50.0, deviation, size, level)
