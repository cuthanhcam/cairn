import pytest
from transformations import (
    REFLECT_X_AXIS,
    SHEAR_X,
    apply,
    compose,
    determinant,
    eigenvalues,
    rotate_about_z,
    rotation,
    scaling,
)


def test_shear_and_reflection_move_basis_vectors():
    assert apply(SHEAR_X, (1.0, 0.0)) == (1.0, 0.0)
    assert apply(SHEAR_X, (0.0, 1.0)) == (1.0, 1.0)
    assert apply(REFLECT_X_AXIS, (2.0, 1.0)) == (2.0, -1.0)


def test_composition_matches_sequential_application_and_order_matters():
    point = (2.0, 1.0)
    turn, scale = rotation(90), scaling(3, 2)
    assert apply(compose(turn, scale), point) == pytest.approx(apply(turn, apply(scale, point)))
    assert apply(compose(turn, scale), point) == pytest.approx((-2.0, 6.0))
    assert apply(compose(scale, turn), point) == pytest.approx((-3.0, 4.0))


def test_determinant_distinguishes_area_orientation_and_collapse():
    assert determinant(compose(rotation(90), scaling(3, 2))) == pytest.approx(6.0)
    assert determinant(REFLECT_X_AXIS) == -1.0
    collapsed = scaling(0, 2)
    assert determinant(collapsed) == 0.0
    assert apply(collapsed, (2.0, 1.0)) == apply(collapsed, (8.0, 1.0))


def test_triangular_eigenpairs_satisfy_the_eigenvector_equation():
    matrix = ((2.0, 1.0), (0.0, 1.0))
    high, low = eigenvalues(matrix)
    assert (high, low) == pytest.approx((2, 1))
    for value, vector in ((high, (1.0, 0.0)), (low, (-1.0, 1.0))):
        expected = tuple(value * component for component in vector)
        assert apply(matrix, vector) == pytest.approx(expected)


def test_quarter_turn_has_complex_eigenvalues():
    assert eigenvalues(rotation(90)) == pytest.approx((1j, -1j))


def test_z_axis_rotation_leaves_height_unchanged():
    assert rotate_about_z((2.0, 1.0, 3.0), 90) == pytest.approx((-1.0, 2.0, 3.0))
