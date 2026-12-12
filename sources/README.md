# Source archive

One card per document imported into the corpus, filed under `sources/<publisher>/<id>.md`. A card records metadata, not text: the archive exists so that every claim in the corpus can be traced to a publisher's document, an access date and, where a file was obtained, a checksum.

The register is machine-readable as [`index.json`](index.json), which declares its `version`, its `fields` and one row per source. [`../docs/sources.html`](../docs/sources.html) is the human view, with a filter by domain and year. Both are generated from the cards by `tools/build_sources.py`; `--check` fails when they disagree.

[`cycle-index.md`](cycle-index.md) closes the December 2026 import cycle: the count of cards by domain, publication year and type, the link check on every URL in the register with the two dead links and their replacements, the coverage count of bibliography keys that rest on a downloaded card, the ranked backlog, the decisions that remain with the owner and what should not be researched again.

## What a card contains

| Field | Meaning |
|---|---|
| `id` | Stable identifier; also the file name. Prefix it with the publisher (`gsma-`, `sbti-`) so two archives cannot collide. |
| `title` | Title as printed on the document or its official page, not a paraphrase. |
| `publisher` | Organisation that published it. For joint publications, all of them. |
| `domain` | Thematic domain: `net-zero`, `estimates`, `products`, `methodology`, `standards`, `energy-efficiency` or `5g`. `net-zero` covers company climate disclosures, including the tower companies' sustainability reports; `estimates` covers the academic literature that estimates sector or operator emissions; `products` covers product-level carbon footprint and life-cycle declarations for network equipment. |
| `year` | Publication year stated by the document or its page. Not the access year. |
| `version` | Edition, revision or effective date, when the document states one. |
| `url` | Official landing page, or the file itself when the publisher offers no page. |
| `file_url` | Direct file link, when there is one. |
| `accessed` | Access date, `YYYY-MM-DD`. |
| `status` | `downloaded` or `metadata-only`; see below. |
| `sha256` | Checksum of the downloaded file; empty when no file was obtained. |
| `bytes`, `pages` | Size and page count of the copy that was read. |
| `licence` | The rights statement the document itself carries, quoted or summarised, and nothing more. |
| `corpus_keys` | Bibliography keys that cite the document, when the corpus already cites it. |

## `metadata-only`

A source is `metadata-only` when the publisher requires an account, a subscription or a form before the file can be read. The card then records only what the public page shows: title, publisher, year, edition, page count, the access rule and the statement that no file was obtained. It carries no hash, because a hash without a file would be a claim about a document nobody here read.

A `metadata-only` card never asserts the contents of the locked document. What it summarises comes from the public abstract, and the card says so. When access is later obtained, the card is completed: status becomes `downloaded`, the hash and byte count are added, and the summary can be rewritten from the text.

The same status is used when an open-access article's file cannot be obtained: several publishers answer a scripted request with HTTP 403 and a bot challenge, and sometimes no repository copy exists. The card then says which endpoint refused and on what date, summarises only the public abstract, and records no hash, because a hash without a file would be a claim about a document nobody here read.

## How the hash is computed

```bash
curl -sL -o file.pdf "<file_url>"
sha256sum file.pdf
wc -c file.pdf
```

The SHA-256 (Secure Hash Algorithm, 256-bit) is computed on the bytes as the publisher served them: no text extraction, no re-saving, no conversion. `bytes` is the size of that same file, and `pages` is the page count reported by a PDF reader. The hash identifies the copy that was read; it is not a canonical edition, and a publisher that reissues a file will produce a different one. If a document is downloaded again and the hash changes, the card is updated with the new hash and access date rather than keeping the old one silently.

A hash is never copied from somewhere else, and a hash is never recorded for a file that was not downloaded and checked.

## Rights and quotations

No card reproduces a protected document. The body describes what the document contains, in the words of this archive, and links to the publisher. Where a card quotes, the quotation is one or two sentences with the page or section, attributed to the document, and it is there to show the document's own wording on a point that matters - a licence clause, a version date, an authorship statement. If a licence forbids even that, the card has no quotation.

Third-party documents remain subject to their own rights. The repository's own licence does not extend to them, and a checksum is not a permission to redistribute a file.

## Writing a card: three fields per sentence

