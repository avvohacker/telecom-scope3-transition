#!/usr/bin/env python3
"""Guardian: the source claim census matches the corpus.

Reads docs/reports/source-claim-census.md and recomputes, from the corpus, which
of the eight sources it tracks are cited by at least one published claim. It
fails when:

  * a source cited in the corpus is missing from the census of claims, or
  * a source appears in the census of claims without being cited in the corpus.

The eight sources are the ones that are not verifiable from the public web:
the four that need paid access and the four that are verifiable only through an
archive copy. Their citation keys come from each card's `corpus_keys` field, so
a key added to a card without updating the census fails here.

Usage:
    python3 tools/check_source_claim_census.py           # exit 1 on a mismatch
    python3 tools/check_source_claim_census.py --check   # same
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "docs" / "reports" / "source-claim-census.md"
SOURCES_DIR = ROOT / "sources"
CORPUS_DIR = ROOT / "corpus"

# The eight sources this census tracks.
TRACKED_CARDS = [
    "cordella-2021",
    "bieser-2024",
    "mytton-network-energy-power-model-2024",
    "belkhir-elmeligi-ict-footprint-2018",
    "radonjic-tompa-telecom-scope3-2018",
    "malmodin-ict-sector-2020-outcome",
    "lovehagen-user-devices-embodied-2023",
    "iea-2025",
]


def card_field(path, field):
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^%s:\s*(.+)$" % re.escape(field), text, re.M)
    if not m:
        return ""
    return m.group(1).strip().strip('"')


def find_card(key):
    for root, _, files in os.walk(SOURCES_DIR):
        for name in files:
            if not name.endswith(".md"):
                continue
            p = Path(root) / name
            try:
                text = p.read_text(encoding="utf-8")
            except OSError:
                continue
            m = re.search(r"^id:\s*(.+)$", text, re.M)
            if m and m.group(1).strip().strip('"') == key:
                return p
    return None


def corpus_keys_for(card_key):
    card = find_card(card_key)
    if card is None:
        return []
    raw = card_field(card, "corpus_keys")
    # parse list like [A, B]
    m = re.match(r"^\[(.*)\]$", raw.strip())
    if not m:
        return []
    return [x.strip().strip('"') for x in m.group(1).split(",") if x.strip()]


def cited_in_corpus(card_key):
    """Return True if any corpus file cites one of the card's corpus keys."""
    keys = corpus_keys_for(card_key)
    if not keys:
        return False
    for root, _, files in os.walk(CORPUS_DIR):
        for name in files:
            if not name.endswith(".md"):
                continue
            p = Path(root) / name
            try:
                text = p.read_text(encoding="utf-8")
            except OSError:
                continue
            for key in keys:
                if re.search(r"\[" + re.escape(key) + r"(?=[,\]])", text):
                    return True
    return False


def parse_census(text):
    """Return set of card keys listed under '## Sources with published claims'."""
    cited = set()
    # find the section
    m = re.search(r"^## Sources with published claims\s*\n(.*?)(?=^## |\Z)",
                  text, re.M | re.S)
    if not m:
        return cited
    section = m.group(1)
    for m2 in re.finditer(r"^###\s+`([a-z0-9-]+)`", section, re.M):
        cited.add(m2.group(1))
    return cited


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    report_path = root / "docs" / "reports" / "source-claim-census.md"
    sources_dir = root / "sources"
    corpus_dir = root / "corpus"

    global SOURCES_DIR, CORPUS_DIR
    SOURCES_DIR = sources_dir
    CORPUS_DIR = corpus_dir

    if not report_path.is_file():
        print("source claim census report missing: %s" % report_path,
              file=sys.stderr)
        return 1
    text = report_path.read_text(encoding="utf-8")

    census_cited = parse_census(text)

    # independently compute which tracked sources are cited in the corpus
    actual_cited = set()
    for key in TRACKED_CARDS:
        if cited_in_corpus(key):
            actual_cited.add(key)

    defects = []
    for key in TRACKED_CARDS:
        in_census = key in census_cited
        in_corpus = key in actual_cited
        if in_corpus and not in_census:
            defects.append("source %s is cited in the corpus but missing from "
                           "the census of claims" % key)
        if in_census and not in_corpus:
            defects.append("source %s appears in the census of claims but is not "
                           "cited by any published claim" % key)

    if defects:
        print("Source claim census defects: %d" % len(defects))
        for d in defects[:30]:
            print("  %s" % d)
        return 1
    print("OK: source claim census matches the corpus (%d cited, %d not cited)"
          % (len(actual_cited), len(TRACKED_CARDS) - len(actual_cited)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
