# Published claims — review sheet (decision only, no change applied)

Date: 2026-12-15.

This sheet lists the 18 overstated claims found verbatim in the published site
by `tools/check_published_claims.py`. No page, number, table or value has been
changed. Each row is a decision item: approve the proposed attenuated text
(the sentence the reader would see after the change) or reject it.

Fingerprints: the SHA-256 is computed on the text after normalising whitespace
(strip leading and trailing spaces, collapse every run of whitespace to a single
space), lower-cased, as in `docs/reports/signature-sheet.md`. Recompute with
`printf '%s' "<text>" | sha256sum` after applying the same normalisation.
Two digests are given per row: `SHA256 (current)` for the text published today
and `SHA256 (proposed)` for the attenuated text. The signature binds to these
exact characters.

Classification of the 18 rows:
- 2 rows are in a real page (`docs/glossary.html`), one sentence per row.
- 16 rows are in versioned table exports (`docs/dist/*/tables.json` and
  `tables.csv`). Each is a full sentence living in a table cell (a note field),
  not a bare number or sigla. None of the 16 is a bare cell, so none is
  removed from the list for that reason.
- No row is left without a proposal.

## Section 1 — Glossary (real page, `docs/glossary.html`)

### Order 261 — overstated

- ID: G261
- Source in the queue: `corpus/reference/glossary.md:59`
- Published location: `docs/glossary.html:82`

Published text today:

> The Kyoto Protocol basket covered by the GHG Protocol comprises carbon dioxide (CO2), methane (CH4), nitrous oxide (N2O), hydrofluorocarbons (HFCs), perfluorocarbons (PFCs), sulphur hexafluoride (SF6) and nitrogen trifluoride (NF3). `[GHGP-CORP, ch. 1]`

Proposed attenuated text:

> The Kyoto Protocol basket covered by the GHG Protocol comprises carbon dioxide (CO2), methane (CH4), nitrous oxide (N2O), hydrofluorocarbons (HFCs), perfluorocarbons (PFCs) and sulphur hexafluoride (SF6); nitrogen trifluoride (NF3) is an additional gas a company may report. `[GHGP-CORP, ch. 1]`

What the reader no longer reads: Removes nitrogen trifluoride (NF3) from the list of gases that make up the Kyoto basket. The cited page lists six gases; NF3 is an additional gas a company may report. The reader no longer reads that NF3 is one of the seven basket gases.

- SHA256 (current):  `8091f005922c010b8cae361d6448dd4bbd1b46a38a009c7403dbdbae5028ef7d`
- SHA256 (proposed): `86482308f3e9040a68e2ca770cc6bcccc2157794553e5693d4d1ccb8da6e57b3`

### Order 264 — overstated

- ID: G264
- Source in the queue: `corpus/reference/glossary.md:67`
- Published location: `docs/glossary.html:90`

Published text today:

> Companies may include more, but not less, and must document exclusions. `[GHGP-S3, §5.5]`

Proposed attenuated text:

> Companies may include more, and must disclose and justify any exclusion from the minimum boundary. `[GHGP-S3, §5.4]`

What the reader no longer reads: Removes 'but not less'. The standard allows an exclusion from the minimum boundary when it is disclosed and justified, so 'but not less' is stricter than the standard. The citation moves from §5.5 to §5.4. The reader no longer reads that no category may be left out.

- SHA256 (current):  `c57440216543fae60abd1cdf7914ca8b3a014264fd2e372a232eaece4a007af8`
- SHA256 (proposed): `b9be5190e54f8a2f30a4087e59cffbb769d5ecb138ccd34de05ee1762f0b8448`

## Section 2 — Versioned table exports

