#!/usr/bin/env python3
import json, collections
pages=json.load(open('.verify/ten/pages10.json'))
def entry(file,page):
    e=pages[f'{file}|{page}']
    return {'page':e['page'],'sha256':e['sha256'],'text':e['text']}
def line(file,page,no):
    return pages[f'{file}|{page}']['text'].split('\n')[no-1]
def dump(path,obj):
    with open(path,'w',encoding='utf-8') as fh:
        json.dump(obj,fh,ensure_ascii=False,indent=2); fh.write('\n')

DT24='.verify/ten/dt-ar-2024.pdf'; DT25='.verify/ten/dt-ar-2025.pdf'
TEF23='.verify/ten/telefonica-ar-2023.pdf'; AEN='.verify/ten/telefonica-aenor-2025.pdf'
EQ='.verify/ten/equinix-2025.pdf'

# ---- company-data-cards ledger + evidence ----
led_path='docs/numbers/company-data-cards.json'; ev_path='docs/numbers/company-data-cards.evidence.json'
led=json.load(open(led_path)); ev=json.load(open(ev_path))
rows={r['id']:r for r in led['rows']}
def upd(rid,**kw):
    r=rows[rid]
    r.pop('reason',None)
    for k,v in kw.items():
        if v is None: r.pop(k,None)
        else: r[k]=v
    return r

# dt-01 matches
ev['entries']['dt-135']=entry(DT24,135)
upd('dt-01', via='page', evidence='dt-135', pdf_page=135, page_line=31,
    quoted_line=line(DT24,135,31), source_value='10141734', verdict='matches',
    page='Deutsche Telekom - Annual Report 2024, p. 135, gross Scopes 1, 2, 3 table, Scope 3 (total) row, 2024 column')
# dt-02 matches
ev['entries']['dt-133']=entry(DT25,133)
upd('dt-02', via='page', evidence='dt-133', pdf_page=133, page_line=20,
    quoted_line=line(DT25,133,20), source_value='9733536', verdict='matches',
    page='Deutsche Telekom - Annual Report 2025, p. 133, gross Scopes 1, 2, 3 table, Scope 3 (total) row, 2024 column')
# tef-01 matches
ev['entries']['tef113']=entry(TEF23,113)
upd('tef-01', via='page', evidence='tef-113', pdf_page=113, page_line=33,
    quoted_line=line(TEF23,113,27), source_value='1036537', verdict='matches',
    page='Telefonica - Annual Report 2023, p. 113, GHG emissions table, Scope 2 (location-based method) row, 2023 column')
# tef-04 not verifiable (page read, no Cat.15 value)
upd('tef-04', via='page', evidence=None, pdf_page=None, page_line=None, quoted_line=None,
    source_value=None, verdict='not verifiable', cloud_page='PDF page 113',
    page='Telefonica - Annual Report 2023, p. 113 (read; the value is not on it)',
    reason='page 113 was read: its footnote names the material categories Cat.1, Cat.2, Cat.3, Cat.6 and Cat.11, and no Category 15 value is printed on the page, so the 35,060 tCO2e kept in the corpus is not confirmed by this page')
# tef-05 not verifiable (same reason class; Scope 3 row prints 1,970,583 excl. Cat.15)
upd('tef-05', via='page', evidence=None, pdf_page=None, page_line=None, quoted_line=None,
    source_value=None, verdict='not verifiable', cloud_page='PDF page 113',
    page='Telefonica - Annual Report 2023, p. 113 (read; the value is not on it)',
    reason='page 113 was read: its Scope 3 row prints 1,970,583 tCO2e for 2023, the headline without Category 15, and no total including Category 15 is printed on the page, so the 2,005,643 tCO2e kept in the corpus is not settled by this page')
# tef-06 not verifiable (derived sum; components are on p.9 printed/PDF 10)
upd('tef-06', via='page', evidence=None, pdf_page=None, page_line=None, quoted_line=None,
    source_value=None, verdict='not verifiable', cloud_page='PDF page 10 (printed p. 9)',
    page='Telefonica - AENOR verification statement 2025, printed p. 9 (PDF page 10) (read; the value is not on it)',
    reason='printed p. 9 (PDF page 10) was read: it prints Category 5 (1,086.79 tCO2e), Category 12 (6,436.13 tCO2e) and Category 14 (10,306.63 tCO2e) separately and no total of 17,830 tCO2e, so the sum kept in the corpus is not settled by one printed line')
