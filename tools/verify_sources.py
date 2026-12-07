#!/usr/bin/env python3
"""Verify source cards by downloading PDFs and checking SHA-256, byte size, and page count.

Usage:
    python3 tools/verify_sources.py --limit 10
    python3 tools/verify_sources.py --only GHGP-S3 --only PCAF
    python3 tools/verify_sources.py --limit 5 --only GHGP-S3 PCAF SBTI-CNZS

Options:
    --limit N       Maximum number of cards to check (default: all downloadable)
    --only KEY      Check only the given key (repeatable). Cannot be used with --limit.
    --delay SEC     Seconds to wait between downloads (default: 2)
    --cache DIR     Cache directory for downloaded PDFs (default: sources_cache)
"""

import argparse
import hashlib
import os
import re
import sys
import time
import urllib.request
from urllib.error import HTTPError, URLError

# --- Paths ---
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES_DIR = os.path.join(PROJECT_ROOT, "sources")
DOCS_SOURCES_DIR = os.path.join(PROJECT_ROOT, "docs", "sources")
CACHE_DIR = os.path.join(PROJECT_ROOT, "sources_cache")
GITIGNORE_PATH = os.path.join(PROJECT_ROOT, ".gitignore")


# Ensure cache directory exists
os.makedirs(CACHE_DIR, exist_ok=True)


# --- PDF page count from raw bytes ---
def count_pdf_pages(data: bytes) -> int | None:
    """Count pages by occurrences of /Type /Page in PDF content."""
    try:
        text = data.decode("latin-1")
    except Exception:
        return None
    pages = re.findall(r"/Type\s+/Page", text)
    return len(pages) if pages else None


# --- Parse front matter from .md file ---
def parse_front_matter(filepath: str) -> dict | None:
    """Parse the YAML front matter from an .md file.

    Returns dict with: title, url, file_url, bytes, sha256, pages
    or None if no front matter found.
    """
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    except Exception:
        return None

    mm = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not mm:
        return None

    fm_text = mm.group(1)
    fields = {}

    # title
    m = re.search(r'title:\s*"([^"]*)"', fm_text)
    if m:
        fields["title"] = m.group(1)

    # url
    m = re.search(r'url:\s*(https?[^\s]+)', fm_text)
    if m:
        fields["url"] = m.group(1)

    # file_url
    m = re.search(r'file_url:\s*(https?[^\s]+)', fm_text)
    if m:
        fields["file_url"] = m.group(1)

    # bytes
    m = re.search(r'bytes:\s*(\d+)', fm_text)
    if m:
        fields["bytes"] = int(m.group(1))

    # sha256
    m = re.search(r'sha256:\s*(\S+)', fm_text)
    if m:
        fields["sha256"] = m.group(1)

    # pages
    m = re.search(r'pages:\s*(\d+)', fm_text)
    if m:
        fields["pages"] = int(m.group(1))

    return fields if fields else None


