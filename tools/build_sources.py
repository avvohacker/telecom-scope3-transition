#!/usr/bin/env python3
"""Build the source import register from the per-source cards.

Each imported source has a Markdown card under ``sources/<publisher>/<id>.md``
whose YAML-style frontmatter records its metadata. This script reads those
cards, writes ``sources/index.json``, publishes an identical copy at
``docs/sources/index.json`` so the register can be read from the site, and fills
the list and filter blocks of ``docs/sources.html``, so the index, its published
copy, the site page and the cards cannot drift apart.

It fetches nothing and hashes nothing: a card records the SHA-256 of a file that
was downloaded and hashed by hand, and a card without a file says so.

Usage:
    python3 tools/build_sources.py
    python3 tools/build_sources.py --check
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = "sources"
INDEX = "sources/index.json"
INDEX_COPY = "docs/sources/index.json"
PAGE = "docs/sources.html"
REPO_URL = "https://github.com/avvohacker/telecom-scope3-transition/blob/main"

REQUIRED = (
    "id",
    "title",
    "publisher",
    "domain",
    "year",
    "url",
    "accessed",
    "status",
    "sha256",
    "licence",
)
STATUSES = {"downloaded", "metadata-only"}
DOMAINS = {"net-zero", "estimates", "products", "methodology", "standards", "energy-efficiency", "5g"}

FIELDS = [
    {"name": "id", "type": "string", "description": "Stable identifier of the source; also the card's file name."},
    {"name": "title", "type": "string", "description": "Title as printed on the document or its official page."},
    {
        "name": "domain",
        "type": "string",
        "description": "Thematic domain: net-zero, estimates, products, methodology, standards, energy-efficiency or 5g.",
    },
    {"name": "host", "type": "string", "description": "Web domain of the official URL, as a reader would check it."},
    {"name": "publisher", "type": "string", "description": "Organisation that published the document."},
    {"name": "year", "type": "integer", "description": "Publication year stated by the document or its page."},
    {"name": "url", "type": "string", "description": "Official landing page of the document."},
    {"name": "sha256", "type": "string", "description": "SHA-256 of the downloaded file; empty when no file was obtained."},
    {"name": "accessed", "type": "string", "description": "Access date, ISO 8601 (YYYY-MM-DD)."},
    {"name": "status", "type": "string", "description": "'downloaded' when a file was obtained and hashed, 'metadata-only' when access needs an account or a form."},
    {"name": "card", "type": "string", "description": "Repository path of the source card."},
]


class CardError(Exception):
    """A card that cannot be read or does not satisfy the contract."""


def split_frontmatter(text: str) -> tuple[dict[str, object], str]:
    """Return the card's frontmatter as a mapping, and the body."""

    if not text.startswith("---\n"):
        raise CardError("missing frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise CardError("frontmatter opened but never closed")
    block = text[4:end]
    body = text[end + 5 :]
    data: dict[str, object] = {}
    for line in block.splitlines():
        if not line.strip():
            continue
        key, separator, value = line.partition(":")
        if not separator:
            raise CardError(f"invalid frontmatter line: {line!r}")
        key = key.strip()
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            data[key] = [item.strip().strip('"') for item in value[1:-1].split(",") if item.strip()]
        elif len(value) >= 2 and value[0] == value[-1] == '"':
            data[key] = value[1:-1]
        else:
            data[key] = value
    return data, body


def read_cards() -> list[dict[str, object]]:
    """Read every card under sources/ and validate its metadata."""

    cards: list[dict[str, object]] = []
    # Index files at the top of sources/ explain the archive; they are not cards.
    NOT_CARDS = {"README.md", "cycle-index.md"}
    paths = sorted(p for p in (ROOT / SOURCES).glob("**/*.md") if p.name not in NOT_CARDS)
    if not paths:
        raise CardError("no cards found under sources/")
    for path in paths:
        relative = str(path.relative_to(ROOT))
        try:
            meta, body = split_frontmatter(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            raise CardError(f"{relative}: cannot read: {exc}") from exc
        except CardError as exc:
            raise CardError(f"{relative}: {exc}") from exc
        missing = [key for key in REQUIRED if key not in meta]
        if missing:
            raise CardError(f"{relative}: missing {', '.join(missing)}")
        identifier = str(meta["id"])
        if identifier != path.stem:
            raise CardError(f"{relative}: id {identifier!r} does not match the file name")
        if meta["status"] not in STATUSES:
            raise CardError(f"{relative}: unknown status {meta['status']!r}")
        if meta["domain"] not in DOMAINS:
            raise CardError(f"{relative}: unknown domain {meta['domain']!r}")
        digest = str(meta["sha256"])
        if meta["status"] == "downloaded" and not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise CardError(f"{relative}: a downloaded source needs a 64-character SHA-256")
        if meta["status"] == "metadata-only" and digest:
            raise CardError(f"{relative}: a metadata-only source cannot claim a hash")
        try:
            year = int(str(meta["year"]))
        except ValueError as exc:
            raise CardError(f"{relative}: year is not an integer") from exc
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(meta["accessed"])):
            raise CardError(f"{relative}: accessed date must be YYYY-MM-DD")
        if not str(meta["url"]).startswith("https://"):
            raise CardError(f"{relative}: url must be https")
        if len(body.strip()) < 200:
            raise CardError(f"{relative}: the card body is too short to describe the source")
        cards.append(
            {
                "id": identifier,
                "title": meta["title"],
                "domain": meta["domain"],
                "host": re.sub(r"^https://(?:www\.)?", "", str(meta["url"])).split("/")[0],
                "publisher": meta["publisher"],
                "year": year,
                "url": meta["url"],
                "sha256": digest,
                "accessed": meta["accessed"],
                "status": meta["status"],
                "card": relative,
            }
        )
    order = {
        domain: index
        for index, domain in enumerate(["net-zero", "estimates", "products", "methodology", "standards", "energy-efficiency", "5g"])
    }
    cards.sort(key=lambda card: (order[card["domain"]], -card["year"], card["id"]))
    return cards


def card_url(card: dict[str, object]) -> str:
    return f"{REPO_URL}/{card['card']}"


def render_index(cards: list[dict[str, object]]) -> str:
    """Serialise sources/index.json with one row per line."""

    head = {
        "version": 1,
        "description": "Import register of the primary sources filed under sources/.",
        "fields": FIELDS,
        "totals": {
            "sources": len(cards),
            "downloaded": sum(1 for card in cards if card["status"] == "downloaded"),
            "metadata_only": sum(1 for card in cards if card["status"] == "metadata-only"),
            "domains": len({card["domain"] for card in cards}),
        },
    }
    text = json.dumps(head, indent=1, ensure_ascii=False)
    body = ",\n".join(json.dumps(card, ensure_ascii=False) for card in cards)
    return text[:-2] + ',\n "rows": [\n' + body + "\n ]\n}\n"


def render_filters(cards: list[dict[str, object]]) -> str:
    """Render the two filter selects."""

    domains = sorted({str(card["domain"]) for card in cards})
    years = sorted({int(card["year"]) for card in cards}, reverse=True)
    lines = [
        '<div class="field">',
        '<label for="domain-filter">Domain</label>',
        '<select id="domain-filter" name="domain">',
        '<option value="any">Any domain</option>',
    ]
    for domain in domains:
        count = sum(1 for card in cards if card["domain"] == domain)
        lines.append(f'<option value="{domain}">{domain} ({count})</option>')
    lines += ["</select>", "</div>", '<div class="field">', '<label for="year-filter">Year</label>', '<select id="year-filter" name="year">', '<option value="any">Any year</option>']
    for year in years:
        count = sum(1 for card in cards if int(card["year"]) == year)
        lines.append(f'<option value="{year}">{year} ({count})</option>')
    lines += ["</select>", "</div>"]
    return "\n".join(lines)


def render_rows(cards: list[dict[str, object]]) -> str:
    """Render one table row per source."""

    lines: list[str] = []
    for card in cards:
        title = str(card["title"]).replace("&", "&amp;").replace("<", "&lt;")
        publisher = str(card["publisher"]).replace("&", "&amp;")
        digest = str(card["sha256"])
        if digest:
            file_cell = f'<code title="{digest}">{digest[:12]}</code>'
            access = "Downloaded"
        else:
            file_cell = '<span class="small">not obtained</span>'
            access = "Metadata only"
        lines.append(
            f'<tr data-domain="{card["domain"]}" data-year="{card["year"]}" '
            f'data-status="{card["status"]}">'
            f'<td><a href="{card_url(card)}">{title}</a></td>'
            f'<td>{publisher}<br><span class="small">{card["host"]}</span></td>'
            f'<td>{card["domain"]}</td>'
            f'<td>{card["year"]}</td>'
            f'<td>{access}</td>'
            f"<td>{file_cell}</td>"
            f'<td><a href="{card["url"]}">official page</a></td>'
            "</tr>"
        )
    return "\n".join(lines)


def replace_block(text: str, name: str, content: str) -> str:
    """Replace the content between the named markers of the page."""

    start = f"<!-- {name}:start -->"
    end = f"<!-- {name}:end -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise CardError(f"{PAGE}: markers for {name!r} not found")
    return pattern.sub(lambda _: f"{start}\n{content}\n{end}", text, count=1)


def build() -> dict[str, str]:
    cards = read_cards()
    page = (ROOT / PAGE).read_text(encoding="utf-8")
    page = replace_block(page, "sources:filters", render_filters(cards))
    page = replace_block(page, "sources:rows", render_rows(cards))
    index = render_index(cards)
    json.loads(index)
    return {INDEX: index, INDEX_COPY: index, PAGE: page}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the outputs with a fresh build")
    args = parser.parse_args()
    try:
        outputs = build()
    except CardError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.check:
        stale = [
            name
            for name, text in outputs.items()
            if not (ROOT / name).exists() or (ROOT / name).read_text(encoding="utf-8") != text
        ]
        if stale:
            print("stale: " + ", ".join(stale), file=sys.stderr)
            return 1
        print(f"{len(outputs)} source outputs are up to date")
        return 0

    for name, text in outputs.items():
        (ROOT / name).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / name).write_text(text, encoding="utf-8")
        print(f"wrote {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
