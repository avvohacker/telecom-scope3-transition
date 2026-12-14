#!/usr/bin/env python3
"""Build docs/reports/evidence-coverage.md.

The page answers one question per citation: does the sentence rest on a
document someone read, on a card nobody opened, or on a document the
repository does not hold? The answer is not typed. It is the join of three
committed data sets:

- the citations of the 25 numbered chapters, read with the corpus lint rules;
- the source cards, which declare keys in `id` and `corpus_keys`;
- the card-check queue, which records the page-level reads, plus the register,
  which records the value and OCR reads.

A citation whose key no card declares is reported as not resolvable, with the
reason, instead of being forced into one of the three classes.

The page is generated, so it cannot drift from the data. `--check` fails when
the page differs, and the same check recomputes every total from the chapter
rows: a total that does not equal the sum of the rows is a failure, not a
rounding difference.

Usage:
    python3 tools/build_evidence_coverage.py           # write the page
    python3 tools/build_evidence_coverage.py --check   # exit 1 if it differs
"""

from __future__ import annotations

import argparse
import collections
import datetime
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import build_card_check_queue as bcq
import build_verification as bv
import lint_citations as lc

PROJECT_ROOT = bv.PROJECT_ROOT
PAGE_FILE = os.path.join(PROJECT_ROOT, "docs", "reports", "evidence-coverage.md")
CHAPTER_RE = re.compile(r"corpus/\d\d-")
CLASSES = ("checked", "unopened", "no-document", "unresolvable")
LABELS = {
    "checked": "Checked",
    "unopened": "Never opened",
    "no-document": "No document",
    "unresolvable": "Not resolvable",
}
TOTALS_HEADING = "## Totals"
CHAPTERS_HEADING = "## Chapters"
UNCOVERED_HEADING = "## Uncovered citations"


def card_index(cards):
    """Return {KEY: [card]} for every key a card declares."""
    index = {}
    for card in cards:
        keys = {card["key"].upper()}
        keys.update(key.upper() for key in card["corpus_keys"])
        for key in keys:
            index.setdefault(key, []).append(card)
    return index


def queue_state():
    """Return ({card key: (state, note)}, {card key: record entry})."""
    rows = bcq.build_queue(held=bcq.held_files(normalise_sha=True))
    record = bcq.load_record()
    entries = {entry["key"]: entry for entry in record.get("checks", [])
               if isinstance(entry, dict) and entry.get("key")}
    states = {row["key"]: bcq.row_state(row, entries) for row in rows}
    return states, entries


def read_kind(key, states, verdicts):
    """Say how one card was read: page, value, open, blocked or no file."""
    if key in states:
        return {"checked": "page", "open": "open", "blocked": "blocked"}[states[key][0]]
    evidence = (verdicts.get(key) or {}).get("evidence")
    if evidence in ("value", "ocr"):
        return "value"
    return "nofile"


def bibliography_lines():
    """Return {key: line} for every `### KEY` entry in the bibliography."""
    lines = {}
    try:
        with open(bv.BIBLIOGRAPHY_FILE, "r", encoding="utf-8") as handle:
            for number, line in enumerate(handle, 1):
                match = bv.BIB_ENTRY_RE.match(line)
                if match:
                    lines[match.group(1)] = number
    except OSError:
        pass
    return lines


def gap_reason(card, kind, entries):
    """Return one sentence that says why a card holds no readable file."""
    entry = entries.get(card["key"])
    if kind == "blocked" and entry and entry.get("state") == "blocked" and entry.get("reason"):
        return entry["reason"]
    if card["status"] == "metadata-only":
        return "the card `%s` is metadata-only: it records no file" % card["file"]
    if card["card_state"] == "incomplete":
        return "the card `%s` records no complete file entry" % card["file"]
    return "no tracked file under `.verify/` has the card's SHA-256"


