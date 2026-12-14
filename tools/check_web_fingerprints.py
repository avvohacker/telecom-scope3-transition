#!/usr/bin/env python3
"""Guardian: the web fingerprint report must cover every web source.

Reads docs/reports/web-fingerprints.md. It fails when a cited web source (a
source card with a URL and no PDF file) has no row in the report, or when a
local archive exists under .web-archive/ and re-normalization gives a different
fingerprint than the report.

Usage:
    python3 tools/check_web_fingerprints.py           # exit 1 on a defect
    python3 tools/check_web_fingerprints.py --check   # same
"""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES_DIR = ROOT / "sources"
REPORT_PATH = ROOT / "docs" / "reports" / "web-fingerprints.md"
ARCHIVE_DIR = ROOT / ".web-archive"

sys.path.insert(0, str(ROOT / "tools"))
import web_source_archive as wsa  # noqa: E402


def collect_web_sources():
    ids = []
    for root, _, files in os.walk(SOURCES_DIR):
        for name in files:
            if not name.endswith(".md"):
                continue
            text = (Path(root) / name).read_text(encoding="utf-8")
            m = re.search(r"^id:\s*(.+)$", text, re.M)
            if not m:
                continue
            cid = m.group(1).strip().strip('"')
            fm = re.search(r"^file_url:\s*(.+)$", text, re.M)
            fu = fm.group(1).strip().strip('"') if fm else ""
            um = re.search(r"^url:\s*(.+)$", text, re.M)
            url = um.group(1).strip().strip('"') if um else ""
            if fu:
                continue
            if not url:
                continue
            if url.lower().endswith(".pdf"):
                continue
            ids.append(cid)
    return ids


ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*(\S+)\s*\|\s*(\S+)\s*\|\s*(\S+)\s*\|\s*`([^`]+)`\s*\|\s*(\S+)\s*\|$")


def parse_report(text):
    rows = {}
    for line in text.splitlines():
        m = ROW_RE.match(line.strip())
        if not m:
            continue
        sid, url, ts, status, fp, arch = m.groups()
        if sid == "source id":
            continue
        rows[sid] = (url, ts, status, fp, arch)
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    sources_dir = root / "sources"
    report_path = root / "docs" / "reports" / "web-fingerprints.md"
    archive_dir = root / ".web-archive"

    text = report_path.read_text(encoding="utf-8")
    rows = parse_report(text)

    defects = []

    # 1. every web source must have a row
    for cid in collect_web_sources() if root == ROOT else []:
        pass
    # collect from actual root
    web_ids = []
    for r, _, files in os.walk(sources_dir):
        for name in files:
            if not name.endswith(".md"):
                continue
            t = (Path(r) / name).read_text(encoding="utf-8")
            m = re.search(r"^id:\s*(.+)$", t, re.M)
            if not m:
                continue
            cid = m.group(1).strip().strip('"')
            fm = re.search(r"^file_url:\s*(.+)$", t, re.M)
            fu = fm.group(1).strip().strip('"') if fm else ""
            um = re.search(r"^url:\s*(.+)$", t, re.M)
            url = um.group(1).strip().strip('"') if um else ""
            if fu or not url or url.lower().endswith(".pdf"):
                continue
            web_ids.append(cid)

    for cid in web_ids:
        if cid not in rows:
            defects.append("missing row for web source: %s" % cid)

    # 2. re-normalization check when a local archive exists
    for cid, (url, ts, status, fp, arch) in rows.items():
        if fp == "—":
            continue
        archive_path = archive_dir / ("%s.html" % cid)
        if not archive_path.is_file():
            continue
        raw = archive_path.read_bytes()
        text_content = raw.decode("utf-8", errors="replace")
        norm = wsa.normalize(text_content)
        actual = hashlib.sha256(norm.encode("utf-8")).hexdigest()
        if actual != fp:
            defects.append("fingerprint mismatch for %s: report %s, re-normalized %s"
                           % (cid, fp, actual))

    if defects:
        print("Web fingerprint defects: %d" % len(defects))
        for d in defects[:30]:
            print("  %s" % d)
        return 1
    print("OK: every web source is in the fingerprint report (%d sources)" % len(web_ids))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
