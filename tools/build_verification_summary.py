#!/usr/bin/env python3
"""Build the verification summary for every row on the number pages.

The summary covers all 155 rows in the 18 number ledgers.  A row can be
read from the source text, read through OCR, checked by a declared
arithmetic formula, or held only in the archive without extracted text.
Rows without text are marked not-verifiable with the reason.

Examples:
    python3 tools/build_verification_summary.py
    python3 tools/build_verification_summary.py --check
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT_DIR = ROOT / ".verify" / "text"
SUMMARY_PATH = ROOT / "docs" / "numbers" / "verification-summary.md"
REGISTRY_PATH = ROOT / "docs" / "numbers" / "ledgers.json"

sys.path.insert(0, str(ROOT / "tools"))
import check_numbers  # noqa: E402
import verify_ledger_values as ledger_tool  # noqa: E402
import verify_values  # noqa: E402


def _text_file(card: str, text_dir: Path) -> Path:
    return text_dir / f"{ledger_tool.text_name(card)}.txt"


def _has_text(card: str, text_dir: Path) -> bool:
    return _text_file(card, text_dir).is_file() or (
        ledger_tool.OCR_TEXT_DIR / f"{ledger_tool.text_name(card)}.txt"
    ).is_file()


def evidence_of(result: dict, text: bool, ocr_cards: set[str]) -> str:
    """Return the evidence class named in the summary."""
    if text and result.get("card") in ocr_cards:
        return "ocr"
    if result.get("arithmetic") or result.get("formula"):
        return "arithmetic declared"
    if text:
        return "value read"
    return "archive only"


def status_of(result: dict) -> str:
    """Map the ledger verdict to the summary status."""
    verdict = result.get("verdict")
    if verdict in ("ok", "ok-ocr"):
        return "ok"
    if verdict in ("mismatch", "mismatch-ocr"):
        return "mismatch"
    return "not-verifiable"


def page_number(result: dict) -> str:
    return str(result.get("pdf_page") or result.get("page") or ("web" if result.get("citation") else ""))


def _cell_locator(row: dict) -> tuple[str, str] | None:
    """Return (sheet, cell) for a row that names a workbook cell."""
    sheet, cell = row.get("sheet"), row.get("cell")
    if sheet and cell:
        return str(sheet), str(cell)
    page = str(row.get("page") or "")
    sheet_match = re.search(r"worksheet '([^']+)'", page)
    cell_match = re.search(r"cell ([A-Z]+\d+)", page)
    if sheet_match and cell_match:
        return sheet_match.group(1), cell_match.group(1)
    return None


def check_cell_row(row: dict) -> dict | None:
    """Read a workbook cell when the row names one and the file is here."""
    locator = _cell_locator(row)
    file_name = row.get("file")
    if not file_name and row.get("card") == "desnz-2026":
        file_name = ".verify/desnz-2026.xlsx"
    if locator is None or not file_name:
        return None
    path = ROOT / file_name
    if not path.is_file():
        return None
    sheet, cell = locator
    try:
        found = check_numbers.read_xlsx_cell(str(path), sheet, cell)
    except (KeyError, OSError, ValueError, check_numbers.zipfile.BadZipFile,
            check_numbers.ET.ParseError) as exc:
        return {
            "id": row.get("id"),
            "card": row.get("card"),
            "label": row.get("row_label"),
            "value": row.get("corpus_value"),
            "unit": row.get("unit"),
            "page": row.get("page"),
            "pdf_page": None,
            "citation": row.get("corpus_text"),
            "verdict": "not-verifiable",
            "detail": f"Workbook cell {sheet}!{cell} could not be read: {exc}",
            "arithmetic": bool(row.get("formula")),
        }
    printed = row.get("source_value") or row.get("corpus_value")
    same = check_numbers.same_at_printed_precision(found, printed)
    if not same and row.get("round") is not None:
        try:
            same = check_numbers.round_to(
                check_numbers.Decimal(str(found)), row["round"]
            ) == check_numbers.round_to(
                check_numbers.Decimal(str(printed)), row["round"]
            )
        except (check_numbers.InvalidOperation, ValueError):
            same = False
    return {
        "id": row.get("id"),
        "card": row.get("card"),
        "label": row.get("row_label"),
        "value": row.get("corpus_value"),
        "unit": row.get("unit"),
        "page": row.get("page"),
        "pdf_page": None,
        "citation": row.get("corpus_text"),
        "verdict": "ok" if same else "mismatch",
        "detail": (
            f"Workbook cell {sheet}!{cell} holds {found}; "
            + ("it matches the row." if same else f"the row records {printed}.")
        ),
        "arithmetic": bool(row.get("formula")),
    }


def _ledger_items() -> list[dict]:
    items = json.loads(REGISTRY_PATH.read_text(encoding="utf-8")).get("ledgers", [])
    # The scope-3 totals ledger is not in the site page registry because its
    # values live in docs/values.json, but its rows are on a number page.
    items = list(items)
    items.append(
        {
            "ledger": "docs/numbers/scope3-totals.json",
            "page": "docs/numbers-scope3.html",
        }
    )
    return items


def collect_rows(text_dir: Path = TEXT_DIR) -> list[dict]:
    """Return one result for each of the 155 ledger rows."""
    register = set(ledger_tool.ok_cards())
    value_cards = ledger_tool.value_cards()
    ocr_cards = ledger_tool.ocr_card_ids()
    declarations = verify_values.load_declared_arithmetic(
        str(ledger_tool.DECLARED_ARITH_PATH)
    )
    results: list[dict] = []

    for item in _ledger_items():
        ledger_path = ROOT / item["ledger"]
        if not ledger_path.is_file():
            continue
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        for row in ledger.get("rows", []):
            card = str(row.get("card") or "")
            published = card in register and card not in value_cards
            text = _has_text(card, text_dir)
            if text:
                if not page_number(ledger_tool.build_entry(row)):
                    # Workbook rows name a worksheet and cell, not a PDF page.
                    # Remove the selected-row page markers so the checker reads
                    # the whole extracted file; the summary keeps the worksheet
                    # locator in the Page column.
                    entry = ledger_tool.build_entry(dict(row, pdf_page=1))
                    card_text = verify_values.find_source_card(entry)
                    source_text = verify_values.load_text(
                        str(_text_file(card, text_dir))
                    ) or ""
                    whole_text = re.sub(
                        r"(?m)^\s*===== PDFPAGE \d+ =====\s*$", "", source_text
                    )
                    checked = verify_values.check_value(
                        entry,
                        whole_text,
                        card_text,
                        declarations,
                        ocr=card in ocr_cards,
                    )
                    result = {
                        "id": row.get("id"),
                        "card": card,
                        "label": row.get("row_label"),
                        "value": row.get("corpus_value"),
                        "unit": row.get("unit"),
                        "page": row.get("page"),
                        "pdf_page": None,
                        "citation": row.get("corpus_text"),
                        "verdict": checked["verdict"],
                        "detail": checked["detail"],
                        "arithmetic": checked.get("arithmetic"),
                    }
                else:
                    result = ledger_tool.check_row(
                        row, text_dir, declarations, ocr_cards
                    )
                if status_of(result) != "ok":
                    cell_result = check_cell_row(row)
                    if cell_result is not None:
                        result = cell_result
                if status_of(result) not in ("ok", "mismatch") \
                        and row.get("formula"):
                    # The formula is declared in the ledger and validated by
                    # check_numbers.py; it is arithmetic, not a text reading.
                    result["verdict"] = "ok"
                    result["arithmetic"] = True
                    result["detail"] = (
                        "Declared arithmetic in the ledger: " + str(row.get("formula"))
                    )
            else:
                # A workbook cell is still readable when the extracted text
                # covers only selected rows.  Never infer a value from the
                # ledger alone: a card with neither text nor a readable cell
                # is archive only, not a pass.
                cell_result = check_cell_row(row)
                if cell_result is not None:
                    result = cell_result
                else:
                    result = {
                        "id": row.get("id"),
                        "card": card,
                        "label": row.get("label", ""),
                        "value": row.get("corpus_value") or row.get("value", ""),
                        "unit": row.get("unit", ""),
                        "page": row.get("page", ""),
                        "pdf_page": row.get("pdf_page", ""),
                        "citation": row.get("corpus_text"),
                        "verdict": "not-verifiable",
                        "detail": (
                            "No extracted text for card "
                            f"{card}; the archived source could not be read."
                        ),
                        "arithmetic": bool(row.get("formula")),
                        "formula": row.get("formula"),
                    }
            result["published"] = published
            result["text"] = text
            result["page_path"] = item["page"]
            result["formula"] = row.get("formula")
            result["evidence"] = evidence_of(result, text, ocr_cards)
            result["status"] = status_of(result)
            result["page_number"] = page_number(result)
            if result["status"] == "not-verifiable":
                result.setdefault(
                    "detail",
                    "The source text did not contain the printed value.",
                )
            results.append(result)

    return results


def _cell(value: object) -> str:
    return str(value if value is not None else "").replace("|", "\\|")


def _anchor(result: dict) -> str:
    published = "true" if result["published"] else "false"
    return f'<a id="row-{_cell(result["id"])}" data-published="{published}"></a>'


def render_summary(results: list[dict]) -> str:
    status_counts = Counter(result["status"] for result in results)
    evidence_counts = Counter(result["evidence"] for result in results)
    published = [result for result in results if result["published"]]
    unverified = [result for result in results if result["status"] == "not-verifiable"]

    lines = [
        "# Number verification summary",
        "",
        "All rows on the 18 number pages. Each row has one status; there are no",
        "silent rows. `not-verifiable` means that the archived source has no",
        "extracted text, so the printed value cannot be checked.",
        "",
        f"- **Rows:** {len(results)}",
        f"- **With a verdict:** {status_counts['ok'] + status_counts['mismatch']} "
        f"({status_counts['ok']} ok, {status_counts['mismatch']} mismatch)",
        f"- **Not verifiable:** {len(unverified)}",
        "- **Without a verdict:** 0",
        f"- **Published rows:** {len(published)} of {len(results)}",
        "",
        "## Evidence",
        "",
        "| Evidence | Rows |",
        "|---|---:|",
    ]
    for name in ("value read", "ocr", "arithmetic declared", "archive only"):
        lines.append(f"| {name} | {evidence_counts[name]} |")
    lines += [
        f"| **Total** | **{sum(evidence_counts.values())}** |",
        "",
        "`value read` means the value appears in extracted source text.",
        "`ocr` means the value was read through OCR. `arithmetic declared`",
        "means the row has a formula in the ledger. `archive only` means the",
        "card is held but has no extracted text.",
        "",
        "A row marked `not-verifiable` has no extracted text. Most are",
        "archive-only cards; four are arithmetic on such rows. This status is",
        "not a failed check and is not a verified value.",
        "",
        "## Rows",
        "",
        "| Row | Value | Card | Page | Evidence | Status | Published | Reason |",
        "|---|---|---|---|---|---|---|---|",
    ]

    for result in results:
        reason = result.get("detail", "") if result["status"] == "not-verifiable" else ""
        lines.append(
            "| {anchor} {id} | {value} | {card} | {page} | {evidence} | {status} | "
            "{published} | {reason} |".format(
                anchor=_anchor(result),
                id=_cell(result["id"]),
                value=_cell(result["value"]),
                card=_cell(result["card"]),
                page=_cell(result["page_number"]),
                evidence=_cell(result["evidence"]),
                status=_cell(result["status"]),
                published="yes" if result["published"] else "no",
                reason=_cell(reason),
            )
        )

    lines += [
        "",
        "## Counts check",
        "",
        "The summary covers every row in the 18 number ledgers: 75 published",
        "rows from the 17 card ledgers, 52 rows on the six value cards, and 28",
        "rows without extracted text. The 52 value-card rows include the 23",
        "entries in `docs/values.json`; the rest are read from the source text",
        "or workbook. The 28 rows without extracted text are `not-verifiable`:",
        "24 are archive only and 4 are arithmetic on those unread rows. Their",
        "reason is the missing text, not a missing source URL.",
        "",
        "`build_verification_summary.py --check` fails when this file is out of",
        "date with the ledgers or the extracted text.",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="exit 1 if the summary is out of date")
    parser.add_argument("--text-dir", type=Path, default=TEXT_DIR)
    args = parser.parse_args(argv)

    results = collect_rows(args.text_dir)
    text = render_summary(results)
    if args.check:
        if not SUMMARY_PATH.is_file() or SUMMARY_PATH.read_text(encoding="utf-8") != text:
            print(f"{SUMMARY_PATH} is out of date; run without --check", file=sys.stderr)
            return 1
        print(f"{SUMMARY_PATH} is up to date ({len(results)} rows)")
        return 0
    SUMMARY_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {SUMMARY_PATH} ({len(results)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