A description of a document's contents is written only with three things in front of you, and each of them goes into the card as a separate field:

| Field | What it is |
|---|---|
| The sentence | The document's words, copied as printed, or this archive's summary of them. Never a sentence that sounds like the document. |
| The page | The page number printed on the page, not the page of the PDF, unless the card says which. `p. ii` for front matter, `p. 12`, `pp. 7-9`. |
| The file | The SHA-256 of the file the sentence was read in, which is the `sha256` in the front matter. |

A sentence without all three is not written. This is not a style preference. Four cards in this archive described contents their files do not hold, and the cause in every case was a sentence written where no page was open: the card was drafted from another card or from memory, and the later download added a hash and never re-read the words.

Every quotation carries a locator: the page it prints on, or the name of the part it sits in (`Section 4.2.1`, `Table 7`, `Introduction`), or the words "no page" when the source prints none, as a web page does. `tests/test_card_evidence.py` refuses a card whose quotation has no locator, and a card that says `downloaded` without a 64-character hash. It cannot tell whether the page is the right page; that is still a person's job, done with the page open.

Worked example, from the Telefónica card corrected on 2026-12-12:

| Field | Value |
|---|---|
| The sentence | "Telefónica's ambition is to achieve net zero emissions by 2040, including its value chain emissions:" |
| The page | p. 7 |
| The file | SHA-256 `2ccc3f5d8a7fa18e30d575d0aed32689d618ce6d176043f2ff8000894e9ee962`, 64 pages |

The card said p. 8 until 2026-12-12, and closed the quotation with a full stop where the document prints a colon. Both are small; both are the kind of error that a reader cannot see without the file. The page and the file were read together, and the card now carries the page it was read at.

## Adding a source

1. Confirm the document exists at a publisher URL, and record what the page says about title, year and edition.
2. Download it if the publisher allows it without an account; compute the hash, the byte count and the page count.
3. Write the card with the fields above, a body of five to ten lines on what the document contains that the corpus needs, and the links. Every sentence in that body names its page, as the section above sets out.
4. Run `python3 tools/build_sources.py` to rebuild `index.json`, its published copy at `docs/sources/index.json` and the site table, then `python3 tools/build_sources.py --check` to confirm the four agree. The validation job also runs `cmp sources/index.json docs/sources/index.json`, so the copy served with the site cannot differ from the register.

Adding a source does not change the corpus. A document becomes a citation when the editorial decision is taken, and that decision changes the bibliography and the declared counts, so it is made deliberately and not as a side effect of an import.

## Known discrepancies

Places where a publisher's own documents disagree, and where the corpus has to choose one. Each entry records what the documents say and which one the corpus followed, so a later reader can see why the text reads as it does.

### SBTi Corporate Net-Zero Standard V2.0: two effective dates, one day apart

The SBTi publishes the standard and a separate *Main Changes Document*, and the two print different effective dates:

- The version history at the front of the standard, on an unnumbered page (page 4 of the PDF), gives release **11 June 2026** and effective **1 February 2027**.
- The *Main Changes Document*, p. 4, gives the approval dates (Technical Council 8 May 2026, Board of Trustees 21 May 2026), the transition period from Q1 2027 to Q1 2028, and states "Corporate Net-Zero Standard V2.0 will be in effect as of 31 January 2027".

The corpus follows the version history of the standard and says **1 February 2027**, and attributes the approval dates and the transition to the Main Changes Document, p. 4. The earlier corpus text said 31 January 2027 and cited page 6 of the standard, which is the executive summary and carries neither date; that citation was wrong and is corrected. This is the one place where the corpus overrides a publisher's sentence rather than averaging the two.

### GHG Protocol: the calculation guidance edition

The corpus described `GHGP-S3-GUIDE` as including an "updated chapter 'Selecting calculation methods', October 2025". The file the publisher serves at that URL is the **2013** edition: the copyright page reads 2013, and the subject appears as an introduction section, "Selecting calculation methods", at p. 11, not as a chapter. The landing page, opened in a browser on 2026-12-06, offers the full guide and a set of chapter PDFs dated 2022, with no 2025 revision and no separate URL for one. The corpus entry now describes the 2013 edition and the section where the guidance actually sits.

### Landing pages

