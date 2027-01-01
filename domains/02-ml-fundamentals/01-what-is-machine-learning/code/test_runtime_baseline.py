from math import sqrt

import pytest
from runtime_baseline import FIXTURES, read_durations, score_constant


def test_baseline_fits_training_rows_and_scores_the_later_jobs():
    train = read_durations(FIXTURES / "runtime-train.csv")
    held_out = read_durations(FIXTURES / "runtime-held-out.csv")
    assert list(train) == list(range(1, 9))
    assert list(held_out) == list(range(9, 13))
    expected_rmse = sqrt((6.625**2 + 5.375**2 + 14.375**2 + 4.375**2) / 4)
    assert score_constant(train, held_out) == pytest.approx((23.625, 7.6875, expected_rmse))


def test_held_out_values_change_error_but_not_the_prediction():
    train = {1: 10.0, 2: 30.0}
    assert score_constant(train, {3: 20.0}) == (20.0, 0.0, 0.0)
    assert score_constant(train, {3: 200.0}) == (20.0, 180.0, 180.0)


@pytest.mark.parametrize("held_out", [{2: 15.0}, {1: 15.0, 4: 30.0}])
def test_rejects_overlap_or_reversed_chronology(held_out):
    with pytest.raises(ValueError, match="must precede"):
        score_constant({1: 10.0, 2: 20.0}, held_out)


def test_rejects_an_empty_partition():
    with pytest.raises(ValueError, match="both contain jobs"):
        score_constant({1: 10.0}, {})
