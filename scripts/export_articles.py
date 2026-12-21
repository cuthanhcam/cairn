"""Plan or write a local Markdown bundle of explicitly opted-in, ready editions."""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

from tools.frontmatter import Document, dump_yaml, load_yaml
from tools.markdown_utils import article_body, inspect, reading_time
from tools.paths import ROOT, config, local_link, relative, resolve_path
from tools.repository import Index, link_errors, read_index, relationship_errors


def eligible_editions(index: Index, required_status: str) -> list[Document]:
    selected = []
    for (kind, identifier, _), document in index.entries.items():
        metadata = document.metadata
        primary = index.entries.get((kind, identifier, "en"))
        if (
            metadata.get("publish") is True
            and metadata["status"] == required_status
            and primary is not None
            and primary.metadata["status"] != "archived"
        ):
            selected.append(document)
    return sorted(selected, key=lambda document: document.path)


def publication_slug(metadata: dict) -> str:
    fallback = f"{metadata['kind']}-{metadata['id'].replace('.', '-')}"
    return metadata.get("publication", {}).get("slug", fallback)


def export_metadata(settings: dict, primary: Document, edition: Document) -> dict:
    # Localized publishing data belongs to the chosen edition.
    data = {"tags": primary.metadata.get("tags", []), **edition.metadata}
    flattened = {
        **data,
        **{f"publication.{key}": value for key, value in data.get("publication", {}).items()},
    }
    flattened["publication.slug"] = publication_slug(data)
    mapped = {
        destination: flattened[source]
        for source, destination in settings["fields"].items()
        if source in flattened
    }
    if field := settings.get("reading_time_field"):
        mapped[field] = reading_time(inspect(edition.body).word_count, settings["words_per_minute"])
    return mapped


def collect_assets(
    root: Path, articles: list[Document], suffixes: set[str]
) -> tuple[set[Path], list[str]]:
    documents = {doc.path for doc in articles}
    assets = set()
    errors = []
    for document in articles:
        links = [(link, False) for link in inspect(document.body).links]
        if cover := document.metadata.get("publication", {}).get("cover"):
            links.append((cover, True))
        for link, is_cover in links:
            try:
                if link.startswith("/") and not link.startswith("//"):
                    raise ValueError("use a relative link in exportable Markdown")
                target = local_link(root, document.path, link)
                if target is None:
                    uri = urlsplit(link)
                    if is_cover and (uri.scheme not in {"http", "https"} or not uri.netloc):
                        raise ValueError("cover must be a local image or an HTTP(S) URL")
                    continue
                path, _ = target
                if path in documents and not is_cover:
                    continue
                if not path.is_file() or path.suffix.lower() not in suffixes:
                    raise ValueError(
                        "target must be an exported edition or a supported local asset"
                    )
                assets.add(path)
            except ValueError as error:
                errors.append(f"{relative(root, document.path)}: {link}: {error}")
    return assets, errors


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(root), *args], text=True, encoding="utf-8"
    ).strip()


def write_bundle(
    root: Path,
    output_root: Path,
    commit: str,
    articles: list[tuple[Document, dict]],
    assets: set[Path],
) -> Path:
    output_root.mkdir(parents=True, exist_ok=True)
    label = output_root / commit
    if label.exists():
        raise ValueError(f"bundle already exists: {relative(root, label)}")
    with TemporaryDirectory(dir=output_root, prefix=".stage-") as work:
        bundle = Path(work) / "bundle"
        bundle.mkdir()
        manifest = []
        for document, mapped in articles:
            source = relative(root, document.path)
            target = bundle / source
            target.parent.mkdir(parents=True, exist_ok=True)
            body = f"---\n{dump_yaml(mapped)}---\n{document.body}"
            target.write_text(body, encoding="utf-8", newline="\n")
            manifest.append(
                {
                    **{key: document.metadata[key] for key in ("kind", "id", "lang")},
                    "translation_key": f"{document.metadata['kind']}:{document.metadata['id']}",
                    "slug": publication_slug(document.metadata),
                    "source": source,
                    "destination": source,
                }
            )
        for asset in sorted(assets):
            target = bundle / relative(root, asset)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(asset, target)
        (bundle / "manifest.json").write_text(
            json.dumps({"commit": commit, "articles": manifest}, indent=2, ensure_ascii=False)
            + "\n",
            encoding="utf-8",
            newline="\n",
        )
        bundle.rename(label)
    return label


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="write a local bundle from a clean checkout"
    )
    args = parser.parse_args()
    settings = config()
    adapter = load_yaml((ROOT / "configs/export.articles.yaml").read_text(encoding="utf-8"))
    index = read_index(ROOT, settings)
    errors = [*index.errors, *relationship_errors(ROOT, settings, index), *link_errors(ROOT, index)]
    selected = []
    for doc in eligible_editions(index, settings["publication"]["required_status"]):
        try:
            selected.append(Document(doc.path, doc.metadata, article_body(doc.body)))
        except ValueError as error:
            errors.append(f"{relative(ROOT, doc.path)}: {error}")
    assets, asset_errors = collect_assets(
        ROOT, selected, set(settings["publication"]["asset_suffixes"])
    )
    errors.extend(asset_errors)
    articles = []
    routes = set()
    for doc in selected:
        meta = doc.metadata
        primary = index.entries[(meta["kind"], meta["id"], "en")]
        mapped = export_metadata(adapter, primary, doc)
        route = (meta["lang"], publication_slug(meta))
        if route in routes:
            errors.append(f"{relative(ROOT, doc.path)}: duplicate export slug {route}")
        routes.add(route)
        articles.append((doc, mapped))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if not selected:
        print("No ready, opted-in editions to export.")
        return 0
    if not args.write:
        for doc in selected:
            print(f"Would export {relative(ROOT, doc.path)}")
        print(f"Dry run: {len(selected)} editions and {len(assets)} assets.")
        return 0
    try:
        if git(ROOT, "status", "--porcelain=v1", "--untracked-files=normal"):
            raise ValueError("commit the input checkout before writing a release bundle")
        commit = git(ROOT, "rev-parse", "HEAD")
        for path in [*(doc.path for doc in selected), *assets]:
            git(ROOT, "ls-files", "--error-unmatch", "--", relative(ROOT, path))
        output = resolve_path(ROOT, ROOT, settings["paths"]["export_root"], public=False)
        if output == ROOT or output.relative_to(ROOT).parts[0] != "temp":
            raise ValueError("article output must stay inside temp/")
        target = write_bundle(ROOT, output, commit, articles, assets)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Export stopped: {error}", file=sys.stderr)
        return 1
    print(f"Exported {len(selected)} editions to {relative(ROOT, target)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