# tef-07 matches (rounded to tonne)
ev['entries']['tef-aenor-10']=entry(AEN,10)
upd('tef-07', via='page', evidence='tef-aenor-10', pdf_page=10, page_line=96,
    quoted_line=line(AEN,10,96), source_value='2817938.96', verdict='matches', round=0,
    page='Telefonica - AENOR verification statement 2025, printed p. 9 (PDF page 10), Gross Scope 3 emissions row, TOTAL column',
    note='The statement prints 2,817,938.96 tCO2e; the corpus keeps 2,817,939 tCO2e, the same value rounded to the tonne (round: 0).')
# tef-08 not verifiable (marked D sum; no total row)
upd('tef-08', via='page', evidence=None, pdf_page=None, page_line=None, quoted_line=None,
    source_value=None, verdict='not verifiable', cloud_page='PDF page 10 (printed p. 9)',
    page='Telefonica - AENOR verification statement 2025, printed p. 9 (PDF page 10) (read; the value is not on it)',
    reason='printed p. 9 (PDF page 10) was read: it prints Gross Scope 1 (80,176.83 tCO2e), Gross market-based Scope 2 (49,255.10 tCO2e) and Gross Scope 3 (2,817,938.96 tCO2e) and no total market-based footprint, so the 2,947,371 tCO2e sum kept in the corpus is not settled by one printed line')

order=['id','company','year','document','page','row_label','kind','origin','corpus_text','corpus_value','unit','card']
tail=['via','evidence','pdf_page','page_line','quoted_line','source_value','round','verdict','note','reason','cloud_page','formula','chain','file','file_sha256','sheet','cell']
for r in led['rows']:
    new=collections.OrderedDict()
    for k in order:
        if k in r: new[k]=r.pop(k)
    for k in tail:
        if k in r: new[k]=r.pop(k)
    for k in sorted(r): new[k]=r[k]
    r.clear(); r.update(new)
dump(led_path,led); dump(ev_path,ev)
print('company ledger rows:',len(led['rows']),'evidence entries:',len(ev['entries']))

# ---- bib ledger (new evidence file) ----
bib_path='docs/numbers/bib.json'; bev_path='docs/numbers/bib.evidence.json'
bib=json.load(open(bib_path)); bev={'schema_version':'1.0','entries':{'eq-3':entry(EQ,3)}}
brows={r['id']:r for r in bib['rows']}
r=brows['bib-01']
r.pop('reason',None)
r.update({'via':'page','verdict':'not verifiable','cloud_page':'cited: gsmai-going-green-4e-2025; the file was not read',
          'page':'cited: gsmai-going-green-4e-2025; the file was not read',
          'reason':'file not downloaded: the publisher asks for a free GSMA Intelligence account or a sign-in before it serves the report (card gsmai-going-green-4e-2025, status metadata-only), so page 11 was not read and the 0.13 kWh per GB kept in the corpus is not settled by any page in the repository'})
r=brows['bib-02']; r.pop('reason',None)
r.update({'via':'page','evidence':'eq-3','pdf_page':3,'page_line':6,'quoted_line':line(EQ,3,6),
          'source_value':'100','verdict':'not verifiable','cloud_page':'PDF page 3',
          'page':'Equinix - 2025 Sustainability Data Summary, p. 3 (read; the value is not on it)',
          'reason':'page 3 was read: it says only that due to rounding some totals and breakouts may differ, and prints no figure for the rounding precision, so the nearest 100 tCO2e recorded in the corpus is not settled by this page'})
order2=['id','row_label','kind','origin','corpus_text','corpus_value','unit','card']
tail2=['via','evidence','pdf_page','page_line','quoted_line','source_value','round','verdict','note','reason','cloud_page']
for r in bib['rows']:
    new=collections.OrderedDict()
    for k in order2:
        if k in r: new[k]=r.pop(k)
    for k in tail2:
        if k in r: new[k]=r.pop(k)
    for k in sorted(r): new[k]=r[k]
    r.clear(); r.update(new)
bib['evidence']='docs/numbers/bib.evidence.json'
dump(bib_path,bib); dump(bev_path,bev)
print('bib done')
