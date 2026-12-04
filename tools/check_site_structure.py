#!/usr/bin/env python3
"""Check the static site for broken local links, invalid JSON-LD and duplicate IDs.

The published site is plain HTML under ``docs/``. This check parses every page
with the standard-library HTML parser and verifies three structural rules:

1. every local ``href`` and ``src`` resolves to a file inside the site root;
2. every ``application/ld+json`` block is valid JSON; and
3. no page repeats an HTML ``id``.

It also checks fragments in local links against the destination page's IDs, so
a removed section cannot leave a dead ``#anchor`` behind. External URLs are not
fetched: the check is deliberately offline and needs no third-party package.

Usage:
    python3 tools/check_site_structure.py
    python3 tools/check_site_structure.py --root docs

The optional ``--root`` is useful for a fixture or a preview copy; the default
is the published ``docs/`` directory. The script exits 1 on any error and
prints a one-line OK otherwise.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ROOT = REPO_ROOT / "docs"
MAX_ERRORS_SHOWN = 50


@dataclass(frozen=True)
class Link:
    """One local-link candidate extracted from an HTML attribute."""

    tag: str
    attribute: str
    value: str


@dataclass
class Page:
    """Parsed structure of one HTML page."""

    path: Path
    ids: list[str] = field(default_factory=list)
    links: list[Link] = field(default_factory=list)
    jsonld: list[str] = field(default_factory=list)


class PageParser(HTMLParser):
    """Collect IDs, href/src values and JSON-LD script bodies from a page."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.links: list[Link] = []
        self.jsonld: list[str] = []
        self._jsonld_buffer: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = {name: value for name, value in attrs}
        if "id" in attributes:
            self.ids.append(attributes["id"] or "")

        for attribute in ("href", "src"):
            value = attributes.get(attribute)
            if value is not None:
                self.links.append(Link(tag, attribute, value))

        if tag == "script":
            media_type = (attributes.get("type") or "").split(";", 1)[0]
            if media_type.strip().lower() == "application/ld+json":
                self._jsonld_buffer = []

    def handle_data(self, data: str) -> None:
        if self._jsonld_buffer is not None:
            self._jsonld_buffer.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "script" and self._jsonld_buffer is not None:
            self.jsonld.append("".join(self._jsonld_buffer))
            self._jsonld_buffer = None

    @property
    def unclosed_jsonld(self) -> bool:
        """Whether the input ended inside a JSON-LD script element."""
        return self._jsonld_buffer is not None


def relative(path: Path, root: Path) -> str:
    """Return a stable display path for an error message."""
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        try:
            return str(path.relative_to(root))
        except ValueError:
            return str(path)


def parse_page(path: Path, root: Path) -> tuple[Page | None, list[str]]:
    """Parse one page and return it with any structural errors."""
    parser = PageParser()
    try:
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
    except (OSError, UnicodeError) as exc:
        return None, [f"{relative(path, root)}: cannot read: {exc}"]
    except Exception as exc:  # HTMLParser can raise on a malformed declaration.
        return None, [f"{relative(path, root)}: cannot parse HTML: {exc}"]
    errors: list[str] = []
    if parser.unclosed_jsonld:
        errors.append(f"{relative(path, root)}: unclosed JSON-LD script")
    return Page(path=path, ids=parser.ids, links=parser.links, jsonld=parser.jsonld), errors


def check_jsonld(page: Page, root: Path) -> list[str]:
    """Check that every JSON-LD block is valid JSON with an object or array root."""
    errors: list[str] = []
    for index, block in enumerate(page.jsonld, start=1):
        label = f"{relative(page.path, root)}: JSON-LD block {index}"
        if not block.strip():
            errors.append(f"{label}: empty")
            continue
        try:
            value = json.loads(block)
        except json.JSONDecodeError as exc:
            errors.append(f"{label}: invalid JSON: {exc}")
            continue
        if not isinstance(value, (dict, list)):
            errors.append(f"{label}: root is not an object or array")
    return errors


