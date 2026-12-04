#!/usr/bin/env python3
"""Validate the corpus and build retrieval-ready JSONL chunks.

Usage:
    python3 tools/build_corpus.py --check    # validate only
    python3 tools/build_corpus.py            # validate and write dist/

The script uses only the Python standard library. It expects one Markdown
document per topic under corpus/, each starting with a YAML-style frontmatter
block delimited by '---'. Only simple scalars, quoted strings and inline lists
are supported, which is all the corpus uses.

The check also fails when a bibliography entry is never cited or when the
published counts in README.md, docs/index.html, docs/corpus.html, index.md,
corpus/reference/bibliography.md or corpus/reference/verification.md disagree
with the generated corpus. It compares dist/corpus.jsonl, dist/manifest.json
and dist/bibliography.json with what a build would write, so a stale build
fails; the manifest's generated_at records the build time and is not compared.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS_DIR = ROOT / "corpus"
BIBLIOGRAPHY = CORPUS_DIR / "reference" / "bibliography.md"
DEFAULT_OUT = ROOT / "dist"
CORPUS_VERSION = "0.6"
SCHEMA_VERSION = "1.0"
SITE_URL = "https://avvohacker.github.io/telecom-scope3-transition"
GITHUB_BLOB = "https://github.com/avvohacker/telecom-scope3-transition/blob/main"

REQUIRED_FIELDS = [
    "id",
    "title",
    "level",
    "scope3_categories",
    "telecom_segments",
    "methods",
    "key_sources",
    "last_reviewed",
    "status",
    "part",
    "order",
    "summary",
    "questions",
]
ALLOWED_LEVELS = {"foundational", "applied", "reference"}
ALLOWED_PARTS = {
    "foundations",
    "categories",
    "levers",
    "targets-plans",
    "practice",
    "regulation",
    "deep-dives",
    "reference",
}
PART_ORDER = {
    "foundations": 1,
    "categories": 2,
    "levers": 3,
    "targets-plans": 4,
    "practice": 5,
    "regulation": 6,
    "deep-dives": 7,
    "reference": 8,
}
ALIASES = [
    {
        "old_id": "S3-TEL-22",
        "new_id": "S3-TEL-24",
        "old_path": "corpus/22-data-centres-ai-demand.md",
        "new_path": "corpus/24-data-centres-ai-demand.md",
        "reason": "Data centres and AI demand moved to 24 in the v0.5 editorial sequence.",
    },
    {
        "old_id": "S3-TEL-23",
        "new_id": "S3-TEL-22",
        "old_path": "corpus/23-csrd-esrs-2026.md",
        "new_path": "corpus/22-csrd-esrs-2026.md",
        "reason": "CSRD/ESRS moved to 22; the new ESRS E1-1 document is 23.",
    },
]
ID_PATTERN = re.compile(r"^S3-TEL-[A-Z0-9-]+$")
HEADING_PATTERN = re.compile(r"^(#{2,3})\s+(.*)$")
CITATION_PATTERN = re.compile(r"\[([A-Z][A-Z0-9-]{1,30})(?:,[^\]]+)?\]")
BIB_ENTRY_PATTERN = re.compile(r"^###\s+([A-Z][A-Z0-9-]+)\s*$", re.MULTILINE)
BIB_SECTION_PATTERN = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
PUBLISHED_PATTERN = re.compile(r"^Published:\s+((?:19|20)\d{2})\.?$", re.MULTILINE)
BIB_URL_PATTERN = re.compile(r"<(https?://[^>]+)>")


def parse_citations(text: str):
    """Yield (key, locator, raw) for each bracket citation in text."""
    for match in CITATION_PATTERN.finditer(text):
        raw = match.group(0)[1:-1]
        key, separator, locator = raw.partition(",")
        yield key.strip(), locator.strip() if separator else "", match.group(0)


def split_inline_items(inner: str) -> list[str]:
    """Split an inline list on commas that are outside quoted strings."""
    items = []
    buffer = []
    quote = ""
    escaped = False
    for char in inner:
        if escaped:
            buffer.append(char)
            escaped = False
            continue
        if quote and char == "\\":
            escaped = True
            continue
        if char in {'"', "'"}:
            if quote == char:
                quote = ""
            elif not quote:
                quote = char
            buffer.append(char)
            continue
        if char == "," and not quote:
            items.append("".join(buffer).strip())
            buffer = []
            continue
        buffer.append(char)
    if quote:
        raise ValueError(f"unterminated quote in inline list: {inner!r}")
    items.append("".join(buffer).strip())
    return [item for item in items if item]


def parse_scalar(raw: str):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        items = []
        for part in split_inline_items(inner):
            if len(part) >= 2 and part[0] == part[-1] and part[0] in {'"', "'"}:
                part = part[1:-1]
            if part.isdigit():
                items.append(int(part))
            else:
                items.append(part)
        return items
    if (raw.startswith('"') and raw.endswith('"')) or (
        raw.startswith("'") and raw.endswith("'")
    ):
        return raw[1:-1]
    return raw


def split_frontmatter(text: str):
    """Return (metadata, body). Metadata is empty when no frontmatter exists."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("frontmatter opened but never closed")
    block = text[4:end]
    body = text[end + 5 :]
    meta = {}
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        meta[key.strip()] = parse_scalar(value)
    return meta, body


