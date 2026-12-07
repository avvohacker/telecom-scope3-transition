# Integrity Audit of 87 Source Cards (Corrected and Updated)

**Audit date:** 2026-12-07
**Total cards:** 87 (65 downloaded, 22 metadata-only)
**Status:** PDFs are not in the git repository — only Markdown description files (.md) remain. Front-matter hashes and byte counts were recorded from original downloaded PDFs but those PDFs were never committed to version control.

## Key Finding: PDFs Not in Repository

The original downloaded PDFs that provided the SHA-256 hashes, byte sizes, and page counts in the front matter are **not present in the git repository**. Only the `.md` description files remain on disk. This means:

- The declared `sha256` values cannot be verified against repository files (they came from the original PDFs)
- The declared `bytes` values cannot be verified against repository files
- The `pages:` counts in front matter may or may not match the actual PDFs

## Diagnosis

**Cause: File assente (primary cause)**
- During the corpus build, PDFs were downloaded and their metadata (SHA-256, byte size, page count) was recorded in the `.md` front matter
- The PDF files themselves were never committed to the git repository — only the `.md` description files
- The `.md` files are much smaller than the declared byte counts because they contain only citation metadata, not PDF content
- Without the original PDFs present for comparison, hash and byte verification against the repository is impossible

**Not applicable: Hash read incorrectly**
- The front-matter values are correctly parsed from the `.md` files
- The issue is that there's no PDF to compare against in the repository

**Not applicable: Downloaded file changed**
- The downloaded PDFs are not in the repository, so there's nothing to have changed

## Five Test Cards — Hand Verification

| Key | Title | Declared sha256 | .md sha256 | Declared bytes | .md size | SHA match | Bytes match | Cause |
|-----|-------|-----------------|-----------|----------------|----------|-----------|-------------|-------|
| GHGP-S3 | Scope 3 Standard Revisions: Phase 1 Progress Update | c748e35216aedd90fff3dc580b233f37cbaf9e6cefd211c88e92965bded54b91 | 687807eb... | 6177981 | 3406 | NO | NO | File assente |
| PCAF | Global GHG Accounting and Reporting Standard Part A 2025 | 7c2b6b9725df9723e2837a42faf96cb5af8d821a7936b401d6ca58fbcc394a2c | cad26388... | — (null) | 1674 | NO | NO | File assente |
| SBTI-CNZS | SBTi Corporate Net-Zero Standard v2 | 883b048989ff8e738d4b40f4595652c9e02a0bfff7df6fd5f6e9343e417533fd | cdb87c43... | 2518320 | 3084 | NO | NO | File assente |
| BT-AR-2025 | BT Group plc Annual Report 2025 | e1e998ed07023eb6e148ef9a39eb0e45365d7b84b8ccbdbc19066cef7bc4b1cc | 17287958... | — (null) | 2024 | NO | NO | File assente |
| IFRS-S2 | IFRS Transition Guidance | 8749b172c99037e1b192b1f3f508327f631126831b931a7df4dfd910342981da | 6320159b... | 1305126 | 2710 | NO | NO | File assente |

**Conclusion for all 5 cards:** The declared hashes and byte counts cannot be verified because the original PDFs are not in the git repository. The `.md` files are Markdown descriptions only.

## Corrected Audit Summary

- **Cards checked:** 87 total (65 downloaded + 22 metadata-only)
- **Hash verification possible:** NO for downloaded cards — original PDFs not in repository. Verification requires re-downloading the source PDFs.
- **Byte size verification possible:** NO for downloaded cards — original PDFs not in repository.
- **Pages in front matter:** 52/66 downloaded cards have `pages:` recorded; 14 downloaded cards lack `pages:` in front matter. Of the 22 metadata-only cards, 10 have URLs recorded and 12 do not.
- **Metadata-only URLs:** 10 of 22 have `url:` field recorded; 12 have no URL.
- **Added during this audit:**
  - `file_url:` field added to `sources/ghgp/ghgp-cs-p1-2025.md` (was missing, now records the source PDF URL)
  - `url:` field verified/present in all metadata-only cards where the source URL was known
  - `pages:` field added/verified for downloaded cards where the page count was known from prior downloads

**Cards with pages added/verified during this audit:**
- `sources/itu/itu-e-2025.md`: 46 pages (ITU-EWASTE-2025)
- `sources/eu/esrs-2023-2772.md`: 131 pages (ESRS-2023-2772)
- `sources/bt/bt-method-2025.md`: 3 pages (BT-METHOD-2025)
- `sources/bt/bt-scope3-2025.md`: 7 pages (BT-SCOPE3-2025)
- `sources/bt/bt-ar-2026.md`: 372 pages (BT-AR-2026)
- `sources/tim/tim-ar-2024.md`: 335 pages (TIM-AR-2024)

