#!/usr/bin/env python3
"""Check the supporting quotations in the proposal sheet against archive text.

Each row of ``docs/reports/proposal-sheet.md`` names a source and carries a
supporting passage quoted verbatim with its page.  This tool extracts each
quoted passage and the page it names, searches the held archive text of the
cited source, and counts six outcomes:

  found at named page    the passage is on the page the row names (or in the
                         source when the row names no page)
  found on another page  the passage is in the source but on a different page
  found with different punctuation
                         the passage has the same words in the same order and
                         case, but differs from the source in punctuation;
                         both versions are shown side by side
  not found              the quoted passage is not in any held text of the
                         cited source
  source unreadable      no extractable text is held for any cited source
  passage to decide      the row is an absence claim about a source (it says
                         a source does not address or mention something), not
                         a quotation; the owner decides it

Normalisation collapses line breaks and repeated spaces only; it keeps case
and punctuation unchanged.  Exact matches are tried first.  A separate
punctuation check compares case-sensitive word sequences and reports the
different-punctuation outcome instead of accepting the quote.  A final
fallback ignores line-leading footnote marker digits in the archive
extraction.  Ellipses are accepted when the pieces around them occur in
order.  Sources
whose archive text is missing are counted as source unreadable, never as
found and never mixed with not found.  Held PDFs and XLSX workbooks with text
layers are read directly when no extracted text exists or the extracted text
omits cells (for example GHGP-ICT, ITU-L1420 and DESNZ-2026).  Rows that name
no page are counted as found when the passage occurs in the cited source.

Supported archive layouts:
  * ``===== PDFPAGE N =====`` / ``===== PAGE N =====`` markers, with the
    printed page read from the page header or footer when present;
  * printed footer page numbers only (EU documents with ELI footers and the
    IFRS S2 standard with ``© IFRS Foundation`` footers);
  * a flat text with no page structure (searched as one unnamed page).

Usage:
    python3 tools/check_proposal_quotes.py
    python3 tools/check_proposal_quotes.py --summary # counts only
    python3 tools/check_proposal_quotes.py --check   # exit 1 on any unresolved passage
"""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
import zlib
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SHEET = ROOT / "docs/reports/proposal-sheet.md"

ARCHIVE_ROOTS = (
    ROOT / ".verify/text",
    ROOT / ".verify/text/ocr",
    ROOT / ".verify/text/ocr2",
    ROOT / ".verify/lotto8/txt",
    ROOT / ".verify/lotto10/text",
)

# Sources whose held PDF has a text layer but no extracted .txt file.
PDF_FALLBACKS = {
    "ghgp-ict": ROOT / ".verify/sources/ghgp-ict.pdf",
    "itu-l1420": ROOT / ".verify/sources/itu-l1420.pdf",
}

# Workbooks whose extracted .txt omitted guidance cells still in the source.
XLSX_FALLBACKS = {
    "desnz-2026": ROOT / ".verify/desnz-2026.xlsx",
}

# A row that says a source does not address something is a proposal to decide,
# not a failed verbatim quotation.
ABSENCE_CLAIM_RE = re.compile(
    r"\bdoes not\s+(?:address|mention|require|state|include|list|cover)\b",
    re.I,
)

# Corpus key (lower case) -> archive text file stems.
TEXT_STEMS = {
    "cellnex-2025": ("cellnex-2025", "cellnex-iar-2025"),
    "csrd-2026-470": ("csrd-2026-470",),
    "desnz-2026": ("desnz-2026",),
    "desnz-2026-methodology": ("desnz-methodology",),
    "equinix-2025": ("equinix-2025",),
    "esrs-2026-1563": ("esrs-2026-1563",),
    "eu-dc-2024": ("eu-dc-2024",),
    "ghgp-corp": ("ghgp-corp",),
    "ghgp-s2": ("ghgp-s2",),
    "ghgp-s3": ("ghgp-s3",),
    "ghgp-s3-guide": ("ghgp-s3-guide",),
    "gsma-circ": ("gsma-circ",),
    "gsma-mnz-2024": ("gsma-2024",),
    "gsma-mnz-2025": ("gsma-2025",),
    "gsma-mnz-2026": ("gsma-2026",),
    "iea-energy-ai": ("iea-energy-ai",),
    # The corpus cites both the IFRS S2 standard and the June 2025 guidance
    # under IFRS-S2.  Both held texts are searched.
    "ifrs-s2": ("ifrs-guidance-2025", "ifrs-transition"),
    "ihs-2025": ("ihs-2025-sustainability-report",),
    "ghgp-ict": (),  # PDF held; read its text layer as a fallback
    "iso-iec-30134-2": (),  # metadata only, no extractable text held
    "itu-l1024": ("itu-l1024",),
    "itu-l1420": (),  # PDF held; read its text layer as a fallback
    "itu-sup57": ("itu-sup57",),
    "ngmn-esr": ("ngmn",),
    "orange-urd-2025": ("orange-urd-2025",),
    "pcaf": ("pcaf",),
    "sbti-cnzs": ("sbti-v1",),
    "telefonica-ar-2023": ("telefonica-ar-2023",),
    "tim-ar-2025": ("tim-ar-2025",),
    "tpt": ("tpt-framework",),
}

# Citation key used in the sheet -> source key with held archive text.
KEY_ALIASES = {
    "orange-2025": "orange-urd-2025",
}

KNOWN_KEYS = sorted(
    {
        "CELLNEX-2025",
        "CSRD-2026-470",
        "DESNZ-2026",
        "DESNZ-2026-METHODOLOGY",
        "EQUINIX-2025",
        "ESRS-2026-1563",
        "EU-DC-2024",
        "GHGP-CORP",
        "GHGP-ICT",
        "GHGP-S2",
        "GHGP-S3",
        "GHGP-S3-GUIDE",
        "GSMA-CIRC",
        "GSMA-MNZ-2024",
        "GSMA-MNZ-2025",
        "GSMA-MNZ-2026",
        "IEA-ENERGY-AI",
        "IFRS-S2",
        "IHS-2025",
        "ISO-IEC-30134-2",
        "ITU-L1024",
        "ITU-L1420",
        "ITU-SUP57",
        "NGMN-ESR",
        "ORANGE-2025",
        "ORANGE-URD-2025",
        "PCAF",
        "SBTI-CNZS",
        "TELEFONICA-AR-2023",
        "TIM-AR-2025",
        "TPT",
    },
    key=len,
    reverse=True,
)

