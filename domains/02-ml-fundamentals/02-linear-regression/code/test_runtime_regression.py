from math import sqrt
from statistics import linear_regression, mean

import pytest
from runtime_regression import FIXTURES, error_metrics, fit_simple_line, read_jobs


def test_recovers_a_known_line_with_an_intercept():
    assert fit_simple_line((1.0, 3.0, 4.0), (5.0, 9.0, 11.0)) == pytest.approx((3.0, 2.0))


def test_centered_fit_matches_the_library_on_training_jobs():
    jobs = read_jobs(FIXTURES / "runtime-train.csv")
    x = tuple(job.files_changed for job in jobs)
    y = tuple(job.runtime for job in jobs)
    reference = linear_regression(x, y)
    assert fit_simple_line(x, y) == pytest.approx((reference.intercept, reference.slope))


def test_row_errors_use_matching_observations():
    assert error_metrics((1.0, 4.0), (2.0, 1.0)) == pytest.approx((2.0, sqrt(5)))
    with pytest.raises(ValueError):
        error_metrics((1.0, 4.0), (2.0,))


def test_line_improves_on_the_same_synthetic_holdout():
    train = read_jobs(FIXTURES / "runtime-train.csv")
    held_out = read_jobs(FIXTURES / "runtime-held-out.csv")
    x = tuple(job.files_changed for job in train)
    y = tuple(job.runtime for job in train)
    intercept, slope = fit_simple_line(x, y)
    observed = tuple(job.runtime for job in held_out)
    predictions = tuple(intercept + slope * job.files_changed for job in held_out)
    base_mae, base_rmse = error_metrics(observed, (mean(y),) * len(observed))
    mae, rmse = error_metrics(observed, predictions)
    assert base_mae == pytest.approx(7.6875)
    assert mae < base_mae
    assert rmse < base_rmse


def test_constant_features_cannot_determine_the_slope():
    with pytest.raises(ValueError, match="varying feature"):
        fit_simple_line((2.0, 2.0), (4.0, 6.0))
