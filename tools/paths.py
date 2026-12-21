"""Repository paths, scope, and generated file writes."""

import os
import re
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile
from urllib.parse import unquote, urlsplit

from tools.frontmatter import load_yaml

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = frozenset({"refs", "ref", "temp", "tmp", ".git"})
DOMAIN_NAME = re.compile(r"([0-9]{2})-([a-z0-9]+(?:-[a-z0-9]+)*)")
LESSON_NAME = re.compile(r"([0-9]{2,})-([a-z0-9]+(?:-[a-z0-9]+)*)")


def config(root: Path = ROOT) -> dict:
    return load_yaml((root / "configs/cairn.config.yaml").read_text(encoding="utf-8"))


def domain_registry(settings: dict) -> dict[str, tuple[str, str]]:
    domains = {}
    for area, entries in settings["knowledge_areas"].items():
        for key, slug in entries.items():
            name = f"{key}-{slug}"
            if key in domains or not DOMAIN_NAME.fullmatch(name):
                raise ValueError(f"invalid or duplicate domain {name}")
            domains[key] = (name, area)
    return domains


def relative(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


def resolve_path(root: Path, base: Path, value: str, *, public: bool = True) -> Path:
    if not value or "\\" in value or ":" in value or any(ord(char) < 32 for char in value):
        raise ValueError(f"expected a portable repository path: {value!r}")
    logical = PurePosixPath(value)
    candidate = (root / value.lstrip("/")) if logical.is_absolute() else (base / value)
    resolved = candidate.resolve()
    if not resolved.is_relative_to(root):
        raise ValueError(f"path leaves repository: {value}")
    if public and any(part.casefold() in PRIVATE for part in resolved.relative_to(root).parts):
        raise ValueError(f"path targets local-only material: {value}")
    return resolved


def local_link(root: Path, source: Path, value: str) -> tuple[Path, str] | None:
    parts = urlsplit(value)
    if parts.scheme or parts.netloc:
        return None
    target = resolve_path(root, source.parent, unquote(parts.path)) if parts.path else source
    if target.is_dir():
        target = target / "README.md"
    return target, unquote(parts.fragment)


def markdown_paths(root: Path, settings: dict) -> list[Path]:
    policy = settings["markdown"]
    paths = {root / name for name in policy["root_files"]}
    for folder in policy["roots"]:
        paths.update((root / folder).rglob("*.md"))
    return sorted(
        path
        for path in paths
        if path.is_file()
        and not any(part.startswith(".") for part in path.relative_to(root).parts)
        and not any(part.casefold() in PRIVATE for part in path.relative_to(root).parts)
    )


def write_generated(path: Path, content: str) -> None:
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="\n", dir=path.parent, delete=False
    ) as handle:
        temporary = Path(handle.name)
        handle.write(content)
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)