PAGE_MARKER_RE = re.compile(r"^===== (?:PDF)?PAGE\s+(\d+)\s+=====\s*$", re.M)
ELLIPSIS_RE = re.compile(r"(?:\.\s*){3,}|…")

# Locator labels used in a passage cell, e.g. "§5.4, p. 31:", "p. 114:",
# "GHGP-S2 §7.5, printed pp. 60-62 (PDF pp. 62-64):".
KEY_ALT = "|".join(re.escape(k) for k in KNOWN_KEYS)
LABEL_RE = re.compile(
    r"(?P<label>(?:"
    rf"(?:{KEY_ALT})(?:\s+[^:;]{{0,100}}?)?"
    r"|(?:§\s*|Annex\s+|Box\s+|ch\.\s*|Chapter\s+)[^:;]{1,90}?"
    r"|(?:printed\s+|PDF\s+)?pp?\.\s*\d+(?:\s*[-–—]\s*\d+)?"
    r"(?:\s*\(PDF\s+pp?\.\s*\d+(?:\s*[-–—]\s*\d+)?\))?"
    r"))\s*:",
    re.I,
)

CITATION_RE = re.compile(r"\[([^\]]+)\]")
CITATION_KEY_RE = re.compile(r"^\s*([A-Z][A-Z0-9-]+)\b")
PAGE_TOKEN_RE = re.compile(
    r"\b(?P<prefix>printed|PDF)?\s*(?P<pp>pp?)\.\s*"
    r"(?P<nums>\d+(?:\s*[-–—]\s*\d+)?"
    r"(?:\s*(?:,\s*|\s+and\s+|\s+to\s+)\d+(?:\s*[-–—]\s*\d+)?)*)",
    re.I,
)
TRAILING_LOCATOR_RE = re.compile(
    r"\s*\((?=[^()]*(?:(?:(?:printed|PDF)\s+)?pp?\.\s*\d|Art\.\s*\d|ch\.\s*\d))[^()]*\)\s*$",
    re.I,
)
OPEN_SINGLE_RE = re.compile(r"(?<![A-Za-z0-9])'([^']{5,}?)'(?![A-Za-z0-9])")
OPEN_SINGLE_CURLY_RE = re.compile(r"(?<![A-Za-z0-9])‘([^’]{5,}?)’(?![A-Za-z0-9])")


@dataclass
class PageSpec:
    kind: str  # "any", "printed" or "pdf"
    numbers: list[int]
    raw: str


@dataclass
class Label:
    text: str = ""
    key: str | None = None
    pages: list[PageSpec] = field(default_factory=list)


@dataclass
class Unit:
    chunks: list[str]
    label: Label


@dataclass
class ArchivePage:
    printed: int | None
    marker: int | None
    text: str
    source: Path

    def label(self) -> str:
        if self.printed is not None and self.marker is not None:
            if self.printed == self.marker:
                return f"p. {self.printed}"
            return f"p. {self.printed} (PDF p. {self.marker})"
        if self.printed is not None:
            return f"p. {self.printed}"
        if self.marker is not None:
            return f"p. {self.marker}"
        return "no page"


def canonical_key(key: str) -> str:
    low = key.lower()
    return KEY_ALIASES.get(low, low)


def normalise(text: str) -> str:
    """Collapse line breaks and repeated spaces; keep punctuation and case."""
    text = text.replace("\u00a0", " ")
    return re.sub(r"\s+", " ", text).strip()


def parse_page_specs(text: str) -> list[PageSpec]:
    specs: list[PageSpec] = []
    for m in PAGE_TOKEN_RE.finditer(text):
        prefix = (m.group("prefix") or "").lower()
        kind = "pdf" if prefix == "pdf" else "printed" if prefix == "printed" else "any"
        raw_nums = m.group("nums")
        numbers: list[int] = []
        for part in re.split(r"\s*(?:,|\band\b|\bto\b)\s*", raw_nums, flags=re.I):
            part = part.strip()
            if not part:
                continue
            rm = re.fullmatch(r"(\d+)\s*[-–—]\s*(\d+)", part)
            if rm:
                a, b = int(rm.group(1)), int(rm.group(2))
                if a <= b:
                    numbers.extend(range(a, b + 1))
                else:
                    numbers.extend([a, b])
            elif part.isdigit():
                numbers.append(int(part))
        if numbers:
            specs.append(PageSpec(kind=kind, numbers=sorted(set(numbers)), raw=m.group(0).strip()))
    return specs


def page_specs_label(specs: list[PageSpec]) -> str:
    if not specs:
        return "none"
    seen: list[str] = []
    for spec in specs:
        if spec.raw not in seen:
            seen.append(spec.raw)
    return ", ".join(seen)


def key_in_label(label_text: str, row_keys: list[str]) -> str | None:
    for key in KNOWN_KEYS:
        folded = label_text.upper()
        if re.search(rf"(?<![A-Z0-9-]){re.escape(key)}(?![A-Z0-9-])", folded):
            return key
    folded = label_text.upper()
    if ("CELLNEX" in folded) and "CELLNEX-2025" in row_keys:
        return "CELLNEX-2025"
    if ("IHS" in folded) and "IHS-2025" in row_keys:
        return "IHS-2025"
    if (
        ("ESRS" in folded or re.search(r"\bAR\s+\d+", folded))
        and "ESRS-2026-1563" in row_keys
    ):
        return "ESRS-2026-1563"
    return None


def make_label(text: str, row_keys: list[str]) -> Label:
    text = text.strip().rstrip(":").strip()
    key = key_in_label(text, row_keys)
    return Label(text=text, key=key, pages=parse_page_specs(text))


def parse_citations(row: dict) -> list[dict]:
    out: list[dict] = []
    for source_col, col in (("exiting", row["exiting"]), ("entering", row["entering"])):
        for m in CITATION_RE.finditer(col):
            body = m.group(1)
            km = CITATION_KEY_RE.match(body)
            if not km:
                continue
            key = km.group(1)
            locator = body[km.end():].strip(" ,;")
            out.append(
                {
                    "raw_key": key,
                    "key": canonical_key(key),
                    "locator": locator,
                    "pages": parse_page_specs(locator),
                    "column": source_col,
                }
            )
    return out


