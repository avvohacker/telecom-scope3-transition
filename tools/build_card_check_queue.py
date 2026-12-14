#!/usr/bin/env python3
"""Build the card-check queue (docs/reports/card-check-queue.md).

The queue lists every card that holds a file, is cited by the corpus, and has no
page-level check in the register. The order puts a card whose figures appear on
a published numbers page first, then a card cited in a chapter, then the rest;
inside a group a card whose file is in the repository comes first.

The checks themselves are a record, not a computation:
docs/reports/card-check-queue.json holds one entry per card read, with the page,
the verdict and the reason. This tool merges that record with the derived queue,
so the page cannot drift from the data.

Usage:
    python3 tools/build_card_check_queue.py           # write the queue
    python3 tools/build_card_check_queue.py --check   # exit 1 if the page differs
"""

import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import build_verification as bv

PROJECT_ROOT = bv.PROJECT_ROOT
NUMBERS_DIR = bv.NUMBERS_DIR
QUEUE_FILE = os.path.join(PROJECT_ROOT, "docs", "reports", "card-check-queue.md")
RECORD_FILE = os.path.join(PROJECT_ROOT, "docs", "reports", "card-check-queue.json")
VERIFY_DIR = ".verify"

# A row is printed on a numbers page unless its anchor carries this attribute.
UNPUBLISHED = 'data-published="false"'
ROW_ANCHOR_RE = re.compile(r'<a id="row-([^"]+)"([^>]*)>')
CHAPTER_RE = re.compile(r"corpus/\d\d-")


def ledger_rows(numbers_dir=NUMBERS_DIR):
    """Return [(ledger name, row)] for every numbers ledger row that names a card."""
    rows = []
    for path in sorted(glob.glob(os.path.join(numbers_dir, "*.json"))):
        try:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict):
            continue
        for row in data.get("rows", []):
            if isinstance(row, dict) and row.get("card"):
                rows.append((os.path.basename(path), row))
    return rows


def published_row_ids(pages_dir=None):
    """Return the ids of the ledger rows a numbers page prints."""
    pages_dir = pages_dir or os.path.join(PROJECT_ROOT, "docs")
    printed = set()
    for path in sorted(glob.glob(os.path.join(pages_dir, "numbers-*.html"))):
        try:
            with open(path, "r", encoding="utf-8") as handle:
                text = handle.read()
        except OSError:
            continue
        for row_id, attributes in ROW_ANCHOR_RE.findall(text):
            if UNPUBLISHED not in attributes:
                printed.add(row_id)
    return printed


def normalised_sha256(value):
    """Return a SHA-256 as written in a card, without the quotes of a quoted scalar."""
    return value.strip().strip('"').strip("'").strip()


