import json
from pathlib import Path

import pytest
from ruamel.yaml.error import YAMLError

from scripts.build_ledger import render_ledger
from scripts.export_articles import collect_assets, eligible_editions, export_metadata, write_bundle
from scripts.sync_roadmap import check_maps
from tools.frontmatter import Document, load_yaml, read_document, roundtrip_yaml
from tools.graph import cycles
from tools.markdown_utils import article_body, inspect
from tools.paths import ROOT, config, domain_registry, local_link, resolve_path
from tools.repository import (
    Index,
    link_errors,
    read_index,
    read_ledger,
    relationship_errors,
    schema,
    structural_errors,
)


def doc(path: Path, language: str = "en", **changes) -> Document:
    metadata = {
        "kind": "article",
        "id": "vectors",
        "title": "Vectors",
        "lang": language,
        "status": "ready",
        "description": "A short explanation.",
        "publish": True,
        **changes,
    }
    return Document(path, metadata, "# Vectors\n")


def test_roundtrip_and_duplicate_yaml_keys():
    source = "# Keep this comment\nid: '01.01'  # Stable lesson ID\nstatus: draft\n"
    transformed = roundtrip_yaml(source, {"status": "ready"})
    assert "# Keep this comment" in transformed
    assert "id: '01.01'" in transformed and "# Stable lesson ID" in transformed
    assert load_yaml(transformed) == {"id": "01.01", "status": "ready"}
    with pytest.raises(YAMLError):
        load_yaml("id: '01.01'\nid: '01.02'\n")


def test_frontmatter_portable_id_and_publish_validation(tmp_path):
    target = tmp_path / "lesson.md"
    target.write_text("---\nid: '01.01'\n---\n\n# Example\n", encoding="utf-8")
    assert read_document(target).metadata == {"id": "01.01"}
    validator = schema(ROOT, "doc-metadata")
    assert validator.is_valid(doc(target).metadata)
    assert not validator.is_valid(doc(target, status="draft").metadata)
    assert not validator.is_valid(doc(target, id=1).metadata)
    assert not validator.is_valid(doc(target, publication={"published_on": "2026-02-31"}).metadata)


def test_markdown_links_resolve_relative_unicode_anchors(tmp_path):
    source = tmp_path / "index.md"
    target = tmp_path / "lesson.md"
    target.write_text("# Nền tảng\n\n# Nền tảng\n", encoding="utf-8")
    body = (
        "[Bài học][lesson]\n\n[lesson]: lesson.md#nền-tảng-1\n\n"
        "```markdown\n[Illustration](missing.md)\n```\n"
    )
    info = inspect(body)
    assert len(info.links) == 1
    assert local_link(tmp_path, source, info.links[0]) == (target, "nền-tảng-1")
    page = Document(source, None, body)
    assert link_errors(tmp_path, Index(documents=[page, read_document(target)])) == []
    with pytest.raises(ValueError, match="local-only"):
        resolve_path(tmp_path, tmp_path, "refs/study-notes.md")


def test_registered_domain_structure(tmp_path):
    settings = config()
    domain = tmp_path / "domains/01-math-foundations"
    domain.mkdir(parents=True)
    assert "missing README.md" in structural_errors(tmp_path, settings)[0]
    (domain / "README.md").touch()
    first = domain / "01-vectors"
    duplicate = domain / "01-projections"
    for folder in (first, duplicate):
        folder.mkdir()
        (folder / "README.md").touch()
    assert "duplicate lesson number 1" in structural_errors(tmp_path, settings)[0]
    assert check_maps(ROOT, domain_registry(settings)) == []


def test_unknown_prerequisite_depth_and_cycle(tmp_path):
    # Explicit lesson IDs exercise dependencies independently of directory order.
    def lesson(identifier, requirements):
        return doc(
            tmp_path / f"{identifier}.md",
            kind="lesson",
            id=identifier,
            domain_id="01",
            target_depth="L2",
            prerequisites=requirements,
            publish=False,
        )

    one = lesson("01.01", [{"lesson_id": "01.02", "min_depth": "L3"}])
    two = lesson(
        "01.02",
        [{"lesson_id": "01.01", "min_depth": "L1"}, {"lesson_id": "01.99", "min_depth": "L1"}],
    )
    index = Index(entries={("lesson", "01.01", "en"): one, ("lesson", "01.02", "en"): two})
    report = "\n".join(relationship_errors(tmp_path, config(), index))
    assert "required depth" in report
    assert "unknown prerequisite 01.99" in report
    assert "01.01 -> 01.02 -> 01.01" in report
    assert cycles({"01.01": [], "01.02": ["01.01"]}) == []