def _paired_spans(cell: str, quote_chars: str) -> list[tuple[int, int, str]]:
    positions: list[int] = []
    for i, ch in enumerate(cell):
        if ch not in quote_chars:
            continue
        prev_ch = cell[i - 1] if i > 0 else ""
        next_ch = cell[i + 1] if i + 1 < len(cell) else ""
        # A single quote between two letters is an apostrophe, not a delimiter.
        if prev_ch.isalnum() and next_ch.isalnum():
            continue
        positions.append(i)
    spans: list[tuple[int, int, str]] = []
    j = 0
    while j + 1 < len(positions):
        a, b = positions[j], positions[j + 1]
        content = cell[a + 1 : b]
        if content.strip():
            spans.append((a, b + 1, content))
        j += 2
    if j < len(positions):
        a = positions[j]
        content = cell[a + 1 :]
        if content.strip():
            spans.append((a, len(cell), content))
    return spans


def find_quote_spans(cell: str) -> list[tuple[int, int, str]]:
    """Return (start, end, content) for quoted pieces in a passage cell."""
    if "`" in cell:
        return _paired_spans(cell, "`")
    for quote_chars in ("'", "‘’"):
        spans = _paired_spans(cell, quote_chars)
        if spans:
            return spans
    return []


def strip_trailing_locator(text: str) -> tuple[str, str]:
    m = TRAILING_LOCATOR_RE.search(text)
    if not m:
        return text, ""
    return text[: m.start()].rstrip(), m.group(0).strip()


def parse_quoted_cell(cell: str, row_keys: list[str]) -> list[Unit]:
    spans = find_quote_spans(cell)
    if not spans:
        return []

    units: list[Unit] = []
    current = Label()
    prev_end = 0
    for start, end, content in spans:
        gap = cell[prev_end:start]
        if ":" in gap:
            candidate = gap[: gap.rfind(":")].strip()
            # Ignore a bare colon after a quoted lead-in such as
            # `d. Generation of ...`: ...
            if candidate and (
                parse_page_specs(candidate)
                or key_in_label(candidate, row_keys)
                or LABEL_RE.search(candidate + ":")
            ):
                current = make_label(candidate, row_keys)
        if units and units[-1].label.text == current.text:
            units[-1].chunks.append(content)
        else:
            units.append(Unit(chunks=[content], label=current))
        prev_end = end

    # A trailing page/source annotation after the last quotation (for example
    # "... quote ... (p. 3)") applies to the last unit.
    tail = cell[prev_end:].strip()
    if tail and not tail.endswith(":"):
        tail_clean, suffix = strip_trailing_locator(tail)
        annotation = tail if suffix else tail_clean
        if annotation and (parse_page_specs(annotation) or key_in_label(annotation, row_keys)):
            merged = make_label(
                " ".join(x for x in (units[-1].label.text, annotation) if x),
                row_keys,
            )
            units[-1].label = merged
    return units


def parse_plain_cell(cell: str, row_keys: list[str]) -> list[Unit]:
    matches = list(LABEL_RE.finditer(cell))
    # Keep only labels that start at the beginning or after whitespace or a
    # sentence separator, never in the middle of a word.
    usable = []
    for m in matches:
        before = cell[: m.start()]
        if not before or before[-1].isspace() or before[-1] in ".;)":
            usable.append(m)

    if not usable:
        body, suffix = strip_trailing_locator(cell)
        label = make_label(suffix, row_keys) if suffix else Label()
        return [Unit(chunks=[body.strip()], label=label)] if body.strip() else []

    units: list[Unit] = []
    if usable[0].start() > 0:
        prefix = cell[: usable[0].start()].strip()
        if prefix:
            units.append(Unit(chunks=[prefix], label=Label()))
    for i, m in enumerate(usable):
        end = usable[i + 1].start() if i + 1 < len(usable) else len(cell)
        body = cell[m.end() : end].strip()
        body, suffix = strip_trailing_locator(body)
        label_text = m.group("label").strip()
        if suffix:
            label_text = (label_text + " " + suffix).strip()
        if body:
            units.append(Unit(chunks=[body], label=make_label(label_text, row_keys)))
    return units


def parse_units(cell: str, row_keys: list[str]) -> list[Unit]:
    units = parse_quoted_cell(cell, row_keys)
    if units:
        return units
    return parse_plain_cell(cell, row_keys)


def detect_printed_page(body: str, marker: int) -> int | None:
    lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
    if not lines:
        return None
    head = lines[:4]
    tail = lines[-4:]
    high: list[int] = []
    low: list[int] = []

    def add(bucket: list[int], value: int) -> None:
        if 1 <= value <= 999 and abs(value - marker) <= 30:
            bucket.append(value)

    # Header patterns (first few lines only).
    for line in head:
        m = re.match(r"^\[(\d{1,4})\]", line)
        if m:
            add(high, int(m.group(1)))
        m = re.match(r"^(\d{1,4})Mobile Net Zero \d{4}$", line)
        if m:
            add(high, int(m.group(1)))
        m = re.search(r"sustainability\s+(\d{1,4})\s+Equinix", line, re.I)
        if m:
            add(high, int(m.group(1)))
        m = re.search(r"\b(\d{1,4})\s+©\s*IFRS Foundation", line)
        if m:
            add(high, int(m.group(1)))
        m = re.search(r"©\s*IFRS Foundation\s+(\d{1,4})\b", line)
        if m:
            add(high, int(m.group(1)))
        m = re.match(r"^(\d{1,4})$", line)
        if m:
            add(low, int(m.group(1)))
        m = re.match(r"^(\d{1,4})\s+\D", line)
        if m:
            add(low, int(m.group(1)))

    # Footer patterns can be followed by a navigation block in the extracted
    # text, so scan the whole page body for unambiguous footer strings.
    for line in lines:
        m = re.match(r"^(\d{1,4})Mobile Net Zero \d{4}$", line)
        if m:
            add(high, int(m.group(1)))
        m = re.search(r"<\s*(\d{1,4})\s*>", line)
        if m:
            add(high, int(m.group(1)))
        m = re.search(r"\|\s*(\d{1,4})\s*$", line)
        if m:
            add(high, int(m.group(1)))
        m = re.search(r"\b(\d{1,4})\s+©\s*IFRS Foundation", line)
        if m:
            add(high, int(m.group(1)))
        m = re.search(r"©\s*IFRS Foundation\s+(\d{1,4})\b", line)
        if m:
            add(high, int(m.group(1)))
        m = re.search(r"Climate Change\s+(\d{1,4})\b", line)
        if m:
            add(high, int(m.group(1)))
        m = re.search(r"Telefónica,\s*S\.\s*A\.\s*(\d{1,4})\b", line)
        if m:
            add(high, int(m.group(1)))

    for line in tail:
        m = re.match(r"^(\d{1,4})$", line)
        if m:
            add(low, int(m.group(1)))
        m = re.search(r"(?:^|\s)(\d{1,4})\s*$", line)
        if m:
            add(low, int(m.group(1)))

    for bucket in (high, low):
        if bucket:
            counts = Counter(bucket)
            # A value equal to the PDF marker is preferred; otherwise prefer
            # a repeated value and then the one closest to the page marker.
            return sorted(
                counts,
                key=lambda v: (0 if v == marker else 1, -counts[v], abs(v - marker)),
            )[0]
    return None


