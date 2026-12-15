#!/usr/bin/env python3
"""Measure whether queued claims have reached the published site.

Reads ``docs/reports/claim-check-queue.json``, takes the claims marked
``unsupported`` or ``overstated``, and searches their text in the published
site pages (``docs/**/*.html``) and in the derived exports the site shows
(tables, numbers, values, site-numbers, and the short ``llms.txt``).

Raw corpus exports (``llms-full.txt``, ``docs/dist/*/corpus.*``) and the
claim-queue reports are excluded: every queued claim lives there by
construction, so matching them would measure the corpus, not a leak.

For each hit it reports the source claim (order, verdict, origin file:line),
the published file and line, and the formulation:

  * identical   - the full claim sentence appears verbatim;
  * attenuated  - a long fragment appears, but not the full sentence;
  * rewritten   - only a shorter fragment appears.

The check fails (exit 1) only on ``unsupported`` claims found ``identical``
in the published site. Attenuated or rewritten forms are counted in a
separate group and never fail: they are work already done, not a defect.
Overstated claims are reported but never fail.

Usage:
    python3 tools/check_published_claims.py           # print the measurement
    python3 tools/check_published_claims.py --check   # same, for CI
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUEUE = ROOT / "docs" / "reports" / "claim-check-queue.json"

BAD_VERDICTS = {"unsupported", "overstated"}


def norm(text):
    text = re.sub(r"\[[^\]]*\]", "", text)
    text = text.replace("**", "")
    text = text.replace("`", "")
    text = " ".join(text.split())
    return text.lower()


def is_raw_corpus_export(rel):
    low = rel.lower()
    if "llms-full.txt" in low:
        return True
    if "corpus.md" in low or "corpus.jsonl" in low or "corpus.json" in low:
        return True
    return False


def is_claim_report(rel):
    low = rel.lower()
    return ("claim" in low and low.endswith((".md", ".json"))) or "queue" in low


def scan_files(root):
    result = []
    for dirpath, _, files in os.walk(root):
        for name in files:
            if not name.endswith((".html", ".md", ".txt", ".json", ".csv", ".jsonl")):
                continue
            full = Path(dirpath) / name
            rel = str(full.relative_to(root)).replace(os.sep, "/")
            if is_raw_corpus_export(rel):
                continue
            if is_claim_report(rel):
                continue
            # Audit/review reports are tracking artifacts, not reader-facing
            # content pages: exclude the whole reports/ directory.
            if rel.startswith("reports/"):
                continue
            result.append((full, rel))
    return result


def line_number(text, index):
    return text.count("\n", 0, index) + 1


def find_claim(scan_targets, claim_text):
    """Return list of (relpath, lineno, formulation)."""
    needle = norm(claim_text)
    if not needle or len(needle) < 20:
        return []
    # fragments for attenuated / rewritten detection
    frag_long = needle[:60] if len(needle) >= 60 else needle[: (len(needle) // 2) or 20]
    frag_short = needle[:30] if len(needle) >= 30 else needle[:20]
    hits = []
    for full, rel in scan_targets:
        try:
            content = full.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        # Normalise the file content the same way as the claim, so that
        # HTML tags and citation markers do not defeat an exact match.
        normalised = norm(re.sub(r"<[^>]+>", " ", content))
        raw_low = content.lower()
        # identical?
        if needle in normalised:
            idx = raw_low.find(frag_short)
            hits.append((rel, line_number(content, idx if idx != -1 else 0), "identical"))
            continue
        # attenuated: long fragment present in normalised text
        if len(frag_long) >= 40 and frag_long in normalised:
            idx = raw_low.find(frag_long[:30])
            hits.append((rel, line_number(content, idx if idx != -1 else 0), "attenuated"))
            continue
        # rewritten: short fragment present in normalised text
        if len(frag_short) >= 20 and frag_short in normalised:
            idx = raw_low.find(frag_short[:20])
            hits.append((rel, line_number(content, idx if idx != -1 else 0), "rewritten"))
    return hits


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    queue_path = root / "docs" / "reports" / "claim-check-queue.json"
    if not queue_path.is_file():
        print("claim check queue missing: %s" % queue_path, file=sys.stderr)
        return 1

    queue = json.loads(queue_path.read_text(encoding="utf-8"))
    claims = [c for c in queue.get("checks", []) if c.get("verdict") in BAD_VERDICTS]

    targets = scan_files(root / "docs")

    identical_unsupported = []
    identical_overstated = []
    attenuated = []
    rewritten = []
    not_found = 0

    for claim in claims:
        sentence = claim.get("sentence", "")
        hits = find_claim(targets, sentence)
        if not hits:
            not_found += 1
            continue
        for rel, lineno, form in hits:
            record = {
                "order": claim.get("order"),
                "verdict": claim.get("verdict"),
                "origin": "%s:%s" % (claim.get("file"), claim.get("line")),
                "published": "%s:%d" % (rel, lineno),
                "formulation": form,
            }
            if form == "identical":
                if claim.get("verdict") == "unsupported":
                    identical_unsupported.append(record)
                else:
                    identical_overstated.append(record)
            elif form == "attenuated":
                attenuated.append(record)
            else:
                rewritten.append(record)

    print("published claims measurement: %d queued claims checked (%d unsupported, %d overstated)" % (
        len(claims),
        sum(1 for c in claims if c.get("verdict") == "unsupported"),
        sum(1 for c in claims if c.get("verdict") == "overstated"),
    ))
    print("scan targets: %d published files" % len(targets))
    print("identical (unsupported): %d" % len(identical_unsupported))
    print("identical (overstated):  %d" % len(identical_overstated))
    print("attenuated:              %d" % len(attenuated))
    print("rewritten:               %d" % len(rewritten))
    print("not found:               %d" % not_found)

    if identical_unsupported:
        print("published claims defects: %d" % len(identical_unsupported))
        for r in identical_unsupported:
            print("  claim %s (%s, %s) identical in %s" % (
                r["order"], r["verdict"], r["origin"], r["published"]))
    if identical_overstated:
        print("identical overstated (reported, not failed):")
        for r in identical_overstated:
            print("  claim %s (%s, %s) identical in %s" % (
                r["order"], r["verdict"], r["origin"], r["published"]))
    if attenuated:
        print("attenuated (reported, not failed):")
        for r in attenuated:
            print("  claim %s (%s, %s) attenuated in %s" % (
                r["order"], r["verdict"], r["origin"], r["published"]))
    if rewritten:
        print("rewritten (reported, not failed):")
        for r in rewritten:
            print("  claim %s (%s, %s) rewritten in %s" % (
                r["order"], r["verdict"], r["origin"], r["published"]))

    if identical_unsupported:
        return 1
    print("OK: no unsupported claim appears verbatim in the published site")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())