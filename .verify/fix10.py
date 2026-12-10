import json, collections
pages=json.load(open('.verify/ten/pages10.json'))
def line(file,page,no): return pages[f'{file}|{page}']['text'].split('\n')[no-1]
def dump(p,o):
    with open(p,'w',encoding='utf-8') as fh: json.dump(o,fh,ensure_ascii=False,indent=2); fh.write('\n')

led=json.load(open('docs/numbers/company-data-cards.json'))
ev=json.load(open('docs/numbers/company-data-cards.evidence.json'))
# tef-01: reuse existing entry tef113 (key created as 'tef113'); rename key to tef-113
ev['entries']['tef-113']=ev['entries'].pop('tef113')
# trailing-space cleanup on my new quotes (keep others untouched)
for r in led['rows']:
    if r['id'] in ('dt-01','dt-02','tef-01','tef-07') and r.get('quoted_line'):
        r['quoted_line']=r['quoted_line'].strip()
# tef-07: quote the figure line itself (value on next line), keep labels in page text
for r in led['rows']:
    if r['id']=='tef-07':
        r['quoted_line']=line('.verify/ten/telefonica-aenor-2025.pdf',10,102).strip()
        r['page_line']=102
# bib-02: drop source_value/evidence register; keep quote out (not verifiable)
bib=json.load(open('docs/numbers/bib.json'))
for r in bib['rows']:
    if r['id']=='bib-02':
        for k in ('source_value','evidence','pdf_page','page_line','quoted_line'): r.pop(k,None)
        r['reason']='page 3 was read: it says only that due to rounding some totals and breakouts may differ, and prints no figure for the rounding precision, so the nearest 100 tCO2e recorded in the corpus is not settled by this page'
# order fix for bib rows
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
dump('docs/numbers/company-data-cards.json',led)
dump('docs/numbers/company-data-cards.evidence.json',ev)
dump('docs/numbers/bib.json',bib)
print('fixed')
