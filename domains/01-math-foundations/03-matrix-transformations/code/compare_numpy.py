"""Compare the teaching examples with NumPy's matrix operations."""

import numpy as np
from transformations import apply, compose, determinant, eigenvalues, rotation, scaling


def main() -> None:
    turn = rotation(90)
    scale = scaling(3.0, 2.0)
    combined = compose(turn, scale)
    expected = np.asarray(turn) @ np.asarray(scale)
    np.testing.assert_allclose(combined, expected, atol=1e-12)
    np.testing.assert_allclose(apply(combined, (2.0, 1.0)), expected @ (2.0, 1.0), atol=1e-12)
    np.testing.assert_allclose(determinant(combined), np.linalg.det(expected), atol=1e-12)

    for matrix in (((2.0, 1.0), (0.0, 1.0)), turn):
        actual = np.sort_complex(eigenvalues(matrix))
        reference = np.sort_complex(np.linalg.eigvals(matrix))
        np.testing.assert_allclose(actual, reference, atol=1e-12)
    print("Composition, point images, determinant, and eigenvalues match NumPy.")


if __name__ == "__main__":
    main()