def test_ledger_missing_evidence_and_rendered_link(tmp_path):
    settings = config()
    for name in ("progress", "schemas", "docs"):
        (tmp_path / name).mkdir()
    path = "schemas/ledger-entry.schema.json"
    (tmp_path / path).write_bytes((ROOT / path).read_bytes())
    (tmp_path / "progress/ledger.yaml").write_text(
        '- lesson_id: "01.01"\n  recorded_on: "2026-12-20"\n'
        "  achieved_depth: L2\n  evidence:\n    - label: Note\n      path: docs/my evidence.md\n",
        encoding="utf-8",
    )
    lesson = doc(tmp_path / "lesson.md", id="01.01", kind="lesson")
    index = Index(entries={("lesson", "01.01", "en"): lesson})
    _, errors = read_ledger(tmp_path, settings, index)
    assert "evidence file does not exist" in errors[0]
    (tmp_path / "docs/my evidence.md").touch()
    entries, errors = read_ledger(tmp_path, settings, index)
    assert not errors
    assert "[Note](../docs/my%20evidence.md)" in render_ledger(entries, "progress/ledger.md")


def test_public_export_includes_only_eligible_editions_and_assets(tmp_path):
    root = tmp_path
    folder = root / "articles"
    folder.mkdir()
    asset = folder / "plot.png"
    asset.write_bytes(b"fixture")
    english = doc(folder / "vectors.md", tags=["linear-algebra"])
    english = Document(english.path, english.metadata, "# Vectors\n\n![Projection](plot.png)\n")
    vietnamese = doc(folder / "vectors.vi.md", "vi", status="draft", publish=False)
    index = Index(
        entries={("article", "vectors", "en"): english, ("article", "vectors", "vi"): vietnamese}
    )
    selected = eligible_editions(index, "ready")
    assert selected == [english]
    assets, errors = collect_assets(root, selected, {".png"})
    assert assets == {asset} and errors == []
    policy = load_yaml((ROOT / "configs/export.articles.yaml").read_text(encoding="utf-8"))
    metadata = export_metadata(policy, english, english)
    assert metadata["slug"] == "article-vectors" and metadata["reading_time"] == 1
    destination = write_bundle(
        root, root / "temp/articles", "commit", [(english, metadata)], assets
    )
    assert (destination / "articles/plot.png").read_bytes() == b"fixture"
    assert "publish" not in read_document(destination / "articles/vectors.md").metadata
    manifest = json.loads((destination / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["commit"] == "commit"
    assert manifest["articles"][0]["source"] == "articles/vectors.md"
    with pytest.raises(ValueError, match="already exists"):
        write_bundle(root, root / "temp/articles", "commit", [], set())


def test_current_repo_index_uses_bilingual_roadmap():
    index = read_index(ROOT, config())
    assert index.errors == []
    assert ("roadmap", "cairn-roadmap", "en") in index.entries
    assert ("roadmap", "cairn-roadmap", "vi") in index.entries


def test_lesson_docs_and_outputs_require_complete_metadata(tmp_path):
    settings = config()
    settings["markdown"]["indexed_files"] = []
    schema_path = tmp_path / "schemas/doc-metadata.schema.json"
    schema_path.parent.mkdir()
    schema_path.write_bytes((ROOT / "schemas/doc-metadata.schema.json").read_bytes())
    lesson = tmp_path / "domains/01-math-foundations/01-vectors"
    explanation = lesson / "docs/en.md"
    explanation.parent.mkdir(parents=True)
    explanation.write_text("# Vectors\n", encoding="utf-8")
    output = lesson / "outputs/reference.md"
    output.parent.mkdir()
    output.write_text(
        "---\nkind: reference\nid: vectors-reference\ntitle: Reference\nlang: en\n"
        "status: draft\nderived_from: []\n---\n\n# Reference\n",
        encoding="utf-8",
    )
    assert read_index(tmp_path, settings).errors == [
        "domains/01-math-foundations/01-vectors/docs/en.md: expected YAML frontmatter",
        "domains/01-math-foundations/01-vectors/outputs/reference.md: "
        "missing required lesson document metadata: derived_from, description, publish",
    ]


def test_translated_articles_preserve_lesson_lineage(tmp_path):
    english = doc(tmp_path / "vectors.md", derived_from=["lesson:01.01"])
    vietnamese = doc(tmp_path / "vectors.vi.md", "vi", derived_from=["lesson:01.02"])
    index = Index(
        entries={("article", "vectors", "en"): english, ("article", "vectors", "vi"): vietnamese}
    )
    for lesson_id in ("01.01", "01.02"):
        index.entries[("lesson", lesson_id, "en")] = doc(
            tmp_path / f"{lesson_id}.md",
            kind="lesson",
            id=lesson_id,
            domain_id="01",
            target_depth="L3",
            prerequisites=[],
        )
    assert relationship_errors(tmp_path, config(), index) == [
        "vectors.vi.md: derived_from differs from the English edition of article:vectors"
    ]
    vietnamese.metadata["derived_from"] = ["lesson:01.01"]
    assert relationship_errors(tmp_path, config(), index) == []


def test_publication_metadata_maps_localized_subtitle_and_accessible_cover(tmp_path):
    validator = schema(ROOT, "doc-metadata")
    publication = {
        "subtitle": "Follow a worked example",
        "slug": "matrix-example",
        "cover": "diagram.png",
        "cover_alt": "Rows and columns connected by arrows",
    }
    edition = doc(tmp_path / "vectors.md", publication=publication)
    assert validator.is_valid(edition.metadata)
    assert not validator.is_valid(doc(edition.path, publication={"cover": "plot.png"}).metadata)
    assert not validator.is_valid(doc(edition.path, publication={"cover_alt": "A plot"}).metadata)
    policy = load_yaml((ROOT / "configs/export.articles.yaml").read_text(encoding="utf-8"))
    mapped = export_metadata(policy, edition, edition)
    assert {key: mapped[key] for key in publication} == publication
    _, errors = collect_assets(tmp_path, [edition], {".png"})
    assert errors
    cover = tmp_path / "diagram.png"
    cover.touch()
    assert collect_assets(tmp_path, [edition], {".png"}) == ({cover}, [])


def test_publication_cannot_be_updated_before_first_publication(tmp_path):
    (tmp_path / "schemas").mkdir()
    schema_path = "schemas/doc-metadata.schema.json"
    (tmp_path / schema_path).write_bytes((ROOT / schema_path).read_bytes())
    settings = {"markdown": {"root_files": ["example.md"], "roots": [], "indexed_files": []}}
    settings |= {"languages": ["en", "vi"], "paths": {"domains": "domains"}}
    (tmp_path / "example.md").write_text(
        "---\nkind: article\nid: example\ntitle: Example\nlang: en\nstatus: draft\n"
        "publication:\n  published_on: '2026-12-20'\n  updated_on: '2026-12-19'\n"
        "---\n\n# Example\n",
        encoding="utf-8",
    )
    assert any("updated_on precedes" in error for error in read_index(tmp_path, settings).errors)


def test_repo_only_navigation_is_removed_and_article_can_export():
    lesson = ROOT / "domains/01-math-foundations/02-vectors-matrices-operations/docs"
    editions = [read_document(lesson / name) for name in ("en.md", "vi.md")]
    exported = [Document(doc.path, doc.metadata, article_body(doc.body)) for doc in editions]
    for document in exported:
        assert "cairn:repo-only" not in document.body
        assert "dense" in document.body
        assert inspect(document.body).links == []
    assert collect_assets(ROOT, exported, {".png"}) == (set(), [])
    with pytest.raises(ValueError, match="closing marker"):
        article_body("<!-- cairn:repo-only -->\n\nUnclosed block\n")