def _pdf_decode_literal(data: bytes) -> str:
    """Decode a PDF literal string used by Tj/TJ text operators."""
    out = bytearray()
    simple = {
        ord("n"): 10,
        ord("r"): 13,
        ord("t"): 9,
        ord("b"): 8,
        ord("f"): 12,
        ord("("): 40,
        ord(")"): 41,
        ord("\\"): 92,
    }
    i = 0
    while i < len(data):
        ch = data[i]
        if ch == 0x5C and i + 1 < len(data):
            nxt = data[i + 1]
            if nxt in simple:
                out.append(simple[nxt])
                i += 2
                continue
            if 48 <= nxt <= 55:
                j = i + 1
                value = 0
                count = 0
                while j < len(data) and 48 <= data[j] <= 55 and count < 3:
                    value = value * 8 + (data[j] - 48)
                    j += 1
                    count += 1
                out.append(value & 0xFF)
                i = j
                continue
            if nxt in (10, 13):
                i += 2
                if nxt == 13 and i < len(data) and data[i] == 10:
                    i += 1
                continue
            out.append(nxt)
            i += 2
            continue
        out.append(ch)
        i += 1
    return bytes(out).decode("latin-1", "replace")


PDF_TEXT_RE = re.compile(
    rb"\((?:\\.|[^\\()])*\)\s*Tj|\[(?:[^\[\]\\]|\\.)*\]\s*TJ", re.S
)


def _pdf_text(data: bytes) -> str:
    """Read literal text operators from one PDF content stream."""
    chunks: list[str] = []
    for match in PDF_TEXT_RE.finditer(data):
        token = match.group(0).rstrip()
        if token.endswith(b"Tj"):
            literal = token[:-2].strip()
            if literal.startswith(b"("):
                chunks.append(_pdf_decode_literal(literal[1:-1]))
        else:
            array = token[:-2].strip()
            if not array.startswith(b"["):
                continue
            for item in re.finditer(
                rb"\((?:\\.|[^\\()])*\)|(-?\d+(?:\.\d+)?)", array[1:-1]
            ):
                group = item.group(0)
                if group.startswith(b"("):
                    chunks.append(_pdf_decode_literal(group[1:-1]))
                else:
                    try:
                        if float(item.group(1)) < -150:
                            chunks.append(" ")
                    except ValueError:
                        pass
    return " ".join("".join(chunks).split())


def load_pdf_pages(path: Path) -> list[ArchivePage]:
    """Read page text from a held PDF with a native or OCR text layer."""
    raw = path.read_bytes()
    objects: dict[int, bytes] = {}
    for match in re.finditer(rb"(?:^|[\r\n])(\d+)\s+\d+\s+obj\b", raw):
        number = int(match.group(1))
        start = match.end()
        end = raw.find(b"endobj", start)
        if end > start:
            objects[number] = raw[start:end]

    for number, body in list(objects.items()):
        if b"/Type/ObjStm" not in body and b"/Type /ObjStm" not in body:
            continue
        count_match = re.search(rb"/N\s+(\d+)", body)
        first_match = re.search(rb"/First\s+(\d+)", body)
        stream_match = re.search(rb"stream\r?\n", body)
        if not (count_match and first_match and stream_match):
            continue
        data = body[stream_match.end() :]
        end = data.rfind(b"endstream")
        data = data[:end].rstrip(b"\r\n")
        try:
            decoded = zlib.decompress(data)
        except zlib.error:
            continue
        first = int(first_match.group(1))
        header = decoded[:first].split()
        try:
            numbers = [int(item) for item in header[0::2]]
            offsets = [int(item) for item in header[1::2]]
        except ValueError:
            continue
        for i, (obj_number, offset) in enumerate(zip(numbers, offsets)):
            end_offset = (
                offsets[i + 1] if i + 1 < len(offsets) else len(decoded) - first
            )
            objects.setdefault(
                obj_number, decoded[first + offset : first + end_offset]
            )

    root: int | None = None
    for number, body in objects.items():
        if b"/Type/Catalog" in body or b"/Type /Catalog" in body:
            pages_match = re.search(rb"/Pages\s+(\d+)\s+0\s+R", body)
            if pages_match:
                root = int(pages_match.group(1))
                break
    if root is None:
        root = next(
            number
            for number, body in objects.items()
            if (b"/Type/Pages" in body or b"/Type /Pages" in body)
            and b"/Parent" not in body
        )

    def walk(node: int) -> list[int]:
        body = objects[node]
        if b"/Type/Pages" in body or b"/Type /Pages" in body:
            kids = re.search(rb"/Kids\s*\[(.*?)\]", body, re.S)
            out: list[int] = []
            if kids:
                for ref in re.findall(rb"(\d+)\s+0\s+R", kids.group(1)):
                    out.extend(walk(int(ref)))
            return out
        return [node]

    order = walk(root)

    def stream(ref: int) -> bytes:
        body = objects[ref]
        stream_match = re.search(rb"stream\r?\n", body)
        if not stream_match:
            return b""
        data = body[stream_match.end() :]
        end = data.rfind(b"endstream")
        data = data[:end].rstrip(b"\r\n")
        if b"FlateDecode" in body[: stream_match.start()]:
            try:
                data = zlib.decompress(data)
            except zlib.error:
                pass
        return data

    pages: list[ArchivePage] = []
    for marker, node in enumerate(order, 1):
        body = objects[node]
        parts: list[bytes] = []
        single = re.search(rb"/Contents\s+(\d+)\s+0\s+R", body)
        if single:
            parts.append(stream(int(single.group(1))))
        else:
            array = re.search(rb"/Contents\s*\[(.*?)\]", body, re.S)
            if array:
                parts.extend(
                    stream(int(ref))
                    for ref in re.findall(rb"(\d+)\s+0\s+R", array.group(1))
                )
        text = " ".join(_pdf_text(part) for part in parts)
        pages.append(
            ArchivePage(
                printed=detect_printed_page(text, marker),
                marker=marker,
                text=text,
                source=path,
            )
        )
    return pages