def check_ids(page: Page, root: Path) -> list[str]:
    """Check duplicate and empty HTML IDs."""
    errors: list[str] = []
    for identifier, count in Counter(page.ids).items():
        if identifier == "":
            errors.append(f"{relative(page.path, root)}: empty id attribute")
        elif count > 1:
            errors.append(
                f"{relative(page.path, root)}: duplicate id {identifier!r} "
                f"appears {count} times"
            )
    return errors


def resolve_local_target(page: Page, path: str, root: Path) -> tuple[Path | None, str | None]:
    """Resolve a local URL path to a file, or return an error message."""
    if path.startswith("/"):
        target = root / path.lstrip("/")
    else:
        target = page.path.parent / path
    try:
        target = target.resolve()
        target.relative_to(root.resolve())
    except (OSError, ValueError):
        return None, f"target {path!r} leaves the site root"
    if target.is_dir():
        target = target / "index.html"
    if not target.is_file():
        return None, f"target {path!r} does not exist"
    return target, None


def check_link(page: Page, link: Link, pages: dict[Path, Page], root: Path) -> list[str]:
    """Check one href/src value. External URLs are ignored."""
    raw = link.value.strip()
    if not raw:
        return []
    try:
        parts = urlsplit(raw)
    except ValueError as exc:
        return [f"{relative(page.path, root)}: malformed {link.attribute} {raw!r}: {exc}"]
    if parts.scheme or parts.netloc:
        # http(s), mailto, tel, data, javascript and protocol-relative URLs are
        # outside the static site. They are not fetched by this offline check.
        return []

    path = unquote(parts.path)
    fragment = unquote(parts.fragment)
    target: Path | None = None
    target_page: Page | None = page

    if path:
        target, error = resolve_local_target(page, path, root)
        if error:
            return [f"{relative(page.path, root)}: {link.attribute} {raw!r}: {error}"]
        target_page = pages.get(target.resolve())

    if fragment and fragment != "top":
        if target_page is not None:
            if fragment not in set(target_page.ids):
                return [
                    f"{relative(page.path, root)}: {link.attribute} {raw!r}: "
                    f"fragment #{fragment} not found in {relative(target_page.path, root)}"
                ]
        elif target is not None and target.suffix.lower() not in {".html", ".htm"}:
            # A fragment on a PDF or another non-HTML artefact is handled by
            # its own viewer, not by this page's IDs.
            pass
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=DEFAULT_ROOT,
        help="site root to check (default: docs)",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        print(f"ERROR: site root is not a directory: {root}", file=sys.stderr)
        return 1

    paths = sorted(root.rglob("*.html"))
    if not paths:
        print(f"ERROR: no HTML pages found under {root}", file=sys.stderr)
        return 1

    errors: list[str] = []
    pages: dict[Path, Page] = {}
    for path in paths:
        page, page_errors = parse_page(path, root)
        errors.extend(page_errors)
        if page is not None:
            pages[path.resolve()] = page

    checked_links = 0
    for page in pages.values():
        errors.extend(check_jsonld(page, root))
        errors.extend(check_ids(page, root))
        for link in page.links:
            if link.value.strip():
                try:
                    parts = urlsplit(link.value.strip())
                except ValueError:
                    pass
                else:
                    if not parts.scheme and not parts.netloc:
                        checked_links += 1
            errors.extend(check_link(page, link, pages, root))

    if errors:
        for error in errors[:MAX_ERRORS_SHOWN]:
            print(f"ERROR: {error}", file=sys.stderr)
        if len(errors) > MAX_ERRORS_SHOWN:
            print(
                f"ERROR: {len(errors) - MAX_ERRORS_SHOWN} more error(s) not shown",
                file=sys.stderr,
            )
        print(f"\nSite structure check failed with {len(errors)} error(s).", file=sys.stderr)
        return 1

    jsonld_blocks = sum(len(page.jsonld) for page in pages.values())
    print(
        f"OK: {len(pages)} HTML pages, {checked_links} local links, "
        f"{jsonld_blocks} JSON-LD blocks; IDs are unique."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
