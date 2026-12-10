#!/usr/bin/env python3
import warnings, json, re
warnings.filterwarnings('ignore')
import fitz
from decimal import Decimal
def norm(t):
    return t.replace('\u2009',' ').replace('\u202f',' ').replace('\u00a0',' ').replace('\u2007',' ').replace('\u200b','')
files={
 'tim-sr-2023':'.verify/ten3/tim-sr-2023.pdf',
 'verizon-2024':'.verify/ten3/verizon-2024.pdf',
 'att-2025':'.verify/ten3/att-2025.pdf',
}
targets={
 'tim-06':('tim-sr-2023','408430.773',140),
 'tim-07':('tim-sr-2023','408430773',140),
 'tim-08':('tim-sr-2023','408431',140),
 'vz-01':('verizon-2024','3511076',18),
 'vz-02':('verizon-2024','3596917',18),
 'att-01':('att-2025','4816513',13),
}
def sepforms(v):
    d=Decimal(v); s=str(d)
    ip,frac=(s.split('.')+[''])[:2] if '.' in s else (s,'')
    g=[]; x=ip
    while len(x)>3: g.append(x[-3:]); x=x[:-3]
    g.append(x); g.reverse()
    out=set([s, s.replace('.',',')])
    for sep in [',','.',' ','\u202f']:
        base=sep.join(g)
        out.add(base+(('.'+frac) if frac else ''))
        out.add(base+((','+frac) if frac else ''))
    iv=int(d.quantize(Decimal('1')))
    for cand in [str(iv), f"{iv:,}"]:
        out.add(cand)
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
json.dump(allp, open('.verify/ten3/allpages.json','w',encoding='utf-8'), ensure_ascii=False)
print('saved', len(allp))
# cited pages dump to log file for manual column reading
with open('.verify/ten3/cited.txt','w',encoding='utf-8') as out:
    for tid,(fname,val,cited) in targets.items():
        rec=allp.get(f"{fname}|{cited}")
        out.write(f"\n===== {tid} {fname} PDF p{cited} val={val}\n")
        if rec:
            for i,l in enumerate(rec['text'].splitlines(),1):
                out.write(f"{i}: {l}\n")
        # neighbours +/-3 labelled
        for pp in range(cited-3, cited+4):
            if pp>=1 and pp!=cited and f"{fname}|{pp}" in allp:
                t=allp[f"{fname}|{pp}"]['text']
                out.write(f"--- neighbour p{pp} first/last lines with Scope/GHG:\n")
                for i,l in enumerate(t.splitlines(),1):
                    if re.search(r'Scope|GHG|emission|Contents|Index', l, re.I): out.write(f" p{pp} L{i}: {l.strip()[:180]}\n")
def digits(s): return re.sub(r'[^0-9]','',s)
for tid,(fname,val,cited) in targets.items():
    fs=sepforms(val)
    print("\n=== "+tid+" val="+val+" doc="+fname+" cited="+str(cited))
    print(" forms:", sorted(fs)[:24])
    core=digits(val)
    found=False
    for key,rec in allp.items():
        if not key.startswith(fname+'|'): continue
        text=rec['text']; lines=text.splitlines()
        hits=[f for f in fs if f in text]
        plain = text.replace('\u202f',' ')
        compact=re.sub(r'[\s,\.]','',plain)
        chit = (core.lstrip('0') in compact.replace('\u00a0','')) if '.' not in val else False
        # also decimal-dot stripped compact for tim-06 etc handled via forms
        if hits or chit:
            found=True
            for idx,line in enumerate(lines):
                if any(f in line for f in fs) or (chit and core in re.sub(r'[\s,\.]','',line)):
                    print("  HIT p%d line%d: %s"%(rec['page'],idx+1,line.strip()[:220]))
    if not found: print("  NO HIT whole document")
