"""Trace reverse-mode derivatives through a small scalar computation graph."""

from __future__ import annotations


class Value:
    def __init__(self, data: float, parents: tuple[tuple[Value, float], ...] = ()) -> None:
        self.data = data
        self.parents = parents

    def __add__(self, other: Value) -> Value:
        return Value(self.data + other.data, ((self, 1.0), (other, 1.0)))

    def __mul__(self, other: Value) -> Value:
        return Value(self.data * other.data, ((self, other.data), (other, self.data)))


def gradients(output: Value) -> dict[Value, float]:
    """Return derivatives of a scalar output with respect to its graph nodes."""
    order: list[Value] = []
    visited: set[Value] = set()

    def visit(node: Value) -> None:
        if node in visited:
            return
        visited.add(node)
        for parent, _ in node.parents:
            visit(parent)
        order.append(node)

    visit(output)
    derivatives = {output: 1.0}
    for node in reversed(order):
        for parent, local_derivative in node.parents:
            contribution = derivatives[node] * local_derivative
            derivatives[parent] = derivatives.get(parent, 0.0) + contribution
    return derivatives


def squared_shared_expression(x: Value, y: Value) -> Value:
    total = x * y + x
    return total * total


def main() -> None:
    x, y = Value(2.0), Value(3.0)
    loss = squared_shared_expression(x, y)
    derivatives = gradients(loss)
    step = 1e-4

    # Evaluate the same function numerically without using the computation graph.
    def objective(a: float, b: float) -> float:
        return (a * (b + 1)) ** 2

    dx = (objective(x.data + step, y.data) - objective(x.data - step, y.data)) / (2 * step)
    dy = (objective(x.data, y.data + step) - objective(x.data, y.data - step)) / (2 * step)
    print(f"loss: {loss.data:.6f}")
    print(f"reverse-mode gradient: ({derivatives[x]:.6f}, {derivatives[y]:.6f})")
    print(f"central-difference gradient: ({dx:.6f}, {dy:.6f})")


if __name__ == "__main__":
    main()
