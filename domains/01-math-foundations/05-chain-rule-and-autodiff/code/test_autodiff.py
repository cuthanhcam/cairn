import pytest
from autodiff import Value, gradients, squared_shared_expression


def test_both_edges_of_a_square_contribute():
    x = Value(3.0)
    y = x * x
    assert gradients(y)[x] == 6


def test_shared_branches_accumulate_into_the_same_input():
    x, y = Value(2.0), Value(3.0)
    loss = squared_shared_expression(x, y)
    derivatives = gradients(loss)
    assert loss.data == 64
    assert derivatives[x] == 64
    assert derivatives[y] == 32
    assert gradients(loss) == derivatives


@pytest.mark.parametrize("point", [(2.0, 3.0), (-1.0, 0.5), (0.0, 4.0)])
def test_graph_gradient_agrees_with_central_differences(point):
    a, b = point
    x, y = Value(a), Value(b)
    result = gradients(squared_shared_expression(x, y))
    step = 1e-4

    def objective(w: float, z: float) -> float:
        return (w * (z + 1)) ** 2

    dx = (objective(a + step, b) - objective(a - step, b)) / (2 * step)
    dy = (objective(a, b + step) - objective(a, b - step)) / (2 * step)
    assert (result[x], result[y]) == pytest.approx((dx, dy), abs=1e-8)
