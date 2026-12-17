# Bibliography duplicate and inconsistency check

Date: 2026-12-17. Check of `corpus/reference/bibliography.md` (89 entries)
for duplicate keys, sources cited under different names, and inconsistent
publication years for the same source. No bibliography entry was changed
and no owner decision was opened.

## Method

- Duplicate keys: count of bibliography keys appearing more than once.
- Shared URLs: count of URL values used by more than one entry.
- Same source under different names: pairwise similarity of the entry
  descriptions (threshold 0.8) and check of source cards backing more
  than one key.
- Inconsistent years: entries where the key's year differs from the
  `Published:` year in a way that is not the normal "fiscal-year report
  published the following year" convention.
- Near-miss citation keys: citation keys used in the corpus that are not
  in the bibliography (typo candidates).

## Results

### Duplicate keys

- Duplicate keys found: 0 (all 89 keys are unique).

### Shared URLs

- URLs shared by more than one entry: 0 (all 89 URLs are distinct).

### Same source cited under different names

- Candidate groups found: 2, both legitimate annual editions of the same
  series, not duplicates:
  - `DT-AR-2024` (pub. 2025) and `DT-AR-2025` (pub. 2026) — Deutsche
    Telekom annual reports for fiscal years 2024 and 2025.
  - `GSMA-MNZ-2024` (pub. 2024) and `GSMA-MNZ-2025` (pub. 2025) —
    GSMA Mobile Net Zero reports for 2024 and 2025.
- Source cards backing more than one bibliography key: 0.
- Other near-duplicate key names (e.g. `EQUINIX-2025` vs
  `EQUINIX-REPORT-2025`, `GHGP-ISO-2026` vs `GHGP-S3-ISO-2026`,
  `ATT-2025` vs `ATT-GHG-2025`) resolve to distinct documents with
  distinct URLs and distinct content; they are not duplicates.

### Inconsistent years

- Entries where the key year differs from the `Published:` year: 28, all
  following the normal convention (a report for fiscal year N is published
  in year N+1), or using the document number rather than a year (ITU
  recommendations, ISO standard, `ISO-IEC-30134-2`).
- Inconsistent years found: 0.

### Near-miss citation keys

- Citation keys used in the corpus but absent from the bibliography: 0
  (the only match, `CSRD`, comes from a markdown link label, not a
  citation).

## Proposed normalisation

None required. No duplicate keys, shared URLs, same-source aliases or
inconsistent years were found beyond the legitimate edition variants
listed above, which are correctly distinguished by year in the key name.

## Summary

- Bibliography entries checked: 89
- Duplicate keys: 0
- Shared URLs: 0
- Same-source-different-name (beyond legitimate editions): 0
- Inconsistent years: 0
- Near-miss citation keys: 0
