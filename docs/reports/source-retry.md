# Source retry, 2026-12-11

Date: 2026-12-11, 02:12-02:25 UTC. Question: are the 9 `unreachable` and 3
`no-file` sources in the verification state still unreachable today, and does
any of them support a published number? The register status was not changed;
the dated outcome is in [retry-2026-12-11.json](../sources/retry-2026-12-11.json).

## Method

All 12 sources were tried with the same method: one `GET`, a fixed user agent
(`source-retry/1.0`), a 30-second timeout, redirects followed, the first
2,000,000 bytes read, and a PDF check on the first four bytes (`%PDF`). The
record has the UTC time, the HTTP status (or the network error), whether the
bytes are a valid PDF, and the byte count.

Three of the 12 cards already hold a dated archived copy. The same `GET` was
run on that archive URL for those three, and the SHA-256 of today's bytes was
compared with the SHA-256 recorded in the card.

## Results

| Source | Old verdict | UTC | Direct status | PDF | Bytes | Archive today | Cited for |
|---|---|---|---|---:|---:|---|---|
| `cordella-2021` | unreachable | 02:12:47 | 403 to `onlinelibrary.wiley.com/doi/10.1111/jiec.13119` | no | 0 | 200, `%PDF`, 801,100 bytes, SHA-256 matches | 77.2 kgCO2e over 4.5 years; 76% materials; 11% use |
| `belkhir-elmeligi-ict-footprint-2018` | unreachable | 02:12:49 | 403 to `sciencedirect.com` | no | 0 | none | not cited |
| `bieser-2024` | unreachable | 02:12:50 | 403 to `onlinelibrary.wiley.com/doi/10.1111/jiec.13524` | no | 0 | 200, `%PDF`, 632,575 bytes, SHA-256 matches | cited, no number in the sentence |
| `radonjic-tompa-telecom-scope3-2018` | unreachable | 02:12:51 | 403 to `sciencedirect.com` | no | 0 | none | not cited |
| `malmodin-ict-sector-2020-outcome` | unreachable | 02:12:52 | 403 to `sciencedirect.com` | no | 0 | none | not cited |
| `lovehagen-user-devices-embodied-2023` | unreachable | 02:12:53 | 403 to `sciencedirect.com` | no | 0 | none | not cited |
| `iea-2025` | unreachable | 02:12:54 | 403 to `iea.org` | no | 0 | none | factor source, no printed value |
| `ericsson-no-public-product-pcf` | unreachable | 02:12:55 | 403 to `ericsson.com` | no | 0 | none | not cited |
| `mytton-network-energy-power-model-2024` | unreachable | 02:12:56 | 403 to `onlinelibrary.wiley.com/doi/10.1111/jiec.13512` | no | 0 | 200, `%PDF`, 903,939 bytes, SHA-256 matches | not cited |
| `nokia-epd-no-public-declaration` | no-file | 02:12:57 | 200, `text/html` | no | 482,936 | none | not cited |
| `iso-30134-2` | no-file | 02:12:59 | 403 to `iso.org/obp/ui` | no | 0 | none | 12 months, the PUE definition |
| `orange-cdp-climate-response-2026` | no-file | 02:13:00 | 200, `text/html` | no | 695,224 | none | not cited |

Totals: 12 attempts, 0 valid PDFs from the registered URL, 10 HTTP 403, 2 HTTP
200 with HTML, 0 network errors. The three archive copies answered 200 with a
valid PDF between 02:24:46 and 02:24:54 UTC; each byte count equals the card's
byte count and each SHA-256 equals the card's SHA-256.

The 403 is the publisher's answer to a scripted client, not a missing page: the
Wiley and ScienceDirect addresses are correct, and the cards record reading the
abstract and, for three of them, the full PDF from a dated archive. No address
changed.

## The 3 `no-file`

- `nokia-epd-no-public-declaration`: the link returns 200 and 482,936 bytes of
  HTML. It is Nokia's sustainability page, not a file. The problem is the link,
  not an empty file: no public EPD file is published; the card says customers
  receive it.
- `iso-30134-2`: the link is the ISO OBP viewer, a page, and it answers 403 to
  a scripted client. The standard is sold and has no public copy. The problem
  is that the link is not a file.
- `orange-cdp-climate-response-2026`: the link returns 200 and 695,224 bytes
  of HTML. It is CDP's general scores page, not the Orange climate response.
  The problem is that the link is not a file and the page is not the Orange
  disclosure.

No `no-file` is an empty file (0 bytes with 200), and none is a wrong address
that resolves elsewhere: all three are pages, not documents.

## Which sources support a number

Two of the 12 are cited in the corpus with a number:

- `cordella-2021` supports a published value: **77.2 kgCO2e** per smartphone
  over 4.5 years, with materials and manufacturing at 76% and use at 11%
  (`corpus/10-cat11-use-of-sold-products.md:76`, published on
  `docs/numbers-cat11.html`). The live DOI answers 403 today; the archived
  publisher PDF answers 200 today with a valid `%PDF`, 801,100 bytes and the
  recorded SHA-256 `a6cb9601...d21ca`. The value is therefore verifiable today
  from the archive, not from the live publisher.
- `iso-30134-2` supports a definition, not a value: the PUE definition uses a
  **12-month** period (`docs/estimates.html:138`). The standard is sold and no
  public copy exists, so the definition cannot be read from a free file today.

