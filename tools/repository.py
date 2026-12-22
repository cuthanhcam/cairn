"""Build the document index and validate repository relationships."""

import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from jsonschema import Draft202012Validator
from ruamel.yaml.error import YAMLError

from tools.frontmatter import Document, load_yaml, read_document
from tools.graph import cycles
from tools.markdown_utils import inspect
from tools.paths import (
    LESSON_NAME,
    domain_registry,
    local_link,
    markdown_paths,
    relative,
    resolve_path,
)


def schema(root: Path, name: str) -> Draft202012Validator:
    data = json.loads((root / "schemas" / f"{name}.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(data)
    return Draft202012Validator(data, format_checker=Draft202012Validator.FORMAT_CHECKER)


def schema_errors(validator: Draft202012Validator, value, label: str) -> list[str]:
    errors = []
    for error in validator.iter_errors(value):
        location = ".".join(str(piece) for piece in error.absolute_path)
        errors.append(f"{label}{':' + location if location else ''}: {error.message}")
    return errors


@dataclass
class Index:
    documents: list[Document] = field(default_factory=list)
    entries: dict[tuple[str, str, str], Document] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)

    @property
    def lessons(self) -> dict[str, Document]:
        return {
            key: doc
            for (kind, key, lang), doc in self.entries.items()
            if kind in {"lesson", "lab"} and lang == "en"
        }


def read_index(root: Path, settings: dict) -> Index:
    validator = schema(root, "doc-metadata")
    required = set(settings["markdown"]["indexed_files"])
    domain_root = settings["paths"]["domains"]
    result = Index()
    for path in markdown_paths(root, settings):
        label = relative(root, path)
        try:
            if resolve_path(root, root, label) != path:
                raise ValueError("indexed Markdown must be a regular path inside the repository")
            document = read_document(path)
        except (OSError, UnicodeError, ValueError, YAMLError) as error:
            result.errors.append(f"{label}: {error}")
            continue
        result.documents.append(document)
        metadata = document.metadata
        parts = path.relative_to(root).parts
        is_domain_index = (
            parts[0] == domain_root
            and len(parts) in {3, 4}
            and path.name in {"README.md", "README.vi.md"}
        )
        is_lesson_document = (
            parts[0] == domain_root and len(parts) >= 5 and parts[3] in {"docs", "outputs"}
        )
        if metadata is None:
            if label in required or is_domain_index or is_lesson_document:
                result.errors.append(f"{label}: expected YAML frontmatter")
            continue
        errors = schema_errors(validator, metadata, label)
        result.errors.extend(errors)
        if errors:
            continue
        if is_lesson_document:
            missing = {"description", "publish"} - metadata.keys()
            if not metadata.get("derived_from"):
                missing.add("derived_from")
            if missing:
                fields = ", ".join(sorted(missing))
                result.errors.append(
                    f"{label}: missing required lesson document metadata: {fields}"
                )
        publication = metadata.get("publication", {})
        published = publication.get("published_on")
        updated = publication.get("updated_on")
        if published and updated and updated < published:
            result.errors.append(f"{label}: publication.updated_on precedes published_on")
        key = (metadata["kind"], metadata["id"], metadata["lang"])
        if key in result.entries:
            previous = relative(root, result.entries[key].path)
            result.errors.append(f"{label}: duplicate document {key}, first defined in {previous}")
        else:
            result.entries[key] = document
        if key[2] not in settings["languages"]:
            result.errors.append(f"{label}: language {key[2]} is not configured")
        named_language = "vi" if path.name == "vi.md" or path.name.endswith(".vi.md") else "en"
        if key[2] != named_language:
            result.errors.append(f"{label}: filename expects lang: {named_language}")
        if is_domain_index:
            expected = "domain" if len(parts) == 3 else "lesson or lab"
            kinds = {"domain"} if len(parts) == 3 else {"lesson", "lab"}
            if key[0] not in kinds:
                result.errors.append(f"{label}: expected kind: {expected}")
        heading = next(
            (line[2:] for line in document.body.splitlines() if line.startswith("# ")), ""
        )
        if heading != metadata["title"]:
            result.errors.append(f"{label}: first H1 must match title")
    seen = {relative(root, document.path) for document in result.documents}
    result.errors.extend(f"{path}: indexed document is missing" for path in sorted(required - seen))
    return result


def structural_errors(root: Path, settings: dict) -> list[str]:
    registry = domain_registry(settings)
    parent = root / settings["paths"]["domains"]
    if not parent.exists():
        return []
    if not parent.is_dir():
        return [f"{relative(root, parent)}: expected a domain directory"]
    errors = []
    expected = {domain for domain, _ in registry.values()}
    for folder in sorted(parent.iterdir()):
        if folder.name.startswith(".") or folder.name == "README.md":
            continue
        if not folder.is_dir() or folder.name not in expected:
            errors.append(f"{relative(root, folder)}: unknown domain folder")
            continue
        if not (folder / "README.md").is_file():
            errors.append(f"{relative(root, folder)}: missing README.md")
        numbers = []
        for child in sorted(folder.iterdir()):
            if child.name.startswith(".") or child.name in {"README.md", "README.vi.md"}:
                continue
            match = LESSON_NAME.fullmatch(child.name)
            if not child.is_dir() or not match:
                errors.append(f"{relative(root, child)}: expected NN-lesson-slug")
                continue
            numbers.append(int(match[1]))
            if not (child / "README.md").is_file():
                errors.append(f"{relative(root, child)}: missing README.md")
        errors.extend(
            f"{relative(root, folder)}: duplicate lesson number {number}"
            for number, count in Counter(numbers).items()
            if count > 1
        )
    return errors


def relationship_errors(root: Path, settings: dict, index: Index) -> list[str]:
    errors = []
    registry = domain_registry(settings)
    lessons = index.lessons
    counts = Counter(
        key for kind, key, lang in index.entries if kind in {"lesson", "lab"} and lang == "en"
    )
    errors.extend(
        f"lesson {key}: ID is shared by a lab and lesson"
        for key, count in counts.items()
        if count > 1
    )
    graph = {key: [] for key in lessons}
    levels = {level: position for position, level in enumerate(settings["depths"])}
    known = {f"{kind}:{key}" for kind, key, _ in index.entries}
    for (kind, key, lang), document in index.entries.items():
        data = document.metadata
        label = relative(root, document.path)
        parts = document.path.relative_to(root).parts
        if lang != "en":
            primary = index.entries.get((kind, key, "en"))
            if primary is None:
                errors.append(f"{label}: English edition missing for {kind}:{key}")
            elif kind in {"article", "reference"} and (
                set(data.get("derived_from", [])) != set(primary.metadata.get("derived_from", []))
            ):
                errors.append(
                    f"{label}: derived_from differs from the English edition of {kind}:{key}"
                )
        if kind == "domain":
            domain = registry.get(key)
            if domain is None or parts[:2] != (settings["paths"]["domains"], domain[0]):
                errors.append(f"{label}: domain ID and directory do not match the registry")
            elif lang == "en" and data.get("knowledge_area") != domain[1]:
                errors.append(f"{label}: knowledge area does not match the registry")
        if kind in {"lesson", "lab"} and lang == "en":
            domain = registry.get(data["domain_id"])
            if domain is None:
                errors.append(f"{label}: unknown domain_id {data['domain_id']}")
            elif parts[0] == settings["paths"]["domains"] and parts[1:2] != (domain[0],):
                errors.append(f"{label}: domain_id does not match containing domain")
            prerequisites = data["prerequisites"]
            dependencies = [item["lesson_id"] for item in prerequisites]
            if len(set(dependencies)) != len(dependencies):
                errors.append(f"{label}: repeated lesson prerequisite")
            graph[key] = dependencies
            for item in prerequisites:
                target = item["lesson_id"]
                if target not in lessons:
                    errors.append(f"{label}: unknown prerequisite {target}")
                elif levels[item["min_depth"]] > levels[lessons[target].metadata["target_depth"]]:
                    errors.append(
                        f"{label}: prerequisite {target} does not teach to the required depth"
                    )
        for target in data.get("lesson_ids", []):
            if target not in lessons:
                errors.append(f"{label}: unknown lesson ID {target}")
        for target in data.get("derived_from", []):
            if target not in known or target == f"{kind}:{key}":
                errors.append(f"{label}: invalid derived_from reference {target}")
    errors.extend("prerequisite cycle: " + " -> ".join(cycle) for cycle in cycles(graph))
    return errors


def link_errors(root: Path, index: Index) -> list[str]:
    errors = []
    documents = {doc.path.resolve(): inspect(doc.body) for doc in index.documents}
    for source, info in documents.items():
        for link in info.links:
            try:
                target = local_link(root, source, link)
                if target is None:
                    continue
                destination, anchor = target
                if not destination.is_file():
                    raise ValueError("target file does not exist")
                if anchor and destination.suffix.lower() == ".md":
                    if destination not in documents:
                        documents_for_target = inspect(read_document(destination).body)
                    else:
                        documents_for_target = documents[destination]
                    if anchor not in documents_for_target.anchors:
                        raise ValueError("heading anchor does not exist")
            except (OSError, ValueError, YAMLError) as error:
                errors.append(f"{relative(root, source)}: {link}: {error}")
    return errors


def read_ledger(root: Path, settings: dict, index: Index) -> tuple[list[dict], list[str]]:
    name = settings["paths"]["ledger"]
    try:
        records = load_yaml((root / name).read_text(encoding="utf-8"))
    except (OSError, ValueError, YAMLError) as error:
        return [], [f"{name}: {error}"]
    if not isinstance(records, list):
        return [], [f"{name}: expected a YAML list"]
    validator = schema(root, "ledger-entry")
    errors = []
    seen = set()
    for number, entry in enumerate(records, start=1):
        label = f"{name} entry {number}"
        invalid = schema_errors(validator, entry, label)
        if invalid:
            errors.extend(invalid)
            continue
        key = (entry["lesson_id"], entry["recorded_on"])
        if key in seen:
            errors.append(f"{label}: duplicate lesson/date {key}")
        seen.add(key)
        if key[0] not in index.lessons:
            errors.append(f"{label}: unknown lesson {key[0]}")
        for evidence in entry["evidence"]:
            try:
                value = evidence["path"]
                if value.startswith("/") or "?" in value or "#" in value:
                    raise ValueError("expected a repository-relative file path")
                target = resolve_path(root, root, value)
                if not target.is_file():
                    raise ValueError("evidence file does not exist")
            except (OSError, ValueError) as error:
                errors.append(f"{label}: {evidence['path']}: {error}")
    return records, errors
