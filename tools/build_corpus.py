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
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS_DIR = ROOT / "corpus"
BIBLIOGRAPHY = CORPUS_DIR / "reference" / "bibliography.md"
DEFAULT_OUT = ROOT / "dist"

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
]
ALLOWED_LEVELS = {"foundational", "applied", "reference"}
ID_PATTERN = re.compile(r"^S3-TEL-[A-Z0-9-]+$")
HEADING_PATTERN = re.compile(r"^(#{2,3})\s+(.*)$")
CITATION_PATTERN = re.compile(r"\[([A-Z][A-Z0-9-]{1,30})(?:,[^\]]+)?\]")
BARE_CITATION_PATTERN = re.compile(r"\[([A-Z][A-Z0-9-]{1,30})\]")
BIB_ENTRY_PATTERN = re.compile(r"^###\s+([A-Z][A-Z0-9-]+)\s*$", re.MULTILINE)
BIB_SECTION_PATTERN = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
PUBLISHED_PATTERN = re.compile(r"^Published:\s+((?:19|20)\d{2})\.?$", re.MULTILINE)
BIB_URL_PATTERN = re.compile(r"<(https?://[^>]+)>")


def parse_scalar(raw: str):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        items = []
        for part in inner.split(","):
            part = part.strip().strip('"').strip("'")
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


def chunk_document(doc_id: str, meta: dict, body: str):
    """Split a document into chunks at H2 and H3 boundaries."""
    lines = body.splitlines()
    h1 = ""
    h2 = ""
    h3 = ""
    chunks = []
    buffer: list[str] = []

    def heading_path():
        path = [h1] if h1 else []
        if h2:
            path.append(h2)
        if h3:
            path.append(h3)
        return path

    def flush(heading_path: list[str]):
        text = "\n".join(buffer).strip()
        if not text:
            return
        text = re.sub(r"\n{3,}", "\n\n", text)
        tokens = max(1, round(len(text.split()) * 1.33))
        chunks.append(
            {
                "doc_id": doc_id,
                "doc_title": meta.get("title", ""),
                "level": meta.get("level", ""),
                "scope3_categories": meta.get("scope3_categories", []),
                "telecom_segments": meta.get("telecom_segments", []),
                "methods": meta.get("methods", []),
                "key_sources": meta.get("key_sources", []),
                "last_reviewed": meta.get("last_reviewed", ""),
                "chunk_id": f"{doc_id}#{len(chunks) + 1:02d}",
                "heading_path": heading_path,
                "text": text,
                "word_count": len(text.split()),
                "tokens_est": tokens,
                "sources_in_text": sorted(set(CITATION_PATTERN.findall(text))),
            }
        )

    for line in lines:
        match = HEADING_PATTERN.match(line)
        if match:
            level, heading = len(match.group(1)), match.group(2).strip()
            if level == 2:
                flush(heading_path())
                buffer = []
                h2 = heading
                h3 = ""
                buffer.append(line)
            elif level == 3:
                flush(heading_path())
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
    flush(heading_path())
    return chunks


