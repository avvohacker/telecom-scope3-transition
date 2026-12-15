#!/usr/bin/env python3
"""Apply approved rows of docs/reports/published-claims-review.md.

Usage:
  apply_published_claims_review.py --ids G261,T3 [--dry-run] [--sheet PATH]

Without --apply nothing is written: --dry-run is the default. Pass --apply to
write. Each approved id is applied only if all of these hold:
  * the id exists in the sheet;
  * the current text's fingerprint matches the one printed in the sheet;
  * the current text occurs exactly once in the cited file;
  * the proposed text differs from the current text.
Otherwise the id is refused and nothing is written for it.

The script never touches a file or a row that is not in the approved list.
Before writing it prints a preview of the change.
"""
import argparse
import hashlib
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


def parse_sheet(path):
    text = open(path, encoding="utf-8").read()
    rows = {}
    # Section 1 glossary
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
        rows[rid_m.group(1)] = {
            "id": rid_m.group(1),
            "file": fpath.strip(),
            "current": cur_m.group(1).strip(),
            "proposed": prop_m.group(1).strip(),
            "sha_current": sha_cur_m.group(1).strip(),
            "sha_proposed": sha_prop_m.group(1).strip(),
        }
    # Section 2 table
    table_section = text.split("## Section 2", 1)
    if len(table_section) == 2:
        for line in table_section[1].splitlines():
            if not line.strip().startswith("|"):
                continue
            if set(line.strip().lstrip("|").rstrip("|").replace(" ", "")) <= set("-:|"):
                continue
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cols) < 8 or cols[0].strip().lower() in ("id",):
                continue
            loc = cols[2].strip().strip("`")
            fpath, _, _ = loc.partition(":")
            rows[cols[0].strip()] = {
                "id": cols[0].strip(),
                "file": fpath.strip(),
                "current": cols[3].strip(),
                "proposed": cols[4].strip(),
                "sha_current": cols[6].strip().strip("`"),
                "sha_proposed": cols[7].strip().strip("`"),
            }
    return rows


def core_of(text):
    return norm(text)


def locate(raw, current_text):
    """Return (start, end) raw indices of the occurrence of current_text in raw,
    including a trailing <code>[...]</code> citation when present. Returns
    (None, count) when not found or not unique."""
    needle = norm(current_text)
    tagged = re.sub(r"<[^>]+>", " ", raw)
    norm_raw = norm(tagged)
    count = norm_raw.count(needle)
    if count == 0:
        return None, 0
    if count != 1:
        return None, count

    words = needle.split()
    pattern = r"\s+".join(re.escape(w) for w in words)
    m = re.search(pattern, raw, re.IGNORECASE)
    if not m:
        return None, count
    start, end = m.start(), m.end()
    # include a trailing citation <code>[...]</code> (glossary style)
    tail = raw[end:]
    m2 = re.match(r"\s*<code>\[[^\]]*\]</code>", tail)
    if m2:
        end = end + m2.end()
    return (start, end), count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True, help="comma or space separated list of ids")
    ap.add_argument("--sheet", default="docs/reports/published-claims-review.md")
    ap.add_argument("--root", default=".")
    ap.add_argument("--dry-run", action="store_true", default=True,
                    help="preview only, write nothing (default)")
    ap.add_argument("--apply", action="store_true", help="actually write changes")
    args = ap.parse_args()

    dry_run = not args.apply

    root = args.root
    sheet_path = args.sheet if os.path.isabs(args.sheet) else os.path.join(root, args.sheet)
    rows = parse_sheet(sheet_path)

    ids = [x.strip() for x in re.split(r"[,\s]+", args.ids) if x.strip()]

    applied = []
    refused = []
    previews = []

    for rid in ids:
        if rid not in rows:
            refused.append((rid, "unknown id (not in sheet)"))
            continue
        r = rows[rid]
        fpath = os.path.join(root, r["file"])
        if not os.path.exists(fpath):
            refused.append((rid, f"cited file does not exist: {r['file']}"))
            continue

        # fingerprint check on sheet
        if sha256(r["current"]) != r["sha_current"]:
            refused.append((rid, "current-text fingerprint in sheet does not match"))
            continue
        if sha256(r["proposed"]) != r["sha_proposed"]:
            refused.append((rid, "proposed-text fingerprint in sheet does not match"))
            continue

        raw = open(fpath, encoding="utf-8").read()
        needle = norm(r["current"])
        proposed_norm = norm(r["proposed"])

        if proposed_norm == needle:
            refused.append((rid, "proposed text is identical to current text"))
            continue

        span, count = locate(raw, r["current"])
        if count == 0:
            refused.append((rid, "current text not found in cited file (fingerprint mismatch)"))
            continue
        if count != 1:
            refused.append((rid, f"current text appears {count} times in the cited file"))
            continue
        if span is None:
            refused.append((rid, "could not locate the single occurrence"))
            continue

        start, end = span
        preview = {
            "id": rid,
            "file": r["file"],
            "before": raw[start:end],
            "after": r["proposed"],
        }
        previews.append(preview)

        if dry_run:
            continue

        proposed = r["proposed"]
        if fpath.endswith(".html"):
            proposed = re.sub(r"`(\[[^\]]*\])`", r"<code>\1</code>", proposed)
        # apply: replace raw span with proposed text
        new_raw = raw[:start] + proposed + raw[end:]
        # write
        with open(fpath, "w", encoding="utf-8") as fh:
            fh.write(new_raw)
        applied.append(rid)

    # print previews
    for p in previews:
        print(f"--- {p['id']}  {p['file']}")
        print("PREVIEW (before):")
        print(p["before"])
        print("PREVIEW (after):")
        print(p["after"])
        print()

    print(f"ids requested: {len(ids)}")
    print(f"refused: {len(refused)}")
    for rid, reason in refused:
        print(f"  REFUSED {rid}: {reason}")
    print(f"eligible: {len(previews)}")
    if dry_run:
        print("DRY RUN: no files written")
    else:
        print(f"applied: {len(applied)}")
        for rid in applied:
            print(f"  APPLIED {rid}")

    if refused:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
