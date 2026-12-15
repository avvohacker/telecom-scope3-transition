#!/usr/bin/env python3
"""Build the claim-check queue (docs/reports/claim-check-queue.md).

The queue lists every sentence in `corpus/` that carries an inline citation to
a key whose file the repository holds. One row is one sentence; the row keeps
the file, the line, the sentence, the keys and the page the sentence names.

The order is the order a reader meets the text:

1. a chapter sentence that a published numbers row quotes, so the reader meets
   it first in the "In the corpus" column of a numbers page;
2. the rest of the chapter body and the reference prose;
3. the glossary.

A sentence in `corpus/reference/company-data-cards.md` is a card sentence, not
a chapter sentence: the cards were read in the previous pass, so a card
sentence cannot take the first group, even when a numbers row quotes it.

The checks themselves are a record, not a computation:
`docs/reports/claim-check-queue.json` holds one entry per sentence read, with
the sentence, the source page and the SHA-256 of the file it was read from.
This tool merges that record with the derived queue, so the page cannot drift
from the data.

Usage:
    python3 tools/build_claim_check_queue.py           # write the queue
    python3 tools/build_claim_check_queue.py --check   # exit 1 if it differs
"""

from __future__ import annotations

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

import build_card_check_queue as ccq  # noqa: E402
import build_verification as bv  # noqa: E402

PROJECT_ROOT = bv.PROJECT_ROOT
CORPUS_DIR = bv.CORPUS_DIR
NUMBERS_DIR = bv.NUMBERS_DIR
SUMMARY_FILE = os.path.join(PROJECT_ROOT, "docs", "numbers", "verification-summary.md")
QUEUE_FILE = os.path.join(PROJECT_ROOT, "docs", "reports", "claim-check-queue.md")
RECORD_FILE = os.path.join(PROJECT_ROOT, "docs", "reports", "claim-check-queue.json")

FRONT_MATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.S)
CITATION_RE = re.compile(r"\[([A-Z][A-Z0-9-]{1,40})(?:\s*,\s*[^\]\n]*)?\]")
PAGE_RE = re.compile(r"\bpp?\.\s*([0-9]{1,4}(?:\s*[-–]\s*[0-9]{1,4})?|[ivxlcdm]+)\b")
CLASS_RE = re.compile(r"corpus/\d\d-")
PLACEHOLDER_RE = re.compile(r"§C(\d+)§")
ABBREVIATIONS = (
    "p", "pp", "no", "nos", "art", "arts", "fig", "figs", "tab", "ch", "chs",
    "sec", "secs", "para", "paras", "cf", "vs", "approx", "al", "e.g", "i.e",
    "u.s", "u.k",
)
ABBREVIATION_RE = re.compile(
    r"(?<![A-Za-z])(?:" + "|".join(re.escape(word) for word in ABBREVIATIONS) + r")\.",
    re.I,
)
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"“'‘(*_§])")

GROUP_NAMES = {
    0: "quoted on a published numbers page",
    1: "chapter body",
    2: "glossary",
}
VERDICTS = ("supported", "overstated", "unsupported", "not checkable", "locator wrong")
REFERENCE_ORDER = {
    "corpus/reference/company-data-cards.md": 30,
    "corpus/reference/verification.md": 31,
    "corpus/reference/bibliography.md": 32,
}


class QueueError(ValueError):
    """A queue row or a recorded check is inconsistent with the data."""


def is_link(text: str, index: int) -> bool:
    """True when the bracket at index opens a Markdown link, image or footnote."""

    if index > 0 and text[index - 1] == "!":
        return True
    closing = text.find("]", index)
    if closing == -1:
        return False
    return text[closing + 1:closing + 2] in {"(", "["}


def mask_citations(line: str) -> tuple[str, list[str]]:
    """Replace every citation with a placeholder and return the exact spans.

    A citation written inside inline code is replaced together with its
    backticks. That keeps the placeholder next to the preceding full stop, so
    the splitter attaches a trailing citation to the sentence it supports.
    """

    spans: list[str] = []
    out: list[str] = []
    position = 0
    for match in CITATION_RE.finditer(line):
        if is_link(line, match.start()):
            continue
        start, end = match.start(), match.end()
        if start > 0 and line[start - 1] == "`" and line[end:end + 1] == "`":
            start -= 1
            end += 1
        out.append(line[position:start])
        out.append("§C%d§" % len(spans))
        spans.append(line[start:end])
        position = end
    out.append(line[position:])
    return "".join(out), spans


