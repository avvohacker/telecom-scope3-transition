# GHG Protocol ICT Sector Guidance citation audit

Date: 2026-12-18.

Base `main` SHA: `cd8267fdac37a71a121537cfb4fe24883e99c1e3`.

Source: the 5 bracketed citations to `GHGP-ICT` in `corpus/` at the base SHA; the held file `.verify/sources/ghgp-ict.pdf` (233 pages, SHA-256 `cf972e5a5f8717f444a34f9aff275e99e38a72d3da27f07e6f7f06f9e8d3b246`); the source card `sources/ghgp/ghgp-ict-sector-guidance-2017.md`. No extracted text file exists for this source; the PDF was read directly.

## Method

Edition. The held file is the GHG Protocol ICT Sector Guidance built on the GHG Protocol Product Life Cycle Accounting and Reporting Standard, July 2017, The Carbon Trust and GeSI, 233 pages, SHA-256 `cf972e5a5f8717f444a34f9aff275e99e38a72d3da27f07e6f7f06f9e8d3b246`. The source card describes the same file.

Page rule. The held copy prints its page numbers as `Page X-Y` in the running header or footer on its numbered pages (for example PDF p. 2 prints `Page 1-2`, PDF p. 40 prints `Page 2-2`, PDF p. 45 prints `Page 2-7`). The cover and chapter-title pages print no number. Printed page = the `Page X-Y` label on that PDF page; unnumbered pages carry no printed number. The corpus cites sections (`ch. 2, §2.3`), not printed pages, so no page correction applies; the printed pages below locate the sections.

Sections. The held copy names its sections with chapter and section numbers (for example `2.3 Establishing the scope of a TNS GHG inventory`, `2.3.1 Defining the functional unit`, `2.4 Boundary setting`, `2.7 Allocation`). The corpus cites these section references. The table below records the section name the corpus writes and the section and printed page where the passage is.

The table has one row for each bracketed citation to `GHGP-ICT` in `corpus/`: 5 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section name the corpus writes. "Reference where the passage is" is the section, box or page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/24-data-centres-ai-demand.md:25` | If the company buys colocation or cloud capacity, the service is Category 1. The provider's operational emissions stay in the provider's Scope 1-2, and the customer must not add the provider's electricity again as its own Scope 2 | `ch. 2, §2.3` | not printed anywhere in the guidance | "Establishing the scope of a TNS GHG inventory" / "Defining the functional unit" (printed p. 2-7) | passage not found | `GHGP-ICT` is a product life-cycle standard; it does not use Scope 3 "Category 1"/"Scope 1-2" language and prints no passage about a customer not adding a provider's electricity as its own Scope 2. The Scope 3 category framing comes from `GHGP-S3`. New open proposal 1. |
| `corpus/24-data-centres-ai-demand.md:57` | For a colocation customer, the provider's hardware and building are inside the purchased service and belong in Category 1; the customer should not also add the provider's capital goods to its own Category 2 | `ch. 2, §2.3` | not printed anywhere in the guidance | "Establishing the scope of a TNS GHG inventory" / "Defining the functional unit" (printed p. 2-7) | passage not found | Same as above: the Category 1/Category 2 scope-3 framing is not printed by `GHGP-ICT`. New open proposal 2. |
| `corpus/24-data-centres-ai-demand.md:67` | Shared infrastructure needs an explicit allocation rule. A customer with racks in a colocation facility may control its own IT equipment but not the building's cooling plant. The contract should say who reports the electricity, the PUE and the embodied emissions, and on what share | `ch. 2, §2.3` | not printed anywhere in the guidance (allocation of shared equipment is printed in `ch. 2, §2.7`, printed p. 2-15, and colocation allocation methods in `ch. 4, §4.2.4`/`§4.7`, printed pp. 4-10 and 4-35) | "A key step in the assessment of TNS is the allocation of emissions from each piece of ICT equipment to the TNS being studied." (printed p. 2-15) | passage not found | §2.3 prints the functional unit, not allocation. The allocation sections print allocation methods (usage-based, provisioned capacity, mean traffic for TNS; rack metering, circuit capacity, square foot and rack power ratings for colocation) but print no "who reports the electricity, the PUE and the embodied emissions" contractual rule. The sentence is editorial. New open proposal 3. |
| `corpus/05-cat1-purchased-goods-services.md:113` | The GHG Protocol ICT Sector Guidance complements the Product Standard with a method for telecommunications network services, including a functional unit and a boundary for the service | `ch. 2, §2.3` | `ch. 2, §2.3` (printed p. 2-7) and `ch. 2, §2.4` (printed p. 2-9) | "In defining the TNS functional unit, it is important to first establish the scope of the particular service being assessed." (printed p. 2-7) | ok | §2.3 prints the functional unit; boundary setting follows in §2.4 (printed p. 2-9). The cited section covers the functional-unit half of the claim. |
| `corpus/10-cat11-use-of-sold-products.md:37` | The GHG Protocol ICT Sector Guidance treats a telecommunications network service as a product system with a functional unit and a defined boundary, which is the right frame when equipment is sold to another operator | `ch. 2, §2.3` | `ch. 2, §2.3` (printed p. 2-7) and `ch. 2, §2.4` (printed p. 2-9) | "In defining the TNS functional unit, it is important to first establish the scope of the particular service being assessed." (printed p. 2-7) | ok | §2.3 prints the functional unit; boundary setting follows in §2.4 (printed p. 2-9). The cited section covers the functional-unit half of the claim. |

## Register locators checked the same way

`corpus/reference/verification.md` names `GHGP-ICT` only in the note at line 95 ("Seven entries that were listed but not cited in the body were integrated with a locator: `GHGP-ICT` (Document 05) ..."). No register row names `GHGP-ICT` with a locator, so no register row was checked or edited. The verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 3 |
| **Total** | **5** |

References corrected in this turn: **0** (the 2 `ok` rows keep their locators; the 3 `passage not found` rows keep their locators because the guidance prints no passage for them).

## Open proposals (text before and after; no existing proposal text was changed in this turn)

1. `corpus/24-data-centres-ai-demand.md:25`, new open proposal (the guidance prints no Scope 3 Category 1 / Scope 1-2 passage for a customer buying colocation or cloud capacity):
   Before: `If the company buys colocation or cloud capacity, the service is Category 1. The provider's operational emissions stay in the provider's Scope 1-2, and the customer must not add the provider's electricity again as its own Scope 2. [GHGP-S3, §5.5, Category 1] [GHGP-ICT, ch. 2, §2.3]`
   After: `If the company buys colocation or cloud capacity, the service is Category 1. The provider's operational emissions stay in the provider's Scope 1-2, and the customer must not add the provider's electricity again as its own Scope 2. [GHGP-S3, §5.5, Category 1]` (drop the `GHGP-ICT` citation)