def parse_bibliography() -> dict[str, dict]:
    """Parse the bibliography into one record per citation key."""
    if not BIBLIOGRAPHY.exists():
        return {}
    text = BIBLIOGRAPHY.read_text(encoding="utf-8")
    entries: dict[str, dict] = {}
    matches = list(BIB_ENTRY_PATTERN.finditer(text))
    sections = list(BIB_SECTION_PATTERN.finditer(text))
    for index, match in enumerate(matches):
        key = match.group(1)
        if key in entries:
            raise ValueError(f"duplicate bibliography entry: {key}")
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        for section in sections:
            if start <= section.start() < end:
                end = section.start()
                break
        body = text[start:end].strip()
        published = PUBLISHED_PATTERN.findall(body)
        if len(published) != 1:
            raise ValueError(
                f"bibliography entry {key!r} has {len(published)} "
                "'Published: YYYY.' lines, expected one"
            )
        citation = PUBLISHED_PATTERN.sub("", body).strip()
        if not citation:
            raise ValueError(f"bibliography entry {key!r} has no citation text")
        section_name = ""
        for section in sections:
            if section.start() < match.start():
                section_name = section.group(1).strip()
            else:
                break
        url = BIB_URL_PATTERN.search(citation)
        entries[key] = {
            "section": section_name,
            "year": int(published[0]),
            "url": url.group(1) if url else "",
            "citation": citation,
        }
    return entries


def iter_documents():
    for path in sorted(CORPUS_DIR.rglob("*.md")):
        if path.name == BIBLIOGRAPHY.name and path.parent == BIBLIOGRAPHY.parent:
            continue
        yield path, path.read_text(encoding="utf-8")