Ten sources support no number: `bieser-2024` is cited for a qualitative
statement; `iea-2025` is named as a factor source but the corpus prints none of
its values; the other eight are not cited in the corpus. They are archive
problems, not data problems.

No published value is left unverifiable today: the only one among the 12,
77.2 kgCO2e, is backed by an archive copy that serves the same bytes today.

## Decision

The status of the 12 stays as it is. The owner decides whether to record the
three archive reads as evidence in the state, whether to change the three
`no-file` cards to a link type, and whether the 403 on a paywall or a bot
challenge should count as `unreachable` in a future pass.

## Recorded reads (2026-12-11)

The owner asked for the three archive reads to be recorded on the cards.
Each card now carries a dated line with the archive address, the HTTP 200
answer, the `%PDF` check, the byte count, the page count and the SHA-256,
and the sentence that the registered address does not serve the file
today. No card status changed and no address changed.

- `cordella-2021`: the read is now recorded on the card, `sources/cordella-2021.md`.
- `bieser-2024`: the read is now recorded on the card, `sources/bieser/bieser-2024.md`.
- `mytton-network-energy-power-model-2024`: the read is now recorded on the card, `sources/mytton/mytton-network-energy-power-model-2024.md`.

## Retry for `esrs-2023-2772` (later the same day, 2026-12-11)

The card [esrs-2023-2772](../../sources/eu/esrs-2023-2772.md) declares 6,104,209
bytes, 284 pages and SHA-256
`6ec2d176f65db389a9ff0f29c3dadd92dd9e40903a7e6126d234f3da3cdb37d6` at the
Publications Office address `publications.europa.eu/resource/celex/32023R2772`.
That address answered with a 662,651-byte RDF record, not the PDF, so three
further routes were tried. Requests used `curl`, a browser user agent, no login,
a referrer page where the server expects one, and a 60-second timeout. "Bytes"
is the length of the response body; the SHA-256 is of that body.

| Route | Address (https, prefix dropped) | Request header | HTTP | Bytes | Body |
|---|---|---|---:|---:|---|
| A. EUR-Lex HTML view | `eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R2772` | none | 202 | 0 | empty |
| A. EUR-Lex HTML view by chapter, OJ id | `eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202302772` | none | 202 | 0 | empty |
| A. EUR-Lex ELI HTML view | `eur-lex.europa.eu/eli/reg_del/2023/2772/oj/eng` | none | 202 | 0 | empty |
| B. OJ PDF, EUR-Lex | `eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202302772` | none | 202 | 0 | empty |
| B. OJ PDF, Publications Office | `publications.europa.eu/resource/oj/L_202302772` | `Accept: application/pdf` | 400 | 205 | error page |
| B. ELI OJ, Publications Office | `publications.europa.eu/resource/eli/reg_del/2023/2772/oj` | `Accept: application/pdf` | 404 | 34 | "Resource not found" |
| B. consolidated text | `publications.europa.eu/resource/consolidation/2023R2772%2F20231222_0000060` | `Accept: application/pdf` | 400 | 205 | error page |
| B. consolidated text, without the header | same | none | 200 | 15,068 | RDF |
| B. corrigendum of 2024-08-12 | `publications.europa.eu/resource/cellar/af29cf4e-5877-11ef-acbc-01aa75ed71a1.0006` | `Accept: application/pdf` | 200 | 447,360 | PDF, a corrigendum of the act |
| C. CELEX download endpoint | `publications.europa.eu/resource/celex/32023R2772` | none | 200 | 662,651 | `application/rdf+xml` |
| C. same, asking for a PDF | same | `Accept: application/pdf` | 400 | 205 | error page |
| C. Cellar work | `publications.europa.eu/resource/cellar/98029000-a070-11ee-b164-01aa75ed71a1` | none | 200 | 662,651 | RDF |
| C. Cellar manifestation, no header | `…/cellar/98029000-a070-11ee-b164-01aa75ed71a1.0006` | none | 200 | 3,602 | RDF |
| C. Cellar manifestation, PDF | `…/cellar/98029000-a070-11ee-b164-01aa75ed71a1.0006` | `Accept: application/pdf` | 200 | 6,104,209 | `%PDF-1.7` |

**What each route gave.** Route A, the EUR-Lex HTML view and its chapter-split
form, answered HTTP 202 (Accepted) with an empty body on every variant: the
server queued the request and sent no content. Route B, the Official Journal
successor formats, gave no file of the act; the RDF record lists ten corrigenda,
`32023R2772R(01)` to `R(10)`, and a consolidated version, and both answered
without a PDF. The 447,360-byte corrigendum PDF is a different instrument and
was not read for this card. Route C, the Publications Office download endpoint
with a plain browser user agent, returned the RDF record at the CELEX address;
the record names the Cellar work `98029000-a070-11ee-b164-01aa75ed71a1`, and its
manifestation with the suffix `.0006` answered with the declared file when the
request asked for `application/pdf`.

**Verification.** The last row has 6,104,209 bytes, 284 pages, starts with
`%PDF-1.7`, and its SHA-256 is
`6ec2d176f65db389a9ff0f29c3dadd92dd9e40903a7e6126d234f3da3cdb37d6`, equal to the
hash the card declares. It was read with a PDF text extractor. The card's two
page claims hold: disclosure requirement E1-6 heads the page printed 72, and
E1-6 paragraph 44 prints on the page printed 80. Both rows are in
[card-reading.md](card-reading.md). No card was changed.
