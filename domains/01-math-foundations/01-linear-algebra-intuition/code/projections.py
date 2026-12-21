"""Explore a Euclidean projection and a matrix–vector transformation."""

import argparse
from math import fsum, hypot

Vector = tuple[float, ...]


def dot(left: Vector, right: Vector) -> float:
    return fsum(x * y for x, y in zip(left, right, strict=True))


def project(vector: Vector, direction: Vector) -> Vector:
    squared_norm = dot(direction, direction)
    if squared_norm == 0:
        raise ValueError("projection needs a nonzero direction")
    coefficient = dot(vector, direction) / squared_norm
    return tuple(coefficient * component for component in direction)


def subtract(left: Vector, right: Vector) -> Vector:
    return tuple(x - y for x, y in zip(left, right, strict=True))


def matrix_vector(rows: tuple[Vector, ...], vector: Vector) -> Vector:
    return tuple(dot(row, vector) for row in rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vector", nargs=2, type=float, default=(3.0, 4.0))
    parser.add_argument("--onto", nargs=2, type=float, default=(2.0, 1.0))
    args = parser.parse_args()
    vector = tuple(args.vector)
    direction = tuple(args.onto)
    try:
        projection = project(vector, direction)
    except ValueError as error:
        parser.error(str(error))
    residual = subtract(vector, projection)

    print(f"input norm: {hypot(*vector)}")
    print(f"projection: {projection}")
    print(f"residual: {residual}")
    print(f"residual dot direction: {dot(residual, direction)}")
    print(f"matrix output: {matrix_vector(((1, 2), (-1, 1)), vector)}")


if __name__ == "__main__":
    main()