def load_xlsx_pages(path: Path) -> list[ArchivePage]:
    """Read worksheet text, including guidance rows, from a held workbook."""
    def local(tag: str) -> str:
        return tag.rsplit("}", 1)[-1]

    try:
        with zipfile.ZipFile(path) as archive:
            shared_root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            shared = [
                "".join(
                    node.text or "" for node in item.iter() if local(node.tag) == "t"
                )
                for item in shared_root
            ]
            workbook = ET.fromstring(archive.read("xl/workbook.xml"))
            rels = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
            relmap = {
                rel.attrib.get("Id"): rel.attrib.get("Target", "") for rel in rels
            }
            pages: list[ArchivePage] = []
            for sheet in workbook.iter():
                if local(sheet.tag) != "sheet":
                    continue
                name = sheet.attrib.get("name", "")
                rel_id = next(
                    (
                        value
                        for key, value in sheet.attrib.items()
                        if local(key) == "id"
                    ),
                    None,
                )
                target = relmap.get(rel_id or "")
                if not target:
                    continue
                if target.startswith("/"):
                    member = target.lstrip("/")
                elif target.startswith("xl/"):
                    member = target
                else:
                    member = "xl/" + target
                if member not in archive.namelist():
                    continue
                sheet_root = ET.fromstring(archive.read(member))
                lines = [name]
                for row in sheet_root.iter():
                    if local(row.tag) != "row":
                        continue
                    values: list[str] = []
                    for cell in row:
                        if local(cell.tag) != "c":
                            continue
                        node = next(
                            (child for child in cell if local(child.tag) == "v"),
                            None,
                        )
                        if node is None or node.text is None:
                            inline = next(
                                (child for child in cell if local(child.tag) == "is"),
                                None,
                            )
                            if inline is not None:
                                text = "".join(
                                    item.text or ""
                                    for item in inline.iter()
                                    if local(item.tag) == "t"
                                )
                                if text:
                                    values.append(text)
                            continue
                        if cell.attrib.get("t") == "s":
                            try:
                                value = shared[int(node.text)]
                            except (ValueError, IndexError):
                                value = node.text
                        else:
                            value = node.text
                        values.append(value)
                    if values:
                        lines.append(" ".join(values))
                pages.append(
                    ArchivePage(
                        printed=None,
                        marker=None,
                        text="\n".join(lines),
                        source=path,
                    )
                )
            if pages:
                return pages
    except (KeyError, zipfile.BadZipFile, ET.ParseError):
        pass
    return [ArchivePage(printed=None, marker=None, text="", source=path)]


def load_pages(path: Path) -> list[ArchivePage]:
    if path.suffix.lower() == ".pdf":
        return load_pdf_pages(path)
    if path.suffix.lower() == ".xlsx":
        return load_xlsx_pages(path)
    raw = path.read_text(encoding="utf-8", errors="replace")
    if "===== CONTENT =====" in raw:
        raw = raw.split("===== CONTENT =====", 1)[1]
    # Strip any service header before the first page marker when markers exist.
    markers = list(PAGE_MARKER_RE.finditer(raw))
    pages: list[ArchivePage] = []
    if markers:
        for i, m in enumerate(markers):
            start = m.end()
            end = markers[i + 1].start() if i + 1 < len(markers) else len(raw)
            marker = int(m.group(1))
            body = raw[start:end]
            pages.append(
                ArchivePage(
                    printed=detect_printed_page(body, marker),
                    marker=marker,
                    text=body,
                    source=path,
                )
            )
        return pages

    # EU documents: footer line carries ELI and N/total.  Parse the page
    # number only at the start or end of the line so digits in the ELI URL
    # (for example /2026/1563) are never read as a page number.
    def eli_footer_number(line: str):
        stripped = line.strip()
        m = re.match(r"^(\d{1,3})/(\d{1,3})\b", stripped)
        if m:
            return int(m.group(1)), int(m.group(2))
        m = re.search(r"(?:^|\s)(\d{1,3})/(\d{1,3})$", stripped)
        if m:
            return int(m.group(1)), int(m.group(2))
        return None

    eli_pages = []
    for line in raw.splitlines():
        if "ELI:" in line:
            num = eli_footer_number(line)
            if num:
                eli_pages.append((line, num))
    if eli_pages:
        current: list[str] = []
        found_footer = False
        for line in raw.splitlines():
            current.append(line)
            if "ELI:" in line:
                num = eli_footer_number(line)
                if num:
                    pages.append(
                        ArchivePage(
                            printed=num[0],
                            marker=None,
                            text="\n".join(current),
                            source=path,
                        )
                    )
                    current = []
                    found_footer = True
        if found_footer:
            if "\n".join(current).strip():
                pages[-1].text += "\n" + "\n".join(current)
            return pages

    # IFRS S2 standard: footer line carries "N © IFRS Foundation" or
    # "© IFRS Foundation N".
    footer_re = re.compile(r"^\s*(?:(\d{1,3})\s+©\s*IFRS Foundation|©\s*IFRS Foundation\s+(\d{1,3}))\s*$")
    if any(footer_re.search(ln) for ln in raw.splitlines()):
        current = []
        found_footer = False
        for line in raw.splitlines():
            current.append(line)
            m = footer_re.search(line)
            if m:
                num = int(m.group(1) or m.group(2))
                pages.append(
                    ArchivePage(
                        printed=num,
                        marker=None,
                        text="\n".join(current),
                        source=path,
                    )
                )
                current = []
                found_footer = True
        if found_footer:
            if "\n".join(current).strip():
                pages[-1].text += "\n" + "\n".join(current)
            return pages

    return [ArchivePage(printed=None, marker=None, text=raw, source=path)]


