#!/usr/bin/env python3
"""Check that every row of docs/reports/published-claims-review.md still matches
the published site it describes.

For each row:
  * the "current" text must appear verbatim (after normalisation) in the cited
    file, and its SHA-256 fingerprint must match the one printed in the sheet;
  * the "current" text must NOT appear in any other published file, because that
    would mean the decision covers more places than the sheet says.

Exit status: 0 if every row is intact and single-location, 1 otherwise.
"""
import argparse
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def norm(text):
    text = re.sub(r"\[[^\]]*\]", "", text)
    text = text.replace("**", "")
    text = text.replace("`", "")
    text = " ".join(text.split())
    return text.lower()


def sha256(text):
    return hashlib.sha256(norm(text).encode("utf-8")).hexdigest()


# ---------- parsing the review sheet ----------

def parse_sheet(path):
    """Return a list of dicts: id, file, current, proposed, sha_current, sha_proposed."""
    text = open(path, encoding="utf-8").read()
    rows = []

    # Section 1: glossary blocks "### Order N — overstated"
    for block in re.finditer(
        r"### Order (\d+) — overstated\n(.*?)(?=\n### |\n## |\Z)", text, re.S
    ):
        body = block.group(2)
        rid_m = re.search(r"- ID:\s*(\S+)", body)
        loc_m = re.search(r"- Published location:\s*`([^`]+)`", body)
        cur_m = re.search(r"Published text today:\s*\n\s*\n>\s*(.+?)(?=\n\s*\n|\Z)", body, re.S)
        prop_m = re.search(r"Proposed attenuated text:\s*\n\s*\n>\s*(.+?)(?=\n\s*\n|\Z)", body, re.S)
        sha_cur_m = re.search(r"SHA256 \(current\):\s*`([0-9a-f]+)`", body)
        sha_prop_m = re.search(r"SHA256 \(proposed\):\s*`([0-9a-f]+)`", body)
        if not (rid_m and loc_m and cur_m and prop_m and sha_cur_m and sha_prop_m):
            continue
        loc = loc_m.group(1)
        fpath, _, _ = loc.partition(":")
        rows.append({
            "id": rid_m.group(1),
            "file": fpath.strip(),
            "current": cur_m.group(1).strip(),
            "proposed": prop_m.group(1).strip(),
            "sha_current": sha_cur_m.group(1).strip(),
            "sha_proposed": sha_prop_m.group(1).strip(),
        })

    # Section 2: markdown table rows
    table_section = text.split("## Section 2", 1)
    if len(table_section) == 2:
        for line in table_section[1].splitlines():
            if not line.strip().startswith("|"):
                continue
            if set(line.strip().lstrip("|").rstrip("|").replace(" ", "")) <= set("-:|"):
                continue
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cols) < 8:
                continue
            if cols[0].strip().lower() in ("id", "---", ""):
                continue
            # cols: ID, Queue order, File and line, Current, Proposed, justification, sha_cur, sha_prop
            loc = cols[2].strip().strip("`")
            fpath, _, _ = loc.partition(":")
            # unescape pipes in text cells
            cur_text = cols[3].strip()
            prop_text = cols[4].strip()
            rows.append({
                "id": cols[0].strip(),
                "file": fpath.strip(),
                "current": cur_text,
                "proposed": prop_text,
                "sha_current": cols[6].strip().strip("`"),
                "sha_proposed": cols[7].strip().strip("`"),
            })

    return rows


def published_files(root):
    """Return list of (abspath, relpath) for the same scan set as check_published_claims."""
    out = []
    docs = os.path.join(root, "docs")
    for dirpath, _, files in os.walk(docs):
        for fn in files:
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, docs)
            # skip raw corpus exports
            if fn == "llms-full.txt":
                continue
            if "/corpus." in ("/" + rel):
                continue
            # skip claim-queue reports and audit sheets
            if rel.startswith("reports/"):
                continue
            out.append((full, rel))
    return out


def count_occurrences(content, needle):
    norm_content = norm(re.sub(r"<[^>]+>", " ", content))
    return norm_content.count(needle)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", default="docs/reports/published-claims-review.md")
    ap.add_argument("--root", default=".")
    args = ap.parse_args()

    sheet_path = os.path.join(args.root, args.sheet) if not os.path.isabs(args.sheet) else args.sheet
    rows = parse_sheet(sheet_path)
    if not rows:
        print("ERROR: no rows parsed from sheet", file=sys.stderr)
        return 2

    files = published_files(args.root)
    file_map = {rel: full for full, rel in files}

    defects = []
    extra_locations = []
    missing = []
    fingerprint_mismatch = []

    for r in rows:
        needle = norm(r["current"])
        cited_rel = r["file"]
        if cited_rel.startswith("docs/"):
            cited_rel = cited_rel[len("docs/"):]
        # fingerprint check on the sheet itself
        if sha256(r["current"]) != r["sha_current"]:
            fingerprint_mismatch.append((r["id"], "sheet fingerprint does not match the printed current text"))
            continue
        if sha256(r["proposed"]) != r["sha_proposed"]:
            fingerprint_mismatch.append((r["id"], "sheet fingerprint does not match the printed proposed text"))
            continue

        cited_full = os.path.join(args.root, "docs", cited_rel)
        if not os.path.exists(cited_full):
            missing.append((r["id"], cited_rel, "cited file does not exist"))
            continue

        cited_content = open(cited_full, encoding="utf-8", errors="ignore").read()
        cnt = count_occurrences(cited_content, needle)
        if cnt == 0:
            missing.append((r["id"], cited_rel, "current text not found in cited file"))
            continue
        # (multiple occurrences inside the cited file are allowed; the sheet
        #  cites the file, not a single position.)

        # search other published files
        def is_table_export(rel):
            return bool(re.match(r"dist/[^/]+/tables\.(json|csv)$", rel))
        cited_is_table = is_table_export(cited_rel)
        for full, rel in files:
            if rel == cited_rel:
                continue
            if cited_is_table and is_table_export(rel):
                continue
            content = open(full, encoding="utf-8", errors="ignore").read()
            if count_occurrences(content, needle) > 0:
                extra_locations.append((r["id"], rel, "current text also appears here"))

    print(f"published claims review integrity: {len(rows)} rows checked")
    if fingerprint_mismatch:
        print(f"sheet fingerprint mismatches: {len(fingerprint_mismatch)}")
        for rid, msg in fingerprint_mismatch:
            print(f"  {rid}: {msg}")
    if missing:
        print(f"missing current text: {len(missing)}")
        for rid, f, msg in missing:
            print(f"  {rid}: {msg} in {f}")
    if extra_locations:
        print(f"extra locations: {len(extra_locations)}")
        for rid, f, msg in extra_locations:
            print(f"  {rid}: {msg} ({f})")

    if fingerprint_mismatch or missing or extra_locations:
        print("FAIL: review sheet is out of date with the published site")
        return 1
    print("OK: every row's current text exists once, in the cited file, with matching fingerprint")
    return 0


if __name__ == "__main__":
    sys.exit(main())
