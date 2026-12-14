#!/usr/bin/env python3
"""Guardian: the PDF fingerprint report must cover every source and stay true.

Reads docs/reports/pdf-fingerprints.md. It fails when:

  * a source card in sources/ has no row in the report;
  * a row carries a fingerprint but the held PDF is available locally and
    re-extraction gives a different fingerprint (the report is stale).

When the held PDFs are not available (for example in CI), only the coverage
check runs and the re-extraction check is skipped.

Usage:
    python3 tools/check_pdf_fingerprints.py           # exit 1 on a defect
    python3 tools/check_pdf_fingerprints.py --check   # same
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=FutureWarning)

ROOT = Path(__file__).resolve().parents[1]
SOURCES_DIR = ROOT / "sources"
REPORT_PATH = ROOT / "docs" / "reports" / "pdf-fingerprints.md"

sys.path.insert(0, str(ROOT / "tools"))
import build_pdf_fingerprints as bpf  # noqa: E402
import pdf_text_fingerprint as ptf  # noqa: E402

ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*(.+?)\s*\|$")


def parse_report(text):
    """Return dict: source id -> (pdf_sha256, fingerprint, status)."""
    rows = {}
    for line in text.splitlines():
        m = ROW_RE.match(line.strip())
        if not m:
            continue
        sid, sha, fp, status = m.groups()
        if sid in ("source id",):
            continue
        rows[sid] = (sha, fp, status.strip())
    return rows


def collect_card_ids():
    ids = []
    for root, _, files in os.walk(SOURCES_DIR):
        for name in files:
            if not name.endswith(".md"):
                continue
            text = (Path(root) / name).read_text(encoding="utf-8")
            m = re.search(r"^id:\s*(.+)$", text, re.M)
            if m:
                ids.append(m.group(1).strip().strip('"'))
    return ids


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    sources_dir = root / "sources"
    report_path = root / "docs" / "reports" / "pdf-fingerprints.md"
    verify_dir = root / ".verify"

    text = report_path.read_text(encoding="utf-8")
    rows = parse_report(text)

    defects = []

    # 1. every source card must appear in the report
    card_ids = []
    for root_, _, files in os.walk(sources_dir):
        for name in files:
            if not name.endswith(".md"):
                continue
            t = (Path(root_) / name).read_text(encoding="utf-8")
            m = re.search(r"^id:\s*(.+)$", t, re.M)
            if m:
                card_ids.append(m.group(1).strip().strip('"'))
    for cid in card_ids:
        if cid not in rows:
            defects.append("missing row for source card: %s" % cid)

    import hashlib
    # 2. re-extraction check when the PDF is held locally
    pdf_index = {}
    if verify_dir.is_dir():
        for r, _, files in os.walk(verify_dir):
            for name in files:
                if not name.lower().endswith(".pdf"):
                    continue
                p = Path(r) / name
                try:
                    pdf_index[hashlib.sha256(p.read_bytes()).hexdigest()] = p
                except OSError:
                    pass

    for cid, (sha, fp, status) in rows.items():
        if fp == "—" or status != "held PDF":
            continue
        pdf = pdf_index.get(sha)
        if pdf is None:
            continue  # cannot re-extract here
        extracted = ptf.extract_text(pdf)
        actual = ptf.fingerprint(extracted)
        if actual != fp:
            defects.append("fingerprint mismatch for %s: report %s, re-extracted %s"
                           % (cid, fp, actual))

    if defects:
        print("PDF fingerprint defects: %d" % len(defects))
        for d in defects[:30]:
            print("  %s" % d)
        return 1
    print("OK: every source card is in the fingerprint report (%d cards, %d with held PDF)"
          % (len(card_ids), sum(1 for r in rows.values() if r[2] == "held PDF")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
