import pytest
from calculus import analytic_gradient, central_difference, loss, numerical_gradient


def test_cubic_central_difference_has_the_predicted_error():
    for step in (0.1, 0.01, 0.001):
        assert central_difference(lambda x: x**3, 2.0, step) == pytest.approx(12 + step**2)


@pytest.mark.parametrize("point", [(1.0, 0.0), (2.0, 1.0), (-0.5, 1.5)])
def test_gradient_matches_independent_numerical_check(point):
    assert numerical_gradient(loss, *point) == pytest.approx(analytic_gradient(*point), abs=1e-8)


def test_update_size_can_reduce_or_increase_loss():
    dw, db = analytic_gradient(1.0, 0.0)
    before = loss(1.0, 0.0)
    assert loss(1.0 - 0.1 * dw, -0.1 * db) < before
    assert loss(1.0 - dw, -db) > before


def test_step_must_be_positive_and_finite():
    with pytest.raises(ValueError, match="finite and positive"):
        central_difference(lambda x: x, 2.0, 0.0)
