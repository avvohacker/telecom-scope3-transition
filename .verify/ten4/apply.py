#!/usr/bin/env python3
import json, collections

def load(p):
    with open(p, encoding='utf-8') as h: return json.load(h, object_pairs_hook=collections.OrderedDict)
def save(p, d):
    with open(p, 'w', encoding='utf-8') as h:
        json.dump(d, h, indent=2, ensure_ascii=False); h.write('\n')
def row(d, rid):
    for r in d['rows']:
        if r['id'] == rid: return r
    raise KeyError(rid)

# --- tim-05: label correction, differs -> matches ---
p = 'docs/numbers/company-data-cards.json'
d = load(p); r = row(d, 'tim-05')
r['row_label'] = 'TIM - Scope 1, 2025 column'
r['verdict'] = 'matches'
r['note'] = ("Label corrected from Scope 1+2 market-based to Scope 1. Printed p. 188, E1-6 table: "
             "'Gross Scope 1 GHG emissions' (line 36) prints tCO2eq 31,853.30 for 2025 (line 38), "
             "the value quoted here. Gross Scope 2 Market-Based for 2025 is printed as a dash (zero) "
             "and no Scope 1+2 market-based row is printed on the page, so the card's Scope 1+2 market "
             "cell of 31,853 tCO2e is numerically the Scope 1 figure alone. This row records the printed "
             "Scope 1 row only; the corpus keeps 31,853 tCO2e and the page prints 31853.3 (round: 0).")
# insert round after source_value, matching tim-03/tim-04 key order
items = list(r.items())
new = collections.OrderedDict()
for k, v in items:
    new[k] = v
    if k == 'source_value':
        new['round'] = 0
r.clear(); r.update(new)
save(p, d)

# --- att-02 / att-03: via: page + not verifiable, whole document checked ---
ATT_REASON = ("printed p. 13 was read and the whole 26-page document was checked in every printed form "
              "({v} with comma, dot and space thousands separators and as bare digits): no page prints this figure. "
              "The contents page (p. 2) lists Efficiency & Emissions at p. 13 and p. 3 points to consolidated data "
              "on the Corporate Responsibility KPIs page (https://sustainability.att.com/progress/corporate-responsibility-kpis), "
              "which is not the publisher file this card hashes (12d7782269f6c69433f5cbb1a34ef1f2a0c8878a71a7e663b8ec9c32eaed5862); "
              "page 13 prints the AT&T GHG inventory chart at million precision for Scope 2 (market-based) only, and the "
              "10-page Basis of Calculations document on the same site was also checked and prints no Scope 2 location-based "
              "value for this year either, so the {v} tCO2e kept in the corpus is not confirmed by this document")
for rid, val, yr in [('att-02', '4,479,117', '2024'), ('att-03', '4,553,005', '2025')]:
    r = row(d, rid)
    r['page'] = 'AT&T - 2025 Sustainability Update, p. 13 (read; the value is not on it)'
    r['reason'] = ATT_REASON.format(v=val)
    new = collections.OrderedDict()
    for k, v in r.items():
        new[k] = v
        if k == 'verdict':
            new['via'] = 'page'
            new['cloud_page'] = 'PDF page 13; whole document checked (26 pages)'
    r.clear(); r.update(new)
save(p, d)

# --- tmus-01 / tmus-02: file not downloaded, publisher refuses scripted retrieval ---
TMUS_REASON = ("file not downloaded, access refused to scripted retrieval: the publisher (T-Mobile US) returned "
               "HTTP 403 on 2026-12-09 and again on 2026-12-10 from the official URL "
               "https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/t-mobile-2025-corporate-responsibility-data-tables.pdf "
               "(card tmobile-2025, SHA-256 9dc3380bcf904ad9973ef8bd586c212f906712a0a94126fc3e840ef52d6144a5); no copy is in this "
               "repository and no third-party copy was used, so the figure on p. 3 was not read and is not confirmed")
for rid in ('tmus-01', 'tmus-02'):
    row(d, rid)['reason'] = TMUS_REASON
save(p, d)

# --- Cordella 77.2 (c11-10 + vr-22): no readable copy obtained ---
CORDELLA_REASON = ("file not read: no readable copy was obtained. On 2026-12-09 six addresses failed (DOI and Wiley PDF "
                   "HTTP 403, Springer PDF a consent page, JRC handle and bitstream stub pages) and on 2026-12-10 the DOI "
                   "again returned HTTP 403, the Springer PDF again returned a 3,038-byte consent page and the official JRC "
                   "PDF URL returned a 244-byte HTML stub, so neither the article (card cordella-2021, which declares no hash) "
                   "nor the underlying JRC assessment could be read in this pass; no third-party copy was used")
save('docs/numbers/cat11.json', (lambda dd: (row(dd, 'c11-10').__setitem__('reason', CORDELLA_REASON), dd)[1])(load('docs/numbers/cat11.json')))

# --- GSMA 0.13 (c12-05 + vr-23): report behind a free account ---
GSMA_REASON = ("file not downloaded, access reserved: the report (card gsmai-going-green-4e-2025, 22 pages, March 2025) is "
               "locked behind a free GSMA Intelligence account; the official page "
               "https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition "
               "returned HTTP 200 on 2026-12-10 and states 'Create a free account or sign in to access and download this report', "
               "no PDF was obtained and no third-party copy was used, so the benchmark on p. 11 was not read")
save('docs/numbers/net12.json', (lambda dd: (row(dd, 'c12-05').__setitem__('reason', GSMA_REASON), dd)[1])(load('docs/numbers/net12.json')))

dv = load('docs/numbers/verification.json')
row(dv, 'vr-22')['reason'] = CORDELLA_REASON
row(dv, 'vr-23')['reason'] = GSMA_REASON + ", as section 4.4 of the register records"
save('docs/numbers/verification.json', dv)
print('applied')
