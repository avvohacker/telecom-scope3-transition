#!/usr/bin/env python3
"""Check that the site's export links match the versioned snapshot.

The JSON-LD Dataset block in docs/corpus.html and the links in docs/llms.txt
must list exactly the files in docs/dist/<version>/. The check extracts the
URLs instead of searching for filenames, so removing a distribution entry
cannot pass because the same filename still appears in a visible link.

Usage:
    python3 tools/check_site_exports.py

The script uses only the Python standard library.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "dist" / "manifest.json"
CORPUS_HTML = ROOT / "docs" / "corpus.html"
LLMS_TXT = ROOT / "docs" / "llms.txt"

JSONLD_PATTERN = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>', re.DOTALL
)
MARKDOWN_URL_PATTERN = re.compile(r"\]\((https?://[^)\s]+)\)")


def export_name(url: str, version: str) -> str:
    """Return the file name of an export URL under /dist/<version>/."""
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"} or not parts.netloc:
        raise ValueError(f"not an absolute HTTP URL: {url}")
    marker = f"/dist/{version}/"
    index = parts.path.find(marker)
    if index == -1:
        raise ValueError(f"not under /dist/{version}/: {url}")
    name = parts.path[index + len(marker) :]
    if not name or "/" in name:
        raise ValueError(f"not a file directly under /dist/{version}/: {url}")
    return name


def jsonld_names(html: str, version: str) -> list[str]:
    """Extract the contentUrl file names from the JSON-LD Dataset block."""
    blocks = JSONLD_PATTERN.findall(html)
    if len(blocks) != 1:
        raise ValueError(f"expected one JSON-LD block, found {len(blocks)}")
    data = json.loads(blocks[0])
    distribution = data.get("distribution")
    if not isinstance(distribution, list) or not distribution:
        raise ValueError("JSON-LD block has no distribution list")
    names = []
    for item in distribution:
        if not isinstance(item, dict):
            raise ValueError("JSON-LD distribution entry is not an object")
        url = item.get("contentUrl")
        if not isinstance(url, str):
            raise ValueError("JSON-LD distribution entry has no contentUrl")
        names.append(export_name(url, version))
    return names


def llms_names(text: str, version: str) -> list[str]:
    """Extract the export file names from Markdown links in llms.txt."""
    urls = [
        url
        for url in MARKDOWN_URL_PATTERN.findall(text)
        if "/dist/" in urlsplit(url).path
    ]
    if not urls:
        raise ValueError("no export links found")
    return [export_name(url, version) for url in urls]


def report(source: str, names: list[str], files: set[str], version: str) -> list[str]:
    """Return the differences between one link list and the snapshot files."""
    errors = []
    found = set(names)
    duplicates = sorted({name for name in names if names.count(name) > 1})
    if duplicates:
        errors.append(f"{source}: duplicate exports: {', '.join(duplicates)}")
    missing = sorted(files - found)
    if missing:
        errors.append(f"{source}: missing exports: {', '.join(missing)}")
    extra = sorted(found - files)
    if extra:
        errors.append(f"{source}: not in docs/dist/{version}/: {', '.join(extra)}")
    return errors


def main() -> int:
    try:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        version = "v" + str(manifest["corpus_version"])
    except (OSError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: dist/manifest.json: {exc}", file=sys.stderr)
        return 1

    snapshot = ROOT / "docs" / "dist" / version
    if not snapshot.is_dir():
        print(
            f"ERROR: missing snapshot directory {snapshot.relative_to(ROOT)}",
            file=sys.stderr,
        )
        return 1
    files = {path.name for path in snapshot.iterdir() if path.is_file()}
    if not files:
        print(f"ERROR: no files in {snapshot.relative_to(ROOT)}", file=sys.stderr)
        return 1

    errors = []
    try:
        jsonld = jsonld_names(CORPUS_HTML.read_text(encoding="utf-8"), version)
    except (OSError, ValueError) as exc:
        errors.append(f"docs/corpus.html: {exc}")
        jsonld = []
    try:
        llms_links = llms_names(LLMS_TXT.read_text(encoding="utf-8"), version)
    except (OSError, ValueError) as exc:
        errors.append(f"docs/llms.txt: {exc}")
        llms_links = []

    if not errors:
        errors.extend(report("docs/corpus.html JSON-LD", jsonld, files, version))
        errors.extend(report("docs/llms.txt", llms_links, files, version))

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"\nSite export check failed with {len(errors)} error(s).", file=sys.stderr)
        return 1

    print(
        f"OK: JSON-LD and llms.txt list the {len(files)} exports in "
        f"docs/dist/{version}/."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
