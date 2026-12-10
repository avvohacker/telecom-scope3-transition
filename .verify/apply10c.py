#!/usr/bin/env python3
import json, hashlib
def load(p): return json.load(open(p,encoding='utf-8'))
def save(p,d): json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
allp3=load('.verify/ten3/allpages.json')
allp2=load('.verify/ten2/allpages.json')
sha={
 'tim-sr-2023':'d4f68a7ac6186577df23af40314726ecbfb1815ae93884861440ec3da858422c',
 'verizon-2024':'2c915f3c7b19ea0ed488d52cbaa901289b040ee490a82c4733c5f0901c59a3bd',
 'att-2025':'12d7782269f6c69433f5cbb1a34ef1f2a0c8878a71a7e663b8ec9c32eaed5862',
 'tim-ar-2025':'45e328ae6253ce5ee00b4399ca557272443f5685f7bfa046430686479aa335ee',
}
for c,s in sha.items():
    path=f'.verify/ten3/{c}.pdf' if c!='tim-ar-2025' else '.verify/ten2/tim-ar-2025.pdf'
    got=hashlib.sha256(open(path,'rb').read()).hexdigest()
    assert got==s,(c,got,s)
led=load('docs/numbers/company-data-cards.json')
ev=load('docs/numbers/company-data-cards.evidence.json')
# reuse tim188 entry (TIM AR2025 p188) already present; add timsr140 and vz18
def add_ev(eid,card,pdfpage,pool):
    rec=pool[f"{card}|{pdfpage}"]
    assert eid not in ev['entries'], eid
    ev['entries'][eid]={'page':pdfpage,'sha256':sha[card],'text':rec['text']}
def lineof(pool,card,pdfpage,quote):
    lines=pool[f"{card}|{pdfpage}"]['text'].splitlines()
    for i,l in enumerate(lines,1):
        if quote in l: return i
    raise SystemExit(f"quote not found {card} p{pdfpage} {quote!r}")
add_ev('timsr140','tim-sr-2023',138,allp3)
add_ev('vz18','verizon-2024',18,allp3)
rows={r['id']:r for r in led['rows']}
def upd(rid,**kw):
    r=rows[rid]
    r.pop('reason',None)
    for k,v in kw.items():
        if v is None: r.pop(k,None)
        else: r[k]=v
    return r
# tim-03 matches on tim188: 2024 location-based 350,081.45 -> corpus 350081 round 0
r=upd('tim-03', via='page', evidence='tim188', pdf_page=188,
      page_line=lineof(allp2,'tim-ar-2025',188,'350,081.45'), quoted_line='350,081.45',
      source_value='350081.45', corpus_value_kept=True, verdict='matches', round=0,
      page='TIM - Annual Report 2025, printed p. 188 (PDF page 188), E1-6 table, "Gross Scope 2 Location-Based GHG emissions" row, 2024 column')
r.pop('corpus_value_kept',None)
# tim-04 matches: 2025 location-based 302,249.37 -> 302249 round 0
r=upd('tim-04', via='page', evidence='tim188', pdf_page=188,
      page_line=lineof(allp2,'tim-ar-2025',188,'302,249.37'), quoted_line='302,249.37',
      source_value='302249.37', verdict='matches', round=0,
      page='TIM - Annual Report 2025, printed p. 188 (PDF page 188), E1-6 table, "Gross Scope 2 Location-Based GHG emissions" row, 2025 column')
# tim-05 differs: row label says Scope 1+2 market-based 2025 = 31,853 in corpus; page prints Gross Scope 1 = 31,853.30 and Gross Scope 2 Market-Based 2025 = dash (zero). So corpus 31,853 is Scope 1 alone, not Scope 1+2 market. Printed total Scope1+2 market = 2,234,229.37. Ledger keeps 31,853 as corpus_value. This magnitude: Scope 1 gross 31,853.30. Mark differs with source_value 31853.30 and note names both. Hmm: need careful: a differs row is checked: source_value != corpus_value. With round? No round for differs? If round=0, verifier for differs does not apply round comparison (only matches). Keep no round? tef differs examples? Check later. Set source_value 31853.3
r=upd('tim-05', via='page', evidence='tim188', pdf_page=188,
      page_line=lineof(allp2,'tim-ar-2025',188,'31,853.30'), quoted_line='31,853.30',
      source_value='31853.3', verdict='differs',
      page='TIM - Annual Report 2025, printed p. 188 (PDF page 188), E1-6 table, "Gross Scope 1 GHG emissions" row, 2025 column',
      note='The page prints Gross Scope 1 GHG emissions of 31,853.30 tCO2eq for 2025 and Gross Scope 2 Market-Based emissions of zero (printed as a dash) for 2025, with Total Scope 1, 2 and 3 Market-Based emissions of 2,234,229.37 tCO2eq. The corpus keeps 31,853 tCO2e under the label Scope 1+2 market-based, 2025 column: the same figure, but it is the Scope 1 value alone, not a Scope 1+2 market-based total.')
r.pop('round',None)
# tim-07 matches in kg on timsr140 (printed p140 = PDF 138)
r=upd('tim-07', via='page', evidence='timsr140', pdf_page=138,
      page_line=lineof(allp3,'tim-sr-2023',138,'408,430,773'), quoted_line='408,430,773',
      source_value='408430773', verdict='matches',
      page='TIM - Sustainability Report 2023, printed p. 140 (PDF page 138), [305-2] table, "Location Based" row, Group 2023 column, kgCO2 eq')