The three GHG Protocol landing pages used by the cards (the scope 3 standard, the calculation guidance, the product standard) were opened in a browser on 2026-12-06; each returned HTTP 200 with its title and body text. That host rejects scripted requests with 403, which is why the cards give the file as `file_url` and the page as `url`. No link needed replacing.

### TIM: the subsidiary and the group use different base years and different perimeters

The public CDP climate response of the TIM group is the one filed by TIM Brasil, and it uses **2019** as its base year for the emissions data and the targets, under operational control, for the Brazilian subsidiary. The group's July 2026 climate transition plan uses **2024** as its base year, because the NetCo spin-off changed the perimeter, and it excludes the Sparkle group. The two documents describe different entities, so their figures are not a time series and cannot be compared or added. The corpus keeps them apart: the CDP card reports TIM Brasil, the plan card reports the group, and each states its own base year. Neither base year is corrected or reconciled here.

## Estimates that diverge

The academic literature agrees on the order of magnitude of ICT's footprint and not much else. The cards in the `estimates` domain record what each study says; the table below puts the numbers for the same year and the same perimeter side by side, because the divergence is itself the finding that a corpus about Scope 3 has to carry. Every value in it was read in the source named.

| Year | Perimeter | Source | Value as published | Scope and method | Why it differs |
|---|---|---|---|---|---|
| 2015 | Global ICT, life cycle | Malmodin & Lundén (2018) | 730 MtCO2e; 1.4% of global GHG; 805 TWh, 3.6% of global electricity | Use stage plus embodied; bottom-up life-cycle assessment on primary data from about 100 companies | Measured-year estimate; the sector's largest sub-sector is user devices (395 Mt) |
| 2020 | Global ICT, life cycle | Malmodin et al. (2024) | 764 MtCO2e; 1.4% of global GHG; about 4% of global electricity in the use stage | Same method as 2015, updated with 2020 data; 57% user devices, 36% embodied | The outcome for the year, published in 2024 |
| 2020 | Global ICT, life cycle | Freitag et al. (2021) | 0.8–2.3 GtCO2e across peer-reviewed studies; 1.0–1.7 GtCO2e and 1.8%–2.8% after adjustment to a common scope; 2.1%–3.9% after adjusting for truncated supply chains | Review and normalisation of the other studies, not a new inventory | The studies use different boundaries and truncate supply-chain pathways |
| 2020 | Global ICT | Belkhir & Elmeligi (2018), as reported by Freitag et al. (2021) | 1.9%–2.3% of global GHG | Model to 2040, production plus operational energy; omits televisions | A projection, not an outcome for the year |
| 2020 | Global ICT | Malmodin, as reported by Freitag et al. (2021) | 1.9% of global GHG | Estimate given in personal communication, before the 2024 publication | An earlier estimate for the same year by the same group |
| 2018 | European telecom network operators | Lundén et al. (2022) | 14 MtCO2e for Europe-30, of which 3.36 Mt for the ETNO reporters; 39.5 TWh and 14.5 TWh | Operational only; a single Scope 3 line for fuel and energy supply; embodied emissions excluded | Extrapolation from the ETNO data set to a regional perimeter; excludes purchased equipment |
| 2020 | Communication user devices, embodied | Lövehagen et al. (2023) | About 180 MtCO2e | Upstream Scope 3 of purchased goods; three allocation approaches compared | The result depends on the allocation method; the authors judge one approach the most reasonable |

Reading the table:

- For 2020 the published estimates for the same perimeter span a factor of about three, from 0.76 GtCO2e to 2.3 GtCO2e, and the share of global emissions from 1.4% to 2.8% before the truncation adjustment. A corpus that quotes one of these numbers without the others is choosing a side in a live disagreement.
- The spread is not a data error. It comes from what each study counts (production, use, televisions, enterprise networks), how it allocates embodied emissions and whether it corrects for supply-chain truncation.
- None of the sector studies reports an operator's Scope 1, 2 and 3, and the one operator-level study in the group (Radonjič & Tompa, 2018) gives no absolute total in its abstract. A company inventory cannot take a sector number as its own, and the table is not a benchmark.
- The regional figures for network operators are not a subset of the global ICT estimates in a way that can be subtracted from them: one is operational, the other life-cycle.

## Product carbon footprint declarations

