#!/usr/bin/env python3
"""Check quoted words in citation locators against held archive text.

For every citation in the corpus whose locator contains a quoted phrase (for
example ``[GSMA-MNZ-2026, "Emissions from mobile operators", p. 14]``), the
quoted phrase is looked up in the archive text held for that source under
``.verify/text/``. Each citation is classified into one of four groups:

  G1  identical to the archive text after normalisation
  G2  identical to the archive text except punctuation or spacing
  G3  differs in one or more words (both versions are printed)
  G4  not found in the archive text

Normalisation: lower case, apostrophes and hyphens unified, whitespace
collapsed. G4 is the only failing class; G1-G3 never fail. Citations whose
source has no held archive text are reported separately and do not fail.

Usage:
    python3 tools/check_quote_fidelity.py
    python3 tools/check_quote_fidelity.py --text-dir .verify/text
    python3 tools/check_quote_fidelity.py --report docs/reports/quote-fidelity.md
    python3 tools/check_quote_fidelity.py --check   # exit 1 on any G4

Exit status 0 unless at least one G4 citation is found (with --check).
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS_GLOB = "corpus/*.md"
CITATION_QUOTE_RE = re.compile(r'\[[^\]]*?"([^"]{3,})"[^\]]*\]')
KEY_RE = re.compile(r"\[\s*([A-Z][A-Z0-9-]+)")
FRONTMATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.S)

ALIASES = {
    "desnz-2026-methodology": "desnz-methodology",
    "gsma-mnz-2024": "gsma-2024",
    "gsma-mnz-2025": "gsma-2025",
    "gsma-mnz-2026": "gsma-2026",
}


def normalise(s: str) -> str:
    s = s.lower()
    s = s.replace("’", "'").replace("‘", "'").replace("`", "'")
    s = s.replace("—", "-").replace("–", "-").replace("−", "-")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def words_only(s: str) -> str:
    s = normalise(s)
    s = re.sub(r"[^\w\s'-]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def text_path(key: str, text_dir: Path) -> Path | None:
    slug = ALIASES.get(key.lower(), key.lower())
    candidate = text_dir / (slug + ".txt")
    return candidate if candidate.is_file() else None


SHA_DECLARED_RE = re.compile(r"SHA-256 \(declared\):\s*([0-9a-fA-F]{7,64})")
SHA_FETCHED_RE = re.compile(r"SHA-256 \(fetched\):\s*([0-9a-fA-F]{7,64})")


def source_change_status(tp: Path) -> tuple[bool, str | None, str | None]:
    """Return (changed, declared_sha, fetched_sha).

    A source is "changed" when its archive text records both a declared
    fingerprint (the value the card carried when the citation was written)
    and a freshly fetched fingerprint, and the two differ. Sources with a
    single fingerprint are treated as unchanged.
    """
    try:
        raw = tp.read_text(encoding="utf-8")
    except OSError:
        return False, None, None
    d = SHA_DECLARED_RE.search(raw)
    f = SHA_FETCHED_RE.search(raw)
    declared = d.group(1).lower() if d else None
    fetched = f.group(1).lower() if f else None
    if declared and fetched and declared != fetched:
        return True, declared, fetched
    return False, declared, fetched


def best_window(quote_words: list[str], archive_words: list[str]):
    L = len(quote_words)
    if L == 0 or not archive_words:
        return None, 0.0
    best = None
    best_score = 0.0
    for start in range(len(archive_words)):
        end = min(start + L, len(archive_words))
        window = archive_words[start:end]
        if len(window) < max(2, L // 2):
            continue
        matches = sum(1 for a, b in zip(quote_words, window) if a == b)
        score = matches / max(len(quote_words), len(window))
        if score > best_score:
            best_score = score
            best = (start, end, window, matches)
    return best, best_score


def classify(quote: str, archive: str):
    """Return (group, archive_snippet)."""
    nq = normalise(quote)
    na = normalise(archive)
    if nq in na:
        return "G1", nq
    nq2 = words_only(quote)
    na2 = words_only(archive)
    if nq2 in na2:
        return "G2", nq2
    qw = nq2.split()
    aw = na2.split()
    best, score = best_window(qw, aw)
    if best is None or score < 0.5:
        return "G4", ""
    _start, _end, window, _matches = best
    return "G3", " ".join(window)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text-dir", default=".verify/text",
                        help="directory holding <key>.txt archive texts")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--report", default="docs/reports/quote-fidelity.md",
                        help="where to write the markdown report")
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if any G4 citation is found")
    args = parser.parse_args(argv)

    root = Path(args.root)
    text_dir = (root / args.text_dir).resolve() if not Path(args.text_dir).is_absolute() else Path(args.text_dir)
    os.chdir(root)

    results = []  # list of dicts: file, line, key, quote, group, snippet
    not_available = []
    changed_sources = {}  # key -> (declared, fetched)

    for path in sorted(Path(".").glob("corpus/*.md")):
        text = path.read_text(encoding="utf-8")
        text = FRONTMATTER_RE.sub("", text, count=1)
        for line_no, line in enumerate(text.splitlines(), 1):
            for m in CITATION_QUOTE_RE.finditer(line):
                quote = m.group(1)
                km = KEY_RE.match(m.group(0))
                key = km.group(1) if km else None
                if not key:
                    continue
                tp = text_path(key, text_dir)
                if tp is None:
                    not_available.append({
                        "file": str(path), "line": line_no, "key": key,
                        "quote": quote,
                    })
                    continue
                changed, declared, fetched = source_change_status(tp)
                if changed and key not in changed_sources:
                    changed_sources[key] = (declared, fetched)
                raw_archive = tp.read_text(encoding="utf-8")
                # Only the content section counts: everything before the
                # "===== CONTENT =====" marker is service metadata (header,
                # tab lists, fingerprints, notes) and must never be searched.
                if "===== CONTENT =====" in raw_archive:
                    archive = raw_archive.split("===== CONTENT =====", 1)[1]
                else:
                    archive = raw_archive
                group, snippet = classify(quote, archive)
                results.append({
                    "file": str(path), "line": line_no, "key": key,
                    "quote": quote, "group": group, "snippet": snippet,
                })

    counts = {"G1": 0, "G2": 0, "G3": 0, "G4": 0}
    for r in results:
        counts[r["group"]] += 1

    # Write report
    report_path = Path(args.report)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    lines = []
    lines.append("# Quote fidelity report")
    lines.append("")
    lines.append("Method: for every citation whose locator contains a quoted phrase, the "
                 "quoted phrase is searched in the held archive text of its source "
                 "(`.verify/text/<key>.txt`), with normalisation (lower case, "
                 "apostrophes and hyphens unified, whitespace collapsed). Each "
                 "citation is classified into one of four groups.")
    lines.append("")
    lines.append("## Counts")
    lines.append("")
    lines.append("| Group | Count | Meaning |")
    lines.append("|---|---|---|")
    lines.append(f"| G1 | {counts['G1']} | identical to the archive text after normalisation |")
    lines.append(f"| G2 | {counts['G2']} | identical except punctuation or spacing |")
    lines.append(f"| G3 | {counts['G3']} | differs in one or more words |")
    lines.append(f"| G4 | {counts['G4']} | not found in the archive text |")
    lines.append(f"| (not available) | {len(not_available)} | source has no held archive text |")
    lines.append("")
    lines.append(f"Checkable citations: {len(results)}; not available: {len(not_available)}; "
                 f"total quoted citations: {len(results) + len(not_available)}.")
    lines.append("")

    if any(r["group"] == "G3" for r in results):
        lines.append("## G3 - differs in some words (both versions)")
        lines.append("")
        for r in results:
            if r["group"] != "G3":
                continue
            lines.append(f"- `{r['file']}:{r['line']}` - source `{r['key']}`")
            lines.append(f"  - quote:   `{r['quote']}`")
            lines.append(f"  - archive: `{r['snippet']}`")
        lines.append("")

    if any(r["group"] == "G4" for r in results):
        lines.append("## G4 - not found in the archive text")
        lines.append("")
        for r in results:
            if r["group"] != "G4":
                continue
            lines.append(f"- `{r['file']}:{r['line']}` - source `{r['key']}` - quote: `{r['quote']}`")
        lines.append("")

    if changed_sources:
        lines.append("## Sources changed (fingerprint mismatch)")
        lines.append("")
        lines.append("A source is listed here when its archive text records both a "
                     "declared fingerprint and a freshly fetched fingerprint that "
                     "differ: the source page changed since the citation was "
                     "written. Citations that rest on that source are listed so "
                     "the change can be reviewed; they are not failed on this "
                     "ground alone.")
        lines.append("")
        for key in sorted(changed_sources):
            declared, fetched = changed_sources[key]
            lines.append(f"- source `{key}`: declared `{declared}` != fetched `{fetched}`")
            for r in results:
                if r["key"] != key:
                    continue
                lines.append(f"  - `{r['file']}:{r['line']}` - quote: `{r['quote']}` "
                             f"(group {r['group']})")
        lines.append("")

    if not_available:
        lines.append("## Not available (no held archive text)")
        lines.append("")
        for na in not_available:
            lines.append(f"- `{na['file']}:{na['line']}` - source `{na['key']}` - quote: `{na['quote']}`")
        lines.append("")

    report_path.write_text("\n".join(lines), encoding="utf-8")

    # Console summary
    print(f"Quote fidelity: G1={counts['G1']} G2={counts['G2']} "
          f"G3={counts['G3']} G4={counts['G4']} not_available={len(not_available)} "
          f"changed_sources={len(changed_sources)}")
    if changed_sources:
        print("Sources changed (fingerprint mismatch):")
        for key in sorted(changed_sources):
            declared, fetched = changed_sources[key]
            print(f"  {key}: {declared} != {fetched}")
    if counts["G4"] > 0:
        print("G4 citations (not found):")
        for r in results:
            if r["group"] == "G4":
                print(f"  {r['file']}:{r['line']}  {r['key']}  {r['quote']!r}")

    if args.check and counts["G4"] > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()