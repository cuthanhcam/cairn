"""Extract links, visible prose and heading anchors from actual Markdown tokens."""

import math
import re
from dataclasses import dataclass, field
from html.parser import HTMLParser
from urllib.parse import unquote

from markdown_it import MarkdownIt
from markdown_it.token import Token

MARKDOWN = MarkdownIt("commonmark", {"html": True}).enable("table")


class HtmlLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links = []
        self.anchors = set()

    def handle_starttag(self, tag, attrs) -> None:
        for key, value in attrs:
            if not value:
                continue
            if key == "id" or (tag == "a" and key == "name"):
                self.anchors.add(value)
            if key in {"href", "src", "poster"}:
                self.links.append(value)


@dataclass
class MarkdownInfo:
    links: list[str] = field(default_factory=list)
    anchors: set[str] = field(default_factory=set)
    word_count: int = 0


def inspect(body: str) -> MarkdownInfo:
    info = MarkdownInfo()
    html = HtmlLinks()
    heading = False
    heading_anchors = set()
    for token in MARKDOWN.parse(body):
        if token.type == "heading_open":
            heading = True
        elif token.type == "heading_close":
            heading = False
        elif token.type == "html_block":
            html.feed(token.content)
        elif token.type == "inline":
            children: list[Token] = token.children or []
            label = "".join(
                child.content
                for child in children
                if child.type in {"text", "code_inline", "image"}
            )
            info.word_count += len(label.split())
            if heading:
                base = re.sub(r"[^\w -]", "", label.lower()).replace(" ", "-")
                anchor = base
                suffix = 1
                while anchor in heading_anchors:
                    anchor = f"{base}-{suffix}"
                    suffix += 1
                heading_anchors.add(anchor)
            for child in children:
                if child.type in {"link_open", "image"}:
                    attr = "href" if child.type == "link_open" else "src"
                    link = child.attrGet(attr)
                    if link is not None:
                        info.links.append(link)
                elif child.type == "html_inline":
                    html.feed(child.content)
    info.links.extend(html.links)
    info.anchors.update(unquote(anchor) for anchor in heading_anchors | html.anchors)
    return info


def reading_time(word_count: int, words_per_minute: int) -> int:
    return max(1, math.ceil(word_count / words_per_minute))


def article_body(body: str) -> str:
    """Remove explicitly marked repository navigation from a published edition."""
    lines = body.splitlines(keepends=True)
    opening = None
    remove = set()
    for token in MARKDOWN.parse(body):
        if token.type != "html_block" or token.map is None:
            continue
        marker = token.content.strip()
        if marker == "<!-- cairn:repo-only -->":
            if opening is not None:
                raise ValueError("repository-only blocks cannot be nested")
            opening = token.map[0]
        elif marker == "<!-- /cairn:repo-only -->":
            if opening is None:
                raise ValueError("repository-only block has no opening marker")
            remove.update(range(opening, token.map[1]))
            opening = None
    if opening is not None:
        raise ValueError("repository-only block has no closing marker")
    return "".join(line for number, line in enumerate(lines) if number not in remove)
