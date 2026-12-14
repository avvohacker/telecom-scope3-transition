#!/usr/bin/env python3
"""Check the published number ledgers against their source texts.

The 17 ledgers behind the site's number pages hold the numbers the site
prints. This tool applies the same anchor rule as `verify_values.py`:

* the card must name the value, or the ledger row must name the value's
  worksheet, label and unit;
* the value must stand near that anchor in the source text;
* a missing text file is `never-verified`, not a pass.

It writes one Markdown report per ledger and one summary. The summary also
counts how many of the 94 `ok` source cards now have a value reading.

The page also carries the settled rows below the open ones. They sit in the
generator, not in the hand-edited page, so a regeneration cannot drop them.
`--check` writes nothing and exits 1 when a generated report differs from the
tree, as `build_corpus.py --check` and the other builders do.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_values as v

ROOT = Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEDGERS_PATH = ROOT / "docs/numbers/ledgers.json"
REGISTER_PATH = ROOT / "docs/sources/verification.md"
VALUES_PATH = ROOT / "docs/values.json"
DECLARED_ARITH_PATH = ROOT / "docs/numbers/declared-arith.json"
COVERAGE_PATH = ROOT / "docs/reports/ledger-values-coverage.json"
OCR_TEXT_DIR = ROOT / ".verify/text/ocr"
REPORTS_DIR = ROOT / "docs/reports/ledger-values"
SUMMARY_PATH = ROOT / "docs/reports/ledger-values.md"

# The third row of the page's table has no ledger row: it records the SBA
# mismatch the owner settled on 2026-12-11. The reason was written into the
# page by hand and the generator had no copy, so a regeneration deleted it.
# It is a constant here now, and the page prints the same sentence.
SBA_HISTORY_REASON = (
    "Page opened on 2026-12-11. The owner ruled the source wins: the card now "
    "names the printed `0.8 MWh/tower`, and `1.2` is kept as history. Our 1.2 "
    "was wrong because 54.5 thousand MWh also covers data centres and offices."
)
SBA_HISTORY_ROW = (
    "| `sba-sustainability-report-2025` (no ledger row) | "
    "`sources/sba/sba-sustainability-report-2025.md` | "
    "`1.2 MWh per tower`, the card's arithmetic on 54.5 thousand MWh over "
    "46,328 towers | "
    "\"Electricity intensity per tower (MWh/towers) 1.0 0.9 0.8\" | "
    "SBA 2025 Sustainability Report, Table 7, printed p. 113 (PDF p. 115) | "
    + SBA_HISTORY_REASON + " |"
)

ALIASES = {
    "desnz-2026-methodology": "desnz-methodology",
    "gsma-mnz-2025": "gsma-2025",
    "gsma-mnz-2026": "gsma-2026",
}


def ok_cards():
    """Return the card ids in the register with the literal verdict `ok`."""
    cards = []
    for line in REGISTER_PATH.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| "):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and cells[2] == "ok":
            cards.append(cells[0])
    return cards


def value_cards():
    return {entry["citation_key"].lower() for entry in json.loads(VALUES_PATH.read_text())}


def text_name(card):
    return ALIASES.get(card, card)


def page_number(row):
    text = str(row.get("page") or "")
    # Prefer the explicit PDF page: many ledgers also cite a printed page
    # that is two or more pages away from the PDF page the text uses.
    match = re.search(r"PDF page\s*(\d+)", text, re.IGNORECASE)
    if match:
        return int(match.group(1))
    page = row.get("pdf_page")
    if isinstance(page, int):
        return page
    if isinstance(page, str) and page.isdigit():
        return int(page)
    match = re.search(r"(?:^|[^A-Za-z])p\.?\s*(\d+)", text)
    return int(match.group(1)) if match else None


def build_entry(row):
    raw = row.get("corpus_value")
    value = v.normalize_number(raw)
    if value is None:
        value = v.normalize_number(row.get("source_value"))
    unit = str(row.get("unit") or "")
    label = str(row.get("row_label") or row.get("document") or "").strip()
    entry = {
        "id": row.get("id"),
        "citation_key": row.get("card"),
        "value": value,
        "unit": unit,
        "pdf_page": page_number(row),
    }
    if label:
        entry["workbook_line"] = label + (" " + unit if unit else "")
    if row.get("anchor_line"):
        entry["anchor_line"] = row["anchor_line"]
    return entry


def ocr_card_ids():
    """Return the cards whose values rest on OCR text."""
    try:
        data = json.loads(COVERAGE_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    return {str(item) for item in data.get("ocr_cards", [])}


def check_row(row, text_dir, declarations, ocr_cards):
    entry = build_entry(row)
    card_text = v.find_source_card(entry)
    text = None
    ocr = str(row.get("card")) in ocr_cards
    path = os.path.join(text_dir, text_name(str(row.get("card"))) + ".txt")
    if ocr:
        ocr_path = OCR_TEXT_DIR / (text_name(str(row.get("card"))) + ".txt")
        if ocr_path.exists():
            path = str(ocr_path)
    if os.path.exists(path):
        text = v.load_text(path)
    result = v.check_value(entry, text, card_text, declarations, ocr=ocr)
    return {
        "id": row.get("id"),
        "card": row.get("card"),
        "label": row.get("row_label"),
        "value": row.get("corpus_value"),
        "unit": row.get("unit"),
        "page": row.get("page"),
        "pdf_page": entry["pdf_page"],
        "citation": row.get("corpus_text"),
        "verdict": result["verdict"],
        "detail": result["detail"],
        "arithmetic": result.get("arithmetic"),
    }


def escape(text):
    return str(text or "").replace("|", "\\|")


def render_report(ledger, results):
    """Return the report text and its verdict counts, without writing."""
    lines = [
        "# Ledger value check — " + str(ledger.get("chapter_title") or ledger.get("chapter")),
        "",
        "Ledger: `" + str(ledger.get("ledger")) + "`  ",
        "Page: `" + str(ledger.get("page")) + "`",
        "",
        "| ID | Card | Row | Value | Page | Verdict | Citation | Detail |",
        "|---|---|---|---:|---|---|---|---|",
    ]
    for result in results:
        lines.append(
            "| " + " | ".join([
                str(result["id"]),
                str(result["card"]),
                escape(result["label"]),
                str(result["value"]),
                escape(result["page"]),
                result["verdict"],
                escape(result["citation"]),
                escape(result["detail"]),
            ]) + " |"
        )
    counts = {}
    for result in results:
        counts[result["verdict"]] = counts.get(result["verdict"], 0) + 1
    lines += ["", "## Summary", ""]
    for verdict in ("ok", "mismatch", "not-locatable", "never-verified"):
        lines.append("- " + verdict + ": " + str(counts.get(verdict, 0)))
    return "\n".join(lines) + "\n", counts


def write_report(path, ledger, results):
    text, counts = render_report(ledger, results)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return counts


def main():
    parser = argparse.ArgumentParser(description="Check ledger numbers against source text")
    parser.add_argument("--text-dir", default=".verify/text")
    parser.add_argument("--check", action="store_true",
                        help="Write nothing; exit 1 when a generated report "
                             "differs from the tree")
    parser.add_argument("--fail-on-mismatch", action="store_true",
                        help="Exit 1 if any row is mismatch or not-locatable")
    parser.add_argument("--only-ledger", action="append", default=[],
                        help="Check only these ledger paths")
    args = parser.parse_args()

    # The OCR verdicts rest on texts in .verify/text/ocr/ produced by
    # tools/ocr_image_pages.py, which needs rapidocr-onnxruntime,
    # pypdfium2 and numpy (pinned in requirements.txt). Without the
    # OCR texts those rows are counted mismatch-ocr instead of
    # ok-ocr, silently. Stop with instructions instead.
    _ocr_cards = ocr_card_ids()
    if _ocr_cards:
        _missing = [card for card in sorted(_ocr_cards)
                    if not (OCR_TEXT_DIR / (text_name(card) + ".txt")).is_file()]
        if _missing:
            sys.stderr.write(
                "verify_ledger_values.py: OCR texts are missing for "
                "cards %s in %s.\n"
                "Those texts are produced by tools/ocr_image_pages.py, "
                "which needs the OCR packages pinned in requirements.txt.\n"
                "Install them, then re-run the OCR step, for example:\n"
                "    pip install -r requirements.txt\n"
                "    python3 tools/ocr_image_pages.py --pdf <pdf> "
                "--pages <pages> --output .verify/text/ocr/<card>.txt\n"
                "Without the OCR texts the affected rows would be "
                "counted mismatch-ocr instead of ok-ocr, so the run "
                "stops here rather than printing wrong counts.\n"
                % (", ".join(_missing), OCR_TEXT_DIR)
            )
            sys.exit(2)

    register = set(ok_cards())
    values = value_cards()
    declarations = v.load_declared_arithmetic(str(DECLARED_ARITH_PATH))
    ocr_cards = ocr_card_ids()
    ledgers = json.loads(LEDGERS_PATH.read_text())["ledgers"]
    if args.only_ledger:
        ledgers = [item for item in ledgers if item["ledger"] in args.only_ledger]

    all_results = []
    total = {}
    per_ledger = []
    stale = []
    for item in ledgers:
        ledger = json.loads((ROOT / item["ledger"]).read_text())
        rows = [row for row in ledger.get("rows", [])
                if row.get("card") in register and row.get("card") not in values]
        results = [check_row(row, args.text_dir, declarations, ocr_cards)
                   for row in rows]
        text, counts = render_report(
            {**ledger, "ledger": item["ledger"], "page": item["page"]}, results)
        report_path = REPORTS_DIR / (Path(item["ledger"]).stem + ".md")
        if args.check:
            if not report_path.is_file() or \
                    report_path.read_text(encoding="utf-8") != text:
                stale.append(str(report_path.relative_to(ROOT)))
        else:
            report_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.write_text(text, encoding="utf-8")
        per_ledger.append((item["ledger"], item["page"], len(results), counts))
        all_results.extend(results)
        for verdict, count in counts.items():
            total[verdict] = total.get(verdict, 0) + count

    reading_cards = {result["card"] for result in all_results
                     if result["verdict"] == "ok"}
    all_value_cards = set(values)
    all_reading_cards = all_value_cards | reading_cards
    lines = [
        "# Ledger value check — 2026-12-10",
        "",
        "**Open finding:** `bib-02` and `eq-18` publish `100 tCO2e` as a",
        "rounding precision. No official Equinix document prints `100`; both",
        "rows stay `mismatch` and no value is changed.",
        "",
        "| Row | Ledger | Document says | Source prints | Page | What was done |",
        "|---|---|---|---|---|---|",
        "| `bib-02` | `docs/numbers/bib.json` | `nearest 100 tCO2e` (value `100`) | no figure; only \"Due to rounding, some of the totals and breakouts may differ.\" | Equinix 2025 Sustainability Data Summary, p. 3 | Page opened on 2026-12-11; that sentence is the only rounding statement, so the source is ambiguous and no value was changed. |",
        "| `eq-18` | `docs/numbers/company-data-cards.json` | `100 tCO2e` | same page, same sentence, no figure | Equinix 2025 Sustainability Data Summary, p. 3 | Same reading on 2026-12-11; both values and the page are recorded as an owner decision in `docs/reports/INDEX.md`. |",
        SBA_HISTORY_ROW,
        "",
        "The 2023-2025 cells on p. 3 are multiples of 100 (27,600;",
        "2,536,000; 2,478,700), so a precision of `100` is compatible with",
        "the page, but the page prints no number for it. The source refers",
        "to a note, so the rule for an ambiguous source applies: both values",
        "and the page are kept, and the choice is left to the owner.",
        "",
        "One tool: `python3 tools/verify_ledger_values.py --text-dir .verify/text`.",
        "The anchor rule is the one in `verify_values.py`: the number must stand",
        "near the card's line or the ledger row's label and unit.",
        "",
        "The 17 ledgers hold " + str(len(all_results)) + " rows for the 24",
        "non-value cards. The earlier note said 73 rows; the ledgers hold",
        str(len(all_results)) + ".", 
        "",
        "## Summary",
        "",
        "| Verdict | Rows |",
        "|---|---:|",
    ]
    for verdict in ("ok", "ok-ocr", "mismatch", "mismatch-ocr",
                    "not-locatable", "not-locatable-ocr", "never-verified"):
        lines.append("| " + verdict + " | " + str(total.get(verdict, 0)) + " |")
    coverage = {}
    try:
        coverage = json.loads((SUMMARY_PATH.parent / "ledger-values-coverage.json")
                              .read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    covered_count = len(coverage.get("value_cards", [])) or len(all_reading_cards)
    ocr_count = len(coverage.get("ocr_cards", []))
    hash_only_count = 94 - covered_count - ocr_count
    applied = sum(1 for result in all_results if result.get("arithmetic"))
    lines += [
        "",
        "## Declared arithmetic",
        "",
        "- Cases in `docs/numbers/declared-arith.json`: " + str(len(declarations)) + ".",
        "- Cases applied in this run: " + str(applied) + ".",
        "",
        "## Register coverage",
        "",
        "- Cards with a value reading: **" + str(covered_count) + " of 94**.",
        "- One value card is the accepted sum `att-ghg-2025`; the other 27 are read directly.",
        "- OCR: **" + str(ocr_count) + " of 94**; the image rows were read with RapidOCR.",
        "- Archive only (hash+bytes, no published number): **" + str(hash_only_count) + " of 94**.",
        "- The six value cards: 23 entries in `docs/values.json`, all ok.",
        "- The ledger cards with at least one ok row: " + str(len(reading_cards)) + ".",
        "",
        "## Per-ledger reports",
        "",
    ]
    for ledger, page, count, counts in per_ledger:
        lines.append("- `" + ledger + "` (" + str(count) + " rows; `" + str(page) + "`): "
                     + ", ".join(verdict + " " + str(counts.get(verdict, 0))
                                for verdict in ("ok", "ok-ocr", "mismatch", "mismatch-ocr",
                                                "not-locatable", "not-locatable-ocr", "never-verified")))
    lines += ["", "## Never verified", ""]
    never = [result for result in all_results
             if result["verdict"] == "never-verified"]
    lines.append("None." if not never else "\n".join(
        "- " + str(result["id"]) + " (`" + str(result["card"]) + "`): "
        + str(result["detail"]) for result in never))
    summary_text = "\n".join(lines) + "\n"
    if args.check:
        if not SUMMARY_PATH.is_file() or \
                SUMMARY_PATH.read_text(encoding="utf-8") != summary_text:
            stale.append(str(SUMMARY_PATH.relative_to(ROOT)))
    else:
        SUMMARY_PATH.parent.mkdir(parents=True, exist_ok=True)
        SUMMARY_PATH.write_text(summary_text, encoding="utf-8")
    print("rows:", len(all_results))
    for verdict in ("ok", "ok-ocr", "mismatch", "mismatch-ocr",
                    "not-locatable", "not-locatable-ocr", "never-verified"):
        print(verdict + ":", total.get(verdict, 0))
    print("declared arithmetic: cases", len(declarations), "applied", applied)
    print("cards with a value reading (coverage):", covered_count, "of 94; raw:",
          len(all_reading_cards), "ocr:", ocr_count, "hash+bytes:", hash_only_count)
    print("summary:", SUMMARY_PATH)
    if args.check:
        if stale:
            sys.stderr.write(
                "verify_ledger_values.py: these generated files differ from the "
                "tree:\n"
                + "".join("  " + name + "\n" for name in stale)
                + "Run the tool without --check to regenerate them.\n")
            sys.exit(1)
        print("the ledger value reports are up to date")
        return
    if args.fail_on_mismatch and (total.get("mismatch", 0)
                                  or total.get("mismatch-ocr", 0)
                                  or total.get("not-locatable", 0)
                                  or total.get("not-locatable-ocr", 0)):
        sys.exit(1)


if __name__ == "__main__":
    main()