def text_files_for_key(key: str) -> list[Path]:
    low = canonical_key(key)
    stems = TEXT_STEMS.get(low)
    if stems is None:
        stems = (low,)
    found: list[Path] = []
    seen: set[Path] = set()
    for root in ARCHIVE_ROOTS:
        for stem in stems:
            candidate = root / f"{stem}.txt"
            if candidate.is_file() and candidate not in seen:
                seen.add(candidate)
                found.append(candidate)
    return found


def source_files_for_key(key: str) -> list[Path]:
    files = list(text_files_for_key(key))
    seen = set(files)
    low = canonical_key(key)
    for table in (PDF_FALLBACKS, XLSX_FALLBACKS):
        extra = table.get(low)
        if extra is not None and extra.is_file() and extra not in seen:
            seen.add(extra)
            files.append(extra)
    return files


def is_decision_passage(passage: str) -> bool:
    """True for an absence claim with no quotation that the owner must decide."""
    return not find_quote_spans(passage) and bool(ABSENCE_CLAIM_RE.search(passage))


def split_pieces(text: str) -> list[str]:
    norm = normalise(text)
    parts = [p.strip() for p in ELLIPSIS_RE.split(norm)]
    return [p for p in parts if p]


WORD_RE = re.compile(r"\w+", re.UNICODE)


def _word_tokens(text: str) -> list[str]:
    return WORD_RE.findall(text)


def _token_spans(text: str) -> list[tuple[str, int, int]]:
    return [(m.group(0), m.start(), m.end()) for m in WORD_RE.finditer(text)]


def _source_excerpt(text: str, start: int, end: int) -> str:
    """Keep punctuation attached to the matched word span."""
    while start > 0 and not text[start - 1].isspace() and not (
        text[start - 1].isalnum() or text[start - 1] == "_"
    ):
        start -= 1
    while end < len(text) and not text[end].isspace() and not (
        text[end].isalnum() or text[end] == "_"
    ):
        end += 1
    return text[start:end]


def match_pieces(page_norm: str, pieces: list[str]) -> bool:
    if not pieces:
        return False
    pos = 0
    for piece in pieces:
        idx = page_norm.find(piece, pos)
        if idx < 0:
            return False
        pos = idx + len(piece)
    return True


def match_pieces_punctuation(
    page_norm: str,
    pieces: list[str],
    *,
    allow_last_prefix: bool = False,
) -> str | None:
    """Return the source excerpt when only punctuation differs, else None.

    Word tokens are compared in order with case preserved.  Whitespace and
    punctuation between tokens may differ, but no word may change.  A sheet
    passage cut at the 220-character cap may end in the middle of its final
    word; ``allow_last_prefix`` handles that cut after punctuation changes.
    """
    page_tokens = _token_spans(page_norm)
    page_words = [token[0] for token in page_tokens]
    piece_word_lists = [_word_tokens(piece) for piece in pieces]
    piece_word_lists = [words for words in piece_word_lists if words]
    pos = 0
    excerpts: list[str] = []
    for index, piece_words in enumerate(piece_word_lists):
        found = -1
        limit = len(page_words) - len(piece_words)
        for start in range(pos, limit + 1):
            if page_words[start : start + len(piece_words)] == piece_words:
                found = start
                break
        if found < 0 and allow_last_prefix and index == len(piece_word_lists) - 1:
            prefix = piece_words[-1]
            for start in range(pos, limit + 1):
                if (
                    page_words[start : start + len(piece_words) - 1] == piece_words[:-1]
                    and page_words[start + len(piece_words) - 1].startswith(prefix)
                ):
                    found = start
                    break
        if found < 0:
            return None
        start_char = page_tokens[found][1]
        end_char = page_tokens[found + len(piece_words) - 1][2]
        excerpts.append(_source_excerpt(page_norm, start_char, end_char))
        pos = found + len(piece_words)
    return " ... ".join(excerpts) if excerpts else None


FOOTNOTE_LINE_PREFIX_RE = re.compile(r"^\s*\d{1,2}(?=\s*[A-Za-z])", re.M)


def strip_footnote_line_prefixes(text: str) -> str:
    """Drop a line-leading footnote number, e.g. '16 Data for 2024...'."""
    return FOOTNOTE_LINE_PREFIX_RE.sub("", text)


def page_matches_specs(page: ArchivePage, specs: list[PageSpec]) -> bool:
    for spec in specs:
        if spec.kind == "pdf":
            if page.marker is not None and page.marker in spec.numbers:
                return True
        elif spec.kind == "printed":
            if page.printed is not None:
                if page.printed in spec.numbers:
                    return True
            elif page.marker is not None and page.marker in spec.numbers:
                return True
        else:  # plain "p. N": printed page when known, else PDF marker
            if page.printed is not None:
                if page.printed in spec.numbers:
                    return True
            elif page.marker is not None and page.marker in spec.numbers:
                return True
    return False


@dataclass
class ChunkResult:
    status: str  # at, moved, different_punctuation, not_found, no_text
    matches: list[ArchivePage]
    named_specs: list[PageSpec]
    candidates: list[str]
    source_texts: list[str] = field(default_factory=list)


def citation_pages_for_key(citations: list[dict], key: str) -> list[PageSpec]:
    """Page specs cited for key, preferring the proposed (entering) text."""
    target = canonical_key(key)
    for column in ("entering", "exiting"):
        specs: list[PageSpec] = []
        for c in citations:
            if c.get("column") == column and c["key"] == target:
                for spec in c["pages"]:
                    if all(spec.raw != old.raw for old in specs):
                        specs.append(spec)
        if specs:
            return specs
    return []


