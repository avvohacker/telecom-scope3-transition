#!/usr/bin/env python3
"""Fetch one web source, archive it locally and print its normalized fingerprint.

The local copy is written under .web-archive/ (gitignored): the text of third
parties is not redistributed. The public report stores only the fingerprint,
the retrieval timestamp, the address and the HTTP status code.

Normalization (so a reader can reproduce the fingerprint from their own copy):

  - decode the response as UTF-8 (replace invalid bytes);
  - remove HTML tags;
  - collapse every run of whitespace to a single space;
  - strip leading and trailing whitespace;
  - SHA-256 of the resulting string encoded as UTF-8.

Usage:
    python3 tools/web_source_archive.py --url <url> --id <source-id>
    python3 tools/web_source_archive.py --url <url> --id <source-id> --json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_DIR = ROOT / ".web-archive"
USER_AGENT = "Mozilla/5.0 (compatible; telecom-scope3-transition-verifier/1.0)"
TIMEOUT = 30


def normalize(text):
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def fetch(url):
    """Return (status_code, raw_bytes, error_string)."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.getcode(), resp.read(), ""
    except urllib.error.HTTPError as e:
        try:
            body = e.read()
        except Exception:
            body = b""
        return e.code, body, ""
    except Exception as e:  # network, timeout, ssl, ...
        return 0, b"", "%s: %s" % (type(e).__name__, str(e))


def archive(url, sid):
    status, raw, err = fetch(url)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    ok = 200 <= status < 400 and not err
    text = raw.decode("utf-8", errors="replace") if (raw and ok) else ""
    norm = normalize(text) if (raw and ok) else ""
    fp = hashlib.sha256(norm.encode("utf-8")).hexdigest() if (raw and ok) else ""
    record = {
        "id": sid,
        "url": url,
        "timestamp_utc": timestamp,
        "http_status": status,
        "error": err,
        "bytes": len(raw) if raw else 0,
        "fingerprint": fp,
        "normalized_chars": len(norm),
        "archived": bool(raw and ok),
    }
    if raw and ok:
        ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
        out = ARCHIVE_DIR / ("%s.html" % sid)
        out.write_bytes(raw)
        record["archive_file"] = str(out.relative_to(ROOT))
    else:
        record["archive_file"] = ""
        # remove any stale archive from a previous run
        stale = ARCHIVE_DIR / ("%s.html" % sid)
        if stale.is_file():
            stale.unlink()
    return record


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True)
    parser.add_argument("--id", required=True)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    record = archive(args.url, args.id)
    if args.json:
        print(json.dumps(record, indent=2))
    else:
        print("%s %s %s" % (record["id"], record["http_status"], record["fingerprint"]))
    return 0 if record["http_status"] and 200 <= record["http_status"] < 400 else 1


if __name__ == "__main__":
    raise SystemExit(main())
