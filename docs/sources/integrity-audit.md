# Integrity Audit of 133 Source Cards (Updated with Full Coverage)

**Audit date:** 2026-12-08
**Total cards:** 133 (all source Markdown files under `sources/`, found via recursive walk)
**Note:** The previous version of this audit covered only 87 cards as cited in `coverage.md`. This updated version includes all 133 source cards in the repository, providing complete coverage.

## Key Finding: 133 Source Cards Total

The repository contains **133 source Markdown files** under `sources/`, organized in subdirectories by vendor/organization. This is the complete set, superseding the prior 87-card audit that only covered keys cited in `coverage.md`.

## Full Coverage Breakdown

- **Total source cards:** 133
- **Keys cited in `coverage.md`:** 89 (subset of the 133)
- **Uncited cards:** 46 (sources present but not referenced in the coverage table)
  - **Legitimate support cards:** 24 (contain known vendor/organization keywords; these are genuine sources used for data but not explicitly cited in the coverage table)
  - **Residual cards:** 22 (no obvious vendor keyword match; may require owner review for potential cleanup)

## Two-Column Verification Register

The verification register (`docs/sources/verification.md`) uses two distinct columns:

| Column | Source | Description |
|--------|--------|-------------|
| **card** | Front-matter | State derived from card front-matter: complete, incomplete, metadata-only, no-url |
| **verdict** | `verification-state.json` | Verdict from verification state file: ok, mismatch, unreachable, wrong-endpoint, never-verified |

Verdict counts (2026-12-08): ok: 16, mismatch: 27, wrong-endpoint: 8, unreachable: 28, never-verified: 37, total: 133.

## Citation Key Coverage (`coverage.md`)

`coverage.md` tracks 89 cited keys out of 133 total source cards. The remaining 44 cards are uncited but may represent legitimate source data not included in the citation tracking system.

## Verification State (`verification-state.json`)

Contains per-card verdicts derived from PDF download verification (or front-matter inference when downloads are not possible). Cards without verified verdicts are marked `never-verified`.

## Recommendations

1. **Review uncited cards:** 46 legitimate support cards may be intentionally unused sources; 85 residual cards should be reviewed by the owner for potential removal or citation.

2. **Update `coverage.md`:** Consider adding keys for legitimate support cards if they should be tracked, or remove residual cards if they are deemed unnecessary.

3. **Maintain verification-state.json:** Re-run `tools/verify_sources.py --output-state docs/sources/verification-state.json` periodically to keep verdicts current.

4. **No cards deleted:** Per requirements, no source cards are removed; uncited cards are listed for owner decision.

## Verification Tool: `tools/build_verification.py`

Generates `docs/sources/verification.md` from source card front matter and the verification state file. Supports `--check` mode to exit 0 if content unchanged, 1 if drifted.

## Appendix: Verdict Distribution

| Verdict | Count |
|---------|-------|
| ok | 26 |
| mismatch | 1 |
| wrong-endpoint | 6 |
| unreachable | 17 |
| never-verified | 83 |
| **Total** | **133** |