# tim-06 tonnes to 3 decimals: same printed kg line; source_value in t = 408430.773. Verifier page_line_carries_value compares numbers read from window at printed precision of source_value (3 decimals). Printed 408,430,773 canonical = 408430773 != 408430.773. So this will FAIL verifier check. Need to think: previous handling for unit conversion? Search... Alternative: keep tim-06 as matches with source_value in kg? No corpus_value is tonnes.
# For now set it and let verifier tell us; adjust after.
r=upd('tim-06', via='page', evidence='timsr140', pdf_page=138,
      page_line=lineof(allp3,'tim-sr-2023',138,'408,430,773'), quoted_line='408,430,773',
      source_value='408430.773', verdict='matches',
      page='TIM - Sustainability Report 2023, printed p. 140 (PDF page 138), [305-2] table, "Location Based" row, Group 2023 column, printed in kgCO2 eq (408,430,773 kgCO2eq = 408,430.773 tCO2e)')
r.pop('round',None)
# tim-08 rounded to tonne: same line, source 408430.773, round 0 -> corpus 408431 matches source rounded. Verifier page_line_carries_value: source canonical 408430.773; printed 408430773 same_at_printed_precision at 3 places -> round(408430773,3)=408430773 vs 408430.773 -> unequal. FAIL likely.
r=upd('tim-08', via='page', evidence='timsr140', pdf_page=138,
      page_line=lineof(allp3,'tim-sr-2023',138,'408,430,773'), quoted_line='408,430,773',
      source_value='408430.773', verdict='matches', round=0,
      page='TIM - Sustainability Report 2023, printed p. 140 (PDF page 138), [305-2] table, "Location Based" row, Group 2023 column, printed in kgCO2 eq (408,430,773 kgCO2eq = 408,430.773 tCO2e, rounded to 408,431 tCO2e)')
# vz-01, vz-02 matches
r=upd('vz-01', via='page', evidence='vz18', pdf_page=18,
      page_line=lineof(allp3,'verizon-2024',18,'3,511,076'), quoted_line='3,511,076',
      source_value='3511076', verdict='matches',
      page='Verizon - 2024 Responsible Business Update, p. 18 (PDF page 18), "2024 GHG emissions breakdown" table, "Scope 2 (location-based)" row, 2023 column')
r=upd('vz-02', via='page', evidence='vz18', pdf_page=18,
      page_line=lineof(allp3,'verizon-2024',18,'3,596,917'), quoted_line='3,596,917',
      source_value='3596917', verdict='matches',
      page='Verizon - 2024 Responsible Business Update, p. 18 (PDF page 18), "2024 GHG emissions breakdown" table, "Scope 2 (location-based)" row, 2024 column')
# att-01 not verifiable: whole 26p doc + att-ghg 10p checked, contents p2, KPI table is web page not in card file; p13 chart is market-based at M precision only
r=upd('att-01', via='page', evidence=None, pdf_page=None, page_line=None, quoted_line=None, source_value=None, verdict='not verifiable',
      cloud_page='PDF page 13; whole document checked (26 pages)',
      page='AT&T - 2025 Sustainability Update, p. 13 (read; the value is not on it)',
      reason='printed p. 13 was read and the whole 26-page document was checked in every printed form (4,816,513 with comma, dot and space thousands separators and as bare digits): no page prints this figure. Page 13 prints the AT&T GHG inventory chart at million precision for Scope 2 (market-based) only, and the contents page (p. 2) and p. 3 point to consolidated data on the Corporate Responsibility KPIs web page, which is not the publisher file this card hashes (12d7782269f6c69433f5cbb1a34ef1f2a0c8878a71a7e663b8ec9c32eaed5862); the 10-page Basis of Calculations document on the same site was also checked and prints no Scope 2 location-based 2023 value either, so the 4,816,513 tCO2e kept in the corpus is not confirmed by this document')
r.pop('evidence',None)
save('docs/numbers/company-data-cards.json',led)
save('docs/numbers/company-data-cards.evidence.json',ev)
# verification ledger vr-21
v=load('docs/numbers/verification.json')
for r in v['rows']:
    if r['id']=='vr-21':
        r['via']='page'
        r['verdict']='not verifiable'
        r.pop('source_value',None); r.pop('evidence',None)
        r['page']='BT Group - Corporate Responsibility Report 2025, the whole 12-page document (read; the value is not in it)'
        r['reason']='the whole 12-page Carbon Reduction Plan 2025 was read and checked in every printed form (2,087,363 with comma, dot and space thousands separators and as bare digits): no page prints this figure, and the document states no Scope 3 category value at all, so the 2,087,363 tCO2e kept in the corpus is not confirmed by this document'
        r['cloud_page']='whole document, PDF pages 1-12'
        print("vr-21 updated")
save('docs/numbers/verification.json',v)
print("done")
for rid in ['tim-03','tim-04','tim-05','tim-06','tim-07','tim-08','vz-01','vz-02','att-01']:
    r=rows[rid]; print(rid,r.get('verdict'),r.get('via'),r.get('evidence'),r.get('pdf_page'),r.get('page_line'),r.get('quoted_line'),r.get('source_value'),r.get('round'),r.get('corpus_value'))
