#!/usr/bin/env python3
import json, warnings, hashlib
warnings.filterwarnings('ignore')
import fitz
def norm(t):
    return t.replace('\u2009',' ').replace('\u202f',' ').replace('\u00a0',' ').replace('\u2007',' ').replace('\u200b','')
files = {
 '.verify/ten/dt-ar-2024.pdf':[135,138],
 '.verify/ten/dt-ar-2025.pdf':[133],
 '.verify/ten/telefonica-ar-2023.pdf':[113],
 '.verify/ten/telefonica-aenor-2025.pdf':[9,10],
 '.verify/ten/equinix-2025.pdf':[3],
}
out={}
for f,pages in files.items():
    sha=hashlib.sha256(open(f,'rb').read()).hexdigest()
    doc=fitz.open(f)
    for pn in pages:
        text=norm(doc[pn-1].get_text())
        out[f'{f}|{pn}']={'file':f,'page':pn,'sha256':sha,'text':text}
        print(f, 'p',pn, 'chars',len(text), 'lines',len(text.splitlines()))
json.dump(out, open('.verify/ten/pages10.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