def check_chunk(
    chunk: str,
    unit: Unit,
    citations: list[dict],
    cache: dict[Path, list[ArchivePage]],
) -> ChunkResult:
    if unit.label.key:
        candidate_display = [unit.label.key]
    else:
        candidate_display = []
        for c in citations:
            if c["raw_key"] not in candidate_display:
                candidate_display.append(c["raw_key"])
    if not candidate_display:
        return ChunkResult("no_text", [], unit.label.pages, [])

    # Candidate keys that have extractable archive, PDF or workbook text.
    candidates = [k for k in candidate_display if source_files_for_key(k)]
    if not candidates:
        return ChunkResult("no_text", [], unit.label.pages, candidate_display)

    pieces = split_pieces(chunk)
    allow_last_prefix = bool(re.search(r"(?:\.\s*){3,}$|…\s*$", normalise(chunk)))
    page_lists: dict[str, list[ArchivePage]] = {}
    for key in candidates:
        paths = source_files_for_key(key)
        for path in paths:
            if path not in cache:
                cache[path] = load_pages(path)
        page_lists[key] = [page for path in paths for page in cache[path]]

    # First pass: exact comparison after whitespace normalisation only.
    matches_by_key: dict[str, list[ArchivePage]] = {}
    for key in candidates:
        key_matches: list[ArchivePage] = []
        seen_pages = set()
        for page in page_lists[key]:
            page_norm = normalise(page.text)
            matched = match_pieces(page_norm, pieces)
            if not matched:
                stripped = normalise(strip_footnote_line_prefixes(page.text))
                if stripped != page_norm:
                    matched = match_pieces(stripped, pieces)
            if matched:
                ident = (str(page.source), page.printed, page.marker)
                if ident not in seen_pages:
                    seen_pages.add(ident)
                    key_matches.append(page)
        if key_matches:
            matches_by_key[key] = key_matches

    if matches_by_key:
        outcomes: list[ChunkResult] = []
        for key, key_matches in matches_by_key.items():
            if unit.label.pages:
                specs = list(unit.label.pages)
            else:
                specs = citation_pages_for_key(citations, key)
            if not specs:
                outcomes.append(ChunkResult("at", key_matches, [], [key]))
            elif any(page_matches_specs(p, specs) for p in key_matches):
                outcomes.append(ChunkResult("at", key_matches, specs, [key]))
            else:
                outcomes.append(ChunkResult("moved", key_matches, specs, [key]))

        # Prefer a match on the named page; otherwise report a moved match.
        for wanted in ("at", "moved"):
            for outcome in outcomes:
                if outcome.status == wanted:
                    outcome.candidates = candidate_display
                    return outcome
        # All outcomes were not_found/no_text is impossible here.
        return outcomes[0]

    # Second pass: the same words in the same order and case, but punctuation
    # differs.  This is a separate outcome, never treated as an exact match.
    punct_by_key: dict[str, list[ArchivePage]] = {}
    source_texts: list[str] = []
    for key in candidates:
        key_matches = []
        seen_pages = set()
        for page in page_lists[key]:
            page_norm = normalise(page.text)
            excerpt = match_pieces_punctuation(
                page_norm, pieces, allow_last_prefix=allow_last_prefix
            )
            if excerpt is None:
                stripped = normalise(strip_footnote_line_prefixes(page.text))
                if stripped != page_norm:
                    excerpt = match_pieces_punctuation(
                        stripped, pieces, allow_last_prefix=allow_last_prefix
                    )
            if excerpt is not None:
                ident = (str(page.source), page.printed, page.marker)
                if ident not in seen_pages:
                    seen_pages.add(ident)
                    key_matches.append(page)
                if excerpt not in source_texts:
                    source_texts.append(excerpt)
        if key_matches:
            punct_by_key[key] = key_matches

    named_specs: list[PageSpec] = []
    if unit.label.pages:
        named_specs = list(unit.label.pages)
    else:
        for key in candidates:
            for spec in citation_pages_for_key(citations, key):
                if all(spec.raw != old.raw for old in named_specs):
                    named_specs.append(spec)

    if punct_by_key:
        punct_pages = [page for pages in punct_by_key.values() for page in pages]
        return ChunkResult(
            "different_punctuation",
            punct_pages,
            named_specs,
            candidate_display,
            source_texts,
        )

    return ChunkResult("not_found", [], named_specs, candidate_display)