# --- Download a URL to cache directory ---
def download_to_cache(url: str, cache_dir: str) -> str | None:
    """Download a URL to cache_dir and return the local file path, or None on failure."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Codebuff-Verify-Sources/1.0"})
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()
        # Extract filename from URL
        filename = os.path.basename(url)
        if not filename or filename == "/":
            filename = "downloaded.pdf"
        # Sanitize filename
        filename = re.sub(r"[^\w\-\.\_]", "_", filename)
        filepath = os.path.join(cache_dir, filename)
        with open(filepath, "wb") as f:
            f.write(data)
        return filepath
    except HTTPError as e:
        print(f"  HTTP error {e.code} for {url}", file=sys.stderr)
        return None
    except URLError as e:
        print(f"  URL error {e.reason} for {url}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"  Error downloading {url}: {e}", file=sys.stderr)
        return None


# --- Main verification for a single key ---
def verify_key(key_name: str, args) -> dict:
    """Verify a single source key.

    Returns a dict with verdict and all relevant fields.
    """
    # Find the .md file matching this key
    md_file = None
    md_root = None
    for root, dirs, fn in os.walk(SOURCES_DIR):
        for f in fn:
            if not f.endswith(".md"):
                continue
            fp = os.path.join(root, f)
            with open(fp, "r", encoding="utf-8", errors="replace") as fh:
                c = fh.read()
            if re.search(key_name, c, re.IGNORECASE):
                md_file = fp
                md_root = root
                break
        if md_file:
            break

    if md_file is None:
        return {
            "key": key_name,
            "title": key_name,
            "url": None,
            "declared_sha": None,
            "declared_bytes": None,
            "declared_pages": None,
            "computed_sha": None,
            "computed_bytes": None,
            "computed_pages": None,
            "verdict": "not-found",
        }

    fm = parse_front_matter(md_file)
    if fm is None:
        return {
            "key": key_name,
            "title": key_name,
            "url": None,
            "declared_sha": None,
            "declared_bytes": None,
            "declared_pages": None,
            "computed_sha": None,
            "computed_bytes": None,
            "computed_pages": None,
            "verdict": "no-frontmatter",
        }

    title = fm.get("title", key_name)
    declared_sha = fm.get("sha256")
    declared_bytes = fm.get("bytes")
    declared_pages = fm.get("pages")
    file_url = fm.get("file_url") or fm.get("url")

    # If no downloadable URL, mark as no-url
    if not file_url:
        return {
            "key": key_name,
            "title": title,
            "url": fm.get("url"),
            "declared_sha": declared_sha,
            "declared_bytes": declared_bytes,
            "declared_pages": declared_pages,
            "computed_sha": None,
            "computed_bytes": None,
            "computed_pages": None,
            "verdict": "no-url",
        }

    # Download the PDF
    time.sleep(args.delay)
    cache_path = download_to_cache(file_url, CACHE_DIR)
    if cache_path is None:
        return {
            "key": key_name,
            "title": title,
            "url": file_url,
            "declared_sha": declared_sha,
            "declared_bytes": declared_bytes,
            "declared_pages": declared_pages,
            "computed_sha": None,
            "computed_bytes": None,
            "computed_pages": None,
            "verdict": "unreachable",
        }

    # Compute SHA-256 and byte size
    with open(cache_path, "rb") as f:
        file_data = f.read()

    computed_sha = hashlib.sha256(file_data).hexdigest()
    computed_bytes = len(file_data)

    # Count pages
    computed_pages = count_pdf_pages(file_data)

    # Clean up cache file
    try:
        os.remove(cache_path)
    except Exception:
        pass

    # Determine verdict
    sha_match = declared_sha is not None and computed_sha == declared_sha
    bytes_match = declared_bytes is not None and computed_bytes == declared_bytes
    pages_match = declared_pages is not None and computed_pages == declared_pages

    if sha_match and bytes_match and pages_match:
        verdict = "ok"
    elif not sha_match and not bytes_match and not pages_match:
        verdict = "mismatch"
    else:
        # Partial match or mixed results
        verdict = "mismatch"

    return {
        "key": key_name,
        "title": title,
        "url": file_url,
        "declared_sha": declared_sha,
        "declared_bytes": declared_bytes,
        "declared_pages": declared_pages,
        "computed_sha": computed_sha,
        "computed_bytes": computed_bytes,
        "computed_pages": computed_pages,
        "verdict": verdict,
    }


# --- Collect all keys from sources directory ---
def collect_keys(only_keys: list | None = None, limit: int | None = None) -> list:
    """Collect keys to check from the sources directory."""

    keys_to_check = []

    if only_keys:
        keys_to_check = list(only_keys)
    else:
        # Walk sources directory and collect keys from front matter
        seen = set()
        for root, dirs, fn in os.walk(SOURCES_DIR):
            for f in fn:
                if not f.endswith(".md"):
                    continue
                fp = os.path.join(root, f)
                with open(fp, "r", encoding="utf-8", errors="replace") as fh:
                    c = fh.read()
                mm = re.search(r"^---\n(.*?)\n---", c, re.DOTALL)
                if not mm:
                    continue
                fm = mm.group(1)
                # Extract key from id: field or use filename
                m = re.search(r"id:\s*(\S+)", fm)
                key = m.group(1) if m else os.path.splitext(f)[0]
                # Normalize key for matching
                key_norm = key.lower().replace("-", "-")
                if key_norm not in seen:
                    seen.add(key_norm)
                    keys_to_check.append(key)

    # If --limit set, truncate
    if limit is not None and len(keys_to_check) > limit:
        keys_to_check = keys_to_check[:limit]

    return keys_to_check


# --- Main entry point ---
def main():
    parser = argparse.ArgumentParser(description="Verify source cards by downloading PDFs")
    parser.add_argument("--limit", type=int, default=None,
                        help="Maximum number of cards to check (default: all downloadable)")
    parser.add_argument("--only", action="append", default=[],
                        help="Check only this key (repeatable). Cannot be used with --limit.")
    parser.add_argument("--delay", type=float, default=2.0,
                        help="Seconds to wait between downloads (default: 2)")
    parser.add_argument("--cache", default="sources_cache",
                        help="Cache directory for downloaded PDFs")
    global args
    args = parser.parse_args()

    # If --only is used, override mode (--limit = len of --only)
    if args.only:
        args.limit = len(args.only)

    # Collect keys to check
    keys_to_check = collect_keys(only_keys=args.only if args.only else None,
                                  limit=args.limit)

    print(f"Verifying {len(keys_to_check)} source cards (cache: {CACHE_DIR})...")
    print("=" * 80)

    results = []
    for i, key in enumerate(keys_to_check, 1):
        print(f"\n[{i}/{len(keys_to_check)}] Checking key: {key}")
        result = verify_key(key, args)
        results.append(result)

        # Print per-card summary
        v = result["verdict"]
        print(f"  title: {result['title']}")
        print(f"  url: {result['url'] or 'N/A'}")
        print(f"  declared_sha: {result['declared_sha'] or 'N/A'}")
        print(f"  declared_bytes: {result['declared_bytes'] or 'N/A'}")
        print(f"  declared_pages: {result['declared_pages'] or 'N/A'}")
        print(f"  computed_sha: {result['computed_sha'] or 'N/A'}")
        print(f"  computed_bytes: {result['computed_bytes'] or 'N/A'}")
        print(f"  computed_pages: {result['computed_pages'] or 'N/A'}")
        print(f"  verdict: {v}")

    # Print summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    counts = {}
    for r in results:
        v = r["verdict"]
        counts[v] = counts.get(v, 0) + 1

    for verdict, count in sorted(counts.items()):
        print(f"  {verdict}: {count}")

    ok_count = counts.get("ok", 0)
    mismatch_count = counts.get("mismatch", 0)
    unreachable_count = counts.get("unreachable", 0)
    no_url_count = counts.get("no-url", 0)

    print(f"\nOK: {ok_count}, Mismatch: {mismatch_count}, Unreachable: {unreachable_count}, No URL: {no_url_count}")

    # Exit
    sys.exit(0)


if __name__ == "__main__":
    main()