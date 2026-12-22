"""Check derivatives and use one gradient step to fit a line."""

from collections.abc import Callable
from math import fsum, isfinite

FEATURES = (0.0, 1.0, 2.0)
TARGETS = (1.0, 3.0, 5.0)


def central_difference(function: Callable[[float], float], x: float, step: float = 1e-4) -> float:
    if not isfinite(step) or step <= 0:
        raise ValueError("step must be finite and positive")
    return (function(x + step) - function(x - step)) / (2 * step)


def numerical_gradient(
    function: Callable[[float, float], float], weight: float, bias: float, step: float = 1e-4
) -> tuple[float, float]:
    return (
        central_difference(lambda w: function(w, bias), weight, step),
        central_difference(lambda b: function(weight, b), bias, step),
    )


def loss(weight: float, bias: float) -> float:
    squared_errors = ((weight * x + bias - y) ** 2 for x, y in zip(FEATURES, TARGETS, strict=True))
    return fsum(squared_errors) / len(FEATURES)


def analytic_gradient(weight: float, bias: float) -> tuple[float, float]:
    residuals = tuple(weight * x + bias - y for x, y in zip(FEATURES, TARGETS, strict=True))
    factor = 2 / len(FEATURES)
    return (
        factor * fsum(error * x for error, x in zip(residuals, FEATURES, strict=True)),
        factor * fsum(residuals),
    )


def main() -> None:
    weight, bias = 1.0, 0.0
    for step in (0.1, 0.01, 0.001):
        estimate = central_difference(lambda value: value**3, 2.0, step)
        print(f"cubic derivative with h={step:g}: {estimate:.6f}")

    dw, db = analytic_gradient(weight, bias)
    nw, nb = numerical_gradient(loss, weight, bias)
    print(f"analytic gradient: ({dw:.6f}, {db:.6f})")
    print(f"numerical gradient: ({nw:.6f}, {nb:.6f})")
    print(f"loss before update: {loss(weight, bias):.6f}")
    for rate in (0.1, 1.0):
        updated_weight, updated_bias = weight - rate * dw, bias - rate * db
        print(f"loss with rate {rate:g}: {loss(updated_weight, updated_bias):.6f}")


if __name__ == "__main__":
    main()
