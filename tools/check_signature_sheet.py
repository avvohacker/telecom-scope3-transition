#!/usr/bin/env python3
"""Guardian: the signature sheet agrees with the value/OCR sentences.

Reads docs/reports/signature-sheet.md and checks:

1. The sheet holds exactly the sentences that evidence coverage records as
   verified by a value or OCR read (one row per citation).
2. Every sentence in the sheet is in that derived set and vice versa.
3. The text of a shared sentence is identical in both places.
4. Every SHA-256 in the sheet equals the hash of the printed sentence,
   normalised by stripping and collapsing whitespace.
5. Every sentence in the sheet is found verbatim in the corpus. A sentence
   that is not found is reported with its ID and the file where it should
   be. A sentence that is legitimately pending (a pending proposal already
   accounts for its substitution in the corpus) is counted separately and
   is not an error.

Row order and pagination do not affect the result: rows are matched by ID.

Usage:
    python3 tools/check_signature_sheet.py           # exit 1 on a mismatch
    python3 tools/check_signature_sheet.py --check   # same
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_evidence_coverage as bec
from build_claim_check_queue import split_sentences

SHEET = os.path.join(ROOT, "docs", "reports", "signature-sheet.md")
PROPOSAL_SHEET = os.path.join(ROOT, "docs", "reports", "proposal-sheet.md")
REVIEW_PAGE = os.path.join(ROOT, "docs", "reports", "claim-replacements-review.md")
CLAIM_REPLACEMENTS = os.path.join(ROOT, "docs", "reports", "claim-replacements.md")
PROPOSAL_ROW_RE = re.compile(
    r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*([0-9a-f]{64})\s*\|\s*([0-9a-f]{64})\s*\|\s*(.+?)\s*\|$"
)
ROW_RE = re.compile(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*([0-9a-f]{64})\s*\|$")


def normalise(text):
    return " ".join(text.split())


def derived_entries():
    """Return list of (chapter, line, key, text) for value/OCR citations."""
    ctx = bec.build_context()
    rows = bec.citation_rows(context=ctx)
    val_rows = [r for r in rows if r["kind"] == "value"]
    entries = []
    for r in val_rows:
        path = os.path.join(ROOT, r["chapter"])
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().splitlines()
        line = lines[r["line"] - 1]
        sents = split_sentences(line)
        cand = [s for s in sents if r["key"] in s]
        text = cand[0] if cand else line.strip()
        entries.append((r["chapter"], r["line"], r["key"], normalise(text)))
    entries.sort(key=lambda e: (e[0], e[1], e[2]))
    return entries


def parse_sheet(path):
    rows = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.rstrip("\n")
            match = ROW_RE.match(line.strip())
            if not match:
                continue
            rid = int(match.group(1))
            group = match.group(2).strip()
            text = match.group(3).strip().replace("\\|", "|")
            digest = match.group(4).strip()
            rows.append({"id": rid, "group": group, "text": text, "hash": digest})
    return rows


def corpus_lines():
    """Return [(file, line, normalised line)] for every corpus Markdown file."""
    result = []
    corpus_dir = os.path.join(ROOT, "corpus")
    for dp, _dirs, files in os.walk(corpus_dir):
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dp, name)
            relative = os.path.relpath(path, ROOT).replace(os.sep, "/")
            with open(path, encoding="utf-8") as handle:
                for index, line in enumerate(handle, 1):
                    result.append((relative, index, normalise(line)))
    return result


def pending_locations():
    """Return set of (file, line) for proposals still awaiting a decision.

    A proposal that is still awaiting approval or still to be decided accounts
    for a substitution the corpus may already have absorbed: in that case the
    old sentence is legitimately pending and is not an error.
    """
    locs = set()
    try:
        with open(CLAIM_REPLACEMENTS, encoding="utf-8") as handle:
            text = handle.read()
    except OSError:
        return locs
    pat = re.compile(r"\*\*State:\*\* `([^`]+)`")
    for match in pat.finditer(text):
        if match.group(1) not in ("awaiting approval", "to decide"):
            continue
        start = max(0, match.start() - 2500)
        chunk = text[start:match.start()]
        locm = re.search(r"`corpus/([^`]+):(\d+)`", chunk)
        if locm:
            locs.add(("corpus/" + locm.group(1), int(locm.group(2))))
    return locs


def find_issues(sheet_rows, derived, corpus=None, pending=None):
    issues = []
    if corpus is None:
        corpus = corpus_lines()
    if pending is None:
        pending = pending_locations()

    # duplicate ids
    ids = [r["id"] for r in sheet_rows]
    if len(ids) != len(set(ids)):
        issues.append("duplicate ID in signature sheet")
    # count
    if len(sheet_rows) != len(derived):
        issues.append("count mismatch: sheet has %d rows, derived has %d"
                      % (len(sheet_rows), len(derived)))
    # map derived by position -> id is 1..N in derived order
    derived_by_id = {i + 1: d for i, d in enumerate(derived)}
    # vice versa on ids
    sheet_ids = {r["id"] for r in sheet_rows}
    derived_ids = set(derived_by_id)
    for rid in sorted(derived_ids - sheet_ids):
        issues.append("missing from sheet: ID %d" % rid)
    for rid in sorted(sheet_ids - derived_ids):
        issues.append("not in derived set: ID %d" % rid)
    # text match and hash check
    by_id = {r["id"]: r for r in sheet_rows}
    for rid, d in derived_by_id.items():
        if rid not in by_id:
            continue
        row = by_id[rid]
        if normalise(row["text"]) != d[3]:
            issues.append("text mismatch for ID %d" % rid)
        if row["hash"] != hashlib.sha256(normalise(row["text"]).encode()).hexdigest():
            issues.append("hash mismatch for ID %d" % rid)
        if row["group"] != d[2]:
            issues.append("group mismatch for ID %d: sheet=%s derived=%s"
                          % (rid, row["group"], d[2]))

    # corpus presence: every sheet sentence must be found verbatim in the corpus
    pending_count = 0
    verified_count = 0
    for row in sheet_rows:
        text_norm = normalise(row["text"])
        found = [entry for entry in corpus if text_norm in entry[2]]
        if found:
            verified_count += 1
            continue
        # not found in the corpus
        d = derived_by_id.get(row["id"])
        expected_file = d[0] if d else "?"
        expected_line = d[1] if d else None
        loc = (expected_file, expected_line) if expected_line is not None else None
        if loc is not None and loc in pending:
            pending_count += 1
            continue
        issues.append("sentence not found in corpus for ID %d (expected %s)"
                      % (row["id"], expected_file))

    # store counts on the issues list carrier via attributes? Return separately.
    find_issues._verified = verified_count
    find_issues._pending = pending_count
    return issues


def parse_proposal_sheet(path):
    rows = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.rstrip("\n")
            match = PROPOSAL_ROW_RE.match(line.strip())
            if not match:
                continue
            rid = int(match.group(1))
            location = match.group(2).strip().replace("\\|", "|")
            exiting = match.group(3).strip().replace("\\|", "|")
            entering = match.group(4).strip().replace("\\|", "|")
            hexit = match.group(5).strip()
            henter = match.group(6).strip()
            diff = match.group(7).strip().replace("\\|", "|")
            rows.append({"id": rid, "location": location, "exiting": exiting,
                        "entering": entering, "hash_exiting": hexit,
                        "hash_entering": henter, "diff": diff})
    return rows


def review_page_row_numbers(path):
    nums = set()
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            match = re.match(r"^\|\s*(\d+)\s*\|", line.strip())
            if match:
                nums.add(int(match.group(1)))
    return nums


def check_proposals():
    issues = []
    rows = parse_proposal_sheet(PROPOSAL_SHEET)
    expected = review_page_row_numbers(REVIEW_PAGE)

    ids = [r["id"] for r in rows]
    if len(ids) != len(set(ids)):
        issues.append("duplicate ID in proposal sheet")

    if len(rows) != len(expected):
        issues.append("count mismatch: sheet has %d rows, review page has %d"
                      % (len(rows), len(expected)))

    sheet_ids = {r["id"] for r in rows}
    for rid in sorted(expected - sheet_ids):
        issues.append("missing from sheet: row %d (cited in review page)" % rid)
    for rid in sorted(sheet_ids - expected):
        issues.append("not in review page: row %d" % rid)

    by_id = {r["id"]: r for r in rows}
    for r in rows:
        exiting_norm = normalise(r["exiting"])
        entering_norm = normalise(r["entering"])
        # hash checks
        if r["hash_exiting"] != hashlib.sha256(exiting_norm.encode()).hexdigest():
            issues.append("exiting hash mismatch for row %d" % r["id"])
        if r["hash_entering"] != hashlib.sha256(entering_norm.encode()).hexdigest():
            issues.append("entering hash mismatch for row %d" % r["id"])
        # entering must differ from exiting
        if exiting_norm == entering_norm:
            issues.append("entering text identical to exiting for row %d" % r["id"])
        # exiting must match the corpus text at file:line
        loc = r["location"]
        if ":" in loc:
            path_part, line_part = loc.rsplit(":", 1)
            try:
                line_no = int(line_part)
                full_path = os.path.join(ROOT, path_part)
                with open(full_path, encoding="utf-8") as handle:
                    corpus_lines = handle.read().splitlines()
                corpus_line = corpus_lines[line_no - 1]
                if exiting_norm not in normalise(corpus_line):
                    issues.append("exiting text does not match corpus for row %d" % r["id"])
            except (ValueError, IndexError, OSError):
                issues.append("cannot read corpus location for row %d" % r["id"])
    return issues, len(rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)

    derived = derived_entries()
    sheet_rows = parse_sheet(SHEET)

    issues = find_issues(sheet_rows, derived)
    verified = getattr(find_issues, "_verified", 0)
    pending = getattr(find_issues, "_pending", 0)

    if issues:
        print("Signature sheet issues: %d" % len(issues))
        for issue in issues:
            print("  %s" % issue)
        return 1
    print("OK: signature sheet matches the value/OCR sentences (%d)" % len(sheet_rows))
    print("OK: signature sheet verified against corpus (%d), pending (%d)"
          % (verified, pending))

    p_issues, p_count = check_proposals()
    if p_issues:
        print("Proposal sheet issues: %d" % len(p_issues))
        for issue in p_issues:
            print("  %s" % issue)
        return 1
    print("OK: proposal sheet matches the review page and corpus (%d)" % p_count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