def split_sentences(line: str) -> list[str]:
    """Split one prose line or table cell into sentences.

    The splitter protects page abbreviations (`p.`, `pp.`) and common
    abbreviations (`e.g.`, `i.e.`, `et al.`) and only splits after a full stop,
    question mark or exclamation mark followed by a capital, a digit, a quote,
    an opening bracket, emphasis or a citation placeholder. A citation that
    follows the full stop is moved back onto the sentence it supports.
    """

    masked, spans = mask_citations(line)
    protected = list(masked)
    for match in ABBREVIATION_RE.finditer(masked):
        protected[match.end() - 1] = "∯"
    parts = SENTENCE_SPLIT_RE.split("".join(protected))

    merged: list[str] = []
    for part in parts:
        leading = re.match(r"^((?:§C\d+§\s*)+)", part)
        if leading and merged:
            merged[-1] = merged[-1].rstrip() + " " + leading.group(1).strip()
            part = part[leading.end():]
        if part.strip():
            merged.append(part.strip())

    sentences = []
    for part in merged:
        text = PLACEHOLDER_RE.sub(lambda m: spans[int(m.group(1))], part)
        text = text.replace("∯", ".").strip()
        if text:
            sentences.append(text)
    return sentences


def prose(sentence: str) -> str:
    """Return the sentence with citations and inline-code backticks removed."""

    return CITATION_RE.sub(" ", sentence).replace("`", "").strip()


def prose_words(sentence: str) -> list[str]:
    """Return the words of the sentence that are not part of a citation."""

    return re.findall(r"[A-Za-z]{2,}", prose(sentence))


def is_label(sentence: str) -> bool:
    """True for a bold label such as `**Source and page.**` and nothing else."""

    plain = prose(sentence).strip().strip("*").strip()
    return bool(re.fullmatch(r"[A-Z][A-Za-z ]{0,40}\.", plain)) and len(plain.split()) <= 5


def source_rank(path: str) -> tuple[int, int]:
    """Return the corpus order: chapters 00-24, then reference pages."""

    match = re.match(r"corpus/(\d\d)-", path)
    if match:
        return 0, int(match.group(1))
    return 1, REFERENCE_ORDER.get(path, 99)


def iter_sentences(path: str):
    """Yield (line number, sentence) for one corpus file, in reading order."""

    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    front = FRONT_MATTER_RE.match(text)
    offset = front.end() if front else 0
    line_offset = text.count("\n", 0, offset)
    in_fence = False

    for index, line in enumerate(text[offset:].split("\n"), 1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if re.fullmatch(r"-{3,}|\*{3,}", stripped):
            continue
        if stripped.startswith("|"):
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        else:
            stripped = re.sub(r"^(?:>+\s*|[-*+]\s+|\d+[.)]\s+)", "", stripped)
            cells = [stripped]
        for cell in cells:
            for sentence in split_sentences(cell):
                yield line_offset + index, sentence


def held_key_map() -> dict[str, dict]:
    """Return {corpus key upper: {card, path}} for every card whose file is held."""

    held = ccq.held_files()
    cards = bv.gather_card_data()
    result: dict[str, dict] = {}
    for card in cards:
        path = held.get(card["key"])
        if not path:
            continue
        for key in {card["key"].upper(), *[k.upper() for k in card["corpus_keys"]]}:
            result.setdefault(key, {"card": card["key"], "path": path})
    return result


def ledger_rows() -> list[dict]:
    """Return every numbers row that names its chapter and quotes the corpus."""

    rows = []
    for path in sorted(glob.glob(os.path.join(NUMBERS_DIR, "*.json"))):
        try:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict):
            continue
        chapter = data.get("chapter")
        for row in data.get("rows", []):
            if not isinstance(row, dict):
                continue
            if row.get("id") and row.get("corpus_text") and chapter:
                rows.append({
                    "id": row["id"],
                    "chapter": chapter,
                    "text": row["corpus_text"],
                    "ledger": os.path.basename(path),
                })
    return rows


