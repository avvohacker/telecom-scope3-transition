# Source access status — 2026-12-15

This report records, for each source that the automated fetcher could not
read (HTTP 403) and for each PDF whose recorded SHA-256 was in question,
whether the document is verifiable today and how. It does not change any
citation, corpus page, number or conclusion: an archive copy is a
verification aid, never a replacement for the cited source.

Four categories are used, one per source:

- **verified** — the file in hand matches the publisher's current file
  (SHA-256, byte count, page count and quoted sentences agree).
- **verified via archive copy** — the publisher page returns 403, but a
  public, stable copy of the same document exists (web archive,
  institutional repository or another domain). The fingerprint and
  capture date below are those of that copy, not of the publisher page.
- **not verifiable without access** — no public copy of the document
  exists; the publisher's gate (paywall, login or bot filter) is the
  only route.
- **different edition** — the file in hand is a different edition from
  the one the card describes.

## Summary

| Category | Count |
|---|---:|
| verified | 6 |
| verified via archive copy | 4 |
| not verifiable without access | 5 |
| different edition | 0 |
| **Total** | **15** |

## Archive copies found (verified via archive copy)

| Source key | Original (publisher) URL | Archive copy URL | Capture date (UTC) | Fingerprint (SHA-256 of the archived file) | Pages |
|---|---|---|---|---|---:|
| `cordella-2021` | https://doi.org/10.1111/jiec.13119 | https://web.archive.org/web/20210717214941id_/https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119 | 2021-07-17 | `a6cb960104c974a0043e39008e27753ff5bf832fb17e3ea542e26d76a29d21ca` | 17 |
| `bieser-2024` | https://doi.org/10.1111/jiec.13524 | https://web.archive.org/web/20240713200054id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524 | 2024-07-13 | `5c193ea37b183ca6d1cb9049bf6dada26e7ad8157f6af3a02ca3771a45e91b00` | 15 |
| `mytton-network-energy-power-model-2024` | https://doi.org/10.1111/jiec.13512 | https://web.archive.org/web/20250615055833id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512 | 2025-06-15 | `b1364d0f2780ce974420758f34ec7d890aec09b73d278928a9b4403010fa18fb` | 15 |
| `belkhir-elmeligi-ict-footprint-2018` | https://www.sciencedirect.com/science/article/pii/S095965261733233X | https://web.archive.org/web/20260810081028id_/https://www.ourwebofinconvenienttruths.com/wp-content/uploads/2015/02/ICT-Global-Emissions-Footprint-Online-version.pdf | 2026-08-10 | `9a116d942c7593a5739f88831cf3938539c17411824fc39449b7b5005cae8d73` | 16 |

Notes on the archive copies:

- `cordella-2021`, `bieser-2024` and `mytton-network-energy-power-model-2024`: the Wayback snapshot serves the publisher's own PDF with a byte count and SHA-256 identical to the card's recorded values. The publisher page itself returns HTTP 403 to a scripted client.
- `belkhir-elmeligi-ict-footprint-2018`: the publisher page (ScienceDirect, PII S095965261733233X) returns HTTP 403. No Wayback snapshot of the publisher PDF exists. The archived copy is a PDF hosted on a third-party site (`ourwebofinconvenienttruths.com`) and captured by the Wayback Machine on 2026-08-10. Its text reads as the published article: *Journal of Cleaner Production* 177 (2018), pp. 448-463, by Belkhir and Elmeligi, 16 pages. It is an archive copy of the published PDF, not the publisher page, and its fingerprint is the SHA-256 of that archived file.

## Not verifiable without access

| Source key | Original URL | Why no public copy exists |
|---|---|---|
| `radonjic-tompa-telecom-scope3-2018` | https://www.sciencedirect.com/science/article/pii/S136403211830666X | The publisher (Elsevier) returns HTTP 403 to every client tested; OpenAlex and Semantic Scholar list no open repository copy (`oa_status: closed`). The Wayback Machine holds only the abstract page (capture 2020-06-28), not the full text. An author upload exists on Academia.edu but is gated behind a login and has no Wayback capture, so it is not a verifiable public copy. |
| `malmodin-ict-sector-2020-outcome` | https://www.sciencedirect.com/science/article/pii/S0308596123002124 | The published article is paywalled (Elsevier). An SSRN preprint exists (DOI 10.2139/ssrn.4424264) but it is the submitted manuscript, not the published version of record, so it is a different edition and is not counted as a copy of the same document. OpenAlex lists no other open location. |
| `lovehagen-user-devices-embodied-2023` | https://www.sciencedirect.com/science/article/pii/S1364032123002794 | The article is marked open access (CC BY-NC-ND 4.0) but the publisher PDF returns HTTP 403 to every client tested. The Wayback Machine holds only the article's HTML page (capture 2024-12-13), not the PDF. An SSRN preprint (DOI 10.2139/ssrn.4258869) is a submitted version, and an Ericsson research brief is a summary; neither is the version of record. |
| `iea-2025` | https://www.iea.org/data-and-statistics/data-product/emissions-factors-2025 | The IEA Emissions Factors 2025 is a paid, licence-restricted data product (from EUR 995; sales now closed). The IEA Terms of Use forbid public use or redistribution of emissions-factors material, so no authorised public copy can exist. Only the methodology documentation and third-party derived extracts are public, and neither is the dataset. |
| `ericsson-ran` | https://www.ericsson.com/49cbbd/assets/local/reports-papers/ericsson-technology-review/docs/2026/breaking-the-energy-curve-in-ran.pdf | The publisher's edge returns HTTP 403 to every automated client tested, including a request carrying a common browser user-agent and the article page as the referer. No alternative address for the same file is exposed by the article page (which itself returns HTTP 403). The Wayback Machine holds no capture of either the article page or the PDF (CDX search returns no results). The document is not behind a subscription; access is blocked by a bot filter. It is listed here so the two citations that rest on it stay marked as not available rather than being silently filled. |

