#!/usr/bin/env python3
"""Check page and section locators in citation locators against held archive text.

For every citation in the corpus whose locator declares a page or a section,
the locator is compared with the archive text held for that source under
`.verify/text/`. Each citation is classified into one of three groups:

  plausible        page (if given) is within the document and the archive text
                   covers that page; any cited section/quoted name is present
  out_of_range     cited page is higher than the number of pages in the document
  implausible      page exists but has no extracted text, or the cited section/
                   quoted name does not appear in the archive text

Out of range is the only failing class; plausible and implausible never fail.
Implausible is a number to watch. Citations whose source has no held archive
text are reported separately and do not fail.

Usage:
    python3 tools/check_locator_plausibility.py
    python3 tools/check_locator_plausibility.py --text-dir .verify/text
    python3 tools/check_locator_plausibility.py --report docs/reports/locator-plausibility.md
    python3 tools/check_locator_plausibility.py --check   # exit 1 on any out-of-range
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.S)
CITATION_QUOTE_RE = re.compile(r'\[[^\]]*?"([^"]{3,})"[^\]]*\]')
KEY_RE = re.compile(r"\[\s*([A-Z][A-Z0-9-]+)")
PAGE_RE = re.compile(r"p\.?\s*(\d+)")
PP_RE = re.compile(r"pp\.?\s*(\d+)\s*[-\u2013]\s*(\d+)")
PAGE_WORD_RE = re.compile(r"page\s+(\d+)", re.I)
SECTION_RE = re.compile(r"\u00a7\s*([\d.]+)")
PAGE_MARKER_RE = re.compile(r"===== (?:PDF)?PAGE\s+(\d+)\s*=====")

ALIASES = {
    "desnz-2026-methodology": "desnz-methodology",
    "gsma-mnz-2024": "gsma-2024",
    "gsma-mnz-2025": "gsma-2025",
    "gsma-mnz-2026": "gsma-2026",
}


def text_path(key: str, text_dir: Path) -> Path | None:
    slug = ALIASES.get(key.lower(), key.lower())
    candidate = text_dir / (slug + ".txt")
    return candidate if candidate.is_file() else None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text-dir", default=".verify/text")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--report", default="docs/reports/locator-plausibility.md")
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if any out-of-range locator is found")
    args = parser.parse_args(argv)

    root = Path(args.root)
    text_dir = (root / args.text_dir).resolve() if not Path(args.text_dir).is_absolute() else Path(args.text_dir)
    os.chdir(root)

    plausible = []
    out_of_range = []
    implausible = []
    not_available = []

    for path in sorted(Path(".").glob("corpus/*.md")):
        text = path.read_text(encoding="utf-8")
        text = FRONTMATTER_RE.sub("", text, count=1)
        for line_no, line in enumerate(text.splitlines(), 1):
            for m in CITATION_QUOTE_RE.finditer(line):
                bracket = m.group(0)
                km = KEY_RE.match(bracket)
                key = km.group(1) if km else None
                if not key:
                    continue
                # only citations that declare a page or a section
                pp = PP_RE.search(bracket)
                ps = PAGE_RE.search(bracket)
                pw = PAGE_WORD_RE.search(bracket)
                secs = SECTION_RE.findall(bracket)
                qm = re.search(r'"([^"]+)"', bracket)
                quoted = qm.group(1) if qm else None
                cited_page = None
                if pp:
                    cited_page = int(pp.group(1))
                elif ps:
                    cited_page = int(ps.group(1))
                elif pw:
                    cited_page = int(pw.group(1))
                if cited_page is None and not secs and not quoted:
                    continue

                tp = text_path(key, text_dir)
                if tp is None:
                    not_available.append({
                        "file": str(path), "line": line_no, "key": key,
                        "page": cited_page, "sections": secs, "quoted": quoted,
                    })
                    continue

                raw = tp.read_text(encoding="utf-8")
                markers = PAGE_MARKER_RE.findall(raw)
                total_pages = len(set(int(x) for x in markers))
                pages_with = set(int(x) for x in markers)
                if "===== CONTENT =====" in raw:
                    content = raw.split("===== CONTENT =====", 1)[1]
                else:
                    content = raw

                def _normalize(s: str, strip_numbers: bool = False) -> str:
                    # lowercase; collapse all whitespace (including newlines) to
                    # one space; turn hyphens/dashes into spaces. Optionally drop
                    # a leading "3." / "5.2" / "5.2.1" title number per line,
                    # so a quoted heading matches even when the source prefixes
                    # it with a section number.
                    if strip_numbers:
                        s = "\n".join(
                            re.sub(r"^\s*\d+(?:\.\d+)*\.?\s+", "", ln)
                            for ln in s.splitlines()
                        )
                    s = s.lower()
                    s = s.replace("-", " ").replace("\u2013", " ").replace("\u2014", " ")
                    s = re.sub(r"\s+", " ", s)
                    return s.strip()

                # Full text (numbers kept) is used for section-number checks,
                # so that a cited "§5.2.2" can be found in the source.
                cn = _normalize(content, strip_numbers=False)
                # Number-stripped text is used for quoted-name checks, so that
                # a quoted heading matches even with a leading section number.
                cn_stripped = _normalize(content, strip_numbers=True)

                section_found = True
                if secs:
                    for s in secs:
                        if _normalize(s, strip_numbers=False) not in cn:
                            section_found = False
                if quoted:
                    qn = _normalize(quoted, strip_numbers=True)
                    if qn not in cn and qn not in cn_stripped:
                        section_found = False

                record = {
                    "file": str(path), "line": line_no, "key": key,
                    "page": cited_page, "total": total_pages,
                    "sections": secs, "quoted": quoted,
                }

                if cited_page is not None and total_pages > 0:
                    if cited_page > total_pages:
                        out_of_range.append(record)
                        continue
                    if cited_page not in pages_with:
                        implausible.append((record, "page has no extracted text"))
                        continue
                    if (secs or quoted) and not section_found:
                        implausible.append((record, "section not found in text"))
                        continue
                    plausible.append(record)
                elif cited_page is not None and total_pages == 0:
                    if (secs or quoted) and not section_found:
                        implausible.append((record, "section not found (no page structure)"))
                    else:
                        plausible.append(record)
                else:
                    if (secs or quoted) and not section_found:
                        implausible.append((record, "section not found in text"))
                    else:
                        plausible.append(record)

    # Write report
    report_path = Path(args.report)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    lines = []
    lines.append("# Locator plausibility report")
    lines.append("")
    lines.append("Method: for every citation whose locator declares a page or a "
                 "section, the locator is compared with the held archive text of "
                 "its source (`.verify/text/<key>.txt`). The page count is the "
                 "number of distinct page markers in the archive text; a page is "
                 "\"covered\" when a marker exists for that page number. A cited "
                 "section or quoted name is checked against the archive text.")
    lines.append("")
    lines.append("## Counts")
    lines.append("")
    lines.append("| Group | Count | Meaning |")
    lines.append("|---|---|---|")
    lines.append(f"| plausible | {len(plausible)} | page within the document and covered by extracted text; cited section present |")
    lines.append(f"| out of range | {len(out_of_range)} | cited page higher than the number of pages in the document |")
    lines.append(f"| implausible | {len(implausible)} | page exists but has no extracted text, or cited section not found |")
    lines.append(f"| (not available) | {len(not_available)} | source has no held archive text |")
    lines.append("")
    lines.append(f"Checkable citations: {len(plausible) + len(out_of_range) + len(implausible)}; "
                 f"not available: {len(not_available)}.")

    if out_of_range:
        lines.append("")
        lines.append("## Out of range (cited page higher than real pages)")
        lines.append("")
        for r in out_of_range:
            lines.append(f"- `{r['file']}:{r['line']}` - source `{r['key']}` - "
                         f"cited page {r['page']} vs {r['total']} real pages"
                         + (f" - quoted `{r['quoted']}`" if r['quoted'] else ""))
    else:
        lines.append("")
        lines.append("## Out of range (cited page higher than real pages)")
        lines.append("")
        lines.append("None.")

    if implausible:
        lines.append("")
        lines.append("## Implausible (number to watch)")
        lines.append("")
        for rec, reason in implausible:
            lines.append(f"- `{rec['file']}:{rec['line']}` - source `{rec['key']}` - "
                         f"{reason} (cited page {rec['page']}, {rec['total']} real pages"
                         + (f", quoted `{rec['quoted']}`" if rec['quoted'] else "") + ")")

    if not_available:
        lines.append("")
        lines.append("## Not available (no held archive text)")
        lines.append("")
        for na in not_available:
            lines.append(f"- `{na['file']}:{na['line']}` - source `{na['key']}`")

    lines.append("")
    report_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"Locator plausibility: plausible={len(plausible)} "
          f"out_of_range={len(out_of_range)} implausible={len(implausible)} "
          f"not_available={len(not_available)}")

    if out_of_range:
        print("Out of range:")
        for r in out_of_range:
            print(f"  {r['file']}:{r['line']}  {r['key']}  p.{r['page']} vs {r['total']} pages")

    if args.check and out_of_range:
        sys.exit(1)


if __name__ == "__main__":
    main()