2. `corpus/24-data-centres-ai-demand.md:57`, new open proposal (the guidance prints no Scope 3 Category 1/Category 2 passage for a colocation customer):
   Before: `For a colocation customer, the provider's hardware and building are inside the purchased service and belong in Category 1; the customer should not also add the provider's capital goods to its own Category 2. The contract and the provider's product carbon footprint (PCF) determine what is included. [GHGP-S3, §5.5, Category 1] [GHGP-ICT, ch. 2, §2.3]`
   After: `For a colocation customer, the provider's hardware and building are inside the purchased service and belong in Category 1; the customer should not also add the provider's capital goods to its own Category 2. The contract and the provider's product carbon footprint (PCF) determine what is included. [GHGP-S3, §5.5, Category 1]` (drop the `GHGP-ICT` citation)

3. `corpus/24-data-centres-ai-demand.md:67`, new open proposal (the guidance prints allocation methods for shared equipment but no "who reports the electricity, the PUE and the embodied emissions" contractual rule):
   Before: `Shared infrastructure needs an explicit allocation rule. A customer with racks in a colocation facility may control its own IT equipment but not the building's cooling plant. The contract should say who reports the electricity, the PUE and the embodied emissions, and on what share. Without that rule, the same megawatt-hour can appear in both parties' inventories or in neither. [GHGP-ICT, ch. 2, §2.3]`
   After: `Shared infrastructure needs an explicit allocation rule. A customer with racks in a colocation facility may control its own IT equipment but not the building's cooling plant. The contract should say who reports the electricity, the PUE and the embodied emissions, and on what share. Without that rule, the same megawatt-hour can appear in both parties' inventories or in neither. [GHGP-ICT, ch. 2, §2.7]` (retarget to the allocation section; the guidance prints allocation methods there but not the "who reports" rule, so the sentence stays editorial)

Files touched: `docs/reports/ghgp-ict-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). The corpus, the verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged. The corpus exports were not regenerated (no value changed).