def unique_pages(pages: list[ArchivePage]) -> list[ArchivePage]:
    seen: set[str] = set()
    out: list[ArchivePage] = []
    for p in pages:
        lab = p.label()
        if lab not in seen:
            seen.add(lab)
            out.append(p)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sheet", default=str(DEFAULT_SHEET), help="proposal sheet path")
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit 1 if any passage is not found exactly or needs a decision",
    )
    parser.add_argument(
        "--summary",
        action="store_true",
        help="print only the proposal and outcome counts",
    )
    args = parser.parse_args(argv)

    sheet_path = Path(args.sheet)
    if not sheet_path.is_absolute():
        sheet_path = (ROOT / sheet_path).resolve()
    rows: list[dict] = []
    for line in sheet_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ") or line.startswith("| ID") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 8 or not cells[0].isdigit():
            continue
        rows.append(
            {
                "id": cells[0],
                "exiting": cells[2],
                "entering": cells[3],
                "passage": cells[7],
            }
        )

    cache: dict[Path, list[ArchivePage]] = {}
    results: list[dict] = []
    all_cited_keys: dict[str, set[str]] = {}

    for row in rows:
        citations = parse_citations(row)
        for c in citations:
            all_cited_keys.setdefault(c["key"], set()).add(row["id"])
        row_keys = [c["raw_key"] for c in citations]
        units = parse_units(row["passage"], row_keys)
        unit_results: list[dict] = []
        for unit in units:
            for chunk in unit.chunks:
                res = check_chunk(chunk, unit, citations, cache)
                unit_results.append(
                    {
                        "chunk": chunk,
                        "result": res,
                    }
                )
        if not unit_results:
            # No quotations and no descriptive body could be extracted.
            unit_results.append(
                {
                    "chunk": row["passage"],
                    "result": ChunkResult("not_found", [], [], []),
                }
            )

        statuses = [u["result"].status for u in unit_results]
        if "no_text" in statuses:
            status = "source_unreadable"
        elif "not_found" in statuses:
            if is_decision_passage(row["passage"]):
                status = "passage_to_decide"
            else:
                status = "not_found"
        elif "different_punctuation" in statuses:
            status = "different_punctuation"
        elif "moved" in statuses:
            status = "moved"
        else:
            status = "at"

        named_specs: list[PageSpec] = []
        match_pages: list[ArchivePage] = []
        source_keys: list[str] = []
        for u in unit_results:
            res = u["result"]
            for spec in res.named_specs:
                if all(spec.raw != s.raw for s in named_specs):
                    named_specs.append(spec)
            match_pages.extend(res.matches)
            for k in res.candidates:
                if k not in source_keys:
                    source_keys.append(k)
        # If all chunks of the row were found and share a page, show that
        # common page rather than pages where only a heading appears (e.g.
        # a table of contents).
        if unit_results and all(u["result"].matches for u in unit_results):
            common_sets = []
            for u in unit_results:
                common_sets.append({
                    (str(p.source), p.printed, p.marker): p
                    for p in u["result"].matches
                })
            common_ids = set(common_sets[0])
            for cs in common_sets[1:]:
                common_ids &= set(cs)
            if common_ids:
                shared_pages = [common_sets[0][i] for i in sorted(common_ids, key=str)]
                for u in unit_results:
                    u["result"].matches = shared_pages
                match_pages = shared_pages

        results.append(
            {
                "row": row,
                "status": status,
                "units": unit_results,
                "named_specs": named_specs,
                "matches": unique_pages(match_pages),
                "source_keys": source_keys,
            }
        )

    counts = {
        key: sum(1 for r in results if r["status"] == key)
        for key in (
            "at",
            "moved",
            "different_punctuation",
            "not_found",
            "source_unreadable",
            "passage_to_decide",
        )
    }
    if args.summary:
        waiting = (
            counts["different_punctuation"]
            + counts["not_found"]
            + counts["source_unreadable"]
            + counts["passage_to_decide"]
        )
        print(f"Proposals: {len(results)}")
        print(f"Found at named page: {counts['at']}")
        print(f"Found on another page: {counts['moved']}")
        print(f"Found with different punctuation: {counts['different_punctuation']}")
        print(f"Not found: {counts['not_found']}")
        print(f"Source unreadable: {counts['source_unreadable']}")
        print(f"Passage to decide: {counts['passage_to_decide']}")
        print(f"Waiting: {waiting}")
        return 0

    no_text_ids = [
        r["row"]["id"]
        for r in results
        if r["units"] and all(u["result"].status == "no_text" for u in r["units"])
    ]

    no_text_sources = []
    for key in sorted(all_cited_keys):
        if not source_files_for_key(key):
            no_text_sources.append((key.upper(), sorted(all_cited_keys[key], key=int)))

    print(f"Proposal quote check — {sheet_path.relative_to(ROOT) if sheet_path.is_relative_to(ROOT) else sheet_path}")
    no_named_page = sum(
        1 for r in results if r["status"] == "at" and not r["named_specs"]
    )
    print(f"Proposals read: {len(results)}")
    print(f"Found at named page: {counts['at']} (includes {no_named_page} with no page named, found in the cited source)")
    print(f"Found on another page: {counts['moved']}")
    print(f"Found with different punctuation: {counts['different_punctuation']}")
    print(f"Not found: {counts['not_found']}")
    print(f"Source unreadable: {counts['source_unreadable']}")
    print(f"Passage to decide: {counts['passage_to_decide']}")
    print()

    print("Different punctuation:")
    punct_rows = [r for r in results if r["status"] == "different_punctuation"]
    if not punct_rows:
        print("  None.")
    else:
        for r in punct_rows:
            named = page_specs_label(r["named_specs"])
            real = ", ".join(p.label() for p in r["matches"]) or "unknown"
            keys = ", ".join(r["source_keys"]) or "unknown"
            print(
                f"  id {r['row']['id']}: different punctuation | "
                f"named page: {named} | real page: {real} | source: {keys}"
            )
            for u in r["units"]:
                res = u["result"]
                if res.status != "different_punctuation":
                    continue
                chunk = u["chunk"].replace("\n", " ")
                source_version = (
                    " ... ".join(res.source_texts)
                    if res.source_texts
                    else "(source text unavailable)"
                )
                print(f"    proposal: {chunk}")
                print(f"    source  : {source_version}")
    print()

    print("Missing, unreadable or open passages:")
    any_issue = False
    for r in results:
        if r["status"] not in (
            "moved",
            "not_found",
            "source_unreadable",
            "passage_to_decide",
        ):
            continue
        any_issue = True
        named = page_specs_label(r["named_specs"])
        all_no_text = bool(r["units"]) and all(
            u["result"].status == "no_text" for u in r["units"]
        )
        if r["status"] == "moved":
            real = ", ".join(p.label() for p in r["matches"])
        elif r["status"] == "source_unreadable" or all_no_text:
            real = "no extractable text"
        elif r["status"] == "passage_to_decide":
            real = "passage to decide"
        else:
            real = "not found"
        keys = ", ".join(r["source_keys"]) or "unknown"
        print(
            f"  id {r['row']['id']}: {r['status'].replace('_', ' ')} | "
            f"named page: {named} | real page: {real} | source: {keys}"
        )
        for u in r["units"]:
            res = u["result"]
            if res.status in ("moved", "not_found", "no_text"):
                chunk = u["chunk"].replace("\n", " ")
                shown = "no extractable text" if res.status == "no_text" else res.status
                print(f"    - {shown}: {chunk[:180]!r}")
    if not any_issue:
        print("  None.")

    print()
    print(
        "Proposals with no extractable text source: "
        + (", ".join(no_text_ids) if no_text_ids else "none")
    )
    print("Sources with no extractable text (never counted as found):")
    if no_text_sources:
        for key, ids in no_text_sources:
            print(f"  {key}: cited in proposals {', '.join(ids)}")
    else:
        print("  None.")

    if args.check:
        print()
        unresolved = (
            counts["different_punctuation"]
            + counts["not_found"]
            + counts["source_unreadable"]
            + counts["passage_to_decide"]
        )
        if unresolved > 0:
            print(
                f"FAIL: {counts['not_found']} not found, "
                f"{counts['different_punctuation']} with different punctuation, "
                f"{counts['source_unreadable']} source unreadable, "
                f"{counts['passage_to_decide']} passage(s) to decide."
            )
            return 1
        print("PASS: every checkable passage is found in its cited source.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
