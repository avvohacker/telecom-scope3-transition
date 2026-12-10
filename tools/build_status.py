#!/usr/bin/env python3
"""Write the source-archive numbers that README.md and docs/method.html publish.

The numbers are computed here from the repository, never typed by hand:

  - the cards under sources/, through the same reader that builds sources/index.json;
  - the verdicts and their run date, from docs/sources/verification-state.json;
  - the bibliography keys, from dist/bibliography.json;
  - the citation references, from dist/corpus.jsonl, counted as the coverage
    report counts them (one per citation in a chunk, plus one per source named
    in the chunk text).

Five places carry a marker block and are rewritten:

  - README.md, between `<!-- source-status:start -->` and `<!-- source-status:end -->`;
  - docs/method.html, between `<!-- source-count:start -->` and `<!-- source-count:end -->`;
  - sources/cycle-index.md, between the `archive-counts`, `coverage-table` and
    `backed-list` markers.

Usage:
    python3 tools/build_status.py           # rewrite the two places
    python3 tools/build_status.py --check   # exit 1 when either place is stale
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import build_sources
import build_verification

ROOT = Path(__file__).resolve().parent.parent
README = "README.md"
METHOD = "docs/method.html"
CYCLE = "sources/cycle-index.md"
STATE = "docs/sources/verification-state.json"
BIBLIOGRAPHY = "dist/bibliography.json"
CORPUS_JSONL = "dist/corpus.jsonl"

VERDICT_ORDER = ["ok", "ok-external", "ok-page", "mismatch", "unreachable", "wrong-endpoint", "blocked-by-cdn", "no-file", "no-url", "never-verified"]


def card_corpus_keys(card: dict[str, object]) -> list[str]:
    """Return the bibliography keys a card lists in its `corpus_keys` field."""
    path = ROOT / str(card["card"])
    text = path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"corpus_keys\s*:\s*\[([^\]]*)\]", text)
    if not match:
        return []
    return [item.strip().strip('"').strip("'") for item in match.group(1).split(",") if item.strip()]


def bibliography_keys() -> set[str]:
    data = json.loads((ROOT / BIBLIOGRAPHY).read_text(encoding="utf-8"))
    return set(data.get("entries", {}).keys())


def citation_references() -> Counter:
    """Count the citation references per key, as the coverage report does."""
    counts: Counter = Counter()
    with open(ROOT / CORPUS_JSONL, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            chunk = json.loads(line)
            for citation in chunk.get("citations", []):
                key = citation.get("key", "")
                if key:
                    counts[key] += 1
            for key in chunk.get("sources_in_text", []):
                if key:
                    counts[key] += 1
    return counts


def archive_numbers() -> dict[str, object]:
    """Compute every number the published status lines need."""
    cards = build_sources.read_cards()
    state = json.loads((ROOT / STATE).read_text(encoding="utf-8"))
    report_verdicts, report_date = build_verification.load_report_verdicts()

    # The latest address report takes precedence over the dated state snapshot,
    # exactly as it does in build_verification.py.  Without this, a source that
    # changed from ok to unreachable leaves the README block stating the old
    # verdict counts even though the register already shows the new ones.
    verdicts = Counter()
    verdict_by_card = {}
    for card in cards:
        key = str(card["id"])
        verdict, _ = build_verification.resolve_verdict(key, state, report_verdicts)
        verdicts[verdict] += 1
        verdict_by_card[key] = verdict

    keys = bibliography_keys()
    backed_keys = set()
    keys_with_card = set()
    keys_metadata_only = set()
    for card in cards:
        listed = {key for key in card_corpus_keys(card) if key in keys}
        keys_with_card |= listed
        # A downloaded file is evidence; so is a web page read as a page.
        if card["status"] == "downloaded" or verdict_by_card.get(str(card["id"])) == "ok-page":
            backed_keys |= listed
        else:
            keys_metadata_only |= listed
    keys_metadata_only -= backed_keys

    references = citation_references()
    return {
        "cards": len(cards),
        "domains": len({card["domain"] for card in cards}),
        "downloaded": sum(1 for card in cards if card["status"] == "downloaded"),
        "metadata_only": sum(1 for card in cards if card["status"] == "metadata-only"),
        "state_date": report_date or state.get("generated", ""),
        "verdicts": verdicts,
        "verdict_total": len(cards),
        "keys": len(keys),
        "backed_keys": len(backed_keys),
        "backed_references": sum(count for key, count in references.items() if key in backed_keys),
        "references": sum(references.values()),
        "backed_key_names": sorted(backed_keys),
        "keys_with_no_card": len(keys - keys_with_card),
        "keys_metadata_only": sorted(keys_metadata_only),
    }


def join_words(items: list[str]) -> str:
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def verdict_phrase(verdicts: Counter) -> str:
    parts = []
    for name in VERDICT_ORDER:
        if verdicts.get(name):
            parts.append(str(verdicts[name]) + " " + name)
    for name in sorted(set(verdicts) - set(VERDICT_ORDER)):
        parts.append(str(verdicts[name]) + " " + name)
    return join_words(parts)


def render_status_block(numbers: dict[str, object]) -> str:
    """The README bullet, rebuilt from the computed numbers."""
    return (
        "- The source archive holds " + str(numbers["cards"]) + " cards in "
        + str(numbers["domains"]) + " domains: " + str(numbers["downloaded"])
        + " with a downloaded and hashed file and " + str(numbers["metadata_only"])
        + " metadata-only, covering the operators' transition plans and CDP responses,"
        " the tower companies' reports, the network vendors' product declarations,"
        " the academic estimates and the sector standards. The verification state of "
        + str(numbers["state_date"]) + " records " + verdict_phrase(numbers["verdicts"])
        + ". Of the " + str(numbers["keys"]) + " bibliography keys, "
        + str(numbers["backed_keys"]) + " rest on a card with evidence, which is "
        + str(numbers["backed_references"]) + " of the " + str(numbers["references"])
        + " citation references in `dist/corpus.jsonl`; the ranked list of the remaining "
        + str(numbers["keys"] - numbers["backed_keys"]) + " and the state of the cycle are in"
        " [`sources/cycle-index.md`](sources/cycle-index.md)."
    )


def render_archive_counts(numbers: dict[str, object]) -> str:
    """The opening count of sources/cycle-index.md."""
    return (
        "**" + str(numbers["cards"]) + " cards**, of which **"
        + str(numbers["downloaded"]) + " carry a downloaded and hashed file** and **"
        + str(numbers["metadata_only"]) + " are metadata-only** (the publisher serves the"
        " document only through an account, a form or a paywall, and the card records the"
        " reason instead of a hash). The register has **" + str(numbers["domains"])
        + " domains** and one card per source."
    )


def render_coverage_table(numbers: dict[str, object]) -> str:
    """The coverage table of sources/cycle-index.md."""
    keys = numbers["keys"]
    backed_keys = numbers["backed_keys"]
    references = numbers["references"]
    backed_references = numbers["backed_references"]
    share = round(100 * backed_references / references, 1) if references else 0.0

    not_backed = []
    if numbers["keys_with_no_card"]:
        not_backed.append(str(numbers["keys_with_no_card"]) + " with no card")
    metadata_only = numbers["keys_metadata_only"]
    if metadata_only:
        names = ", ".join("`" + key + "`" for key in metadata_only)
        prefix = "1" if len(metadata_only) == 1 else str(len(metadata_only))
        not_backed.append(prefix + " with a metadata-only card: " + names)

    return (
        "| Measure | Backed | Not backed | Total |\n"
        "|---|---:|---:|---:|\n"
        "| Bibliography keys | **" + str(backed_keys) + "** | **" + str(keys - backed_keys)
        + "** (" + ", ".join(not_backed) + ") | " + str(keys) + " |\n"
        "| Citation references in `dist/corpus.jsonl` | **" + str(backed_references)
        + "** (" + str(share) + "%) | " + str(references - backed_references)
        + " | " + str(references) + " |"
    )


def render_backed_list(numbers: dict[str, object]) -> str:
    """The list of backed bibliography keys, in alphabetical order."""
    names = ["`" + key + "`" for key in numbers["backed_key_names"]]
    return "The " + str(len(names)) + " backed keys, in alphabetical order: " + ", ".join(names)


def replace_block(text: str, name: str, content: str, source: str) -> str:
    """Replace what sits between the named markers."""
    start = "<!-- " + name + ":start -->"
    end = "<!-- " + name + ":end -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise SystemExit("ERROR: markers for " + name + " not found in " + source)
    return pattern.sub(lambda _: start + content + end, text, count=1)


def build() -> dict[str, str]:
    numbers = archive_numbers()
    outputs = {}
    readme = (ROOT / README).read_text(encoding="utf-8")
    outputs[README] = replace_block(readme, "source-status", "\n" + render_status_block(numbers) + "\n", README)
    method = (ROOT / METHOD).read_text(encoding="utf-8")
    outputs[METHOD] = replace_block(method, "source-count", str(numbers["cards"]), METHOD)
    cycle = (ROOT / CYCLE).read_text(encoding="utf-8")
    cycle = replace_block(cycle, "archive-counts", render_archive_counts(numbers), CYCLE)
    cycle = replace_block(cycle, "coverage-table", render_coverage_table(numbers), CYCLE)
    cycle = replace_block(cycle, "backed-list", render_backed_list(numbers), CYCLE)
    outputs[CYCLE] = cycle
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the published text with a fresh build")
    args = parser.parse_args()

    outputs = build()

    if args.check:
        stale = [name for name, text in outputs.items() if not (ROOT / name).exists() or (ROOT / name).read_text(encoding="utf-8") != text]
        if stale:
            print("stale: " + ", ".join(stale) + " (run python3 tools/build_status.py)", file=sys.stderr)
            return 1
        print("the published number blocks are up to date")
        return 0

    for name, text in outputs.items():
        (ROOT / name).write_text(text, encoding="utf-8")
        print("wrote " + name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
