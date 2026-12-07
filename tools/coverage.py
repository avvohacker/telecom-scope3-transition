#!/usr/bin/env python3
"""Generate docs/sources/coverage.md and support --check mode for CI."""

import json
import os
import re
import sys
from collections import Counter

CORPUS_PATH = "dist/corpus.jsonl"
SOURCES_DIR = "sources"
COVERAGE_PATH = "docs/sources/coverage.md"


def parse_corpus_citations():
    """Parse dist/corpus.jsonl and count citations per key."""
    citation_counts = Counter()
    all_keys = set()
    with open(CORPUS_PATH, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            chunk = json.loads(line)
            for c in chunk.get("citations", []):
                key = c.get("key", "")
                if key:
                    citation_counts[key] += 1
                    all_keys.add(key)
            for s in chunk.get("sources_in_text", []):
                if s:
                    citation_counts[s] += 1
                    all_keys.add(s)
    return citation_counts, all_keys


def parse_source_cards():
    """Parse all .md cards in sources/ to extract corpus_keys, status, domain."""
    # Map from key -> list of (card_id, status, domain)
    key_cards = {}
    all_keys = set()

    for root, dirs, files in os.walk(SOURCES_DIR):
        for fname in sorted(files):
            if not fname.endswith(".md"):
                continue
            fpath = os.path.join(root, fname)
            with open(fpath, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()

            # Extract front-matter
            m = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
            if not m:
                continue
            front_matter = m.group(1)

            # Extract corpus_keys
            km = re.search(r"corpus_keys:\s*\[([^\]]+)\]", front_matter)
            card_keys = []
            if km:
                ks_str = km.group(1)
                card_keys = [k.strip().strip('"').strip("'") for k in ks_str.split(",") if k.strip()]

            # Extract status
            sm = re.search(r"status:\s*(\S+)", front_matter)
            status = sm.group(1) if sm else "unknown"

            # Extract domain
            dm = re.search(r"domain:\s*(\S+)", front_matter)
            domain = dm.group(1) if dm else "unknown"

            # Extract card id (from the file path, id line in front matter)
            id_m = re.search(r"^id:\s*(\S+)", front_matter, re.MULTILINE)
            card_id = id_m.group(1) if id_m else os.path.relpath(fpath, SOURCES_DIR)

            for k in card_keys:
                if k not in key_cards:
                    key_cards[k] = []
                key_cards[k].append({
                    "card_id": card_id,
                    "status": status,
                    "domain": domain,
                })
                all_keys.add(k)

    return key_cards, all_keys


def generate_coverage_md(citation_counts, key_cards, all_keys):
    """Generate the coverage.md content."""
    # Compute covered/uncovered
    covered_keys = set(citation_counts.keys()) & set(key_cards.keys())
    uncovered_keys = set(citation_counts.keys()) - covered_keys

    # Total keys cited in corpus
    total_cited = len(citation_counts)
    # Keys that have at least one card covering them
    total_covered = len(covered_keys)
    total_uncovered = len(uncovered_keys)
    percentage = round(total_covered / total_cited * 100, 1) if total_cited > 0 else 0

    # Build rows: for each key, we need citation count, card covering it (or "scoperta"),
    # card status, domain. Sort by citations descending.
    rows = []
    for key in sorted(citation_counts.keys(), key=lambda k: citation_counts[k], reverse=True):
        count = citation_counts[key]
        if key in covered_keys:
            # Take the first card that covers this key
            card_info = key_cards[key][0]
            card_ref = card_info["card_id"]
            card_status = card_info["status"]
            card_domain = card_info["domain"]
        else:
            card_ref = "scoperta"
            card_status = "?"
            card_domain = "?"

        rows.append((key, count, card_ref, card_status, card_domain))

    # Header lines
    lines = [
        "# Copertura delle chiavi di citazione",
        "",
        "| Misura | Valore |",
        "|---|---|",
        f"| Chiavi citate nel corpus | {total_cited} |",
        f"| Chiavi coperte (have a card with `corpus_keys`) | {total_covered} |",
        f"| Chiavi scoperte (no card with `corpus_keys`) | {total_uncovered} |",
        f"| Percentuale di citazioni coperte | {percentage}% |",
        "",
        "| Chiave | Citazioni | Scheda | Stato scheda | Dominio |",
        "|---|---|---|---|---|",
    ]

    # Add rows
    for key, count, card_ref, card_status, card_domain in rows:
        # Escape pipe characters in key if any (shouldn't happen with our keys)
        key_display = key.replace("|", "\\|")
        card_ref_display = card_ref.replace("|", "\\|")
        status_display = card_status.replace("|", "\\|")
        domain_display = card_domain.replace("|", "\\|")
        lines.append(f"| {key_display} | {count} | {card_ref_display} | {status_display} | {domain_display} |")

    lines.append("")
    return "\n".join(lines)


def main():
    args = sys.argv[1:]

    has_check = "--check" in args
    if has_check:
        args = [a for a in args if a != "--check"]

    citation_counts, corpus_keys = parse_corpus_citations()
    key_cards, source_keys = parse_source_cards()

    # Generate the content
    content = generate_coverage_md(citation_counts, key_cards, corpus_keys)

    if has_check:
        # Check mode: compare generated content with committed file
        if os.path.exists(COVERAGE_PATH):
            with open(COVERAGE_PATH, "r", encoding="utf-8") as f:
                committed_content = f.read()
            if content == committed_content:
                sys.exit(0)
            else:
                sys.exit(1)
        else:
            # No committed file, check mode fails
            sys.exit(1)

    # Normal mode: write the file
    os.makedirs(os.path.dirname(COVERAGE_PATH), exist_ok=True)
    with open(COVERAGE_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated {COVERAGE_PATH}")


if __name__ == "__main__":
    main()