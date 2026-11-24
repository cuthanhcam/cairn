"""Exercise the installed package in fresh processes without importing demo tasks."""

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "examples/planning/workflow.json"


def test_plan_matches_golden_across_processes(tmp_path: Path) -> None:
    outputs = []
    for seed in ("1", "42"):
        output = tmp_path / f"plan-{seed}.json"
        result = subprocess.run(
            [sys.executable, "-m", "cairn", "plan", str(EXAMPLE), "--output", str(output)],
            cwd=tmp_path,
            env={**os.environ, "PYTHONHASHSEED": seed},
            capture_output=True,
            text=True,
            check=True,
        )
        outputs.append(output.read_bytes())
        assert json.loads(result.stdout)["node_order"] == ["normalize", "evaluate"]
    assert outputs[0] == outputs[1] == (ROOT / "tests/fixtures/plan-v1.canonical").read_bytes()
    assert json.loads(outputs[0]) == json.loads(
        (ROOT / "tests/fixtures/plan-v1.json").read_text(encoding="utf-8")
    )


def test_bad_definition_does_not_write_output(tmp_path: Path) -> None:
    definition = tmp_path / "bad.json"
    definition.write_text('{"name":"a","name":"b"}', encoding="utf-8")
    output = tmp_path / "plan.json"
    result = subprocess.run(
        [sys.executable, "-m", "cairn", "plan", str(definition), "--output", str(output)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "Duplicate JSON key" in result.stderr
    assert not output.exists()


def test_unknown_fields_are_rejected(tmp_path: Path) -> None:
    data = json.loads(EXAMPLE.read_text())
    data["unexpected"] = 1
    definition = tmp_path / "bad.json"
    definition.write_text(json.dumps(data))
    result = subprocess.run(
        [sys.executable, "-m", "cairn", "plan", str(definition)], capture_output=True, text=True
    )
    assert result.returncode == 2
    assert "Unknown fields" in result.stderr