def slugify(value: str) -> str:
    """Return a stable ASCII slug for a heading or title."""
    ascii_value = (
        unicodedata.normalize("NFKD", value)
        .encode("ascii", "ignore")
        .decode("ascii")
    )
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_value).strip("-").lower()
    return slug or "section"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def chunk_document(doc_id: str, meta: dict, body: str, path: Path | None = None):
    """Split a document into summary and heading-aligned retrieval chunks."""
    lines = body.splitlines()
    h1 = ""
    h2 = ""
    h3 = ""
    chunks = []
    buffer: list[str] = []
    used_sections: set[str] = set()
    rel_path = str(path.relative_to(ROOT)) if path is not None else ""
    canonical_url = f"{GITHUB_BLOB}/{rel_path}" if rel_path else ""

    def heading_path():
        path_parts = [h1] if h1 else []
        if h2:
            path_parts.append(h2)
        if h3:
            path_parts.append(h3)
        return path_parts

    def next_section_id(heading_path_parts: list[str]) -> str:
        base = "/".join(slugify(part) for part in heading_path_parts if part)
        base = base or slugify(str(meta.get("title", "")))
        candidate = base
        suffix = 2
        while candidate in used_sections:
            candidate = f"{base}-{suffix}"
            suffix += 1
        used_sections.add(candidate)
        return candidate

    def add_chunk(
        text: str,
        heading_path_parts: list[str],
        *,
        has_source_heading: bool = True,
    ):
        text = "\n".join(text.splitlines()).strip()
        if not text:
            return
        text = re.sub(r"\n{3,}", "\n\n", text)
        nonempty = [line for line in text.splitlines() if line.strip()]
        # A lone H1 is not a retrieval section. The summary chunk now carries
        # the document-level orientation that the old H1 chunk used to hold.
        if len(nonempty) == 1 and nonempty[0].startswith("# "):
            return
        citations = []
        for key, locator, raw in parse_citations(text):
            citations.append({"key": key, "locator": locator, "raw": raw})
        tokens = max(1, round(len(text.split()) * 1.33))
        chunks.append(
            {
                "schema_version": SCHEMA_VERSION,
                "corpus_version": CORPUS_VERSION,
                "doc_id": doc_id,
                "doc_title": meta.get("title", ""),
                "doc_path": rel_path,
                "canonical_url": canonical_url,
                "level": meta.get("level", ""),
                "part": meta.get("part", ""),
                "order": int(meta.get("order", 0)),
                "status": meta.get("status", ""),
                "summary": meta.get("summary", ""),
                "questions": meta.get("questions", []),
                "scope3_categories": meta.get("scope3_categories", []),
                "telecom_segments": meta.get("telecom_segments", []),
                "methods": meta.get("methods", []),
                "key_sources": meta.get("key_sources", []),
                "last_reviewed": meta.get("last_reviewed", ""),
                "section_id": next_section_id(heading_path_parts),
                "chunk_id": f"{doc_id}#{len(chunks) + 1:02d}",
                "heading_path": heading_path_parts,
                "has_source_heading": has_source_heading,
                "text": text,
                "word_count": len(text.split()),
                "tokens_est": tokens,
                "content_sha256": sha256_bytes(text.encode("utf-8")),
                "citations": citations,
                "sources_in_text": sorted({item["key"] for item in citations}),
            }
        )

    summary = str(meta.get("summary", "")).strip()
    if summary:
        add_chunk(
            f"## Summary\n\n{summary}",
            [meta.get("title", ""), "Summary"],
            has_source_heading=False,
        )

    for line in lines:
        match = HEADING_PATTERN.match(line)
        if match:
            level, heading = len(match.group(1)), match.group(2).strip()
            if level == 2:
                add_chunk("\n".join(buffer), heading_path())
                buffer = []
                h2 = heading
                h3 = ""
                buffer.append(line)
            elif level == 3:
                add_chunk("\n".join(buffer), heading_path())
                buffer = []
                h3 = heading
                buffer.append(line)
            else:
                buffer.append(line)
            continue
        if line.startswith("# "):
            h1 = line[2:].strip()
            buffer.append(line)
            continue
        buffer.append(line)
    add_chunk("\n".join(buffer), heading_path())
    return chunks


def validate(docs, known_sources):
    errors = []
    warnings = []
    seen_ids = {}
    seen_order = {}
    cited_sources = set()

    for path, meta, body in docs:
        rel = path.relative_to(ROOT)
        if not meta:
            errors.append(f"{rel}: missing frontmatter")
            continue
        for field in REQUIRED_FIELDS:
            if field not in meta:
                errors.append(f"{rel}: missing required field '{field}'")
        doc_id = meta.get("id", "")
        if not ID_PATTERN.match(str(doc_id)):
            errors.append(f"{rel}: invalid id {doc_id!r}")
        if doc_id in seen_ids:
            errors.append(f"{rel}: duplicate id {doc_id!r} also used by {seen_ids[doc_id]}")
        seen_ids[doc_id] = rel
        if meta.get("level") not in ALLOWED_LEVELS:
            errors.append(f"{rel}: invalid level {meta.get('level')!r}")
        reviewed = str(meta.get("last_reviewed", ""))
        try:
            dt.date.fromisoformat(reviewed)
        except ValueError:
            errors.append(f"{rel}: last_reviewed is not an ISO date: {reviewed!r}")
        if meta.get("part") not in ALLOWED_PARTS:
            errors.append(f"{rel}: invalid part {meta.get('part')!r}")
        try:
            order = int(meta.get("order", ""))
        except (TypeError, ValueError):
            errors.append(f"{rel}: order must be an integer, got {meta.get('order')!r}")
        else:
            if order < 1:
                errors.append(f"{rel}: order must be positive")
            order_key = (meta.get("part"), order)
            if order_key in seen_order:
                errors.append(
                    f"{rel}: duplicate part/order {order_key!r} also used by {seen_order[order_key]}"
                )
            seen_order[order_key] = rel
        summary = str(meta.get("summary", "")).strip()
        if not summary:
            errors.append(f"{rel}: summary must not be empty")
        questions = meta.get("questions", [])
        if not isinstance(questions, list) or not questions:
            errors.append(f"{rel}: questions must be a non-empty list")
        elif any(not str(question).strip() for question in questions):
            errors.append(f"{rel}: questions must not contain empty entries")
        for source in meta.get("key_sources", []):
            if source not in known_sources:
                errors.append(f"{rel}: unknown key_sources entry {source!r}")
        if "TODO" in body or "TBD" in body:
            warnings.append(f"{rel}: contains TODO/TBD")
        if not re.search(r"^## ", body, re.MULTILINE):
            warnings.append(f"{rel}: no H2 sections")
        unknown_keys = set()
        missing_locators = set()
        for key, locator, _raw in parse_citations(body):
            if key not in known_sources:
                unknown_keys.add(key)
            if not locator:
                missing_locators.add(key)
            cited_sources.add(key)
        for key in sorted(unknown_keys):
            errors.append(f"{rel}: citation key {key!r} not in bibliography")
        for key in sorted(missing_locators):
            errors.append(
                f"{rel}: citation {key!r} has no page, section, table or criterion locator"
            )

    uncited = sorted(set(known_sources) - cited_sources)
    if uncited:
        errors.append(
            "bibliography entries not cited in the corpus: " + ", ".join(uncited)
        )

    return errors, warnings


