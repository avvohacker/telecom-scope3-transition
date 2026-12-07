#!/usr/bin/env python3
"""Print selected PDF pages from the extracted text."""
import pathlib
import re
import sys

name, start, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
text = pathlib.Path(f".verify/text/{name}.txt").read_text(encoding="utf-8", errors="replace")
parts = re.split(r"\n===== PDFPAGE (\d+) =====\n", text)
for i in range(1, len(parts), 2):
    page = int(parts[i])
    if start <= page <= end:
        body = re.sub(r"\s+", " ", parts[i + 1]).strip()
        print(f"\n--- {name} PDFPAGE {page} ---\n{body}")
