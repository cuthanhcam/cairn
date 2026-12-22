"""Generate the Markdown progress ledger from verified evidence records."""

import argparse
import posixpath
import sys
from pathlib import PurePosixPath
from urllib.parse import quote

from tools.paths import ROOT, config, write_generated
from tools.repository import read_index, read_ledger


def table_text(text: str) -> str:
    return text.replace("|", r"\|").replace("\r", " ").replace("\n", " ")


def render_ledger(records: list[dict], output: str) -> str:
    lines = [
        "# Learning progress",
        "",
        "Generated from [ledger.yaml](ledger.yaml).",
        "Run `uv run --locked python -m scripts.build_ledger` after recording evidence.",
        "",
    ]
    if not records:
        return "\n".join([*lines, "The ledger has no recorded evidence yet."]) + "\n"
    lines += [
        "| Date | Lesson | Achieved depth | Evidence | Notes |",
        "| --- | --- | --- | --- | --- |",
    ]
    folder = str(PurePosixPath(output).parent)
    for entry in sorted(
        records, key=lambda row: (row["recorded_on"], row["lesson_id"]), reverse=True
    ):
        evidence = []
        for item in entry["evidence"]:
            path = quote(posixpath.relpath(item["path"], folder), safe="/")
            label = table_text(item["label"]).replace("[", r"\[").replace("]", r"\]")
            evidence.append(f"[{label}]({path})")
        lines.append(
            f"| {entry['recorded_on']} | {entry['lesson_id']} | {entry['achieved_depth']} "
            f"| {', '.join(evidence)} | {table_text(entry.get('notes', ''))} |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check ledger without writing")
    args = parser.parse_args()
    settings = config()
    index = read_index(ROOT, settings)
    records, errors = read_ledger(ROOT, settings, index)
    errors = [*index.errors, *errors]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    output = settings["paths"]["ledger_output"]
    target = ROOT / output
    content = render_ledger(records, output)
    if args.check:
        if not target.is_file() or target.read_text(encoding="utf-8") != content:
            print(f"{output}: run python -m scripts.build_ledger", file=sys.stderr)
            return 1
    else:
        write_generated(target, content)
    print(f"Progress ledger validated with {len(records)} entries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
