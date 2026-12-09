#!/usr/bin/env python3
"""Render the bibliography and glossary as static HTML pages.

The Markdown registers remain the source of truth. This script keeps the two
site pages in sync without adding a front-end build step.

Usage:
    python3 tools/build_reference_pages.py
    python3 tools/build_reference_pages.py --check
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
BIBLIOGRAPHY = ROOT / "dist" / "bibliography.json"
GLOSSARY = ROOT / "corpus" / "reference" / "glossary.md"
VERSION = "0.6"
SITE = "https://avvohacker.github.io/telecom-scope3-transition"
NAV = [
    ("findings.html", "Findings"),
    ("verification.html", "Verification"),
    ("estimates.html", "Estimates"),
    ("method.html", "Method"),
    ("corpus.html", "Corpus"),
    ("sources.html", "Sources"),
    ("data.html", "Data"),
    ("gaps.html", "Gaps"),
    ("search.html", "Search"),
    ("about.html", "About"),
]


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        r'<a href="\2">\1</a>',
        text,
    )
    text = re.sub(
        r"&lt;(https?://[^&]+?)&gt;",
        r'<a href="\1">\1</a>',
        text,
    )
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def slugify(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value).strip("-").lower()
    return value or "section"


def page(filename: str, title: str, description: str, kicker: str, heading: str, lede: str, body: str) -> str:
    nav = []
    for href, label in NAV:
        current = ' aria-current="page"' if href == filename else ""
        nav.append(f'      <a href="{href}"{current}>{label}</a>')
    canonical = f"{SITE}/{filename}"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} · Scope 3 in Telecommunications</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title)} · Scope 3 in Telecommunications">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{canonical}">
  <meta name="twitter:card" content="summary">
  <link rel="stylesheet" href="assets/style.css?v=20261209a">
</head>
<body>
  <header class="site-header">
    <a class="site-title" href="index.html">Scope 3 in Telecommunications</a>
    <nav>
{chr(10).join(nav)}
    </nav>
  </header>

  <main>
    <p class="kicker">{kicker} · Version {VERSION}</p>
    <h1>{heading}</h1>
    <p class="lede">{lede}</p>
{body}
    <footer>
      <p>Version {VERSION} · 4 December 2026 · <a href="https://github.com/avvohacker/telecom-scope3-transition/blob/main/LICENSE">All rights reserved</a>.</p>
      <p><a href="data.html">Data</a> · <a href="cite.html">Cite</a> · <a href="corpus.html">Corpus</a> · <a href="method.html">Method</a></p>
    </footer>
  </main>
</body>
</html>
"""


def render_blocks(markdown: str) -> str:
    lines = markdown.replace("\r\n", "\n").splitlines()
    blocks = []
    paragraph = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            if paragraph:
                blocks.append(f"      <p>{inline(' '.join(paragraph))}</p>")
                paragraph = []
            continue
        if stripped == "---":
            continue
        if stripped.startswith("## "):
            if paragraph:
                blocks.append(f"      <p>{inline(' '.join(paragraph))}</p>")
                paragraph = []
            heading = stripped[3:].strip()
            blocks.append(f'      <h2 id="{slugify(heading)}">{inline(heading)}</h2>')
            continue
        if stripped.startswith("# "):
            continue
        paragraph.append(stripped)
    if paragraph:
        blocks.append(f"      <p>{inline(' '.join(paragraph))}</p>")
    return "\n\n".join(blocks)


def bibliography_page() -> str:
    data = json.loads(BIBLIOGRAPHY.read_text(encoding="utf-8"))
    entries = data["entries"]
    sections: dict[str, list[tuple[str, dict]]] = {}
    for key, entry in entries.items():
        sections.setdefault(entry.get("section", "Sources"), []).append((key, entry))
    body = [
        "    <section>",
        "      <h2>How to read this list</h2>",
        f"      <p>This page renders the {len(entries)} entries in the bibliography register. The Markdown file remains the canonical source. Every entry is cited in the corpus; the build fails if a key is not cited or if a citation has no locator.</p>",
        '      <p><a href="https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/bibliography.md">Open the Markdown register</a></p>',
        "    </section>",
    ]
    for section, items in sections.items():
        body.append("    <section>")
        body.append(f'      <h2 id="{slugify(section)}">{inline(section)}</h2>')
        for key, entry in items:
            citation = inline(entry.get("citation", ""))
            body.append(f'      <p id="{key.lower()}"><code>{html.escape(key)}</code> — {citation}</p>')
        body.append("    </section>")
    return page(
        "bibliography.html",
        "Bibliography",
        f"The {len(entries)} sources cited in the telecommunications Scope 3 corpus, with identifiers, publication years and links.",
        "Reference",
        "Bibliography",
        f"The {len(entries)} sources cited in the corpus. Each entry has a stable key, a publication year and, where available, a link.",
        "\n".join(body),
    )


def glossary_page() -> str:
    text = GLOSSARY.read_text(encoding="utf-8")
    end = text.find("\n---\n", 4)
    body = text[end + 5 :] if end != -1 else text
    rendered = render_blocks(body)
    wrapper = f"""    <section>
      <p class="small">Rendered from <a href="https://github.com/avvohacker/telecom-scope3-transition/blob/main/corpus/reference/glossary.md">the glossary register</a>. Definitions follow the cited standards; the source key and locator are shown in the text.</p>
    </section>

    <section>
{rendered}
    </section>"""
    return page(
        "glossary.html",
        "Glossary",
        "Terms and acronyms used in the telecommunications Scope 3 corpus, with definitions and source locators.",
        "Reference",
        "Glossary",
        "Definitions for telecom practitioners. Where a standard defines a term, the definition follows that standard and the source key is given.",
        wrapper,
    )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate without writing")
    args = parser.parse_args(argv)

    generated = {
        DOCS / "bibliography.html": bibliography_page(),
        DOCS / "glossary.html": glossary_page(),
    }
    errors = []
    for path, content in generated.items():
        data = content.encode("utf-8")
        if args.check:
            if not path.exists():
                errors.append(f"{path.relative_to(ROOT)}: missing")
            elif path.read_bytes() != data:
                errors.append(f"{path.relative_to(ROOT)}: stale")
        else:
            path.write_bytes(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    if args.check:
        print("OK: bibliography.html and glossary.html are current.")
    else:
        print("Wrote docs/bibliography.html and docs/glossary.html.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