## PDF editions checked (verified)

The six PDFs below were checked against the publisher's current file
without regenerating any fingerprint. For each, the held file's
SHA-256, byte count and page count match the publisher's current file,
and the sentences quoted in the source card are present in the text.

| Source key | SHA-256 | Bytes | Pages | Result |
|---|---|---:|---:|---|
| `malmodin-lunden-ict-em-2018` | `3e6bd8df548a456832b7b7ffce98781c6667a5c984cc8ef557c2666d06b29e2e` | 11710078 | 31 | verified: same edition (MDPI *Sustainability* 10(9):3027, 2018); quoted sentence present |
| `vodafone-esg-2025` | `7f1812cf849078fbc315ab80e795ec21cfbb8eadc0be953d7c297d4c5b3953bc` | 869920 | 42 | verified: same edition (Vodafone ESG addendum FY2025) |
| `vodafone-climate-transition-plan-2025-2027` | `d527c2d94f602ef0f6c718e6694c893738fabb0ce2378a97d70473fc5263265c` | 773127 | 33 | verified: same edition; quoted sentence present |
| `ghgp-scope2-guidance-2015` | `b4f17030e5d723d5b9b65ed85592c5449dafe4f798eb845ed9db0465893c894a` | 3446578 | 120 | verified: same edition (GHG Protocol Scope 2 Guidance) |
| `ghgp-corp-2004` | `cfcda4dd20a0b0936b30e5e5c7c635c26efdfa770d29c1004f549bf082c0fe3c` | 3680902 | 116 | verified: same edition (GHG Protocol Corporate Standard, revised edition) |
| `ghgp-ict-sector-guidance-2017` | `cf972e5a5f8717f444a34f9aff275e99e38a72d3da27f07e6f7f06f9e8d3b246` | 10453659 | 233 | verified: same edition; quoted sentence present |

No PDF in this set is a different edition. The earlier suspicion of a
mismatch came from failed downloads in a pass without network access;
with the publisher's current file in hand, every recorded SHA-256,
byte count and page count agree, and the quoted sentences are present.

## What a person with access still needs to do

1. `radonjic-tompa-telecom-scope3-2018` — read the full text of the
   published article (Elsevier, *Renewable and Sustainable Energy
   Reviews* 98:361-375, 2018) through an institutional subscription,
   or obtain the author's Academia.edu upload directly from the author.
2. `malmodin-ict-sector-2020-outcome` — read the published article
   (Elsevier, *Telecommunications Policy* 48(3):102701, 2024). The
   SSRN preprint (DOI 10.2139/ssrn.4424264) is available now but is
   the submitted manuscript; confirm whether the published version
   differs from it.
3. `lovehagen-user-devices-embodied-2023` — download the publisher PDF
   (Elsevier, *Renewable and Sustainable Energy Reviews* 183:113422,
   2023, CC BY-NC-ND 4.0) in a browser session that passes the
   publisher's bot filter; or read the SSRN preprint (DOI
   10.2139/ssrn.4258869) and note any difference from the version of
   record.
4. `iea-2025` — obtain the IEA Emissions Factors 2025 workbook
   (EUR 995, or an institutional Dotstat subscription, or contact
   datasales@iea.org). Until then, only the methodology documentation
   and third-party derived extracts are available.
5. `ericsson-ran` — read the full text of *Breaking the Energy Curve in
   RAN* (Ericsson Technology Review, June 2026, 8 pages) in a browser
   session that passes the publisher's bot filter, or obtain the PDF
   directly from the publisher. The two corpus citations that rest on
   it (`corpus/12-network-energy-efficiency.md:18`, twice) stay marked
   as not available until then.

No corpus page, citation, number or conclusion changes as a result of
this report. The four archive copies above are verification aids only.
