#!/usr/bin/env python3
"""Check that every bibliography entry rests on evidence or names its access.

The corpus cites a key; the bibliography entry carries the address; the source
register carries the verdict for that key. If the verdict is negative (the file
was not reached, the address serves no file, the publisher sells the document)
then the entry must say so next to the citation, with the real access
condition: where the document lives, who serves it, and why it cannot be
downloaded. Otherwise a reader follows a citation and finds no explanation.

An entry may also name a condition for a key with no card at all, or for a key
whose card is positive. The second case is an error: a stale condition on a
card that already has evidence misleads the reader in the other direction.

Usage: python3 tools/check_bibliography_access.py [--root DIR]
Exit 1 and one line per problem when the check fails.
"""

import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIBLIOGRAPHY = os.path.join("corpus", "reference", "bibliography.md")
STATE = os.path.join("docs", "sources", "verification-state.json")
SOURCES = "sources"

# A verdict that says the source was seen: the entry needs no explanation.
POSITIVE = {"ok", "ok-external", "ok-page"}
# A verdict that says the source was not obtained: the entry needs one.
NEGATIVE = {"mismatch", "unreachable", "wrong-endpoint", "blocked-by-cdn",
            "no-file", "no-url", "never-verified", "no-frontmatter"}

ENTRY_RE = re.compile(r"^### (\S+)\s*$", re.MULTILINE)
ACCESS_RE = re.compile(r"^Access:\s*(\S.*)$", re.MULTILINE)


def load_bibliography(path):
    """Return {key: access line or None} for every entry of the bibliography."""
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    starts = [(m.start(), m.group(1)) for m in ENTRY_RE.finditer(text)]
    entries = {}
    for index, (start, key) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(text)
        body = text[start:end]
        match = ACCESS_RE.search(body)
        entries[key] = match.group(1).strip() if match else None
    return entries


def load_cards(root):
    """Return {bib key: [card ids]} for the keys the cards declare in corpus_keys."""
    by_key = {}
    for folder, _, files in os.walk(os.path.join(root, SOURCES)):
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            path = os.path.join(folder, name)
            with open(path, "r", encoding="utf-8", errors="replace") as handle:
                text = handle.read()
            card = re.search(r"^id\s*:\s*(\S+)", text, re.MULTILINE)
            keys = re.search(r"^corpus_keys\s*:\s*\[([^\]]*)\]", text, re.MULTILINE)
            if not card or not keys:
                continue
            for item in keys.group(1).split(","):
                key = item.strip().strip("\"'")
                if key:
                    by_key.setdefault(key.upper(), []).append(card.group(1))
    return by_key


def load_verdicts(root):
    with open(os.path.join(root, STATE), "r", encoding="utf-8") as handle:
        return {entry["key"]: entry["verdict"] for entry in json.load(handle)["cards"]}


def find_problems(entries, card_by_key, verdicts):
    """Return one message per entry that fails the rule."""
    problems = []
    for key in sorted(entries):
        access = entries[key]
        cards = card_by_key.get(key.upper())
        if isinstance(cards, str):
            cards = [cards]
        if not cards:
            if not access:
                problems.append(
                    "%s: no card declares this key and the entry names no access condition" % key)
            continue
        verdict_list = [(card, verdicts.get(card)) for card in cards]
        positive = [(card, verdict) for card, verdict in verdict_list if verdict in POSITIVE]
        if positive:
            if access:
                card, verdict = positive[0]
                problems.append(
                    "%s: card %s is %s, so the access condition is stale: %s" % (key, card, verdict, access))
            continue
        unknown = [(card, verdict) for card, verdict in verdict_list
                   if verdict is not None and verdict not in NEGATIVE]
        if unknown:
            card, verdict = unknown[0]
            problems.append(
                "%s: card %s has the unknown verdict %r" % (key, card, verdict))
            continue
        if access:
            continue
        missing = [card for card, verdict in verdict_list if verdict is None]
        if missing:
            problems.append(
                "%s: the register has no verdict for card %s and the entry names no access condition"
                % (key, missing[0]))
        else:
            card, verdict = verdict_list[0]
            problems.append(
                "%s: card %s is %s and the entry names no access condition" % (key, card, verdict))
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=ROOT)
    args = parser.parse_args(argv)

    entries = load_bibliography(os.path.join(args.root, BIBLIOGRAPHY))
    card_by_key = load_cards(args.root)
    verdicts = load_verdicts(args.root)
    problems = find_problems(entries, card_by_key, verdicts)

    if problems:
        for problem in problems:
            print("FAIL: " + problem, file=sys.stderr)
        print("FAIL: %d bibliography entr%s need a card with evidence or an access condition."
              % (len(problems), "y" if len(problems) == 1 else "ies"), file=sys.stderr)
        return 1

    positive = 0
    for key in entries:
        cards = card_by_key.get(key.upper()) or []
        if isinstance(cards, str):
            cards = [cards]
        if any(verdicts.get(card) in POSITIVE for card in cards):
            positive += 1
    declared = len(entries) - positive
    print("OK: %d bibliography entries; %d rest on a card with evidence, %d name their access condition."
          % (len(entries), positive, declared))
    return 0


if __name__ == "__main__":
    sys.exit(main())