def build_context():
    """Read the three data sets once and return what the join needs."""
    cards = bv.gather_card_data()
    state_data = bv.load_verification_state()
    report, _date = bv.load_report_verdicts()
    verdicts = {row["key"]: row for row in bv.gather_verdicts(cards, state_data, report)}
    states, entries = queue_state()
    kinds = {card["key"]: read_kind(card["key"], states, verdicts) for card in cards}
    return {
        "cards": cards,
        "index": card_index(cards),
        "kinds": kinds,
        "entries": entries,
        "by_key": {card["key"]: card for card in cards},
        "bibliography": bibliography_lines(),
    }


def classify(key, context):
    """Return (class, reason, read kind) for one cited key."""
    cards = context["index"].get(key)
    if not cards:
        why = "no card declares this key"
        line = (context.get("bibliography") or {}).get(key)
        if line:
            why += ("; the bibliography has an entry at "
                    "`corpus/reference/bibliography.md:%d`" % line)
        return "unresolvable", why, None
    kinds = [context["kinds"][card["key"]] for card in cards]
    if "page" in kinds:
        return "checked", "", "page"
    if "value" in kinds:
        return "checked", "", "value"
    if "open" in kinds:
        return "unopened", "", None
    for card in cards:
        if context["kinds"][card["key"]] == "blocked":
            return "no-document", gap_reason(card, "blocked", context["entries"]), None
    card = cards[0]
    return "no-document", gap_reason(card, "nofile", context["entries"]), None


def chapter_paths(root=None):
    """Return the numbered chapter files, in order."""
    root = root or os.path.join(PROJECT_ROOT, "corpus")
    paths = []
    for path in sorted(glob.glob(os.path.join(root, "*.md"))):
        relative = os.path.relpath(path, PROJECT_ROOT).replace(os.sep, "/")
        if CHAPTER_RE.search(relative):
            paths.append((path, relative))
    return paths


def citation_rows(paths=None, context=None):
    """Return one row per citation in the numbered chapters."""
    paths = paths if paths is not None else chapter_paths()
    context = context if context is not None else build_context()
    rows = []
    for path, relative in paths:
        try:
            with open(path, "r", encoding="utf-8") as handle:
                text = handle.read()
        except OSError:
            continue
        for reference, line, _column in lc.iter_citations(lc.mask_non_prose(text)):
            token = reference[1:-1].split(",")[0].strip()
            if token.isdigit():
                cls, why, kind = ("unresolvable",
                                  "the citation names entry %s, not a key" % token,
                                  None)
            else:
                cls, why, kind = classify(token.upper(), context)
            rows.append({
                "chapter": relative,
                "line": line,
                "key": token,
                "reference": reference,
                "class": cls,
                "why": why,
                "kind": kind,
            })
    return rows


def totals_of(rows, attribute="class"):
    """Return a Counter over one attribute of the rows."""
    return collections.Counter(row[attribute] for row in rows)


