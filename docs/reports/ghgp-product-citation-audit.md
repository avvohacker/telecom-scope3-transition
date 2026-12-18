# GHGP-PRODUCT citation audit

Date: 2026-12-18.

Base `main` SHA: `28c837c33732462f4171a795aeccd7311247987c`.

Source: the 3 bracketed citations to `GHGP-PRODUCT` in `corpus/` at the base SHA (two in `corpus/reference/glossary.md` at lines 27 and 77, one in `corpus/21-enablement-avoided-emissions.md` at line 33); the held file `.verify/sources/ghgp-product.pdf` (148 pages, 3,427,182 bytes, SHA-256 `fdc21b798b9c8908f6e55e8caca22e5d8b281ede3601f6950649244d418d3c0c`); the extracted text `.verify/text/ghgp-product.txt`; the source card `sources/ghgp/ghgp-product-standard-2011.md` (*Product Life Cycle Accounting and Reporting Standard*, WRI/WBCSD, September 2011); the bibliography entry `GHGP-PRODUCT` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains no register row naming `GHGP-PRODUCT`.

## Method

Edition. The held PDF is the *Product Life Cycle Accounting and Reporting Standard*, September 2011, first edition, 148 pages, SHA-256 `fdc21b79…418d3c0c`, the file the source card and the bibliography entry name (downloaded from `ghgprotocol.org/sites/default/files/standards/Product-Life-Cycle-Accounting-Reporting-Standard_041613.pdf`).

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head in brackets. For the cited pages, **printed page N = PDF page N − 2** (front matter of 2 unnumbered pages): PDF p. 9 prints `[07]`, PDF p. 10 is the chapter-2 title page, PDF p. 11 prints `[09]`, PDF p. 23 prints `[21]`, PDF p. 87 prints `[85]`, PDF p. 92 prints `[90]`.

Sections. Chapter 1 (Introduction, printed p. 7 = PDF p. 9) states that the Product Standard accounts for the GHG emissions and removals that occur during a product's life cycle. Chapter 5 (printed p. 21 = PDF p. 23, §5.2) states that product GHG inventories, also commonly known as product carbon footprints, are a subset of LCA. Chapter 11 (printed pp. 85-91 = PDF pp. 87-93) carries the inventory-results requirements: §11.2 (GWP), §11.3.1 (calculating results), §11.3.2 (offsets and avoided emissions), where avoided emissions are defined and where the standard states that avoided emissions may not be subtracted from the total inventory results but may be reported separately.

Claim-check record. The claim-check queue contains no record keyed `GHGP-PRODUCT`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The bibliography entry names the file and was checked and left unchanged.

The table has one row per bracketed citation to `GHGP-PRODUCT` in `corpus/` (3 rows). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the clause and page the corpus writes at the base SHA. "Reference where the passage is" is the clause, printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited clause and page print the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/glossary.md:27` | Avoided emissions are emission reductions that occur outside a product's life cycle or value chain as a consequence of using it; reported separately from Scope 1, 2 and 3 and not deducted from the inventory. | §11.2-11.3.2 | §11.3.2, printed p. 91 (PDF p. 93), within the cited range §11.2-11.3.2 | printed p. 91 (PDF p. 93): "This standard does not allow avoided emissions to be subtracted from the total inventory results. However, companies may report avoided emissions separately in the inventory report." (and p. 90 (PDF p. 92): "In this standard, avoided emissions are quantified as emissions reductions that are indirectly caused by market responses to the studied product or process that occurs in the studied product's life cycle.") | ok | The avoided-emissions passage prints in §11.3.2, which is inside the cited range. The range also covers §11.2 (GWP) and §11.3.1, which are not about avoided emissions. No locator corrected (the range contains the passage). |
| `corpus/reference/glossary.md:77` | Product carbon footprint (PCF): the life-cycle greenhouse gas emissions of a product, usually cradle-to-gate or cradle-to-grave, expressed per functional unit. | ch. 2 | ch. 5, §5.2, printed p. 21 (PDF p. 23) | printed p. 21 (PDF p. 23): "Product GHG inventories, also commonly known as product carbon footprints, are a subset of LCA because they focus only on the climate change impact category." (ch. 1, §1.7, printed p. 7 (PDF p. 9) adds: "The Product Standard accounts for the GHG emissions and removals that occur during a product's life cycle.") | section wrong | Chapter 2 ("Defining Business Goals", printed pp. 8-12 (PDF pp. 10-14)) does not define the product carbon footprint. The passage that names "product carbon footprints" prints in ch. 5, §5.2. The locator was corrected from `[GHGP-PRODUCT, ch. 2]` to `[GHGP-PRODUCT, ch. 5, §5.2]` in `corpus/reference/glossary.md:77`. |
| `corpus/21-enablement-avoided-emissions.md:33` | The GHG Protocol Product Standard is explicit that avoided emissions shall not be deducted from a product's inventory but may be reported separately. | §11.2-11.3.2 | §11.3.2, printed p. 91 (PDF p. 93), within the cited range §11.2-11.3.2 | printed p. 91 (PDF p. 93): "This standard does not allow avoided emissions to be subtracted from the total inventory results. However, companies may report avoided emissions separately in the inventory report." | ok | The cited range contains the passage. No locator corrected. |

## Register locators checked the same way

No register row names `GHGP-PRODUCT`, so none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 |
| `section wrong` | 1 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **3** |

References corrected in this turn: **1**. The bracketed citation at `corpus/reference/glossary.md:77` was corrected from `[GHGP-PRODUCT, ch. 2]` to `[GHGP-PRODUCT, ch. 5, §5.2]`. The other two citations keep their locators. The corpus exports were not regenerated (the change is a locator text edit in a reference file). The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the avoided-emissions passage is printed in §11.3.2 within the cited range, and the PCF passage is printed in ch. 5, §5.2 (locator corrected).

Files touched: `docs/reports/ghgp-product-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `corpus/reference/glossary.md` (one locator corrected), `.verify/sources/ghgp-product.pdf` (retrieved), `.verify/text/ghgp-product.txt` (extracted).
