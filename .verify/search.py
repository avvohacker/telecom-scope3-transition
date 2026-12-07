#!/usr/bin/env python3
"""Search extracted PDF text and report file, PDF page and context."""
import argparse
import pathlib
import re
import sys

TEXT_DIR = pathlib.Path(".verify/text")
PAGE_RE = re.compile(r"\n===== PDFPAGE (\d+) =====\n")


def pages_of(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    parts = PAGE_RE.split(text)
    # parts: ['', '1', 'body1', '2', 'body2', ...]
    for i in range(1, len(parts), 2):
        yield int(parts[i]), parts[i + 1]


def normalise(value):
    value = value.replace("\u2019", "'").replace("\u2018", "'")
    value = value.replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", value).strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("queries", help="file with lines 'label|regex'")
    parser.add_argument("--max", type=int, default=3, help="max matches per query")
    parser.add_argument("--window", type=int, default=220, help="context chars")
    parser.add_argument("--only", default="", help="restrict to files whose name contains this text")
    args = parser.parse_args()

    queries = []
    for line in pathlib.Path(args.queries).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        label, pattern = line.split("|", 1)
        queries.append((label, re.compile(pattern, re.IGNORECASE)))

    files = sorted(TEXT_DIR.glob("*.txt"))
    if args.only:
        files = [path for path in files if args.only in path.stem]
    for label, pattern in queries:
        print(f"\n### {label}")
        found = 0
        for path in files:
            for page, body in pages_of(path):
                flat = normalise(body)
                match = pattern.search(flat)
                if not match:
                    continue
                start = max(0, match.start() - args.window // 2)
                end = min(len(flat), match.end() + args.window // 2)
                snippet = flat[start:end]
                print(f"  {path.stem} p.{page}: ...{snippet}...")
                found += 1
                if found >= args.max:
                    break
            if found >= args.max:
                break
        if not found:
            print("  NO MATCH")


if __name__ == "__main__":
    main()
