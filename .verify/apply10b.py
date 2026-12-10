import json, hashlib
def load(p): return json.load(open(p,encoding='utf-8'))
def save(p,d): json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
allp=load('.verify/ten2/allpages.json')
led=load('docs/numbers/company-data-cards.json')
ev=load('docs/numbers/company-data-cards.evidence.json')
# sha per card from downloaded files in ten2
sha={
 'orange-urd-2025':'844c7fdf8bfd21bed694b02a80a67448c1b659d84991c47731875c472ce0f370',
 'bt-ar-2025':'e1e998ed07023eb6e148ef9a39eb0e45365d7b84b8ccbdbc19066cef7bc4b1cc',
 'bt-crp-2025':'e3d744e7aea0e8dd37368d13b24ec496e28d60b8bba16bac1ee344e23e50ae58',
 'bt-ar-2026':'42f0f92b9d245108422ef4946954871559823958b8449f4e0f18d92b0b9d565c',
 'tim-ar-2024':'8a69612df181918d0412794da41b87f61a30483e663564d0049f66a4781cb38f',
 'tim-ar-2025':'45e328ae6253ce5ee00b4399ca557272443f5685f7bfa046430686479aa335ee',
}
# verify downloaded hashes again
for c,s in sha.items():
    got=hashlib.sha256(open(f'.verify/ten2/{c}.pdf','rb').read()).hexdigest()
    assert got==s, (c,got)
def add_ev(eid,card,pdfpage):
    rec=allp[f"{card}|{pdfpage}"]
    assert eid not in ev['entries'], eid
    ev['entries'][eid]={'page':pdfpage,'sha256':sha[card],'text':rec['text']}
def lineof(card,pdfpage,quote):
    lines=allp[f"{card}|{pdfpage}"]['text'].splitlines()
    for i,l in enumerate(lines,1):
        if quote in l: return i
    raise SystemExit(f"quote not found {card} p{pdfpage} {quote!r}")
updates={
 # id: (evidence_id, card, pdf_page, quoted_line, page_field, note?)
 'ora-01':('ora-383','orange-urd-2025',383,'1,063,777','Orange - Universal Registration Document 2025, printed p. 381 (PDF page 383), E1-6 table, "Gross GHG emissions from scope 2 (location based)" block, 2023 comparable-basis column (Group total)',None),
 'ora-02':('ora-384','orange-urd-2025',383,'1,104,385','Orange - Universal Registration Document 2025, printed p. 381 (PDF page 383), E1-6 table, "Gross GHG emissions from scope 2 (location based)" block, 2024 comparable-basis column (Group total)',None),
 'ora-03':('ora-385','orange-urd-2025',383,'1,025,455','Orange - Universal Registration Document 2025, printed p. 381 (PDF page 383), E1-6 table, "Gross GHG emissions from scope 2 (location based)" block, 2025 column (Group total)',None),
 'bt-01':('bt71-73','bt-ar-2025',73,'59,111','BT Group - Annual Report 2025, printed p. 71 (PDF page 73), worldwide energy and GHG table, Scope 2 (electricity incl nuclear and CHP) block, FY25 non-UK column',None),
 'bt-07':('bt71-65','bt-ar-2026',65,'2,691,172','BT Group - Annual Report 2026, printed p. 71 (PDF page 65), worldwide energy and GHG table, "Total Scope 3" row, FY25 non-UK column',None),
 'bt-08':('bt71-65b','bt-ar-2026',65,'654,765','BT Group - Annual Report 2026, printed p. 71 (PDF page 65), worldwide energy and GHG table, "Total Scopes 1 & 2 (Location-based)" row, FY25 non-UK column',None),
 'bt-09':('bt71-65c','bt-ar-2026',65,'3,345,937','BT Group - Annual Report 2026, printed p. 71 (PDF page 65), worldwide energy and GHG table, "Total emissions (Scopes 1,2,3)" row, FY25 total column',None),
 'tim-01':('tim193','tim-ar-2024',193,'2,025,399.85','TIM - Annual Report 2024, printed p. 193 (PDF page 193), E1-6 table, "Gross Scope 3 GHG emissions" row, 2024 column',None),
 'tim-02':('tim188','tim-ar-2025',188,'2,170,925.37','TIM - Annual Report 2025, printed p. 188 (PDF page 188), E1-6 table, "Gross Scope 3 GHG emissions" row, 2024 restated column',None),
}
seen=set()
for r in led['rows']:
    rid=r['id']
    if rid in updates:
        eid,card,pdfpage,quote,pagefield,note=updates[rid]
        # bt rows share evidence page bt71-65 / etc only once
        if eid not in ev['entries']:
            add_ev(eid,card,pdfpage)
        r['via']='page'; r['evidence']=eid; r['pdf_page']=pdfpage
        r['page_line']=lineof(card,pdfpage,quote); r['quoted_line']=quote
        r['source_value']=r['corpus_value']; r['verdict']='matches'; r['page']=pagefield
        r.pop('reason',None); r.pop('cloud_page',None)
        if note: r['note']=note
        seen.add(rid)
    elif rid=='bt-04':
        r['via']='page'
        r['verdict']='not verifiable'
        r.pop('source_value',None); r.pop('evidence',None); r.pop('pdf_page',None)
        r['page']='BT Group - Corporate Responsibility Report 2025, pp. 7-8 (read; the value is not on them)'
        r['reason']='pages 7-8 were read and the whole 12-page document was checked in every printed form (2,087,363 with comma, dot and space thousands separators and as bare digits): no page prints this figure. The document states no Scope 3 category value at all; the 2,087,363 tCO2e kept in the corpus is not confirmed by this document'
        r['cloud_page']='PDF pages 7-8'
        seen.add(rid)
assert seen==set(updates)|{'bt-04'}, seen
save('docs/numbers/company-data-cards.json',led)
save('docs/numbers/company-data-cards.evidence.json',ev)
print('seen',sorted(seen))
for rid in sorted(seen):
    r=[x for x in led['rows'] if x['id']==rid][0]
    print(rid,r.get('verdict'),r.get('via'),r.get('evidence'),r.get('pdf_page'),r.get('page_line'),r.get('quoted_line'),r.get('source_value'))
