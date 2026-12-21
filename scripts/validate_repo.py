"""Validate the Cairn document index, links, structure and progress evidence."""

import argparse
import sys

from tools.paths import ROOT, config
from tools.repository import (
    link_errors,
    read_index,
    read_ledger,
    relationship_errors,
    structural_errors,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structure-only", action="store_true")
    args = parser.parse_args()
    settings = config()
    errors = structural_errors(ROOT, settings)
    if not args.structure_only:
        index = read_index(ROOT, settings)
        errors.extend(index.errors)
        errors.extend(relationship_errors(ROOT, settings, index))
        errors.extend(link_errors(ROOT, index))
        _, ledger_errors = read_ledger(ROOT, settings, index)
        errors.extend(ledger_errors)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Cairn structure validated." if args.structure_only else "Cairn documentation validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