def validate(docs, known_sources):
    errors = []
    warnings = []
    seen_ids = {}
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
        for source in meta.get("key_sources", []):
            if source not in known_sources:
                errors.append(f"{rel}: unknown key_sources entry {source!r}")
        if "TODO" in body or "TBD" in body:
            warnings.append(f"{rel}: contains TODO/TBD")
        if not re.search(r"^## ", body, re.MULTILINE):
            warnings.append(f"{rel}: no H2 sections")
        for key in set(CITATION_PATTERN.findall(body)):
            if key not in known_sources:
                errors.append(f"{rel}: citation key {key!r} not in bibliography")
        for key in set(BARE_CITATION_PATTERN.findall(body)):
            errors.append(f"{rel}: citation {key!r} has no page, section, table or criterion locator")
        cited_sources.update(CITATION_PATTERN.findall(body))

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
            r"structured knowledge base of (\d+) documents",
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
            r"The corpus contains (\d+) documents and (\d+) sections; all (\d+) bibliography entries are cited in the text\.",
            (document_count, chunk_count, bibliography_count),
        ),
        (
            "docs/index.html",
            "home contents count",
            r"The (\d+) documents, the bibliography and the glossary",
            (document_count,),
        ),
        (
            "docs/corpus.html",
            "corpus meta description",
            r"Index of the (\d+) documents in the telecommunications Scope 3 corpus\.",
            (document_count,),
        ),
        (
            "docs/corpus.html",
            "corpus summary counts",
            r"The corpus contains (\d+) documents, (\d+) sections and (\d+) sources; all (\d+) are cited in the text\.",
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


def compare_outputs(
    out_dir: Path, corpus_bytes: bytes, bibliography_bytes: bytes, manifest: dict
) -> list[str]:
    """Compare the committed build outputs with what a build would write."""
    errors: list[str] = []
    rebuild = "run python3 tools/build_corpus.py"
    corpus_path = out_dir / "corpus.jsonl"
    bibliography_path = out_dir / "bibliography.json"
    manifest_path = out_dir / "manifest.json"

    if not corpus_path.exists():
        errors.append(f"{display(corpus_path)}: missing; {rebuild}")
    elif corpus_path.read_bytes() != corpus_bytes:
        errors.append(f"{display(corpus_path)}: stale; {rebuild}")

    if not bibliography_path.exists():
        errors.append(f"{display(bibliography_path)}: missing; {rebuild}")
    elif bibliography_path.read_bytes() != bibliography_bytes:
        errors.append(f"{display(bibliography_path)}: stale; {rebuild}")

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

    all_chunks = []
    doc_rows = []
    for path, meta, body in docs:
        chunks = chunk_document(meta["id"], meta, body)
        all_chunks.extend(chunks)
        doc_rows.append(
            {
                "id": meta["id"],
                "title": meta["title"],
                "level": meta["level"],
                "path": str(path.relative_to(ROOT)),
                "scope3_categories": meta.get("scope3_categories", []),
                "chunks": len(chunks),
                "words": sum(c["word_count"] for c in chunks),
            }
        )

    doc_rows.sort(key=lambda row: row["id"])
    all_chunks.sort(key=lambda chunk: (chunk["doc_id"], chunk["chunk_id"]))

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
    manifest = {
        "corpus_version": "0.4",
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "document_count": len(docs),
        "chunk_count": len(all_chunks),
        "bibliography_keys": len(known_sources),
        "documents": doc_rows,
    }
    bibliography_bytes = (
        json.dumps(
            {
                "corpus_version": "0.4",
                "source": "corpus/reference/bibliography.md",
                "entry_count": len(bibliography),
                "entries": bibliography,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    ).encode("utf-8")

    if args.check:
        errors = compare_outputs(out_dir, corpus_bytes, bibliography_bytes, manifest)
        if errors:
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
            print(f"\nValidation failed with {len(errors)} error(s).", file=sys.stderr)
            return 1
        print(
            f"OK: {len(docs)} documents, {len(all_chunks)} chunks, "
            f"{len(known_sources)} bibliography keys, all cited; "
            f"{display(out_dir / 'corpus.jsonl')}, "
            f"{display(out_dir / 'bibliography.json')} and "
            f"{display(out_dir / 'manifest.json')} are current."
        )
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    jsonl_path = out_dir / "corpus.jsonl"
    bibliography_path = out_dir / "bibliography.json"
    manifest_path = out_dir / "manifest.json"
    jsonl_path.write_bytes(corpus_bytes)
    bibliography_path.write_bytes(bibliography_bytes)
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(
        f"Wrote {display(jsonl_path)} ({len(all_chunks)} chunks), "
        f"{display(bibliography_path)} ({len(bibliography)} entries) and "
        f"{display(manifest_path)} ({len(docs)} documents)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
