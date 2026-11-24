"""Check maintained documentation without third-party dependencies.

Does not validate external URLs, heading anchors, or Mermaid rendering.
"""

from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"!?\[[^\]\n]*\]\(([^\n)]+)\)")


def check() -> int:
    paths = sorted(ROOT.glob("*.md")) + sorted((ROOT / "docs").rglob("*.md"))
    paths += [ROOT / name for name in (".gitignore", ".gitattributes", ".editorconfig")]
    paths += sorted((ROOT / "ops").rglob("*.py"))
    paths += sorted((ROOT / "docs").rglob("*.json"))
    paths += sorted(p for p in (ROOT / ".github").rglob("*") if p.is_file())
    errors: list[str] = []
    for path in paths:
        relative = path.relative_to(ROOT)
        data = path.read_bytes()
        try:
            content = data.decode("utf-8")
        except UnicodeDecodeError:
            errors.append(f"{relative}: invalid UTF-8")
            continue
        if data.startswith(b"\xef\xbb\xbf") or b"\r" in data:
            errors.append(f"{relative}: expected UTF-8 without BOM and LF endings")
        if not data.endswith(b"\n"):
            errors.append(f"{relative}: missing final newline")
        if path.suffix == ".json":
            try:
                json.loads(content)
            except ValueError as error:
                errors.append(f"{relative}: invalid JSON: {error}")
        fence = None
        for number, line in enumerate(content.splitlines(), 1):
            if line.rstrip() != line:
                errors.append(f"{relative}:{number}: trailing whitespace")
            if path.suffix != ".md":
                continue
            marker = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
            if marker:
                token, rest = marker.groups()
                if fence is None:
                    fence = token
                elif token[0] == fence[0] and len(token) >= len(fence) and not rest.strip():
                    fence = None
                continue
            if fence:
                continue
            for match in LINK.finditer(line):
                target = match.group(1).strip()
                if target.startswith("<") and ">" in target:
                    target = target[1:target.index(">")]
                else:
                    target = target.split(' "', 1)[0]
                parsed = urlsplit(target)
                if parsed.scheme or target.startswith(("#", "//")):
                    continue
                local = unquote(parsed.path)
                if local and not (path.parent / local).is_file():
                    errors.append(f"{relative}:{number}: missing local file: {local}")
        if fence:
            errors.append(f"{relative}: unclosed Markdown fence")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {len(paths)} maintained files: encoding, whitespace, local links, fences OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(check())