def render(rows, today=None):
    """Render the page from the citation rows."""
    today = today or datetime.date.today().isoformat()
    totals = totals_of(rows)
    per_chapter = collections.OrderedDict()
    for row in rows:
        per_chapter.setdefault(row["chapter"], collections.Counter())[row["class"]] += 1
    kinds = totals_of([row for row in rows if row["class"] == "checked"], "kind")
    uncovered = [row for row in rows if row["class"] != "checked"]
    total = len(rows)

    lines = [
        "# Evidence coverage\n\n",
        "Which chapter citations rest on a source we read, and which do not? ",
        "Every citation in the 25 numbered chapters is joined to the card that ",
        "declares its key, and the card is joined to the record of its reading.\n\n",
        "*Generated by `tools/build_evidence_coverage.py` on " + today
        + " from the corpus, the source cards, the card-check queue and the "
        "register of value and OCR reads. Do not edit this page by hand: the "
        "tool writes it from the data and `--check` fails on a difference.*\n\n",
        TOTALS_HEADING + "\n\n",
        "| Class | Citations |\n|---|---:|\n",
    ]
    for name in CLASSES:
        lines.append("| " + LABELS[name] + " | " + str(totals[name]) + " |\n")
    lines.append("| **Total** | **" + str(total) + "** |\n")
    lines.append(
        "\nOf the " + str(totals["checked"]) + " checked citations, "
        + str(kinds["page"]) + " rest on a page-level check that records a page "
        "and a verdict, and " + str(kinds["value"]) + " on a value or OCR read "
        "recorded in the register.\n"
    )

    lines.append("\n" + CHAPTERS_HEADING + " (" + str(len(per_chapter)) + ")\n\n")
    lines.append("| Chapter | Citations | Checked | Never opened | No document "
                 "| Not resolvable |\n|---|---:|---:|---:|---:|---:|\n")
    for chapter, counts in per_chapter.items():
        citations = sum(counts.values())
        lines.append(
            "| `" + chapter + "` | " + str(citations)
            + " | " + str(counts["checked"])
            + " | " + str(counts["unopened"])
            + " | " + str(counts["no-document"])
            + " | " + str(counts["unresolvable"]) + " |\n"
        )

    gaps = sum(1 for counts in per_chapter.values()
               if sum(counts.values()) - counts["checked"] > 0)
    lines.append(
        "\n" + str(gaps) + " of the " + str(len(per_chapter)) + " chapters carry at "
        "least one uncovered citation.\n"
    )

    lines.append("\n" + UNCOVERED_HEADING + " (" + str(len(uncovered)) + ")\n\n")
    lines.append("| # | Chapter | Line | Key | Class | Why |\n|---:|---|---:|---|---|---|\n")
    for index, row in enumerate(uncovered, 1):
        lines.append(
            "| " + str(index)
            + " | `" + row["chapter"] + "`"
            + " | " + str(row["line"])
            + " | `" + row["key"] + "`"
            + " | " + LABELS[row["class"]].lower()
            + " | " + row["why"] + " |\n"
        )

    lines.append(
        "\n## How the count is made\n\n"
        "- A citation is a bracket in a chapter's prose that names a key, "
        "`[KEY, locator]`. The `key_sources` lists in front matter name sources "
        "but do not quote a sentence, so they are not counted. Front matter and "
        "fenced code blocks are skipped, and a Markdown link is not a citation: "
        "the rules are those of `tools/lint_citations.py`.\n"
        "- The chapters are the 25 numbered Markdown files under `corpus/`. The "
        "reference pages and the site pages are not chapters.\n"
        "- A key resolves to every card that declares it, as the card's `id` or "
        "in its `corpus_keys` list. Five keys are declared by two cards: "
        "`AMERICAN-TOWER-2025`, `ATT-2025`, `CELLNEX-2024`, `CELLNEX-2025` and "
        "`DESNZ-2026`. A citation is checked when at least one of its cards has "
        "been read, because then the sentence rests on a document someone read.\n"
        "- `Checked`: the card queue records a page and a verdict for the card, "
        "or the register records a value or OCR read. `Never opened`: a card "
        "declares the key, a file with its SHA-256 is held, and no read is "
        "recorded. `No document`: a card declares the key and no file with its "
        "SHA-256 is held, either because the card records no file or because the "
        "publisher refuses it. `Not resolvable`: no card declares the key, so "
        "there is nothing to read and nothing to hold.\n"
        "- The line number is the line of the chapter file, at the bracket.\n"
        "- `tests/test_evidence_coverage.py` fails when a total at the top "
        "differs from the sum of the chapter rows, and when this page differs "
        "from what the tool writes.\n"
    )
    return "".join(lines)


def cells(line):
    """Return the stripped cells of a Markdown table row, or []."""
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        return []
    return [part.strip() for part in stripped[1:-1].split("|")]


def section(text, heading, next_heading):
    """Return the text between two headings."""
    start = text.find(heading)
    if start == -1:
        return ""
    end = text.find(next_heading, start + len(heading))
    return text[start:] if end == -1 else text[start:end]


