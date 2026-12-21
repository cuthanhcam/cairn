"""Compare the projection with a NumPy least-squares solution."""

import numpy as np
from projections import project


def main() -> None:
    cases = [((3.0, 4.0), (2.0, 1.0)), ((1.0, 4.0), (2.0, 1.0))]
    for vector, direction in cases:
        basis = np.asarray(direction).reshape(-1, 1)
        coefficients, *_ = np.linalg.lstsq(basis, np.asarray(vector), rcond=None)
        reference = basis @ coefficients
        calculated = project(vector, direction)
        np.testing.assert_allclose(calculated, reference, rtol=1e-12, atol=1e-12)
        print(f"{vector} onto {direction}: {calculated} matches least squares")


if __name__ == "__main__":
    main()