def validate_count_claims(document_count, chunk_count, bibliography_count):
    """Check every published count against the generated corpus."""
    claims = [
        (
            "README.md",
            "document count",
            r"structured knowledge base of (\d+) indexed documents",
            (document_count,),
        ),
        (
            "README.md",
            "bibliography table count",
            r"All (\d+) cited sources with identifiers and links",
            (bibliography_count,),
        ),
        (
            "README.md",
            "bibliography count",
            r"The bibliography contains (\d+) entries, and every entry is cited in the corpus\.",
            (bibliography_count,),
        ),
        (
            "docs/index.html",
            "home summary counts",
            r"The corpus contains (\d+) indexed documents and (\d+) retrieval chunks; all (\d+) bibliography entries are cited in the text\.",
            (document_count, chunk_count, bibliography_count),
        ),
        (
            "docs/index.html",
            "home contents count",
            r"The (\d+) indexed documents, the bibliography and the glossary",
            (document_count,),
        ),
        (
            "docs/corpus.html",
            "corpus meta description",
            r"Index of the (\d+) indexed documents in the telecommunications Scope 3 corpus\.",
            (document_count,),
        ),
        (
            "docs/corpus.html",
            "corpus summary counts",
            r"The corpus contains (\d+) indexed documents, (\d+) retrieval chunks and (\d+) sources; all (\d+) are cited in the text\.",
            (document_count, chunk_count, bibliography_count, bibliography_count),
        ),
        (
            "docs/corpus.html",
            "bibliography row count",
            r"The (\d+) bibliography entries, all cited in the corpus",
            (bibliography_count,),
        ),
        (
            "index.md",
            "index bibliography count",
            r"the (\d+) cited sources",
            (bibliography_count,),
        ),
        (
            "corpus/reference/bibliography.md",
            "bibliography note count",
            r"The bibliography has (\d+) entries, all cited in the corpus\.",
            (bibliography_count,),
        ),
        (
            "corpus/reference/verification.md",
            "verification bibliography count",
            r"The bibliography now has (\d+) entries, all cited\.",
            (bibliography_count,),
        ),
    ]

    errors = []
    for rel_path, label, pattern, expected in claims:
        path = ROOT / rel_path
        try:
            text = path.read_text(encoding="utf-8")
        except FileNotFoundError:
            errors.append(f"{rel_path}: file not found while checking {label}")
            continue
        match = re.search(pattern, text)
        if not match:
            errors.append(f"{rel_path}: count claim not found ({label})")
            continue
        actual = tuple(int(group) for group in match.groups())
        if actual != expected:
            errors.append(f"{rel_path}: {label} is {actual}, expected {expected}")

    return errors


def display(path: Path) -> str:
    """Return a path relative to the repository root when it is inside it."""
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def doc_order(meta: dict):
    return (PART_ORDER.get(str(meta.get("part", "")), 99), int(meta.get("order", 999)), meta.get("id", ""))


