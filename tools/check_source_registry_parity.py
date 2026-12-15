#!/usr/bin/env python3
"""Guardian: the internal source-access registry and the published page agree.

Compares ``docs/reports/source-access-status.md`` (the internal registry) with
the public table in ``docs/how-to-verify.html`` (the page the reader sees),
entry by entry. It fails on every substantial difference:

  * a source present in one copy but not the other;
  * for a source present in both, a difference in access category,
    verification status, fingerprint (SHA-256) or date.

Ordering and date format are normalised before comparison, so purely
cosmetic differences do not fail.

Usage:
    python3 tools/check_source_registry_parity.py           # exit 1 on a mismatch
    python3 tools/check_source_registry_parity.py --check   # same
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "docs" / "reports" / "source-access-status.md"
PAGE = ROOT / "docs" / "how-to-verify.html"

DATE_FORMATS = (
    "%Y-%m-%d",
    "%Y/%m/%d",
    "%d/%m/%Y",
    "%m/%d/%Y",
    "%d-%m-%Y",
    "%Y%m%d",
    "%B %d, %Y",
    "%b %d, %Y",
    "%d %B %Y",
    "%d %b %Y",
    "%B %d %Y",
)


def norm_text(value):
    return " ".join(str(value).split()).casefold()


def norm_sha(value):
    return str(value).strip().lower()


def norm_date(value):
    value = str(value).strip()
    if not value:
        return ""
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            continue
    return value


def parse_report(text):
    entries = {}
    section = None
    for line in text.splitlines():
        low = line.lower().strip()
        if low.startswith("## "):
            if "archive copies" in low:
                section = "archive"
            elif "not verifiable" in low:
                section = "notverif"
            elif "pdf editions" in low:
                section = "verified"
            else:
                section = None
            continue
        if not line.strip().startswith("|"):
            continue
        m = re.match(r"^\|\s*`([a-z0-9-]+)`\s*\|", line.strip())
        if not m:
            continue
        key = m.group(1)
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if section == "archive":
            # key | orig url | archive url | date | sha | pages
            date = cells[3] if len(cells) > 3 else ""
            sha = cells[4].strip("`") if len(cells) > 4 else ""
            entries[key] = {
                "category": "verified via archive copy",
                "status": "",
                "sha": sha,
                "date": date,
            }
        elif section == "verified":
            # key | sha | bytes | pages | result
            sha = cells[1].strip("`") if len(cells) > 1 else ""
            result = cells[-1] if len(cells) > 1 else ""
            entries[key] = {
                "category": "verified",
                "status": result,
                "sha": sha,
                "date": "",
            }
        elif section == "notverif":
            entries[key] = {
                "category": "not verifiable without access",
                "status": "",
                "sha": "",
                "date": "",
            }
    return entries


def parse_page(text):
    entries = {}
    for m in re.finditer(
        r"<tr><td><code>([a-z0-9-]+)</code></td><td>([^<]+)</td><td>(.*?)</td></tr>",
        text,
        re.S,
    ):
        key = m.group(1)
        category = m.group(2).strip()
        detail_raw = m.group(3)
        detail = " ".join(re.sub(r"<[^>]+>", " ", detail_raw).split())
        sha_m = re.search(r"Fingerprint \(SHA-256\):\s*([0-9a-fA-F]{64})", detail_raw)
        sha = sha_m.group(1) if sha_m else ""
        date_m = re.search(r"Capture date \(UTC\):\s*(\d{4}-\d{2}-\d{2})", detail_raw)
        date = date_m.group(1) if date_m else ""
        status = ""
        low = detail.lower()
        idx = low.find("verified:")
        if idx != -1:
            status = detail[idx:]
        entries[key] = {
            "category": category,
            "status": status,
            "sha": sha,
            "date": date,
        }
    return entries


def normalise(entry):
    return {
        "category": norm_text(entry.get("category", "")),
        "status": norm_text(entry.get("status", "")),
        "sha": norm_sha(entry.get("sha", "")),
        "date": norm_date(entry.get("date", "")),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    report_path = root / "docs" / "reports" / "source-access-status.md"
    page_path = root / "docs" / "how-to-verify.html"

    if not report_path.is_file():
        print("source registry report missing: %s" % report_path, file=sys.stderr)
        return 1
    if not page_path.is_file():
        print("published page missing: %s" % page_path, file=sys.stderr)
        return 1

    report_entries = parse_report(report_path.read_text(encoding="utf-8"))
    page_entries = parse_page(page_path.read_text(encoding="utf-8"))

    report_keys = set(report_entries)
    page_keys = set(page_entries)

    print("source registry parity: report=%d page=%d" % (len(report_keys), len(page_keys)))

    defects = []
    for key in sorted(report_keys - page_keys):
        defects.append("source %s: present in the internal registry, missing from the published page" % key)
    for key in sorted(page_keys - report_keys):
        defects.append("source %s: present on the published page, missing from the internal registry" % key)

    fields = ("category", "status", "sha", "date")
    field_labels = {
        "category": "access category",
        "status": "verification status",
        "sha": "fingerprint (SHA-256)",
        "date": "date",
    }
    for key in sorted(report_keys & page_keys):
        left = normalise(report_entries[key])
        right = normalise(page_entries[key])
        for field in fields:
            if left[field] != right[field]:
                defects.append(
                    "source %s: %s differs: registry %r vs page %r"
                    % (key, field_labels[field], report_entries[key].get(field, ""),
                       page_entries[key].get(field, ""))
                )

    if defects:
        print("source registry parity defects: %d" % len(defects))
        for defect in defects:
            print("  %s" % defect)
        return 1
    print("OK: source registry and published page agree (%d sources)" % len(report_keys))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())