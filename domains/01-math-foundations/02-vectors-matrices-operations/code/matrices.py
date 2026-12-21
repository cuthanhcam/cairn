"""Implement small matrix operations and a batched dense layer."""

from collections.abc import Callable
from math import fsum
from operator import mul

type Vector = tuple[float, ...]
type Matrix = tuple[Vector, ...]


def shape(matrix: Matrix) -> tuple[int, int]:
    if not matrix or not matrix[0] or any(len(row) != len(matrix[0]) for row in matrix):
        raise ValueError("expected a nonempty rectangular matrix")
    return len(matrix), len(matrix[0])


def elementwise(left: Matrix, right: Matrix, operation: Callable[[float, float], float]) -> Matrix:
    if shape(left) != shape(right):
        raise ValueError("elementwise operands must have the same shape")
    return tuple(
        tuple(operation(x, y) for x, y in zip(a, b, strict=True))
        for a, b in zip(left, right, strict=True)
    )


def transpose(matrix: Matrix) -> Matrix:
    shape(matrix)
    return tuple(zip(*matrix, strict=True))


def matmul(left: Matrix, right: Matrix) -> Matrix:
    if shape(left)[1] != shape(right)[0]:
        raise ValueError("matrix multiplication requires matching inner dimensions")
    columns = transpose(right)
    return tuple(
        tuple(fsum(x * y for x, y in zip(row, col, strict=True)) for col in columns) for row in left
    )


def determinant_2x2(matrix: Matrix) -> float:
    if shape(matrix) != (2, 2):
        raise ValueError("expected a 2 x 2 matrix")
    (a, b), (c, d) = matrix
    return a * d - b * c


def inverse_2x2(matrix: Matrix) -> Matrix:
    det = determinant_2x2(matrix)
    if det == 0:
        raise ValueError("singular matrix has no inverse")
    (a, b), (c, d) = matrix
    return ((d / det, -b / det), (-c / det, a / det))


def dense_relu(batch: Matrix, weights: Matrix, bias: Vector) -> Matrix:
    if len(bias) != shape(weights)[1]:
        raise ValueError("bias needs one value per output feature")
    return tuple(
        tuple(max(0.0, value + offset) for value, offset in zip(row, bias, strict=True))
        for row in matmul(batch, weights)
    )


def main() -> None:
    left = ((1.0, 2.0), (3.0, 4.0))
    right = ((2.0, 0.0), (1.0, 3.0))
    batch = ((1.0, 2.0, -1.0), (-1.0, 1.0, 2.0))
    weights = ((2.0, -1.0), (0.0, 3.0), (1.0, 1.0))
    bias = (1.0, -5.0)

    print(f"elementwise product: {elementwise(left, right, mul)}")
    print(f"matrix product: {matmul(left, right)}")
    print(f"determinant: {determinant_2x2(left)}")
    print(f"matrix times its inverse: {matmul(left, inverse_2x2(left))}")
    output = dense_relu(batch, weights, bias)
    print(f"dense output: {output}, shape={shape(output)}")


if __name__ == "__main__":
    main()
