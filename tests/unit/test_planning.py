"""Acceptance cases for graph validity and frozen-plan identity."""

import json
from dataclasses import replace

import pytest

from cairn import InputRef, Node, WorkflowDefinition, WorkflowError, plan_workflow


def workflow() -> WorkflowDefinition:
    return WorkflowDefinition(
        "demo",
        (
            Node("first", "demo.tasks:first", "1", (("source", InputRef("source")),)),
            Node("second", "demo.tasks:second", "1", (("value", InputRef("result", "first")),)),
        ),
        ("source",),
    )


def test_topological_order_is_independent_of_declaration_order() -> None:
    original = workflow()
    forward = plan_workflow(original, {"source": 1})
    reverse = plan_workflow(replace(original, nodes=original.nodes[::-1]), {"source": 1})
    assert forward.node_order == ("first", "second")
    assert forward == reverse


@pytest.mark.parametrize(
    "nodes, message",
    [
        ((), "at least one"),
        ((Node("x", "m:f", "1"), Node("x", "m:g", "1")), "Duplicate node"),
        ((Node("x", "m:f", "1", (("a", InputRef("missing")),)),), "Unbound"),
        ((Node("x", "m:f", "1", (("a", InputRef("result", "missing")),)),), "Unknown"),
        ((Node("x", "m:f", "1", (("a", InputRef("result", "x")),)),), "cycle"),
        ((Node("x", "m:f", ""),), "version"),
        ((Node("x", "lambda", "1"),), "module:function"),
        ((Node("x", "m:f", "1", outputs=("out", "out")),), "Duplicate output"),
        ((Node("x", "m:f", "1", outputs=()),), "Output required"),
        ((Node("x", "m:f", "1", (("a", InputRef("s")), ("a", InputRef("s")))),), "Duplicate input"),
    ],
)
def test_invalid_graphs_are_rejected(nodes: tuple[Node, ...], message: str) -> None:
    with pytest.raises(WorkflowError, match=message):
        plan_workflow(WorkflowDefinition("demo", nodes, ("s",)), {"s": 1})


def test_indirect_cycle() -> None:
    definition = WorkflowDefinition(
        "demo",
        (
            Node("a", "m:a", "1", (("x", InputRef("result", "b")),)),
            Node("b", "m:b", "1", (("x", InputRef("result", "a")),)),
        ),
    )
    with pytest.raises(WorkflowError, match="cycle"):
        plan_workflow(definition, {})


@pytest.mark.parametrize("value", [1.2, float("nan"), float("inf"), 2**53, {1: "x"}, object()])
def test_unsupported_values(value: object) -> None:
    with pytest.raises(WorkflowError):
        plan_workflow(workflow(), {"source": value})


@pytest.mark.parametrize("values", [{}, {"source": 1, "extra": 2}])
def test_input_binding_must_be_exact(values: dict[str, object]) -> None:
    with pytest.raises(WorkflowError, match="exactly"):
        plan_workflow(workflow(), values)


@pytest.mark.parametrize("version", [2, True])
def test_unknown_schema(version: int) -> None:
    with pytest.raises(WorkflowError, match="schema_version"):
        plan_workflow(replace(workflow(), schema_version=version), {"source": 1})


def test_snapshot_cannot_change_when_original_values_are_mutated() -> None:
    values: dict[str, object] = {"source": [1, {"unicode": "hello"}]}
    frozen = plan_workflow(workflow(), values)
    digest = frozen.digest
    values["source"] = [99]
    assert json.loads(frozen.canonical_bytes)["inputs"]["source"][0] == 1
    assert frozen.digest == digest
    assert plan_workflow(workflow(), values).digest != digest


def test_task_version_changes_plan_identity() -> None:
    definition = workflow()
    changed = replace(
        definition, nodes=(replace(definition.nodes[0], version="2"), definition.nodes[1])
    )
    assert (
        plan_workflow(definition, {"source": 1}).digest
        != plan_workflow(changed, {"source": 1}).digest
    )


def test_unknown_output_is_rejected() -> None:
    definition = workflow()
    bad = replace(definition.nodes[1], inputs=(("x", InputRef("absent", "first")),))
    with pytest.raises(WorkflowError, match="Unknown node output"):
        plan_workflow(replace(definition, nodes=(definition.nodes[0], bad)), {"source": 1})


def test_invalid_unicode_is_rejected_as_contract_error() -> None:
    with pytest.raises(WorkflowError, match="UTF-8"):
        plan_workflow(workflow(), {"source": "\ud800"})


def test_branching_graph_has_stable_lexical_ties() -> None:
    root = Node("root", "m:root", "1")
    left = Node("left", "m:left", "1", (("x", InputRef("result", "root")),))
    right = Node("right", "m:right", "1", (("x", InputRef("result", "root")),))
    assert plan_workflow(WorkflowDefinition("branch", (right, root, left)), {}).node_order == (
        "root",
        "left",
        "right",
    )
