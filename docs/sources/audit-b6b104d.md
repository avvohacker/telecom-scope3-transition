# Independent audit of commit b6b104d

Audit date: 2026-12-08. Target: `main` at `b6b104d`, the commit the remote reports.
Method: read the tools, run them on a working copy, recompute card hashes against the archived
files under `.verify/`, and compare published quotations and values with the documents in that
archive. Nothing in this file corrects the repository; it records what was found.

Status of the evidence: "verified" means a command was run and its output is quoted here.
"Not covered" means no copy of the cited document exists in the archive or could be retrieved,
so the claim could not be tested either way.

## 1. What `tools/verify_sources.py` actually decides

`verify_key()` (lines 140-256) opens the card, parses the front matter and downloads the URL.
The verdict is decided by three lines and by nothing else:

- line 244: `sha_match = declared_sha is not None and computed_sha == declared_sha`
- line 245: `bytes_match = declared_bytes is not None and computed_bytes == declared_bytes`
- line 247: `verdict = "ok" if sha_match and bytes_match else "mismatch"`

The cited values in the card body are never read: the function contains no reference to the
text after the front matter, so `ok` says that the downloaded file is byte-identical to the file
the card was written from. It says nothing about whether any number, unit or page in the card
appears in that file.

Two defects make the verdict weaker than even that:

1. The front-matter regexes do not match the cards' own format. Line 70 is
   `r'bytes\s*:(\d+)'`, which requires `bytes:1234` with no space; every card that carries the
   field writes `bytes: 1234`. Line 75 is `r'sha256\s*:?"([a-f0-9]+)"?'`, which requires a
   quotation mark after the optional colon; every card writes `sha256: <hex>` unquoted. For all
   131 cards with front matter, `parse_front_matter()` returns no `sha256`, no `bytes` and no
   `pages`. With
   `declared_sha` and `declared_bytes` always `None`, `sha_match` and `bytes_match` are always
   false and the tool can never print `ok` for any card in this repository.
2. The card is located by `re.search(key_name, whole_file_text)` (lines 142-155), so the first
   file whose *body* mentions the key wins. 28 of the 131 card ids resolve to a different file,
   most of them to `sources/cycle-index.md`, which lists keys in a table and has no front matter.

Concrete effect: `python3 tools/verify_sources.py --only vodafone-ar-2025` prints
`verdict: no-frontmatter`, because it reads `sources/cycle-index.md` instead of
`sources/vodafone/vodafone-ar-2025.md`.

## 2. Break test on a working copy

A card was written in a copy under `/tmp/brk` with a URL served from `127.0.0.1`, the SHA-256 and
byte count of the served file, and one cited value, then re-run four times:

| Run | Change | Verdict printed |
|---|---|---|
| A | value `1 tCO2e` | `ok` |
| B | value changed to `9,000,000 tCO2e` | `ok` |
| C | value replaced by `NOT IN THE PDF AT ALL` | `ok` |
| D | card untouched, a different PDF served | `mismatch` |

The verdict follows the bytes of the download, never the cited value. Two further runs on the
committed cards confirm it from the other side: `--only ckh-ghg` prints `mismatch` against the
register's `ok`, and `--only vodafone-ar-2025` prints `no-frontmatter`.

`tests/test_verdict_logic.py` does not guard this: it fails at import (`ModuleNotFoundError: No
module named 'verify_sources'`, it inserts `tests/` on `sys.path` but the module is in `tools/`),
and its success assertion is `assert verdict in ("ok", "mismatch")`, which cannot fail.

## 3. The 16 `ok` verdicts in the register

None of the 16 is supported by the tool.

- `docs/sources/verification-state.json` records `"source": "verify_sources.py --limit 60"`, yet
  the file describes 133 cards.
- Each of the 16 `ok` entries carries only `key`, `verdict`, `date`, and then `computed_sha:
  null`, `computed_bytes: null`, `url: null`. `verify_key()` always returns those fields with a
  value or `null` after a download; an entry with no URL and no computed hash cannot be its
  output, and its verdict cannot be `ok`.
- `tools/build_verification.py` does not check anything: `resolve_verdict()` returns the verdict
  stored in that JSON, and the JSON is hand-written.
- Re-run today on seven of the 16: `ckh-ghg` → `mismatch`; `connect-europe-2026` →
  `wrong-endpoint`; `csrd-2026-470`, `esrs-2026-1563`, `desnz-2026`, `eu-dc-2024`, `equinix-2025`
  → `no-frontmatter`. Not one reproduces `ok`.

