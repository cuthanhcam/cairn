"""Compare the batched layer and inverse with NumPy."""

import numpy as np
from matrices import dense_relu, inverse_2x2


def main() -> None:
    x = ((1.0, 2.0, -1.0), (-1.0, 1.0, 2.0))
    w = ((2.0, -1.0), (0.0, 3.0), (1.0, 1.0))
    b = (1.0, -5.0)
    square = ((1.0, 2.0), (3.0, 4.0))

    np.testing.assert_allclose(
        dense_relu(x, w, b), np.maximum(0, np.asarray(x) @ np.asarray(w) + b)
    )
    np.testing.assert_allclose(inverse_2x2(square), np.linalg.inv(square))
    print("Dense layer and 2 x 2 inverse match NumPy.")


if __name__ == "__main__":
    main()
