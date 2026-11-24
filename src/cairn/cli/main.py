"""Initial CLI accepts a strict versioned JSON definition and writes a frozen plan."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from cairn import InputRef, Node, WorkflowDefinition, WorkflowError, plan_workflow


def _object(value: Any, required: set[str], optional: set[str] | None = None) -> dict[str, Any]:
    if not isinstance(value, dict) or not required <= value.keys():
        raise WorkflowError(f"Expected object with required fields {sorted(required)}")
    if value.keys() - required - (optional or set()):
        raise WorkflowError("Unknown fields in workflow definition")
    return value


def _pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise WorkflowError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def load_definition(path: Path) -> tuple[WorkflowDefinition, dict[str, object]]:
    """Parse exact fields; reject malformed ports and unsupported schema versions."""
    data = _object(
        json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_pairs),
        {"schema_version", "name", "inputs", "nodes"},
    )
    if not isinstance(data["inputs"], dict) or not isinstance(data["nodes"], list):
        raise WorkflowError("inputs must be an object; nodes must be an array")
    nodes = []
    for item in data["nodes"]:
        node = _object(item, {"id", "task", "version", "inputs", "outputs"})
        if not isinstance(node["inputs"], dict) or not isinstance(node["outputs"], list):
            raise WorkflowError("Node inputs must be an object; outputs must be an array")
        bindings = []
        for port, binding in node["inputs"].items():
            ref = _object(binding, {"name", "node"})
            if ref["node"] is not None and not isinstance(ref["node"], str):
                raise WorkflowError("Reference node must be a string or null")
            bindings.append((port, InputRef(ref["name"], ref["node"])))
        nodes.append(
            Node(node["id"], node["task"], node["version"], tuple(bindings), tuple(node["outputs"]))
        )
    return (
        WorkflowDefinition(
            data["name"], tuple(nodes), tuple(data["inputs"]), data["schema_version"]
        ),
        data["inputs"],
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="cairn", description="Validate and freeze workflow plans")
    parser.add_argument("--version", action="version", version="cairn 0.0.1")
    commands = parser.add_subparsers(dest="command", required=True)
    plan = commands.add_parser("plan", help="Validate JSON without executing tasks")
    plan.add_argument("definition", type=Path)
    plan.add_argument("--output", type=Path, help="Write canonical JSON bytes to this file")
    args = parser.parse_args(argv)
    try:
        definition, values = load_definition(args.definition)
        frozen = plan_workflow(definition, values)
        if args.output:
            args.output.write_bytes(frozen.canonical_bytes)
        print(json.dumps({"digest": frozen.digest, "node_order": frozen.node_order}))
    except (WorkflowError, OSError, ValueError, TypeError, RecursionError) as error:
        print(f"cairn: {error}", file=sys.stderr)
        return 2
    return 0
