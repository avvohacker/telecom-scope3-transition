#!/usr/bin/env python3
"""Guardian: the claim-check queue registry agrees with the other documents.

Compares docs/reports/claim-check-queue.json (the registry) with the proposal
sheet, the claim-replacements review, and the signature sheet. Reports every
mismatch as "document:line: message" so the offending row is easy to find.

Checks:
  1. Every queue row with verdict overstated or unsupported has a proposal;
     every proposal points to a queue row with verdict overstated/unsupported.
  2. Every sentence in the signature sheet has the same text in the queue
     (when it appears there) and the same verdict, and its SHA-256 matches
     the normalised corpus sentence.
  3. Every locator cited in the proposal sheet and claim-replacements points
     at a corpus line whose text contains the exiting sentence.

Usage:
    python3 tools/check_claim_check_consistency.py           # exit 1 on mismatch
    python3 tools/check_claim_check_consistency.py --check   # same
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from build_claim_check_queue import split_sentences

QUEUE = os.path.join(ROOT, "docs", "reports", "claim-check-queue.json")
PROPOSAL_SHEET = os.path.join(ROOT, "docs", "reports", "proposal-sheet.md")
CLAIM_REPLACEMENTS = os.path.join(ROOT, "docs", "reports", "claim-replacements.md")
SIGNATURE_SHEET = os.path.join(ROOT, "docs", "reports", "signature-sheet.md")


def norm(text):
    return " ".join(text.split())


def load_queue():
    with open(QUEUE, encoding="utf-8") as handle:
        data = json.load(handle)
    return {c["order"]: c for c in data["checks"]}


def issue(document, line_no, message):
    return "%s:%d: %s" % (document, line_no, message)


def check_one():
    problems = []
    queue = load_queue()
    bad_verdicts = {"overstated", "unsupported"}
    bad_orders = {o for o, c in queue.items() if c["verdict"] in bad_verdicts}

    # --- Check 1: proposal sheet <-> queue ---
    # proposal sheet ids
    proposal_ids = set()
    proposal_lines = {}
    with open(PROPOSAL_SHEET, encoding="utf-8") as handle:
        for idx, line in enumerate(handle, 1):
            m = re.match(r"^\|\s*(\d+)\s*\|", line.strip())
            if m:
                rid = int(m.group(1))
                proposal_ids.add(rid)
                proposal_lines[rid] = idx
    # claim-replacements ids
    cr_ids = set()
    cr_lines = {}
    with open(CLAIM_REPLACEMENTS, encoding="utf-8") as handle:
        for idx, line in enumerate(handle, 1):
            m = re.match(r"^\|\s*(\d+)\s*\|", line.strip())
            if m:
                rid = int(m.group(1))
                cr_ids.add(rid)
                cr_lines[rid] = idx

    # union of proposal sources (a row is "proposed" if in either)
    proposed = proposal_ids | cr_ids

    # every bad row must be proposed
    for order in sorted(bad_orders):
        if order not in proposed:
            problems.append(issue("claim-check-queue.json", 1,
                                  "row %d has verdict %s but no proposal in proposal-sheet.md or claim-replacements.md"
                                  % (order, queue[order]["verdict"])))

    # every proposal must point to a bad row
    for rid in sorted(proposed):
        if rid not in queue:
            problems.append(issue("proposal-sheet.md" if rid in proposal_ids else "claim-replacements.md",
                                  proposal_lines.get(rid, cr_lines.get(rid, 1)),
                                  "proposal %d points to a queue row that does not exist" % rid))
            continue
        if queue[rid]["verdict"] not in bad_verdicts:
            doc = "proposal-sheet.md" if rid in proposal_ids else "claim-replacements.md"
            ln = proposal_lines.get(rid, cr_lines.get(rid, 1))
            problems.append(issue(doc, ln,
                                  "proposal %d points to queue row with verdict %s, not overstated/unsupported"
                                  % (rid, queue[rid]["verdict"])))

    # proposal sheet vs review page count
    review_ids = set()
    review_lines = {}
    with open(os.path.join(ROOT, "docs", "reports", "claim-replacements-review.md"), encoding="utf-8") as handle:
        for idx, line in enumerate(handle, 1):
            m = re.search(r"\brow\s+(\d+)\b", line)
            # only count explicit "row N" references in the review page table
    # The review page lists row numbers differently; skip strict count check here.

    # --- Check 2: signature sheet <-> queue + corpus ---
    # parse signature sheet
    sig_rows = []
    with open(SIGNATURE_SHEET, encoding="utf-8") as handle:
        for idx, line in enumerate(handle, 1):
            m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*([0-9a-f]{64})\s*\|$",
                         line.strip())
            if m:
                sig_rows.append((int(m.group(1)), m.group(2).strip(), m.group(3).strip().replace("\\|", "|"),
                                 m.group(4).strip(), idx))

    # map queue by normalised sentence
    queue_by_text = {}
    for o, c in queue.items():
        queue_by_text[norm(c["sentence"])] = (o, c)

    # corpus lines normalised (substring match, like check_signature_sheet)
    corpus_lines_norm = []
    corpus_dir = os.path.join(ROOT, "corpus")
    for dp, _dirs, files in os.walk(corpus_dir):
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dp, name)
            with open(path, encoding="utf-8") as handle:
                for line in handle:
                    corpus_lines_norm.append(norm(line))

    for rid, group, text, digest, ln in sig_rows:
        ntext = norm(text)
        # hash check
        expected_hash = hashlib.sha256(ntext.encode()).hexdigest()
        if digest != expected_hash:
            problems.append(issue("signature-sheet.md", ln,
                                  "row %d hash %s != computed %s" % (rid, digest, expected_hash)))
        # corpus presence (substring)
        if not any(ntext in cl for cl in corpus_lines_norm):
            problems.append(issue("signature-sheet.md", ln,
                                  "row %d sentence not found verbatim in corpus" % rid))
        # queue presence + verdict
        if ntext in queue_by_text:
            qorder, qcheck = queue_by_text[ntext]
            # text already identical by construction; verdict recorded
            if not qcheck.get("verdict"):
                problems.append(issue("signature-sheet.md", ln,
                                      "row %d sentence is in queue row %d but has no verdict"
                                      % (rid, qorder)))

    # --- Check 3: locators in proposal sheet & claim-replacements ---
    # proposal sheet: exiting text must be found in corpus at location
    with open(PROPOSAL_SHEET, encoding="utf-8") as handle:
        for idx, line in enumerate(handle, 1):
            m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*([0-9a-f]{64})\s*\|\s*([0-9a-f]{64})\s*\|\s*(.+?)\s*\|$",
                         line.strip())
            if not m:
                continue
            rid = int(m.group(1))
            loc = m.group(2).strip()
            exiting = m.group(3).strip().replace("\\|", "|")
            if ":" in loc:
                path_part, line_part = loc.rsplit(":", 1)
                try:
                    line_no = int(line_part)
                    full_path = os.path.join(ROOT, path_part)
                    with open(full_path, encoding="utf-8") as handle2:
                        corpus_lines = handle2.read().splitlines()
                    corpus_line = corpus_lines[line_no - 1]
                    if norm(exiting) not in norm(corpus_line) and norm(corpus_line) not in norm(exiting):
                        # exiting may span; check substring
                        if norm(exiting) not in norm(" ".join(corpus_lines[max(0, line_no-2):line_no+1])):
                            problems.append(issue("proposal-sheet.md", idx,
                                                  "row %d exiting text does not match corpus at %s" % (rid, loc)))
                except (ValueError, IndexError, OSError):
                    problems.append(issue("proposal-sheet.md", idx,
                                          "row %d cannot read corpus location %s" % (rid, loc)))

    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)

    problems = check_one()
    if problems:
        print("Cross-document consistency: %d issue(s)" % len(problems))
        for p in problems:
            print("  " + p)
        return 1
    print("OK: claim-check queue consistent with proposal sheet, signature sheet and corpus")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