What equipment vendors publish at product level is the bottom of the supply chain, and it is where an operator's Category 2 either gets a supplier-specific factor or gets a model. The public declarations found on 2026-12-07 are almost all Cisco's; the two other vendors checked publish either relative claims or customer-only documents. Every value below was read in the document named.

| Product | Code | Vendor | Declared value | Perimeter and unit | Document |
|---|---|---|---|---|---|
| 8201 provider-edge router | 8201-SYS | Cisco | 8,939 kg CO2e | cradle-to-grave, per device; use 96%, manufacturing 3% | ISO-aligned LCA report, September 2024 |
| 8011 router | 8011-4G24Y4H-I | Cisco | 3,374 kg CO2e (previous generation 4,436) | cradle-to-grave, per device; use 92% | ISO-aligned comparative LCA report, November 2023 |
| Catalyst 8300 router | C8300-1N1S-6T | Cisco | 1,926 kg CO2e | cradle-to-grave, per device; use 88.1%, manufacturing 10.8% | ISO-aligned LCA report, July 2024 |
| Catalyst 9500 switch | C9500-48Y4C | Cisco | 5,054 kg CO2e | cradle-to-grave, per device; use 94% | ISO-aligned LCA report, July 2024 |
| Catalyst 9300 switch | C9300-48P | Cisco | 2,720 kg CO2e | cradle-to-grave, per device; use 85%, manufacturing 14% | ISO-aligned LCA report, February 2024 |
| N9300 data-centre switch | N9324C-SE1U | Cisco | 16,638 kg CO2e | cradle-to-grave, per device; use 94% | ISO-aligned LCA report, August 2025 |
| IR1101 industrial router | IR1101-K9 | Cisco | 256 kg CO2e | cradle-to-grave, per device; use 79% | ISO-aligned LCA report, July 2024 |
| MDS 9148V fibre-channel switch | DS-C9148V-48PEVK9 | Cisco | 2,877 ± 2,106 kg CO2e (minimum configuration) and 3,641 ± 2,995 kg CO2e (maximum) | cradle-to-grave, per configuration; use 71.2% and 77.1% | PAIA screening report, May 2025 |
| AirScale base stations and radios | not stated | Nokia | not publicly declared | EPD supplied to customers, LCA to ITU-T L.1410 and ISO 14040/14044 | no public file |
| Radio and transport portfolio | not stated | Ericsson | not publicly declared; relative claims only | embodied carbon, cradle-to-gate by definition | no public file |

Reading the table:

- **The unit is the device, not a system.** Every Cisco value is one box as configured, over a 5-year life on the United States grid. None of the reports produces a functional-unit result, and none claims a per-port or per-gigabyte intensity.
- **Only the 8011 report supports a comparison.** It sets the new router against the previous generation on the same method, grid and lifetime, and reports a 24% reduction. Comparing two different products across the other rows is a comparison of boxes that do different jobs, and the reports say so by setting no functional unit.
- **The PAIA report is not comparable with the others.** It uses a streamlined screening model rather than a full ISO 14040/14044 assessment, models the use in Europe rather than the United States, publishes two configurations with a wide uncertainty band, and states that its results are not intended for comparison. Putting its 2.9–3.6 tCO2e next to the 5.0 tCO2e of the ISO-aligned switch would be a method error, not a finding.
- **A product footprint tracks the use-stage assumption.** The N9324C's 16.6 tCO2e follows from 6,832.8 kWh a year, not from a different boundary; change the grid or the lifetime and the number moves. That is why the declaration must travel with its assumptions.
- **No public declaration exists for the two vendors the lot started from.** Nokia supplies EPDs to customers and Ericsson publishes relative reductions against an unpublished baseline. An operator's Category 2 for their hardware cannot be built from a public figure today, and the archive records the absence rather than substituting a model.

## Tower and passive-infrastructure disclosures

Five tower companies' reports, imported on 2026-12-07, are the first sources in this archive that put a number on the site rather than on the company: they are the other half of the boundary problem, because a mobile operator's site energy is a tower company's Scope 1-2 and the operator's Category 8. Every value below was read in the document named; the values marked *derived* are this archive's arithmetic on two figures the company publishes, not a company metric.