def parse_totals(text):
    """Return the class totals the page prints at the top."""
    totals = {}
    for line in section(text, TOTALS_HEADING, CHAPTERS_HEADING).splitlines():
        row = cells(line)
        if len(row) != 2:
            continue
        label = row[0].strip("* ")
        value = row[1].strip("* ")
        if value.isdigit():
            totals[label] = int(value)
    return totals


def parse_chapters(text):
    """Return the per-chapter rows the page prints, as dicts of integers."""
    rows = []
    for line in section(text, CHAPTERS_HEADING, UNCOVERED_HEADING).splitlines():
        row = cells(line)
        if len(row) != 6 or not row[0].startswith("`"):
            continue
        numbers = [cell.strip("* ") for cell in row[1:]]
        if not all(number.isdigit() for number in numbers):
            continue
        rows.append({
            "chapter": row[0].strip("`"),
            "citations": int(numbers[0]),
            "checked": int(numbers[1]),
            "unopened": int(numbers[2]),
            "no-document": int(numbers[3]),
            "unresolvable": int(numbers[4]),
        })
    return rows


def parse_uncovered(text):
    """Return the uncovered citations the page lists at the bottom."""
    rows = []
    for line in section(text, UNCOVERED_HEADING, "## How the count is made").splitlines():
        row = cells(line)
        if len(row) != 6 or not row[0].isdigit():
            continue
        rows.append({
            "number": int(row[0]),
            "chapter": row[1].strip("`"),
            "line": int(row[2]),
            "key": row[3].strip("`"),
            "class": row[4],
            "why": row[5],
        })
    return rows


def sum_problems(text):
    """Return one message per total that does not equal the sum of the rows."""
    totals = parse_totals(text)
    rows = parse_chapters(text)
    problems = []
    for name in CLASSES:
        label = LABELS[name]
        if label not in totals:
            problems.append("the page prints no %s total" % label)
            continue
        summed = sum(row[name] for row in rows)
        if totals[label] != summed:
            problems.append(
                "%s: the page says %d, the %d chapter rows sum to %d"
                % (label, totals[label], len(rows), summed))
    four = sum(totals.get(LABELS[name], 0) for name in CLASSES)
    if totals.get("Total") != four:
        problems.append(
            "Total: the page says %s, the four classes sum to %d"
            % (totals.get("Total"), four))
    for row in rows:
        summed = sum(row[name] for name in CLASSES)
        if row["citations"] != summed:
            problems.append(
                "%s: %d citations, the four classes sum to %d"
                % (row["chapter"], row["citations"], summed))
    return problems


def main():
    parser = argparse.ArgumentParser(description="Build the evidence coverage page")
    parser.add_argument("--check", action="store_true",
                        help="Exit 1 if the page differs from the data")
    args = parser.parse_args()

    markdown = render(citation_rows())

    if args.check:
        try:
            with open(PAGE_FILE, "r", encoding="utf-8") as handle:
                disk = handle.read()
        except OSError:
            print("evidence-coverage.md is missing: run python3 tools/build_evidence_coverage.py")
            return 1
        mask = lambda text: re.sub(r"\d{4}-\d{2}-\d{2}", "DATE", text)
        if mask(disk) != mask(markdown):
            print("evidence-coverage.md is out of date: run python3 tools/build_evidence_coverage.py")
            return 1
        problems = sum_problems(disk)
        if problems:
            for problem in problems:
                print(problem)
            return 1
        print("evidence-coverage.md is up to date and its totals equal the chapter rows")
        return 0

    with open(PAGE_FILE, "w", encoding="utf-8") as handle:
        handle.write(markdown)
    counts = totals_of(citation_rows(), "class")
    print("Wrote evidence-coverage.md with %d citations: %d checked, %d unopened, "
          "%d no document, %d not resolvable"
          % (sum(counts.values()), counts["checked"], counts["unopened"],
             counts["no-document"], counts["unresolvable"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
