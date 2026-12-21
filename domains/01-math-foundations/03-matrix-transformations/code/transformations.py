"""Explore how small linear transformations act on vectors and area."""

from cmath import sqrt
from math import cos, radians, sin

type Point = tuple[float, float]
type Matrix = tuple[Point, Point]

SHEAR_X: Matrix = ((1.0, 1.0), (0.0, 1.0))
REFLECT_X_AXIS: Matrix = ((1.0, 0.0), (0.0, -1.0))


def apply(matrix: Matrix, point: Point) -> Point:
    (a, b), (c, d) = matrix
    x, y = point
    return a * x + b * y, c * x + d * y


def rotation(degrees: float) -> Matrix:
    angle = radians(degrees)
    c, s = cos(angle), sin(angle)
    return ((c, -s), (s, c))


def scaling(x_factor: float, y_factor: float) -> Matrix:
    return ((x_factor, 0.0), (0.0, y_factor))


def compose(outer: Matrix, inner: Matrix) -> Matrix:
    """Return the matrix that applies inner and then outer."""
    (a, b), (c, d) = inner
    first_column = apply(outer, (a, c))
    second_column = apply(outer, (b, d))
    return (
        (first_column[0], second_column[0]),
        (first_column[1], second_column[1]),
    )


def determinant(matrix: Matrix) -> float:
    (a, b), (c, d) = matrix
    return a * d - b * c


def eigenvalues(matrix: Matrix) -> tuple[complex, complex]:
    """Use the characteristic polynomial for a small, moderate-scale example."""
    trace = matrix[0][0] + matrix[1][1]
    root = sqrt(trace**2 - 4 * determinant(matrix))
    return (trace + root) / 2, (trace - root) / 2


def rotate_about_z(point: tuple[float, float, float], degrees: float) -> tuple[float, float, float]:
    x, y, z = point
    rotated_x, rotated_y = apply(rotation(degrees), (x, y))
    return rotated_x, rotated_y, z


def main() -> None:
    point = (2.0, 1.0)
    scale = scaling(3.0, 2.0)
    quarter_turn = rotation(90)
    scale_then_rotate = compose(quarter_turn, scale)
    triangular = ((2.0, 1.0), (0.0, 1.0))

    print(f"scale then rotate: {apply(scale_then_rotate, point)}")
    print(f"rotate then scale: {apply(compose(scale, quarter_turn), point)}")
    print(f"x-shear: {apply(SHEAR_X, point)}")
    print(f"reflection across x-axis: {apply(REFLECT_X_AXIS, point)}")
    print(f"determinant of scale then rotate: {determinant(scale_then_rotate)}")
    print(f"triangular eigenvalues: {eigenvalues(triangular)}")
    print(f"quarter-turn eigenvalues: {eigenvalues(quarter_turn)}")
    print(f"rotation about z: {rotate_about_z((2.0, 1.0, 3.0), 90)}")


if __name__ == "__main__":
    main()