The same parser bug reaches the register's own "card" column: `build_verification.py` lines 56,
60 and 64 repeat the regexes that cannot match the card format, so `parse_card_front_matter()`
sees no hash for any card and the register prints `complete 1 / incomplete 132`. By a
space-tolerant count, 84 of the 131 cards carry sha256, bytes and pages.

## 4. Quotations attributed to sources

39 block quotations in `sources/**/*.md`. Each was normalised (whitespace, quotation marks,
dashes) and searched in every text and PDF under `.verify/`:

- 21 found verbatim, including all eight Cisco LCA quotations, the Lunden, Malmodin-Lunden and
  ITU L1420 quotations, and the BT, Orange, Telekom, TIM and Vodafone transition-plan quotations.
- 18 not covered: no copy of the document exists in the archive (Ericsson, Nokia, Belkhir,
  Radonjic, SBTi near-term criteria, GHGP product standard and calculation guidance, ITU L1410
  and L1450, Telefónica climate action plan, GSMA True North, Lovehagen, Freitag, and the
  Malmodin 2020 outcome). These are untested, not disproved.
- 1 not verbatim: `sources/gsma/gsma-mnz-2026.md:46` quotes "This sixth annual assessment report
  tracks the progress of the mobile industry in reaching its goal to achieve net zero carbon
  emissions by 2050." The report's Executive summary (PDF page 5) reads "…to achieve net zero by
  2050, drawing on energy and emissions data from more than 200 mobile network operators and
  suppliers." The words "carbon emissions" were inserted inside the quotation marks.
  The 2025 card's quotation matches its source verbatim, truncated with an ellipsis.

## 5. Numbers checked against the archived documents

- Vodafone annual report 2025: downloaded live, SHA-256 `4bcd1269…a11bb` and 5,710,423 bytes
  match the card exactly. Printed page 7 gives Scope 1+2 market-based 0.27 MtCO2e and Scope 3
  6.61 / 7.17 / 8.21 MtCO2e for 2025 / 2024 / 2023, which is the card's series.
- Cellnex 2025 and 2024 integrated reports: 603,073; 803,745; 288,926; 331,703; 5,165; 608,238;
  297,577.28; 414,708.87; 346,206.87; 456,936.04 all appear in the archived text.
- Vantage Towers FY25: all 26 checked values appear, in the report's space-separated format
  (48 167 towers, 338 575 tCO2e, and the rest).
- SBA 2025 (17 values), American Tower supplement (27 values) and IHS 2025 (all but one) appear
  in their archived texts; the IHS components sum to the printed total 3,833,903 MWh.
- The eight Cisco LCA cards' declared values are the quoted sentences of the reports.

No fabricated figure was found in these samples. The value side of the corpus is better than the
verification apparatus that is supposed to police it.

## 6. Internal contradictions found

- `docs/sources/integrity-audit.md`: the body says 22 residual cards, the recommendations say
  "85 residual cards"; the appendix verdict table (ok 26, mismatch 1, wrong-endpoint 6,
  unreachable 17, never-verified 83) contradicts the headline (16 / 27 / 8 / 28 / 37) in the same
  file.
- `README.md:60` offers "88 source cards with verdicts" for a register that lists 133.
- `docs/verification.html:118` locates the GSMA 116-operators / 85%-of-connections sentence at "Executive summary, p. 3". That locator is right: the report's own contents list puts the Executive summary at printed page 3, which is PDF page 5. The source card and `corpus/00-telecom-value-chain.md:80` said "p. 5", mixing the PDF page with the printed page; both were corrected on 2026-12-09.
- `.verify/` is tracked in Git and contains 3,590 files of a Python virtual environment; the
  working tree is 685 MB.

## 7. State of the remote and of the worktree

`git ls-remote origin` reports `refs/heads/main` = `b6b104d4f4b1a182c0fdd8f72d559f0f92a5a0c8`,
so this audit covers the whole published repository. The local `main` ref is six commits ahead
(`a00a1f3`, `8e50311`, `572acdf`, `1e1638b`, `f3ea89f`, `ab6d448`) and contains
`tools/verify_values.py`, `docs/values.json` and the Telenor, Telia, Tele2, KDDI and Chunghwa
cards. None of that is published, and none of it was audited here.

## 8. Open

- 18 quotations and every company figure whose cited annual report is absent from the archive
  remain untested; retrieving them is the only way to close them.
- The 27 `mismatch` verdicts in the register were not re-derived one by one. Given section 1,
  they are a byte comparison against a hash the parser cannot read, so they carry no information
  about the cards' content either.
