"""Immutable graph definitions. Literal JSON is supplied separately at planning time."""

from dataclasses import dataclass


class WorkflowError(ValueError):
    """The definition or supplied values violate the workflow contract."""


@dataclass(frozen=True)
class InputRef:
    """Bind an input to a workflow input, or to a named node output."""

    name: str
    node: str | None = None


@dataclass(frozen=True)
class Node:
    """One invocation with explicit input and output port names."""

    id: str
    task: str
    version: str
    inputs: tuple[tuple[str, InputRef], ...] = ()
    outputs: tuple[str, ...] = ("result",)


@dataclass(frozen=True)
class WorkflowDefinition:
    """Static workflow with a versioned manifest contract."""

    name: str
    nodes: tuple[Node, ...]
    inputs: tuple[str, ...] = ()
    schema_version: int = 1