def published_ids() -> set[str]:
    """Return the ids of the rows the summary marks `data-published="true"`."""

    try:
        with open(SUMMARY_FILE, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError:
        return set()
    return set(re.findall(r'<a id="row-([^"]+)" data-published="true"></a>', text))


def group_for(path: str, sentence: str, published: dict[str, list[dict]]) -> tuple[int, list[str]]:
    """Return (group, published row ids) for one sentence."""

    if CLASS_RE.match(path):
        rows = [row["id"] for row in published.get(path, [])
                if len(row["text"]) >= 8 and row["text"] in sentence]
        if rows:
            return 0, rows
    if path == "corpus/reference/glossary.md":
        return 2, []
    return 1, []


def citation_parts(sentence: str, held: dict[str, dict]) -> tuple[list[str], list[str], list[str], list[dict]]:
    """Return the held keys, locators, pages and citation records of a sentence."""

    keys: list[str] = []
    locators: list[str] = []
    pages: list[str] = []
    citations: list[dict] = []
    for match in CITATION_RE.finditer(sentence):
        if is_link(sentence, match.start()):
            continue
        inner = match.group(0)[1:-1]
        key = inner.split(",", 1)[0].strip().upper()
        if key not in held:
            continue
        locator = inner[len(inner.split(",", 1)[0]):].strip().lstrip(",").strip()
        page_match = PAGE_RE.search(locator)
        page = page_match.group(0) if page_match else ""
        if key not in keys:
            keys.append(key)
        if locator and locator not in locators:
            locators.append(locator)
        if page and page not in pages:
            pages.append(page)
        citations.append({"key": key, "locator": locator, "page": page})
    return keys, locators, pages, citations


def build_queue() -> list[dict]:
    """Return every queue row, in reading order."""

    held = held_key_map()
    rows = ledger_rows()
    published = {row["id"]: row for row in rows}
    wanted = published_ids()
    by_chapter: dict[str, list[dict]] = {}
    for row in rows:
        if row["id"] in wanted:
            by_chapter.setdefault(row["chapter"], []).append(row)

    queue: list[dict] = []
    for path in sorted(glob.glob(os.path.join(CORPUS_DIR, "**", "*.md"), recursive=True)):
        relative = os.path.relpath(path, PROJECT_ROOT).replace(os.sep, "/")
        for line, sentence in iter_sentences(path):
            keys, locators, pages, citations = citation_parts(sentence, held)
            if not keys:
                continue
            if len(prose_words(sentence)) < 3 or is_label(sentence):
                continue
            if not prose(sentence).endswith((".", "!", "?")):
                continue
            group, published_rows = group_for(relative, sentence, by_chapter)
            queue.append({
                "file": relative,
                "line": line,
                "sentence": sentence,
                "keys": keys,
                "locators": locators,
                "pages": pages,
                "citations": citations,
                "group": group,
                "published_rows": published_rows,
            })

    queue.sort(key=lambda row: (
        row["group"], source_rank(row["file"]), row["line"],
        row["sentence"],
    ))

    # Keep the order numbers already recorded as stable: a sentence that has
    # been checked keeps its number, and new sentences are appended at the end
    # in reading order. Re-numbering existing rows would move every external
    # reference (signature sheet, proposals, reports) onto a different sentence.
    record = load_record()
    stable_map = {}
    for check in record.get("checks", []):
        if not isinstance(check, dict):
            continue
        key = (check.get("file"), check.get("line"), check.get("sentence"))
        order = check.get("order")
        if isinstance(order, int):
            stable_map[key] = order
    stable_rows = [row for row in queue
                   if (row["file"], row["line"], row["sentence"]) in stable_map]
    new_rows = [row for row in queue
                if (row["file"], row["line"], row["sentence"]) not in stable_map]
    stable_rows.sort(key=lambda row: stable_map[(row["file"], row["line"], row["sentence"])])
    new_rows.sort(key=lambda row: (
        row["group"], source_rank(row["file"]), row["line"], row["sentence"],
    ))
    queue = stable_rows + new_rows
    for index, row in enumerate(queue, 1):
        row["order"] = index
    return queue


def load_record(path: str = RECORD_FILE) -> dict:
    """Read the record of checks done, or an empty record."""

    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return {"queue_size": 0, "checks": []}
    if not isinstance(data, dict):
        return {"queue_size": 0, "checks": []}
    data.setdefault("queue_size", 0)
    data.setdefault("checks", [])
    return data


def validate_record(queue: list[dict], record: dict) -> list[str]:
    """Return every inconsistency between the queue and the recorded checks."""

    problems: list[str] = []
    if record.get("queue_size") != len(queue):
        problems.append("record queue_size is %r, the queue has %d"
                        % (record.get("queue_size"), len(queue)))
    checks = record.get("checks")
    if not isinstance(checks, list):
        return problems + ["record checks is not a list"]

    seen = set()
    expected = 1
    for check in checks:
        if not isinstance(check, dict):
            problems.append("a check is not an object")
            continue
        order = check.get("order")
        if not isinstance(order, int) or not 1 <= order <= len(queue):
            problems.append("check order %r is outside the queue" % order)
            continue
        if order in seen:
            problems.append("check order %d appears twice" % order)
            continue
        if order != expected:
            problems.append("checks are not consecutive: expected %d, found %d"
                            % (expected, order))
        expected = order + 1
        seen.add(order)
        covered_by = check.get("covered_by")
        if covered_by is not None:
            if (not isinstance(covered_by, int) or isinstance(covered_by, bool)
                    or not 1 <= covered_by <= len(queue)):
                problems.append("#%d: covered_by %r is outside the queue" % (order, covered_by))
            elif covered_by == order or covered_by not in seen:
                problems.append("#%d: covered_by %d is not an earlier checked row"
                                % (order, covered_by))
        row = queue[order - 1]
        for field in ("file", "line", "sentence"):
            if check.get(field) != row[field]:
                problems.append("#%d: %s does not match the queue row" % (order, field))
        key = check.get("key")
        if key not in row["keys"]:
            problems.append("#%d: key %r is not one of %s" % (order, key, row["keys"]))
        page = check.get("page")
        if page and page not in row["pages"]:
            problems.append("#%d: page %r is not one the sentence names %s"
                            % (order, page, row["pages"]))
        verdict = check.get("verdict")
        if verdict not in VERDICTS:
            problems.append("#%d: verdict %r is not one of %s" % (order, verdict, VERDICTS))
        digest = check.get("sha256")
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            problems.append("#%d: sha256 is not a lowercase SHA-256" % order)
        also = check.get("also_read") or []
        if not isinstance(also, list):
            problems.append("#%d: also_read is not a list" % order)
        else:
            for source in also:
                if not isinstance(source, dict) or not source.get("path"):
                    problems.append("#%d: an also_read entry has no path" % order)
                    continue
                extra = source.get("sha256")
                if not isinstance(extra, str) or not re.fullmatch(r"[0-9a-f]{64}", extra):
                    problems.append("#%d: also_read sha256 is not a lowercase SHA-256" % order)
        if not check.get("read_from"):
            problems.append("#%d: read_from is missing" % order)
        if not check.get("reason"):
            problems.append("#%d: reason is missing" % order)
        if verdict in ("supported", "overstated", "unsupported") and not check.get("quote"):
            problems.append("#%d: a %s verdict needs the document's words" % (order, verdict))
    return problems


def render(queue: list[dict], record: dict, today: str | None = None) -> str:
    """Render the queue page, with the checks already recorded."""

    today = today or datetime.date.today().isoformat()
    checks = {check.get("order"): check for check in record.get("checks", [])
              if isinstance(check, dict) and isinstance(check.get("order"), int)}
    counts = {verdict: 0 for verdict in VERDICTS}
    covered = 0
    for check in checks.values():
        if check.get("covered_by"):
            covered += 1
        elif check.get("verdict") in counts:
            counts[check["verdict"]] += 1

    lines = [
        "# Claim check queue\n\n",
        "*Generated by `tools/build_claim_check_queue.py` on " + today
        + " from the corpus, the numbers ledgers and the files in `.verify/`. "
        "Do not edit the queue by hand: edit `docs/reports/claim-check-queue.json` "
        "and run the tool.*\n\n",
        "## How the queue is built\n\n",
        "- A row is one sentence in `corpus/**/*.md` that carries an inline "
        "citation to a key whose file is held in the repository. The key list "
        "on a row is the held keys the sentence cites; a key with no held file "
        "is not a row of its own and is not silently treated as checked.\n",
        "- The first group is a chapter sentence that a published numbers row "
        "quotes in its `corpus_text` field, the text a numbers page prints in "
        "its \"In the corpus\" column. The company data cards are a reference "
        "page, not a chapter, and the cards were read in the previous pass, so "
        "a card sentence cannot take this group.\n",
        "- The second group is the rest of the chapter body and the reference "
        "prose. The third group is the glossary. Inside a group the order is "
        "the corpus order: chapters 00-24, then the reference pages.\n",
        "- The page column is the page the sentence names, not the page the "
        "checker chose. A sentence that names no page leaves it empty; the "
        "check record gives the page, cell or worksheet it was read from, the "
        "file and its SHA-256, and `also_read` when a second held file was read.\n",
        "- A check with `covered_by` repeats an earlier section. It is shown as "
        "`covered by N`, counted once under `covered`, and is not a new finding.\n\n",
        "## Queue (" + str(len(queue)) + ")\n\n",
        "| # | Group | Chapter | Line | Sentence | Key | Page | Published row |\n",
        "|---:|---|---|---:|---|---|---|---|\n",
    ]
    for row in queue:
        sentence = row["sentence"].replace("|", "\\|").replace("\n", " ")
        keys = ", ".join("`" + key + "`" for key in row["keys"])
        pages = ", ".join(row["pages"]) if row["pages"] else ""
        quoted = ", ".join(row["published_rows"]) if row["published_rows"] else ""
        lines.append(
            "| " + str(row["order"])
            + " | " + GROUP_NAMES[row["group"]]
            + " | `" + row["file"] + "`"
            + " | " + str(row["line"])
            + " | " + sentence
            + " | " + keys
            + " | " + pages
            + " | " + quoted
            + " |\n"
        )

    checked = len(checks)
    verdict_text = ", ".join(verdict + " " + str(counts[verdict]) for verdict in VERDICTS)
    if covered:
        verdict_text += ", covered " + str(covered)
    summary = ["\n## Summary\n\n",
               "**Queue:** " + str(len(queue)) + " sentences; "
               "**checked:** " + str(checked) + "; "
               "**verdicts:** " + verdict_text + "; "
               "**next row:** " + (str(checked + 1) if checked < len(queue)
                                   else "none, the queue is complete") + ".\n"]
    lines.extend(summary)

    if checks:
        lines.append("\n## Verdicts recorded\n\n")
        lines.append("| # | Verdict | Page read | File read and SHA-256 | Quote or reason |\n")
        lines.append("|---:|---|---|---|---|\n")
        for order in sorted(checks):
            check = checks[order]
            label = ("covered by " + str(check["covered_by"])
                     if check.get("covered_by")
                     else "`" + str(check.get("verdict", "")) + "`")
            quote = check.get("reason") if check.get("covered_by") else (check.get("quote") or check.get("reason") or "")
            quote = quote.replace("|", "\\|").replace("\n", " ")
            files = ["`" + str(check.get("read_from", "")) + "`",
                     "`" + str(check.get("sha256", "")) + "`"]
            for source in check.get("also_read") or []:
                if not isinstance(source, dict):
                    continue
                files.append("also `" + str(source.get("path", "")) + "`")
                files.append("`" + str(source.get("sha256", "")) + "`")
            lines.append(
                "| " + str(order)
                + " | " + label
                + " | " + str(check.get("source_page") or check.get("page") or "")
                + " | " + "; ".join(files)
                + " | " + quote
                + " |\n"
            )

    return "".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the claim-check queue")
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if the page or the record differs from the data")
    args = parser.parse_args(argv)

    queue = build_queue()
    record = load_record()
    problems = validate_record(queue, record)
    if problems:
        for problem in problems:
            print(problem)
        print("FAIL: the recorded checks do not match the queue")
        return 1

    markdown = render(queue, record)
    if args.check:
        try:
            with open(QUEUE_FILE, "r", encoding="utf-8") as handle:
                disk = handle.read()
        except OSError:
            print("claim-check-queue.md is missing: run python3 tools/build_claim_check_queue.py")
            return 1
        mask = lambda text: re.sub(r"\d{4}-\d{2}-\d{2}", "DATE", text)
        if mask(disk) == mask(markdown):
            print("claim-check-queue.md is up to date")
            return 0
        print("claim-check-queue.md is out of date: run python3 tools/build_claim_check_queue.py")
        return 1

    with open(QUEUE_FILE, "w", encoding="utf-8") as handle:
        handle.write(markdown)
    print("Wrote claim-check-queue.md with %d sentences, %d checked"
          % (len(queue), len(record.get("checks", []))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
