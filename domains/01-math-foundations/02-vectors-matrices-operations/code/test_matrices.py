from operator import add, mul

import pytest
from matrices import dense_relu, determinant_2x2, elementwise, inverse_2x2, matmul, shape, transpose


def test_elementwise_and_matrix_products_differ():
    left = ((1.0, 2.0), (3.0, 4.0))
    right = ((2.0, 0.0), (1.0, 3.0))
    assert elementwise(left, right, mul) == ((2.0, 0.0), (3.0, 12.0))
    assert elementwise(left, right, add) == ((3.0, 2.0), (4.0, 7.0))
    assert matmul(left, right) == ((4.0, 6.0), (10.0, 12.0))


def test_transpose_changes_rectangular_shape():
    matrix = ((1.0, 2.0, 3.0), (4.0, 5.0, 6.0))
    assert shape(transpose(matrix)) == (3, 2)
    assert transpose(transpose(matrix)) == matrix


def test_invalid_shapes_are_rejected():
    with pytest.raises(ValueError, match="rectangular"):
        shape(((1.0, 2.0), (3.0,)))
    with pytest.raises(ValueError, match="same shape"):
        elementwise(((1.0,),), ((1.0, 2.0),), mul)
    with pytest.raises(ValueError, match="inner dimensions"):
        matmul(((1.0, 2.0),), ((1.0, 2.0),))


def test_inverse_and_singular_case():
    matrix = ((1.0, 2.0), (3.0, 4.0))
    assert determinant_2x2(matrix) == -2.0
    assert matmul(matrix, inverse_2x2(matrix)) == ((1.0, 0.0), (0.0, 1.0))
    with pytest.raises(ValueError, match="singular"):
        inverse_2x2(((1.0, 2.0), (2.0, 4.0)))


def test_dense_layer_broadcasts_bias_to_each_row_and_applies_relu():
    batch = ((1.0, 2.0, -1.0), (-1.0, 1.0, 2.0))
    weights = ((2.0, -1.0), (0.0, 3.0), (1.0, 1.0))
    assert dense_relu(batch, weights, (1.0, -5.0)) == ((2.0, 0.0), (1.0, 1.0))
    assert dense_relu(batch, weights, (1.0, -3.0)) == ((2.0, 1.0), (1.0, 3.0))
    with pytest.raises(ValueError, match="output feature"):
        dense_relu(batch, weights, (1.0,))
