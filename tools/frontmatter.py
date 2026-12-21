"""Read Markdown frontmatter and write YAML without sorting the keys."""

from dataclasses import dataclass
from io import StringIO
from pathlib import Path
from typing import Any

from ruamel.yaml import YAML


def load_yaml(text: str) -> Any:
    parser = YAML(typ="safe", pure=True)
    parser.allow_duplicate_keys = False
    return parser.load(text)


def dump_yaml(data: Any) -> str:
    stream = StringIO()
    writer = YAML()
    writer.indent(mapping=2, sequence=4, offset=2)
    writer.dump(data, stream)
    return stream.getvalue()


def roundtrip_yaml(text: str, updates: dict[str, Any]) -> str:
    """Update top-level values while retaining existing YAML comments and order."""
    writer = YAML()
    writer.preserve_quotes = True
    writer.indent(mapping=2, sequence=4, offset=2)
    data = writer.load(text)
    data.update(updates)
    stream = StringIO()
    writer.dump(data, stream)
    return stream.getvalue()


@dataclass(frozen=True)
class Document:
    path: Path
    metadata: dict[str, Any] | None
    body: str


def read_document(path: Path) -> Document:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return Document(path, None, text)
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            metadata = load_yaml("".join(lines[1:end]))
            if not isinstance(metadata, dict) or not all(isinstance(key, str) for key in metadata):
                raise ValueError("frontmatter must be a mapping with string keys")
            return Document(path, metadata, "".join(lines[end + 1 :]))
    raise ValueError("frontmatter has no closing delimiter")
