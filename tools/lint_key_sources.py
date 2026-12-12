#!/usr/bin/env python3
"""Check that each document's key-sources list matches what the document cites.

The corpus rule is "every source a document leans on is registered and
verified". Until now that rule lived in a person reading the text, so it held
only on the days somebody read it. This tool asserts three things for every
document that carries a `key_sources` list, and it fails when one of them is
false:

1. every key in the list exists in the bibliography and resolves to a card in
   the source register, so a reader can follow the key to an entry and then to
   the file and its verdict;
2. every key cited in the body text of the document appears in that document's
   own list, so the list is not missing a source the text uses;
3. every key in the list is cited somewhere in that document, so the list is
   not carrying a source the text never uses.

Rules 1 and 2 fail the run. Rule 3 is a finding for the owner of the document:
removing a key changes what the document claims to rest on, so this tool reports
the unused keys with a count and does not fail on them unless you ask it to with
`--fail-on-unused`.

The document paths are written out in `DOCUMENTS` below, not read with a glob,
so a new document cannot join the check, or slip past it, without an edit here.

Usage:
    python3 tools/lint_key_sources.py            # report, exit 0 when rules 1-2 hold
    python3 tools/lint_key_sources.py --check    # same, and exit 1 on a violation
    python3 tools/lint_key_sources.py --fail-on-unused    # rule 3 also fails

One line per violation: the file, the line, the key and the rule it breaks.
"""

from __future__ import annotations

import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import lint_citations  # noqa: E402  (the citation scanner and the key pattern)
from check_bibliography_access import load_bibliography, load_cards  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIBLIOGRAPHY = "corpus/reference/bibliography.md"
SOURCES = "sources"

# The documents that carry a key-sources list. Written out on purpose: a
# document that is added to the corpus must be added here by hand, so the check
# never quietly grows or shrinks with the directory.
DOCUMENTS = [
    "corpus/00-telecom-value-chain.md",
    "corpus/01-scopes-boundaries-consolidation.md",
    "corpus/02-scope3-categories.md",
    "corpus/03-data-quality-uncertainty.md",
    "corpus/04-emission-factors.md",
    "corpus/05-cat1-purchased-goods-services.md",
    "corpus/06-cat2-capital-goods.md",
    "corpus/07-cat3-fuel-energy-related.md",
    "corpus/08-other-upstream.md",
    "corpus/09-downstream-non-use.md",
    "corpus/10-cat11-use-of-sold-products.md",
    "corpus/11-cat15-investments.md",
    "corpus/12-network-energy-efficiency.md",
    "corpus/13-renewables-self-generation.md",
    "corpus/14-circular-economy.md",
    "corpus/15-supplier-engagement.md",
    "corpus/16-target-setting-sbti.md",
    "corpus/17-transition-plan-frameworks.md",
    "corpus/18-transition-plan-components.md",
    "corpus/19-measurement-workflow.md",
    "corpus/20-calculation-recipes.md",
    "corpus/21-enablement-avoided-emissions.md",
    "corpus/22-csrd-esrs-2026.md",
    "corpus/23-esrs-e1-1-transition-plan.md",
    "corpus/24-data-centres-ai-demand.md",
]

# Keys the corpus deliberately keeps without a source card. Each one must say
# so in its bibliography entry, in an "Access:" line that contains "no source
# card"; if that line goes away, the exemption does too and rule 1 fires.
NO_CARD_REASONS = {
    "GHGP-S3-ISO-2026":
        "a working-draft TWG presentation read from the publisher's own copy; the "
        "corpus keeps the address and the entry says 'no source card'",
}

FRONT_MATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
KEY_SOURCES_RE = re.compile(r"^key_sources\s*:\s*\[(.*?)\]\s*$", re.M)


class Finding:
    """One violation: a rule, a file, a line, a key and what is wrong."""

    def __init__(self, rule: int, path: str, line: int, key: str, message: str) -> None:
        self.rule = rule
        self.path = path
        self.line = line
        self.key = key
        self.message = message

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: rule {self.rule}: {self.key}: {self.message}"


def split_keys(text: str) -> list[str]:
    """Return the keys of a `key_sources: [...]` list, in the order written."""

    return [item.strip().strip("\"'") for item in text.split(",") if item.strip()]


def read_list(path: str) -> tuple[list[str], int]:
    """Return the key-sources list of one document and the line it starts on."""

    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    match = KEY_SOURCES_RE.search(text)
    if not match:
        return [], 0
    line = text.count("\n", 0, match.start()) + 1
    return split_keys(match.group(1)), line