def build_flat_corpus(ordered_docs) -> bytes:
    """Return the whole corpus as one readable Markdown file."""
    header = (
        "# Telecom Scope 3 Transition corpus\n\n"
        f"Version {CORPUS_VERSION}. Generated from the individual Markdown documents "
        "in this repository. The frontmatter of each document is preserved so that "
        "a reader can recover its identifiers, boundary and source list.\n\n"
        "All rights reserved. See LICENSE and docs/cite.html.\n\n"
        "The individual documents remain the authoritative source; this file is a "
        "convenience export for reading and retrieval.\n"
    )
    sections = []
    for path, meta, body in ordered_docs:
        full_text = path.read_text(encoding="utf-8").strip()
        rel = path.relative_to(ROOT)
        sections.append(
            f"\n\n---\n\n<!-- source: {rel}; id: {meta['id']} -->\n\n{full_text}\n"
        )
    return (header + "".join(sections)).encode("utf-8")


def build_manifest(docs, doc_rows, all_chunks, bibliography) -> dict:
    bib_text = BIBLIOGRAPHY.read_text(encoding="utf-8")
    bib_meta, _ = split_frontmatter(bib_text)
    bib_rel = str(BIBLIOGRAPHY.relative_to(ROOT))
    auxiliary = [
        {
            "id": bib_meta.get("id", "S3-TEL-REF-02"),
            "title": bib_meta.get("title", "Bibliography and source register"),
            "level": "reference",
            "part": bib_meta.get("part", "reference"),
            "order": int(bib_meta.get("order", 2)),
            "status": bib_meta.get("status", ""),
            "role": "bibliography",
            "indexed": False,
            "path": bib_rel,
            "canonical_url": f"{GITHUB_BLOB}/{bib_rel}",
            "summary": bib_meta.get("summary", ""),
            "questions": bib_meta.get("questions", []),
        }
    ]
    return {
        "schema_version": SCHEMA_VERSION,
        "corpus_version": CORPUS_VERSION,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "canonical_url": SITE_URL + "/",
        "license": "All rights reserved.",
        "document_count": len(docs),
        "indexed_document_count": len(docs),
        "markdown_file_count": len(list(CORPUS_DIR.rglob("*.md"))),
        "chunk_count": len(all_chunks),
        "bibliography_keys": len(bibliography),
        "documents": doc_rows,
        "auxiliary": auxiliary,
        "aliases": ALIASES,
    }


