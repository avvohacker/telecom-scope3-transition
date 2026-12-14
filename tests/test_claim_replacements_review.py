"""The review page must hold exactly the proposals that await approval.

`claim-replacements.md` is the record; `claim-replacements-review.md` is the
page the owner signs. A section added, removed or renumbered in one file and
not in the other is a failure, and so is a group count that does not match
its own rows.
"""

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "reports" / "claim-replacements.md"
REVIEW = ROOT / "docs" / "reports" / "claim-replacements-review.md"

SECTION = re.compile(r"^## (\d+)\. ", re.M)
STATE = re.compile(r"\*\*State:\*\* `([^`]+)`")
GROUP = re.compile(r"^## Group (\d) — .* \((\d+)\)$", re.M)
ROW = re.compile(r"^\| (\d+) \|", re.M)


def awaiting_rows():
    text = RECORD.read_text(encoding="utf-8")
    starts = [(m.start(), int(m.group(1))) for m in SECTION.finditer(text)]
    rows = []
    for index, (start, number) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(text)
        state = STATE.search(text[start:end])
        if state and state.group(1) == "awaiting approval":
            rows.append(number)
    return rows


def review_groups():
    text = REVIEW.read_text(encoding="utf-8")
    heads = list(GROUP.finditer(text))
    groups = {}
    for index, head in enumerate(heads):
        end = heads[index + 1].start() if index + 1 < len(heads) else len(text)
        body = text[head.end():end]
        groups[int(head.group(1))] = (int(head.group(2)), [int(n) for n in ROW.findall(body)])
    return groups


class ClaimReplacementsReviewTest(unittest.TestCase):
    def test_the_review_page_exists(self):
        self.assertTrue(REVIEW.is_file(), "docs/reports/claim-replacements-review.md is missing")

    def test_the_page_holds_the_four_groups(self):
        self.assertEqual(sorted(review_groups()), [1, 2, 3, 4])

    def test_the_page_and_the_record_hold_the_same_rows(self):
        record = awaiting_rows()
        listed = [n for _, rows in review_groups().values() for n in rows]
        self.assertEqual(sorted(listed), sorted(record),
                         "the review page and claim-replacements.md disagree on the awaiting rows")
        self.assertEqual(len(listed), len(set(listed)), "a row appears in two groups")

    def test_each_group_count_matches_its_rows(self):
        for number, (declared, rows) in review_groups().items():
            with self.subTest(group=number):
                self.assertEqual(declared, len(rows))

    def test_the_group_counts_add_to_the_awaiting_total(self):
        groups = review_groups()
        total = sum(declared for declared, _ in groups.values())
        self.assertEqual(total, len(awaiting_rows()))
        self.assertIn(f"**Total:** {groups[1][0]} + {groups[2][0]} + {groups[3][0]} + {groups[4][0]} = {total}",
                      REVIEW.read_text(encoding="utf-8"))

    def test_every_row_names_the_three_words_and_the_change(self):
        text = REVIEW.read_text(encoding="utf-8")
        for line in text.splitlines():
            if ROW.match(line):
                with self.subTest(line=line[:40]):
                    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
                    self.assertEqual(len(cells), 3)
                    self.assertTrue(cells[1], "the old sentence needs its three words")
                    self.assertTrue(cells[2], "the row needs the change")


if __name__ == "__main__":
    unittest.main()
