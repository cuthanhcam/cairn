from math import fsum
from statistics import linear_regression

import pytest
from linear_fit import fit_line, solve_2x2


def test_elimination_swaps_rows_when_the_first_pivot_is_zero():
    assert solve_2x2(((0.0, 2.0), (1.0, 3.0)), (4.0, 8.0)) == pytest.approx((2.0, 2.0))


def test_elimination_rejects_a_singular_system():
    with pytest.raises(ValueError, match="singular"):
        solve_2x2(((1.0, 2.0), (2.0, 4.0)), (2.0, 5.0))


def test_fit_matches_library_and_residual_is_perpendicular_to_design_columns():
    x = (-1.0, 0.0, 1.0, 2.0)
    y = (0.0, 2.0, 2.0, 5.0)
    intercept, slope = fit_line(x, y)
    reference = linear_regression(x, y)
    assert (intercept, slope) == pytest.approx((reference.intercept, reference.slope))
    residual = tuple(target - (intercept + slope * feature) for feature, target in zip(x, y))
    assert residual == pytest.approx((0, 0.5, -1, 0.5))
    assert fsum(residual) == pytest.approx(0)
    assert fsum(feature * error for feature, error in zip(x, residual)) == pytest.approx(0)


def test_constant_feature_cannot_identify_both_coefficients():
    with pytest.raises(ValueError, match="singular"):
        fit_line((2.0, 2.0, 2.0), (1.0, 3.0, 5.0))


def test_fit_requires_matching_observations():
    with pytest.raises(ValueError, match="matching observations"):
        fit_line((0.0, 1.0), (1.0,))