def cited_keys(path: str) -> list[tuple[str, int]]:
    """Return (key, line) for each key the body of one document cites.

    Front matter and fenced blocks are skipped and Markdown links are not
    citations: the scan is the same one `lint_citations.py` uses, so the two
    tools cannot disagree about what a citation is.
    """

    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    front = FRONT_MATTER_RE.match(text)
    offset = front.end() if front else 0
    masked = lint_citations.mask_non_prose(text[offset:])
    found: list[tuple[str, int]] = []
    seen: set[str] = set()
    for reference, line, _column in lint_citations.iter_citations(masked):
        token = reference[1:-1].split(",")[0].strip()
        if token.isdigit():
            continue
        key = token.strip().strip("\"'")
        if key and key not in seen:
            seen.add(key)
            found.append((key, line + (text.count("\n", 0, offset) if offset else 0)))
    return found


def lint_document(path: str, bibliography: set[str], card_by_key: dict[str, str],
                  access: dict[str, str | None] | None = None) -> list[Finding]:
    """Return the findings for one document: rules 1, 2 and 3."""

    access = access or {}
    listed, list_line = read_list(path)
    cited = cited_keys(path)
    cited_keys_only = [key for key, _line in cited]
    findings: list[Finding] = []

    for key in listed:
        if key not in bibliography:
            findings.append(Finding(
                1, path, list_line, key,
                "the list names a key that has no entry in " + BIBLIOGRAPHY))
        elif key.upper() not in card_by_key:
            entry = access.get(key) or ""
            if key in NO_CARD_REASONS and "no source card" in entry.lower():
                continue
            findings.append(Finding(
                1, path, list_line, key,
                "the list names a key that no source card declares in corpus_keys"
                + (" and the exemption in NO_CARD_REASONS no longer holds"
                   if key in NO_CARD_REASONS else "")))

    for key, line in cited:
        if key not in listed:
            findings.append(Finding(
                2, path, line, key,
                "the body cites this key and the key-sources list omits it"))

    for key in listed:
        if key not in cited_keys_only:
            findings.append(Finding(
                3, path, list_line, key,
                "the list names this key and the body never cites it"))

    return findings


def lint_tree(root: str) -> tuple[list[Finding], int, int]:
    """Lint every document in DOCUMENTS; returns (findings, documents, listed keys)."""

    bibliography_path = os.path.join(root, BIBLIOGRAPHY)
    with open(bibliography_path, "r", encoding="utf-8") as handle:
        bibliography = set(lint_citations.bibliography_keys(handle.read()))
    card_by_key = load_cards(root)
    access = load_bibliography(bibliography_path)

    findings: list[Finding] = []
    total_listed = 0
    for relative in DOCUMENTS:
        path = os.path.join(root, relative)
        findings.extend(lint_document(path, bibliography, card_by_key, access))
        listed, _line = read_list(path)
        total_listed += len(listed)
    return findings, len(DOCUMENTS), total_listed


def exit_code(findings: list[Finding], check: bool, fail_on_unused: bool) -> int:
    """Return the exit status for a set of findings and the two flags.

    Rule 1 and rule 2 findings fail only under ``--check``. Rule 3 findings fail
    only under ``--fail-on-unused``, because a listed key the body never cites is
    a decision for the owner of the document, not a build error of its own.
    """

    if any(finding.rule in (1, 2) for finding in findings):
        return 1 if check else 0
    if fail_on_unused and any(finding.rule == 3 for finding in findings):
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true",
                        help="exit 1 when a rule 1 or rule 2 violation is found")
    parser.add_argument("--fail-on-unused", action="store_true",
                        help="exit 1 when a listed key is never cited (rule 3)")
    parser.add_argument("--root", default=ROOT, help="checkout to lint")
    args = parser.parse_args(argv)

    findings, documents, total_listed = lint_tree(args.root)
    hard = [finding for finding in findings if finding.rule in (1, 2)]
    unused = [finding for finding in findings if finding.rule == 3]

    for finding in hard + unused:
        print(finding)

    if unused:
        print("NOTE: %d key(s) in the lists are never cited; no key was removed, "
              "the owner of the document decides." % len(unused))
    if hard:
        print("FAIL: %d violation(s) in %d document(s) that carry a key-sources list "
              "(rule 1: %d, rule 2: %d); %d unused key(s) reported, not removed."
              % (len(hard), documents, len([f for f in hard if f.rule == 1]),
                 len([f for f in hard if f.rule == 2]), len(unused)))
        return exit_code(findings, args.check, args.fail_on_unused)
    if unused and args.fail_on_unused:
        print("FAIL: %d unused key(s) and --fail-on-unused was given." % len(unused))
        return exit_code(findings, args.check, args.fail_on_unused)

    print("OK: %d documents, %d listed keys; every listed key is registered and "
          "resolves to a card, every cited key is in its list, %d unused key(s) reported."
          % (documents, total_listed, len(unused)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
