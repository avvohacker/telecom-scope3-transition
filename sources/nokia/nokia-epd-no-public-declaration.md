---
id: nokia-epd-no-public-declaration
title: "Environmental product declarations: customer-only, no public product carbon footprint"
publisher: "Nokia Corporation"
domain: products
year: 2026
version: "Checked against Nokia's published statements, 2023–2026"
url: https://www.nokia.com/about-us/sustainability/decarbonization-circular-transition/circularity-and-geodiversity
accessed: 2026-12-07
status: metadata-only
file_status: no-public-document
link_status: "2026-12-09 the circularity page answers HTTP 200 and says 'We provide an environmental product declaration (EPD) to our customers for most of our products', so the declaration is customer-only and no public product carbon footprint exists. The card declares no file, so the register records no-file and no download is attempted. 2026-12-12T12:29:36Z a browser session read the page: HTTP 200 after one 308 redirect to the trailing-slash address, and the page still says 'We provide an environmental product declaration (EPD) to our customers for most of our products'. The declaration stays customer-only and no public file exists."
sha256: ""
bytes: 0
pages: 0
licence: "No document was obtained. The statements quoted are Nokia's own web pages and sustainability reports, which carry Nokia's copyright and reserve all rights."
corpus_keys: []
---

# Nokia: no public product carbon footprint declaration

**Publisher.** Nokia Corporation.

**Year and version.** Checked on 2026-12-07 and again on 2026-12-09 against Nokia's sustainability pages and its People & Planet reports from 2021 to 2025.

**Official URL.** <https://www.nokia.com/about-us/sustainability/decarbonization-circular-transition/circularity-and-geodiversity>

**Accessed.** 2026-12-07.

**File.** None, and none is published. Nokia states that it "provide[s] an environmental product declaration (EPD) to our customers for most of our products", and that those life cycle assessments follow ITU-T L.1410 and ISO 14040/14044. The declarations are customer documents, released under the agreement with the customer; the public pages give no product-level carbon figure. The company's public product documents, such as the AirScale radio descriptions, refer the reader to the EPD for the values and print none themselves.

**Why the register says `no-file`.** The card carries the field `file_status: no-public-document`. It tells the verification script that the card asserts the absence of a public document, so the script must not download a page and compare its bytes with nothing. The earlier verdict `mismatch` came from exactly that mistake: the tool read the landing page, took a PDF link from it and compared a file with a hash the card does not declare.

**Rights.** Nokia's copyright, all rights reserved. The card records metadata and one short quotation of a public page and does not reproduce any EPD.

## What it contains that the corpus needs

- The finding: an operator asking Nokia for a product carbon footprint will get an EPD, but the public corpus cannot cite one. Any Category 2 estimate built from Nokia hardware therefore rests either on the operator's own supplier data or on a model, not on a public declaration.
- What a Nokia EPD contains, as Nokia describes it: material composition, embodied emissions for raw material acquisition, production, installation, maintenance, distribution and end-of-life treatment, power consumption and recycling instructions.
- Method stated by Nokia: life cycle assessment to ITU-T L.1410 and ISO 14040/14044 — the same family of standards the public Cisco reports claim to follow, but without a published result to compare.
- Why no card of a declaration: a metadata-only card never asserts the contents of a document nobody read. If an EPD is later obtained lawfully from Nokia or from an operator that holds one, the card can be completed with the product code, the value and the hash.

## Quotation

> "We provide an environmental product declaration (EPD) to our customers for most of our products."

Nokia, "Circularity and geodiversity", web page, no page numbers, accessed 2026-12-07.

## Links

- Nokia circularity and geodiversity page: <https://www.nokia.com/about-us/sustainability/decarbonization-circular-transition/circularity-and-geodiversity>
- Nokia People & Planet 2023: <https://www.nokia.com/sites/default/files/2024-03/nokia_people_and_planet-2023.pdf>
- Corpus bibliography: no key cites a Nokia product declaration.

**Access recheck 2026-12-09.** Direct nokia.com URL opened HTTP 200, title 'Circularity and geodiversity | Nokia'. The page is the official catalogue page for the claim; still no public EPD file (file_status remains no-public-document).
