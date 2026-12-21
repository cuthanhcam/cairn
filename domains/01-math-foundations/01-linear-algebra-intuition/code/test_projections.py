import pytest
from projections import dot, matrix_vector, project, subtract


def test_projection_reconstructs_vector_with_orthogonal_residual():
    vector = (3.0, 4.0)
    direction = (2.0, 1.0)
    projection = project(vector, direction)
    residual = subtract(vector, projection)

    assert projection == pytest.approx((4.0, 2.0))
    assert residual == pytest.approx((-1.0, 2.0))
    assert dot(residual, direction) == pytest.approx(0.0)
    assert tuple(a + b for a, b in zip(projection, residual, strict=True)) == pytest.approx(vector)


def test_rescaling_direction_leaves_projection_unchanged():
    vector = (1.0, 4.0)
    assert project(vector, (-4.0, -2.0)) == pytest.approx(project(vector, (2.0, 1.0)))


def test_already_orthogonal_vector_projects_to_origin():
    assert project((1.0, -2.0), (2.0, 1.0)) == pytest.approx((0.0, 0.0))


def test_zero_direction_is_rejected():
    with pytest.raises(ValueError, match="nonzero direction"):
        project((3.0, 4.0), (0.0, 0.0))


def test_different_dimensions_are_rejected():
    with pytest.raises(ValueError):
        project((3.0, 4.0), (1.0, 2.0, 3.0))


def test_each_matrix_row_produces_one_weighted_sum():
    assert matrix_vector(((1.0, 2.0), (-1.0, 1.0)), (3.0, 4.0)) == pytest.approx((11.0, 1.0))
