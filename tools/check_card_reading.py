#!/usr/bin/env python3
"""Count the rows of card-reading.json and compare them with the report's prose.

The report prints its counts in two tables of `docs/reports/card-reading.md`: the
`## Result` table and the card-state table. This script recomputes every count from
`docs/reports/card-reading.json` and fails (exit 1) when a number printed in the
report disagrees with the rows it claims to summarise.

Standard library only. No network access, no document reading.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "docs" / "reports" / "card-reading.json"
MD_PATH = ROOT / "docs" / "reports" / "card-reading.md"

RESULT_LABELS = {
    "Cards read": "cards",
    "Figures registered in total": "figures",
    "Card value matches the page": "match",
    "Card value differs from the page": "differ",
    "No card value to compare (the card names no figure)": "no_card_value",
    "Image-only table (page opened, no text)": "image_only",
    "Card and page differ in something other than the figure": "note",
    "Page placings that differ from what the card says": "placings",
    "Documents that could not be opened": "not_opened",
}


def count_rows(data: dict) -> dict:
    rows = data["rows"]
    cards = data["cards"]
    placings = data["placeings"]

    states = {"match": 0, "differ": 0, "no card value": 0,
              "image-only": 0, "note": 0}
    for row in rows:
        state = row["state"]
        if state not in states:
            raise SystemExit("unknown row state: %r" % state)
        states[state] += 1

    checkable = {}
    rests = {"page": 0, "partly": 0, "nothing": 0}
    for card in cards.values():
        key = card["checkable"]
        checkable[key] = checkable.get(key, 0) + 1
        rests[card["rests"]] += 1

    # Placings differ per (card, card-named place, page that prints). One placing
    # may carry several figure rows, so the report prints both numbers
    # ("4 (10 figure rows)").
    distinct = {(e["card"], e["card_says"], e["page_prints"]) for e in placings}
    placing_rows = len(placings)

    return {
        "cards": len(cards),
        "figures": len(rows),
        "match": states["match"],
        "differ": states["differ"],
        "no_card_value": states["no card value"],
        "image_only": states["image-only"],
        "note": states["note"],
        "placings": len(distinct),
        "placing_rows": placing_rows,
        "checkable": checkable,
        "rests": rests,
        "not_opened": checkable.get("not opened", 0),
        "order": len(data["order"]),
    }


def read_result_table(text: str) -> dict:
    """Parse the `## Result` markdown table into {label: (count, extra)}."""
    section = text.split("## Result", 1)[1].split("\n## ", 1)[0]
    found = {}
    for line in section.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 2 or not cells[0].startswith(("|", "`")) and cells[0] == "":
            continue
        label, value = cells
        if label in RESULT_LABELS:
            match = re.search(r"(\d+)", value)
            if not match:
                raise SystemExit("no number in row %r" % label)
            extra = re.search(r"(\d+)\s+figure rows", value)
            found[RESULT_LABELS[label]] = (
                int(match.group(1)),
                int(extra.group(1)) if extra else None,
            )
    return found


def read_state_table(text: str) -> dict:
    """Parse the card-state table (`| State | Cards |`) into {state: count}."""
    section = text.split("**Can the figures the cards name be checked", 1)[1]
    section = section.split("\n## ", 1)[0]
    found = {}
    for line in section.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 2:
            continue
        state = cells[0].strip("` ")
        if state in {"readable", "no figure named", "image-only", "not opened"}:
            found[state] = int(cells[1])
    return found


def main() -> int:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    text = MD_PATH.read_text(encoding="utf-8")
    counted = count_rows(data)
    printed = read_result_table(text)
    printed_states = read_state_table(text)

    problems = []

    print("Counts recomputed from docs/reports/card-reading.json")
    print("  orders (cards listed)          %d" % counted["order"])
    print("  figures (rows)                 %d" % counted["figures"])
    print("  matching                       %d" % counted["match"])
    print("  differing                      %d" % counted["differ"])
    print("  rows with no figure            %d" % counted["no_card_value"])
    print("  image-only                     %d" % counted["image_only"])
    print("  notes                          %d" % counted["note"])
    print("  placings that differ           %d (%d figure rows)"
          % (counted["placings"], counted["placing_rows"]))
    print("  cards                          %d" % counted["cards"])
    for state in sorted(counted["checkable"]):
        print("    %-16s %d" % (state, counted["checkable"][state]))
    print("  cards resting on a read page   %d" % counted["rests"]["page"])
    print("  cards resting partly           %d" % counted["rests"]["partly"])
    print("  cards resting on nothing       %d" % counted["rests"]["nothing"])

    print("\nCounts printed in the report")
    for label, key in RESULT_LABELS.items():
        if key not in printed:
            problems.append("the report has no row for %r" % label)
            continue
        value, extra = printed[key]
        print("  %-64s %d" % (label, value))
        if key == "placings" and extra is not None and extra != counted["placing_rows"]:
            problems.append("placings: report says %d figure rows, rows give %d"
                            % (extra, counted["placing_rows"]))
        if value != counted[key]:
            problems.append("%s: report says %d, rows give %d"
                            % (key, value, counted[key]))
    for state, value in printed_states.items():
        print("  %-64s %d" % (state + " (cards)", value))
        if value != counted["checkable"].get(state, 0):
            problems.append("%s: report says %d cards, rows give %d"
                            % (state, value, counted["checkable"].get(state, 0)))
    for state in counted["checkable"]:
        if state not in printed_states:
            problems.append("the report has no state row for %r" % state)

    if problems:
        print("\nDISAGREEMENT between the report and its rows:")
        for problem in problems:
            print("  - " + problem)
        return 1
    print("\nThe report and the rows agree on every count.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