| ID | Queue order | File and line | Current text (as published) | Proposed attenuated text | Queue claim that justifies it | SHA256 (current) | SHA256 (proposed) |
|---:|---:|---|---|---|---|---|---|
| T1 | 202 | `docs/dist/v0.2/tables.json:4384` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T2 | 202 | `docs/dist/v0.2/tables.csv:125` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T3 | 202 | `docs/dist/v0.3/tables.json:4640` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T4 | 202 | `docs/dist/v0.3/tables.csv:132` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T5 | 202 | `docs/dist/v0.4/tables.json:4929` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T6 | 245 | `docs/dist/v0.4/tables.json:5663` | The company updated its GHG boundary in 2025, and the adjustments explain small differences from earlier editions. | The company updated its GHG boundary, and the adjustments explain small differences from earlier editions. | The page states the update and that the adjustments explain the discrepancies; it gives no year for the update. | `3aaf830001c5c9b4ed5b1771092f713bec5e71df5c94d73f8f4ee0fbee9af92f` | `e77997bdab223d807b800c91b9f53d21547c30d836ca482384ede7f29e07ed24` |
| T7 | 202 | `docs/dist/v0.4/tables.csv:140` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T8 | 245 | `docs/dist/v0.4/tables.csv:161` | The company updated its GHG boundary in 2025, and the adjustments explain small differences from earlier editions. | The company updated its GHG boundary, and the adjustments explain small differences from earlier editions. | The page states the update and that the adjustments explain the discrepancies; it gives no year for the update. | `3aaf830001c5c9b4ed5b1771092f713bec5e71df5c94d73f8f4ee0fbee9af92f` | `e77997bdab223d807b800c91b9f53d21547c30d836ca482384ede7f29e07ed24` |
| T9 | 202 | `docs/dist/v0.5/tables.json:4929` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T10 | 245 | `docs/dist/v0.5/tables.json:5663` | The company updated its GHG boundary in 2025, and the adjustments explain small differences from earlier editions. | The company updated its GHG boundary, and the adjustments explain small differences from earlier editions. | The page states the update and that the adjustments explain the discrepancies; it gives no year for the update. | `3aaf830001c5c9b4ed5b1771092f713bec5e71df5c94d73f8f4ee0fbee9af92f` | `e77997bdab223d807b800c91b9f53d21547c30d836ca482384ede7f29e07ed24` |
| T11 | 202 | `docs/dist/v0.5/tables.csv:140` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T12 | 245 | `docs/dist/v0.5/tables.csv:161` | The company updated its GHG boundary in 2025, and the adjustments explain small differences from earlier editions. | The company updated its GHG boundary, and the adjustments explain small differences from earlier editions. | The page states the update and that the adjustments explain the discrepancies; it gives no year for the update. | `3aaf830001c5c9b4ed5b1771092f713bec5e71df5c94d73f8f4ee0fbee9af92f` | `e77997bdab223d807b800c91b9f53d21547c30d836ca482384ede7f29e07ed24` |
| T13 | 202 | `docs/dist/v0.6/tables.json:4900` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T14 | 245 | `docs/dist/v0.6/tables.json:5697` | The company updated its GHG boundary in 2025, and the adjustments explain small differences from earlier editions. | The company updated its GHG boundary, and the adjustments explain small differences from earlier editions. | The page states the update and that the adjustments explain the discrepancies; it gives no year for the update. | `3aaf830001c5c9b4ed5b1771092f713bec5e71df5c94d73f8f4ee0fbee9af92f` | `e77997bdab223d807b800c91b9f53d21547c30d836ca482384ede7f29e07ed24` |
| T15 | 202 | `docs/dist/v0.6/tables.csv:131` | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 2025 report says 79% of Scope 3 was calculated with primary data. | The 79% figure is printed on p. | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` | `897d6d2ae0d93d2b1e81ecc199b8243e1e07d79a0ef005a78b097210b3350683` |
| T16 | 245 | `docs/dist/v0.6/tables.csv:152` | The company updated its GHG boundary in 2025, and the adjustments explain small differences from earlier editions. | The company updated its GHG boundary, and the adjustments explain small differences from earlier editions. | The page states the update and that the adjustments explain the discrepancies; it gives no year for the update. | `3aaf830001c5c9b4ed5b1771092f713bec5e71df5c94d73f8f4ee0fbee9af92f` | `e77997bdab223d807b800c91b9f53d21547c30d836ca482384ede7f29e07ed24` |

## Summary

- Entries in this sheet: 18 (2 glossary + 16 table-export).
- Table-cell rows that are bare numbers or sigla rather than sentences: 0.
- Rows left without a proposal: 0.

## Notes

- Order 202: the sentence is correct; the overstatement is the page field
  (381-382). The attenuation is a citation fix, not a wording change.
- Orders 245, 261, 264: the attenuation changes wording per proposals 243, 259
  and 262 in `docs/reports/claim-replacements.md`. No published number changes.