def compare_outputs(
    out_dir: Path,
    corpus_bytes: bytes,
    bibliography_bytes: bytes,
    manifest: dict,
    routing_bytes: bytes,
    flat_bytes: bytes,
) -> list[str]:
    """Compare the committed build outputs with what a build would write."""
    errors: list[str] = []
    rebuild = "run python3 tools/build_corpus.py"
    checks = [
        ("corpus.jsonl", corpus_bytes),
        ("bibliography.json", bibliography_bytes),
        ("routing.json", routing_bytes),
        ("corpus.md", flat_bytes),
    ]
    for name, expected in checks:
        path = out_dir / name
        if not path.exists():
            errors.append(f"{display(path)}: missing; {rebuild}")
        elif path.read_bytes() != expected:
            errors.append(f"{display(path)}: stale; {rebuild}")

    manifest_path = out_dir / "manifest.json"
    if not manifest_path.exists():
        errors.append(f"{display(manifest_path)}: missing; {rebuild}")
        return errors
    try:
        committed = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{display(manifest_path)}: invalid JSON: {exc}; {rebuild}")
        return errors
    if not isinstance(committed, dict):
        errors.append(f"{display(manifest_path)}: not a JSON object; {rebuild}")
        return errors

    expected = dict(manifest)
    expected["generated_at"] = committed.get("generated_at", manifest["generated_at"])
    expected_bytes = (
        json.dumps(expected, ensure_ascii=False, indent=2) + "\n"
    ).encode("utf-8")
    if manifest_path.read_bytes() != expected_bytes:
        errors.append(f"{display(manifest_path)}: stale; {rebuild}")
    return errors


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate without writing")
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="output directory")
    args = parser.parse_args(argv)

    try:
        bibliography = parse_bibliography()
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    known_sources = set(bibliography)
    if not known_sources:
        print("ERROR: bibliography has no parseable '### KEY' entries", file=sys.stderr)
        return 1

    docs = []
    for path, text in iter_documents():
        try:
            meta, body = split_frontmatter(text)
        except ValueError as exc:
            print(f"ERROR: {path.relative_to(ROOT)}: {exc}", file=sys.stderr)
            return 1
        docs.append((path, meta, body))

    errors, warnings = validate(docs, known_sources)
    for warning in warnings:
        print(f"WARNING: {warning}", file=sys.stderr)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"\nValidation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1

    ordered_docs = sorted(docs, key=lambda item: doc_order(item[1]))
    all_chunks = []
    doc_rows = []
    for path, meta, body in ordered_docs:
        chunks = chunk_document(meta["id"], meta, body, path)
        all_chunks.extend(chunks)
        doc_rows.append(
            {
                "id": meta["id"],
                "title": meta["title"],
                "level": meta["level"],
                "part": meta.get("part", ""),
                "order": int(meta.get("order", 0)),
                "status": meta.get("status", ""),
                "path": str(path.relative_to(ROOT)),
                "canonical_url": f"{GITHUB_BLOB}/{path.relative_to(ROOT)}",
                "summary": meta.get("summary", ""),
                "questions": meta.get("questions", []),
                "scope3_categories": meta.get("scope3_categories", []),
                "telecom_segments": meta.get("telecom_segments", []),
                "methods": meta.get("methods", []),
                "key_sources": meta.get("key_sources", []),
                "last_reviewed": meta.get("last_reviewed", ""),
                "chunks": len(chunks),
                "words": sum(c["word_count"] for c in chunks),
                "tokens_est": sum(c["tokens_est"] for c in chunks),
                "sha256": sha256_bytes(path.read_bytes()),
            }
        )

    doc_rank = {row["id"]: index for index, row in enumerate(doc_rows)}
    all_chunks.sort(key=lambda chunk: (doc_rank.get(chunk["doc_id"], 999), chunk["chunk_id"]))

    count_errors = validate_count_claims(
        len(docs), len(all_chunks), len(known_sources)
    )
    if count_errors:
        for error in count_errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(
            f"\nValidation failed with {len(count_errors)} error(s).",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(args.out)
    corpus_bytes = "".join(
        json.dumps(chunk, ensure_ascii=False) + "\n" for chunk in all_chunks
    ).encode("utf-8")
    manifest = build_manifest(docs, doc_rows, all_chunks, bibliography)
    routing = {
        "schema_version": SCHEMA_VERSION,
        "corpus_version": CORPUS_VERSION,
        "canonical_url": SITE_URL + "/",
        "license": "All rights reserved.",
        "document_count": len(doc_rows),
        "routes": doc_rows,
    }
    routing_bytes = (
        json.dumps(routing, ensure_ascii=False, indent=2) + "\n"
    ).encode("utf-8")
    flat_bytes = build_flat_corpus(ordered_docs)
    bibliography_entries = {}
    for key, entry in bibliography.items():
        bibliography_entries[key] = {"key": key, **entry}
    bibliography_bytes = (
        json.dumps(
            {
                "schema_version": SCHEMA_VERSION,
                "corpus_version": CORPUS_VERSION,
                "canonical_url": SITE_URL + "/",
                "license": "All rights reserved.",
                "source": "corpus/reference/bibliography.md",
                "entry_count": len(bibliography),
                "entries": bibliography_entries,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    ).encode("utf-8")

    if args.check:
        errors = compare_outputs(
            out_dir, corpus_bytes, bibliography_bytes, manifest, routing_bytes, flat_bytes
        )
        if errors:
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
            print(f"\nValidation failed with {len(errors)} error(s).", file=sys.stderr)
            return 1
        print(
            f"OK: {len(docs)} documents, {len(all_chunks)} chunks, "
            f"{len(known_sources)} bibliography keys, all cited; "
            f"{display(out_dir / 'corpus.jsonl')}, "
            f"{display(out_dir / 'bibliography.json')}, "
            f"{display(out_dir / 'manifest.json')}, "
            f"{display(out_dir / 'routing.json')} and "
            f"{display(out_dir / 'corpus.md')} are current."
        )
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    jsonl_path = out_dir / "corpus.jsonl"
    bibliography_path = out_dir / "bibliography.json"
    manifest_path = out_dir / "manifest.json"
    routing_path = out_dir / "routing.json"
    flat_path = out_dir / "corpus.md"
    jsonl_path.write_bytes(corpus_bytes)
    bibliography_path.write_bytes(bibliography_bytes)
    routing_path.write_bytes(routing_bytes)
    flat_path.write_bytes(flat_bytes)
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(
        f"Wrote {display(jsonl_path)} ({len(all_chunks)} chunks), "
        f"{display(bibliography_path)} ({len(bibliography)} entries), "
        f"{display(manifest_path)} ({len(docs)} documents), "
        f"{display(routing_path)} and {display(flat_path)}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
