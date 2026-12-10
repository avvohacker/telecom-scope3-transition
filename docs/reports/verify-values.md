# Numerical value check — 2026-12-10

Command: `python3 tools/verify_values.py --text-dir .verify/text`

The check is anchored to the source card. A value away from its anchor is a mismatch, not an `ok`. A missing text file is `never-verified`.

| ID | Citation key | Value | Page | Verdict | Detail |
|---|---|---:|---:|---|---|
| telenor-2025-s3-total | TELENOR-2025 | 1097573 | 94 | never-verified | no extracted text supplied |
| telia-2025-s3-total | TELIA-AR-2025 | 579277 | 86 | never-verified | no extracted text supplied |
| tele2-2025-s3-total | TELE2-2025 | 240827 | 74 | never-verified | no extracted text supplied |
| kddi-2025-s3-non-consolidated | KDDI-2025 | 5392175 | 86 | never-verified | no extracted text supplied |
| chunghwa-2025-s3-total | CHUNGHWA-2025 | 1706690.1409 | 30 | never-verified | no extracted text supplied |
| desnz-2026-cr-78-i59 | DESNZ-2026 | 9.00687 | 59 | never-verified | no extracted text supplied |
| desnz-2026-vr-38-i59 | DESNZ-2026 | 9.00687 | 59 | never-verified | no extracted text supplied |
| desnz-2026-dn-01-i59 | DESNZ-2026 | 9.00687 | 59 | never-verified | no extracted text supplied |
| desnz-2026-rn-06-e25 | DESNZ-2026 | 0.13096 | 25 | never-verified | no extracted text supplied |
| desnz-2026-vr-34-e25 | DESNZ-2026 | 0.13096 | 25 | never-verified | no extracted text supplied |
| desnz-2026-cr-42-i52 | DESNZ-2026 | 520.58 | 52 | never-verified | no extracted text supplied |
| desnz-2026-vr-35-i52 | DESNZ-2026 | 520.58 | 52 | never-verified | no extracted text supplied |
| desnz-2026-cr-55-e25 | DESNZ-2026 | 0.13096 | 25 | never-verified | no extracted text supplied |
| desnz-2026-vr-33-e25 | DESNZ-2026 | 0.13096 | 25 | never-verified | no extracted text supplied |
| desnz-2026-rn-04-e25 | DESNZ-2026 | 0.13096 | 25 | never-verified | no extracted text supplied |
| desnz-2026-cr-76-e25 | DESNZ-2026 | 0.13096 | 25 | never-verified | no extracted text supplied |
| desnz-2026-c11-03-e25 | DESNZ-2026 | 0.13096 | 25 | never-verified | no extracted text supplied |
| desnz-2026-vr-32-e25 | DESNZ-2026 | 0.13096 | 25 | never-verified | no extracted text supplied |
| desnz-2026-cr-40-d57 | DESNZ-2026 | 0.07835 | 57 | never-verified | no extracted text supplied |
| desnz-2026-cr-52-d54 | DESNZ-2026 | 0.17265 | 54 | never-verified | no extracted text supplied |
| desnz-2026-vr-36-d54 | DESNZ-2026 | 0.17265 | 54 | never-verified | no extracted text supplied |
| desnz-2026-en-01-d54 | DESNZ-2026 | 0.17265 | 54 | never-verified | no extracted text supplied |
| desnz-2026-cr-45-e27 | DESNZ-2026 | 0.15282 | 27 | never-verified | no extracted text supplied |

## Summary

- ok: 0
- mismatch: 0
- not-locatable: 0
- never-verified: 23

## Missing source texts

- **CHUNGHWA-2025** — 1 entry/entries; text file missing: `.verify/text/chunghwa-2025.txt`; source: https://www.cht.com.tw/home/cht/-/media/web/pdf/sustainability/csr-report-download/csr-report-en/2025/2025-esg-report-en.pdf?sc_lang=en
- **DESNZ-2026** — 18 entry/entries; text file missing: `.verify/text/desnz-2026.txt`; source: https://assets.publishing.service.gov.uk/media/6a29392bade52dc0882218a8/ghg-conversion-factors-2026-full-set.xlsx
- **KDDI-2025** — 1 entry/entries; text file missing: `.verify/text/kddi-2025.txt`; source: https://www.kddi.com/extlib/files/english/corporate/ir/ir-library/sustainability-integrated-report/pdf/kddi_sir2025_e_yme7th.pdf
- **TELE2-2025** — 1 entry/entries; text file missing: `.verify/text/tele2-2025.txt`; source: https://www.tele2.com/files/Main/3372/4327560/tele2-annual-and-sustainability-report-2025.pdf
- **TELENOR-2025** — 1 entry/entries; text file missing: `.verify/text/telenor-2025.txt`; source: https://www.telenor.com/binaries/investors/reports-and-information/annual/annual-report-2025/Annual-Report-2025-English.pdf
- **TELIA-AR-2025** — 1 entry/entries; text file missing: `.verify/text/telia-ar-2025.txt`; source: https://www.teliacompany.com/downloads/u5c1v3pt22v8/5rdR72LuLgRQ5Ge4bOprhJ/1d446df8ad766c19090613b162b24952/Telia_Annual_report_2025.pdf

A missing text is not a value finding. It means the repository has no extracted text for that source, so the value was not checked.