def held_files(verify_dir=VERIFY_DIR, normalise_sha=False):
    """Return {card key: path} for every card whose file is in the repository.

    A file counts as held when a tracked file under `.verify/` has the card's
    SHA-256. The working tree may hold only part of `.verify/`, so the object
    database decides, not the checkout.

    With `normalise_sha`, a SHA-256 written as a quoted scalar is compared
    without its quotes. The default keeps the exact text, which is what the
    other queues read.
    """
    try:
        listing = subprocess.run(
            ["git", "ls-tree", "-r", "-l", "HEAD", "--", verify_dir],
            cwd=PROJECT_ROOT, capture_output=True, text=True, check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return {}
    by_size = {}
    for line in listing.splitlines():
        parts = line.split(None, 4)
        if len(parts) < 5:
            continue
        by_size.setdefault(int(parts[3]), []).append((parts[2], parts[4]))

    held = {}
    for card in bv.gather_card_data():
        if not (card["status"] == "downloaded" and card["has_sha256"] and card["has_bytes"]):
            continue
        path = os.path.join(PROJECT_ROOT, "sources", card["file"])
        try:
            with open(path, "r", encoding="utf-8") as handle:
                text = handle.read()
        except OSError:
            continue
        size = re.search(r"^bytes:\s*(\d+)", text, re.M)
        sha = re.search(r"^sha256:\s*(\S+)", text, re.M)
        if not (size and sha):
            continue
        declared = normalised_sha256(sha.group(1)) if normalise_sha else sha.group(1)
        for blob, blob_path in by_size.get(int(size.group(1)), []):
            data = subprocess.run(["git", "cat-file", "-p", blob],
                                  cwd=PROJECT_ROOT, capture_output=True).stdout
            if hashlib.sha256(data).hexdigest() == declared:
                held[card["key"]] = blob_path
                break
    return held


def chapter_keys():
    """Return the keys named by a chapter: its key_sources list or its citations."""
    keys = set()
    for path in sorted(glob.glob(os.path.join(bv.CORPUS_DIR, "*.md"))):
        if not CHAPTER_RE.search(path.replace(os.sep, "/")):
            continue
        try:
            with open(path, "r", encoding="utf-8") as handle:
                text = handle.read()
        except OSError:
            continue
        front = bv.FRONT_MATTER_RE.search(text)
        body = text
        if front:
            listed = bv.KEY_SOURCES_RE.search(front.group(1))
            if listed:
                keys.update(part.strip().strip('"').upper()
                            for part in listed.group(1).split(",") if part.strip())
            body = text[front.end():]
        keys.update(key.upper() for key in bv.CITATION_RE.findall(body))
    return keys


def load_record(path=RECORD_FILE):
    """Read the record of checks done, or an empty record."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return {"checks": []}
    if not isinstance(data, dict):
        return {"checks": []}
    data.setdefault("checks", [])
    return data


def build_queue(held=None, named=None, rows=None, printed=None):
    """Return the queue rows, in order, with the state of each card."""
    held = held if held is not None else held_files()
    named = named if named is not None else bv.corpus_named_keys()
    rows = rows if rows is not None else ledger_rows()
    printed = printed if printed is not None else published_row_ids()
    chapters = chapter_keys()

    per_card = {}
    for ledger, row in rows:
        per_card.setdefault(row["card"], []).append(row["id"])

    state = bv.load_verification_state()
    report, _date = bv.load_report_verdicts()
    verdicts = {r["key"]: r for r in bv.gather_verdicts(bv.gather_card_data(), state, report)}

    queue = []
    for card in bv.gather_card_data():
        key = card["key"]
        if not (card["status"] == "downloaded" and card["has_sha256"] and card["has_bytes"]):
            continue
        if verdicts[key]["evidence"] in ("value", "ocr"):
            continue
        cited = bool(set(card["corpus_keys"]) & named)
        ids = per_card.get(key, [])
        published = [row_id for row_id in ids if row_id in printed]
        in_chapter = bool(set(card["corpus_keys"]) & chapters)
        group = 0 if published else (1 if in_chapter else 2)
        queue.append({
            "key": key,
            "file": card["file"],
            "group": group,
            "cited": cited,
            "held": key in held,
            "held_path": held.get(key),
            "ledger_rows": len(ids),
            "published_rows": len(published),
        })

    queue.sort(key=lambda row: (row["group"], 0 if row["held"] else 1,
                                -row["published_rows"], -row["ledger_rows"], row["key"]))
    for index, row in enumerate(queue, 1):
        row["order"] = index
    return queue


GROUP_NAMES = {
    0: "figures on a published page",
    1: "cited in a chapter",
    2: "cited elsewhere",
}


def row_state(row, checks):
    """Return (state, note) for one queue row.

    The one rule that turns a card into open, checked or blocked. The page and
    the evidence-coverage join both read it, so a card cannot be checked on one
    page and open on another.
    """
    entry = checks.get(row["key"])
    if entry and entry.get("state") == "blocked":
        return "blocked", entry.get("reason", "")
    if entry and entry.get("verdict"):
        return "checked", "%s, %s" % (entry["verdict"], entry.get("page", "no page"))
    if not row["held"]:
        # A file we do not hold is a fact about the holdings, not a person's
        # decision: the row is blocked by the data itself.
        return "blocked", "no tracked file under `.verify/` has the card's SHA-256"
    return "open", ""


def render(queue, record, today=None):
    """Render the queue page."""
    today = today or datetime.date.today().isoformat()
    checks = {entry.get("key"): entry for entry in record.get("checks", [])
              if isinstance(entry, dict) and entry.get("key")}
    for row in queue:
        row["state"], row["note"] = row_state(row, checks)

    counts = {"open": 0, "checked": 0, "blocked": 0}
    for row in queue:
        counts[row["state"]] += 1

    lines = [
        "# Card check queue\n\n",
        "*Generated by `tools/build_card_check_queue.py` on " + today
        + " from the cards, the corpus, the numbers ledgers and the files in `.verify/`. "
        "Do not edit this page by hand: edit `docs/reports/card-check-queue.json` and run the tool.*\n\n",
        "## How the queue is built\n\n",
        "- A card is in the queue when it holds a file and the register records no "
        "page-level check (`value` or `ocr`) for it. Citation by the corpus is not a "
        "condition: a card on a document we hold is a card to read, cited or not, and "
        "the `Cited` column says which it is.\n",
        "- Order: a card whose figures appear on a published numbers page first, then a "
        "card cited in a chapter, then the rest. Inside a group, a card whose file is in "
        "the repository comes first, then the card with more ledger rows.\n",
        "- `checked` means a person read a file with the card's SHA-256 and recorded the "
        "page; `blocked` means no file with that hash was found; `open` means nobody has "
        "looked yet.\n",
        "- The `File at HEAD` column is the narrow test: a tracked file at HEAD carries the "
        "card's SHA-256. The object database and the checkout can hold the same bytes at "
        "another path, and the reason of a check names the copy that was read. A row with "
        "no such copy anywhere is `blocked` by the data, not by a person. A SHA-256 "
        "written between quotes in a card is compared without the quotes on this page; "
        "`held_files()` still returns the exact text to the other queues.\n\n",
        "## Queue (" + str(len(queue)) + ")\n\n",
        "| # | Card | Group | Cited | File at HEAD | Ledger rows | State | Note |\n",
        "|---:|---|---|---|---|---:|---|---|\n",
    ]
    for row in queue:
        lines.append(
            "| " + str(row["order"])
            + " | `" + row["key"] + "`"
            + " | " + GROUP_NAMES[row["group"]]
            + " | " + ("yes" if row["cited"] else "no")
            + " | " + ("yes" if row["held"] else "no")
            + " | " + str(row["ledger_rows"])
            + " | `" + row["state"] + "`"
            + " | " + row["note"]
            + " |\n"
        )

    lines.append("\n## Count\n\n")
    lines.append("| State | Cards |\n|---|---:|\n")
    for name in ("open", "checked", "blocked"):
        lines.append("| `" + name + "` | " + str(counts[name]) + " |\n")
    lines.append("| **Total** | **" + str(len(queue)) + "** |\n")

    checked = [row for row in queue if row["state"] == "checked"]
    if checked:
        lines.append("\n## Checks recorded\n\n")
        for row in checked:
            entry = checks[row["key"]]
            lines.append("- **`" + row["key"] + "`** — " + str(entry.get("verdict", ""))
                         + ", " + str(entry.get("page", "no page")) + ". "
                         + str(entry.get("reason", "")) + "\n")

    blocked = [row for row in queue if row["state"] == "blocked"]
    if blocked:
        lines.append("\n## Blocked\n\n")
        for row in blocked:
            lines.append("- **`" + row["key"] + "`** — " + str(row["note"]) + "\n")

    return "".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Build the card-check queue")
    parser.add_argument("--check", action="store_true",
                        help="Exit 1 if the page differs from the data")
    args = parser.parse_args()

    # This page reads a quoted SHA-256 without its quotes. held_files() keeps the
    # exact text by default, which is what the claim queue reads.
    queue = build_queue(held=held_files(normalise_sha=True))
    markdown = render(queue, load_record())

    if args.check:
        try:
            with open(QUEUE_FILE, "r", encoding="utf-8") as handle:
                disk = handle.read()
        except OSError:
            print("card-check-queue.md is missing: run python3 tools/build_card_check_queue.py")
            sys.exit(1)
        mask = lambda text: re.sub(r"\d{4}-\d{2}-\d{2}", "DATE", text)
        if mask(disk) == mask(markdown):
            print("card-check-queue.md is up to date")
            sys.exit(0)
        print("card-check-queue.md is out of date: run python3 tools/build_card_check_queue.py")
        sys.exit(1)

    with open(QUEUE_FILE, "w", encoding="utf-8") as handle:
        handle.write(markdown)
    print("Wrote card-check-queue.md with " + str(len(queue)) + " cards")


if __name__ == "__main__":
    main()