| Company | Sites declared | Energy per site (MWh/yr) | Renewable electricity | Year | What the per-site figure covers |
|---|---|---|---|---|---|
| American Tower | ~150,000 communications sites | **11.0 company-wide, published**; Africa and Asia-Pacific 53.1, Europe 2.0, Latin America 0.5, United States and Canada 1.9 | No share stated; 58,775 MWh on-site renewable and 38,246 MWh purchased renewable within a 2,031,394 MWh total | 2025 | American Tower-metered operational energy, customer equipment excluded; data centres outside the per-site table |
| Cellnex | 113,801 sites | 12.5 *derived* (1,421,442 MWh / 113,801); the company publishes emissions instead: **5 tCO2e/site**, whole footprint, market-based | 100% since FY25, from 77% in 2019 and 91% in 2024 | 2025 | Group energy total; the report gives no per-site energy and no meter boundary |
| IHS Towers | 37,590 towers | 102.0 *derived* (3,833,903 MWh / 37,590); tower diesel and tower electricity alone 99.5 | No share stated; 43% of African sites excluding South Africa on hybrid diesel-solar-battery, 38% with solar | 2025 | Group energy total, about 89% of it diesel burnt at towers |
| SBA Communications | 46,328 towers | 1.2 *derived*, electricity only (54.5 GWh / 46,328); fuel 35.5 GWh not split by asset | 41% of electricity (22.3 of 54.5 GWh) | 2025 | Company electricity, customer consumption excluded |
| Vantage Towers | 48,167 towers | 3.4 *derived* (164,315 MWh / 48,167) | About 97% (159,686 of 164,315 MWh) | FY25 | Group energy total, grid-dominated |

Reading the table:

- **The span is two orders of magnitude, and it is the power source that sets it.** A grid-connected European site is 2.0 to 3.4 MWh a year; an African site on diesel is about 53 MWh at American Tower and about 102 MWh at IHS. The same table gives the reason in emissions terms: American Tower reports 0.07 tCO2e per MWh in Europe and 0.53 in Africa and Asia-Pacific.
- **The per-site figures are not comparable across rows without the meter boundary.** American Tower states what the boundary excludes (customer equipment, which it reports in Scope 3 Category 13) and IHS states what dominates it (its own diesel). Cellnex publishes the mechanism that explains part of its own high figure: its Tower Energy Efficiency Index divides the total energy used at a site by the energy its customers' equipment consumes, so the total it reports includes the tenant load that American Tower keeps out (2025 Integrated Annual Report, p. 97). That narrows the gap between 12.5 and 2.0 MWh without closing it: neither company publishes the split between tower, cooling and tenant equipment, so the residual difference cannot be quantified from these disclosures and the 12.5 remains a group average over a portfolio whose smallest sites may not be metered the same way.
- **The published emissions intensities have different perimeters too.** American Tower's 2.7 tCO2e per site is Scope 1 and 2; Cellnex's 5 tCO2e per site is the whole market-based footprint; SBA's 0.5 tCO2e per tower is Scope 1 and 2. They answer different questions and must not be ranked.
- **Vantage and Cellnex put the tower's own weight in Category 2, not at the meter.** Capital goods are 141,161 tCO2e of Vantage's 342,014 total, and Cellnex's Categories 1 and 2 are 73% of its footprint. A tower company's per-site electricity can approach zero while its footprint grows with construction, which is the opposite of a diesel portfolio's profile.
- **No total is additive.** The five portfolios overlap in what they count (Data centres at American Tower, small cells at Vantage, managed power at IHS) and no two use the same boundary, so the rows cannot be summed into a tower-sector energy figure.

What the archive can say about a tower, and what it cannot:

- It can say, with a published figure, that a communications site's operational energy ranges from 0.5 MWh a year on a grid-connected Latin American site to 53 MWh on an African one, and that a diesel-powered tower portfolio averages about 102 MWh per tower.
- It can say that in Europe the site's electricity is a small number and the embodied emissions are the large one, and it can show the Category 2 shares that say so.
- It cannot give a per-tower embodied figure: no company in the lot publishes tonnes of CO2e per tower constructed. Capital goods are reported as a portfolio total, which mixes new build, upgrades and equipment.
- It cannot give a per-tenant or per-antenna figure, and it cannot convert any of these site numbers into a mobile operator's Category 8 without the contract that says who meters the site.
