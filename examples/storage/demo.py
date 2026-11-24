"""Demonstrate local IO and metadata contracts, without a workflow executor."""

import argparse
import json
from pathlib import Path

from cairn import InputRef, Node, WorkflowDefinition, plan_workflow
from cairn.runtime.context import TaskContext
from cairn.storage.artifacts import FileArtifactStore
from cairn.storage.metadata import SQLiteMetadataStore


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(".cairn"))
    args = parser.parse_args()
    artifacts = FileArtifactStore(args.root)
    metadata = SQLiteMetadataStore(args.root, artifacts)
    try:
        workflow = WorkflowDefinition(
            "storage-demo",
            (
                Node("source", "demo:source", "1"),
                Node("copy", "demo:copy", "1", (("source", InputRef("result", "source")),)),
            ),
        )
        run_id = metadata.create_run(plan_workflow(workflow, {}))
        source_id = metadata.start_attempt(run_id, "source")
        source = TaskContext(source_id, {}, ("result",), artifacts)
        source.write_output("result", b"Cairn storage demo\n", "text/plain")
        metadata.commit_outputs(
            source_id, {name: artifacts.publish(staged) for name, staged in source.outputs.items()}
        )
        copy_id = metadata.start_attempt(run_id, "copy")
        context = TaskContext(
            copy_id,
            {"source": metadata.get_output(run_id, "source", "result")},
            ("result",),
            artifacts,
        )
        context.write_output("result", context.read_input("source"), "text/plain")
        metadata.commit_outputs(
            copy_id, {name: artifacts.publish(staged) for name, staged in context.outputs.items()}
        )
        print(json.dumps(metadata.inspect_run(run_id), indent=2))
    finally:
        metadata.close()


if __name__ == "__main__":
    main()