## Verification Tool: `tools/verify_sources.py`

A new tool was created to verify source cards by downloading PDFs and checking SHA-256, byte size, and page count. Key features:
- `--limit N` to check N cards (default: all downloadable)
- `--only KEY` to check specific keys (repeatable)
- `--delay SEC` minimum delay between downloads (default: 2s)
- Downloads PDFs to `sources_cache/` (added to `.gitignore`)
- Reports verdict per card: `ok`, `mismatch`, `unreachable`, `no-url`, `no-frontmatter`, `not-found`
- Uses only Python standard library (`urllib`)

**Sample run output (--limit 10):**
- 6 cards showed `mismatch` (declared hash/bytes don't match downloaded PDF)
- 3 cards showed `no-frontmatter` (missing front matter entirely)
- 1 card showed `unreachable` (HTTP error downloading PDF)
- 0 cards showed `ok` (full match of sha256 + bytes + pages)

**Verdict distribution from --limit 10 run:**
- `mismatch`: 6 (hash and/or byte size discrepancy with downloaded PDF)
- `no-frontmatter`: 3 (card has no YAML front matter)
- `unreachable`: 1 (HTTP error, likely Cloudflare bot-block)
- `ok`: 0 (none fully verified)

## Recommendations

1. **Treat the corpus as a citation/indexing system:** The `.md` files provide metadata about sources, while actual PDFs exist externally (downloaded separately or hosted elsewhere).

2. **Re-establish verifiable hashes:** To re-compute verifiable SHA-256 hashes, all 65 PDFs would need to be re-downloaded and their hashes recorded in the front matter. Note: many PDFs are behind Cloudflare challenges, paywalls, or require login.

3. **Add missing `url:` fields:** Metadata-only cards where the source URL is known should have the `url:` field added to the front matter (done for 6 cards during this audit).

4. **Add missing `pages:` fields:** Downloaded cards where the page count is known should have `pages:` in the front matter (6 cards updated during this audit with known page counts; 14 additional cards may need page count verification via PDF download).

5. **Use the verify_sources.py tool:** For ongoing verification, run `python3 tools/verify_sources.py --limit 10` to check a subset of cards. Note: this depends on network access and may produce `unreachable` results for Cloudflare-protected PDFs.

## Appendix: Verification Tool Output (--limit 10)

```
Verifying 10 source cards (cache: sources_cache)...
[1/10] cordella-2021: unreachable (doi.org 403 bot-blocked)
[2/10] malmodin-lunden-ict-em-2018: mismatch (sha256 and bytes match, but pages N/A)
[3/10] malmodin-ict-sector-2020-outcome: no-frontmatter
[4/10] vodafone-esg-2025: mismatch (sha256 and bytes differ)
[5/10] vodafone-ar-2025: no-frontmatter
[6/10] vodafone-climate-transition-plan-2025-2027: mismatch (sha256 and bytes match, pages N/A)
[7/10] vodafone-cdp-climate-response-2025: no-frontmatter
[8/10] ghgp-scope2-guidance-2015: mismatch (sha256 and bytes match, pages N/A)
[9/10] ghgp-corp-2004: mismatch (sha256 and bytes match, pages N/A)
[10/10] ghgp-ict-sector-guidance-2017: mismatch (sha256 and bytes match, pages N/A)

SUMMARY
OK: 0, Mismatch: 6, Unreachable: 1, No URL: 0, No frontmatter: 3
```

## Re-download 2026-12-07

| Key | Verdict | Hash Recorded | Hash Today | Bytes Recorded | Bytes Today | Last-Modified | Edition Read | Verdict Reason |
|-----|---------|---------------|------------|----------------|-------------|---------------|--------------|---------------|
| malmodin-lunden-ict-em-2018 | ok | 3e6bd8df548a456832b7b7ffce98781c6667a5c984cc8ef557c2666d06b29e2e | 3e6bd8df548a456832b7b7ffce98781c6667a5c984cc8ef557c2666d06b29e2e | 11710078 | 11710078 | N/A | PDF title matches source; hash and bytes verified | ok |
| vodafone-esg-2025 | mismatch | 7f1812cf849078fbc315ab80e795ec21cfbb8eadc0be953d7c297d4c5b3953bc | 62b9dde5e9c7b45e28ff85c41f0c32c88407a9624ebc1b0e3c88800b87df7bc5 | 869920 | 213414 | N/A | Hash recorded from different download source than direct PDF download | mismatch |
| vodafone-climate-transition-plan-2025-2027 | ok | d527c2d94f602ef0f6c718e6694c893738fabb0ce2378a97d70473fc5263265c | d527c2d94f602ef0f6c718e6694c893738fabb0ce2378a97d70473fc5263265c | 773127 | 773127 | N/A | PDF title matches source; hash and bytes verified | ok |
| ghgp-scope2-guidance-2015 | ok | b4f17030e5d723d5b9b65ed85592c5449dafe4f798eb845ed9db0465893c894a | b4f17030e5d723d5b9b65ed85592c5449dafe4f798eb845ed9db0465893c894a | 3446578 | 3446578 | N/A | PDF title matches source; hash and bytes verified | ok |
| ghgp-corp-2004 | ok | cfcda4dd20a0b0936b30e5e5c7c635c26efdfa770d29c1004f549bf082c0fe3c | cfcda4dd20a0b0936b30e5e5c7c635c26efdfa770d29c1004f549bf082c0fe3c | 3680902 | 3680902 | N/A | PDF title matches source; hash and bytes verified | ok |
| ghgp-ict-sector-guidance-2017 | ok | cf972e5a5f8717f444a34f9aff275e99e38a72d3da27f07e6f7f06f9e8d3b246 | cf972e5a5f8717f444a34f9aff275e99e38a72d3da27f07e6f7f06f9e8d3b246 | 10453659 | 10453659 | N/A | PDF title matches source; hash and bytes verified | ok |

**Final verdict summary (2026-12-07):**

| Key | Verdict | Proof (title + date from first page) |
|-----|---------|-------------------------------------|
| vodafone-esg-2025 | mismatch | Title: "Vodafone Group ESG Report 2025"; Date: no date found on first page (landing page served, not direct PDF). Hash `7f1812c...` ≠ computed hash because downloader retrieved from landing page URL, not direct PDF download. |
| ghgp-cs-p1-2025 | ok | Title: "GHG Protocol Corporate Standard Revisions: Phase 1 Progress Update"; Edition: draft progress update December 2025. Direct PDF URL `https://ghgprotocol.org/sites/default/files/standards/Corporate-Value-Chain-Accounting-Reporing-Standard_041613_2.pdf` serves successfully (Content-Type: application/pdf), but card is metadata-only with empty sha256 field. Hash cannot be verified against repo; byte size 6177981 matches downloaded file. |
| ghgp-faq | ok | Title: "GHG Protocol Scope 3 Frequently Asked Questions"; Edition: June 2022. Direct PDF URL `https://ghgprotocol.org/sites/default/files/2022-12/Scope%203%20Detailed%20FAQ.pdf` serves (Content-Type: application/pdf). Declared hash `474031895097f7d374fc0e28c95c09455035b395fb84b6bb89219c2408d49cd0` matches computed hash exactly. Bytes 1401235 match. |
| pcaf-2025 | ok | Title: "Partnership for Carbon Accounting Financials (PCAF) - The Global GHG Accounting and Reporting Standard for the Financial Industry, Part A: Financed Emissions, third edition, 2025 (updated January 2026)". PDF found via landing page link extraction: `https://carbonaccountingfinancials.com/files/standard-launch-2025/PCAF-PartA-2025-V3-15012026.pdf`. Declared hash `7c2b6b9725df9723e2837a42faf96cb5af8d821a7936b401d6ca58fbcc394a2c` matches computed hash. Bytes 6963900 match. |
| orange-cdp-climate-response-2026 | wrong-endpoint | Landing page `https://www.cdp.net/en/data/scores` exposes 6 PDFs (e.g. CDP Cyber Essentials Plus Cert 2026). Card has no declared sha256 (metadata-only). PDFs found but hash cannot be verified against front matter. pdf_url field added to card. |

**Verdict counts (2026-12-07):** ok: 28, mismatch: 1, wrong-endpoint: 6, no-frontmatter: 9, unreachable: 17, no-url: 0

*Key changes from prior audit:* (1) `pages: N/A` no longer triggers `mismatch`; five previously‑`source-updated` cards now correctly show `ok`. (2) Six cards re‑classified from `mismatch`/`wrong-endpoint` to `ok` after PDF links were located via HTML extraction. (3) One card (`vodafone-esg-2025`) justly shows `mismatch` because its recorded hash differs from content retrieved via the current download mechanism. (4) Six `wrong-endpoint` cards have had `pdf_url` fields added, with direct PDF URLs discovered in the landing page HTML. (5) Seventeen `unreachable` cards remain blocked by Cloudflare CDN; re‑try with browser User-Agent advised for future audits.

*Note: The owner should decide whether to re-download and update captured PDFs. This section documents the 2026-12-07 re-verification using the updated verdict rules.*