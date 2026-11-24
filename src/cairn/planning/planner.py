"""Validate static DAGs and freeze their complete input values into canonical bytes."""

import hashlib
import json
import re
from dataclasses import dataclass

from cairn.domain.models import WorkflowDefinition, WorkflowError

IDENTIFIER = re.compile(r"[A-Za-z_][A-Za-z0-9_-]*\Z")
ENTRYPOINT = re.compile(r"[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*:[A-Za-z_]\w*\Z", re.ASCII)


def _name(value: str) -> None:
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise WorkflowError(f"Invalid identifier: {value!r}")


def _unique(values: tuple[str, ...], label: str) -> None:
    for value in values:
        _name(value)
    if len(values) != len(set(values)):
        raise WorkflowError(f"Duplicate {label}")


def _json_value(value: object) -> None:
    if value is None or isinstance(value, (str, bool)):
        return
    if type(value) is int and -(2**53 - 1) <= value <= 2**53 - 1:
        return
    if isinstance(value, list):
        for item in value:
            _json_value(item)
        return
    if isinstance(value, dict) and all(isinstance(key, str) for key in value):
        for item in value.values():
            _json_value(item)
        return
    raise WorkflowError("Values must be JSON with safe integers; floats are not supported in v1")


@dataclass(frozen=True)
class FrozenPlan:
    """Immutable canonical snapshot; its digest identifies content, not a run."""

    canonical_bytes: bytes
    node_order: tuple[str, ...]

    @property
    def digest(self) -> str:
        return hashlib.sha256(self.canonical_bytes).hexdigest()


def plan_workflow(definition: WorkflowDefinition, values: dict[str, object]) -> FrozenPlan:
    """Validate and freeze without importing task modules or creating runtime state."""
    if type(definition.schema_version) is not int or definition.schema_version != 1:
        raise WorkflowError("Unsupported schema_version; expected 1")
    _name(definition.name)
    _unique(definition.inputs, "workflow input")
    if set(values) != set(definition.inputs):
        raise WorkflowError("Supplied values must exactly match declared workflow inputs")
    _json_value(values)
    if not definition.nodes:
        raise WorkflowError("A workflow must contain at least one node")
    _unique(tuple(node.id for node in definition.nodes), "node ID")
    nodes = {node.id: node for node in definition.nodes}
    dependencies: dict[str, set[str]] = {}
    for node in definition.nodes:
        if not isinstance(node.task, str) or not ENTRYPOINT.fullmatch(node.task):
            raise WorkflowError(f"Task must be module:function: {node.task!r}")
        if not isinstance(node.version, str) or not node.version.strip():
            raise WorkflowError(f"Task version required: {node.id}")
        _unique(node.outputs, "output port")
        if not node.outputs:
            raise WorkflowError(f"Output required: {node.id}")
        _unique(tuple(port for port, _ in node.inputs), "input port")
        dependencies[node.id] = set()
        for _, reference in node.inputs:
            _name(reference.name)
            if reference.node is None:
                if reference.name not in definition.inputs:
                    raise WorkflowError(f"Unbound workflow input: {reference.name}")
            else:
                upstream = nodes.get(reference.node)
                if upstream is None or reference.name not in upstream.outputs:
                    raise WorkflowError(f"Unknown node output: {reference.node}.{reference.name}")
                dependencies[node.id].add(reference.node)
    order: list[str] = []
    while dependencies:
        ready = sorted(key for key, deps in dependencies.items() if not deps)
        if not ready:
            raise WorkflowError("Workflow contains a dependency cycle")
        for key in ready:
            order.append(key)
            del dependencies[key]
        for deps in dependencies.values():
            deps.difference_update(ready)
    manifest = {
        "schema_version": 1,
        "workflow": definition.name,
        "inputs": values,
        "nodes": [
            {
                "id": node.id,
                "task": node.task,
                "version": node.version,
                "outputs": sorted(node.outputs),
                "inputs": {port: {"name": ref.name, "node": ref.node} for port, ref in node.inputs},
            }
            for key in order
            for node in [nodes[key]]
        ],
    }
    try:
        data = json.dumps(
            manifest, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
        ).encode("utf-8")
    except UnicodeEncodeError as error:
        raise WorkflowError("Strings must contain valid UTF-8 characters") from error
    return FrozenPlan(data, tuple(order))
