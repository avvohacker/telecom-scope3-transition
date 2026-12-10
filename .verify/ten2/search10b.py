#!/usr/bin/env python3
import warnings, json, re
warnings.filterwarnings('ignore')
import fitz
from decimal import Decimal
def norm(t):
    return t.replace('\u2009',' ').replace('\u202f',' ').replace('\u00a0',' ').replace('\u2007',' ').replace('\u200b','')
files={
 'orange-urd-2025':'.verify/ten2/orange-urd-2025.pdf',
 'bt-ar-2025':'.verify/ten2/bt-ar-2025.pdf',
 'bt-crp-2025':'.verify/ten2/bt-crp-2025.pdf',
 'bt-ar-2026':'.verify/ten2/bt-ar-2026.pdf',
 'tim-ar-2024':'.verify/ten2/tim-ar-2024.pdf',
 'tim-ar-2025':'.verify/ten2/tim-ar-2025.pdf',
}
targets={
 'ora-01':('orange-urd-2025','1063777',383),
 'ora-02':('orange-urd-2025','1104385',383),
 'ora-03':('orange-urd-2025','1025455',383),
 'bt-01':('bt-ar-2025','59111',71),
 'bt-04':('bt-crp-2025','2087363',[7,8]),
 'bt-07':('bt-ar-2026','2691172',71),
 'bt-08':('bt-ar-2026','654765',71),
 'bt-09':('bt-ar-2026','3345937',71),
 'tim-01':('tim-ar-2024','2025399.85',193),
 'tim-02':('tim-ar-2025','2170925.37',188),
}
def sepforms(v):
    d=Decimal(v); s=str(d)
    if '.' in s: ip,frac=s.split('.')
    else: ip,frac=s,''
    g=[]; x=ip
    while len(x)>3: g.append(x[-3:]); x=x[:-3]
    g.append(x); g.reverse()
    out=set()
    out.add(s); out.add(s.replace('.',','))
    for sep in [',','.',' ','\u202f']:
        base=sep.join(g)
        out.add(base+ (('.'+frac) if frac else ''))
        out.add(base+ ((','+frac) if frac else ''))
    # rounded to integer and .0/.00
    iv=int(d.quantize(Decimal('1')))
    for cand in [str(iv), f"{iv:,}", str(iv).replace(',','')]:
        out.add(cand)
    # thousands groups for rounded
    gg=[]; x=str(iv)
    while len(x)>3: gg.append(x[-3:]); x=x[:-3]
    gg.append(x); gg.reverse()
    for sep in [',','.',' ']:
        out.add(sep.join(gg))
    return {x for x in out if x}
allp={}
for name,f in files.items():
    doc=fitz.open(f)
    for i,p in enumerate(doc):
        allp[name+"|"+str(i+1)]={'file':f,'page':i+1,'text':norm(p.get_text())}
    print(name, doc.page_count)
json.dump(allp, open('.verify/ten2/allpages.json','w',encoding='utf-8'), ensure_ascii=False)
print('saved', len(allp))
def digits(s): return re.sub(r'[^0-9]','',s)
for tid,(fname,val,cited) in targets.items():
    fs=sepforms(val)
    print("\n=== "+tid+" val="+val+" doc="+fname+" cited="+str(cited))
    print(" forms:", sorted(fs)[:20])
    core=digits(val)
    found=False
    for key,rec in allp.items():
        if not key.startswith(fname+'|'): continue
        text=rec['text']; lines=text.splitlines()
        hits=[f for f in fs if f in text]
        compact=re.sub(r'[\s,\.]','',text)
        chit = (core in compact) if '.' not in val else False
        if hits or chit:
            found=True
            for idx,line in enumerate(lines):
                if any(f in line for f in fs) or (chit and core in re.sub(r'[\s,\.]','',line)):
                    print("  HIT p%d line%d: %s"%(rec['page'],idx+1,line.strip()[:220]))
            if not hits:
                print("  compact-only p%d"%rec['page'])
    if not found: print("  NO HIT whole document")
