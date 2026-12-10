"""Alternate-document search for the closest partial chapter (12).

Scope: readable PDFs already held under .verify/ (size > 10,000 bytes).
Quantity: 0.13 kWh per GB = 130 MWh per PB (1 PB = 1,000,000 GB;
1 MWh = 1,000 kWh, so kWh/GB x 1,000 = MWh/PB).
Also sweeps 77.2 for the tied chapter 10 row c11-10.
Prints every exact hit with page and context; coincidental numbers
in a different unit or quantity are reported as such, never used.
"""
import fitz, glob, os, re
pdfs = [p for p in sorted(glob.glob(".verify/**/*.pdf", recursive=True))
        if os.path.getsize(p) > 10000]
print("readable PDFs swept:", len(pdfs))
def ctx(t, m, a=140, b=140):
    return t[max(0, m.start()-a):m.end()+b].replace("\n", " ")
for pdf in pdfs:
    try: doc = fitz.open(pdf)
    except Exception: continue
    for i, pg in enumerate(doc):
        t = pg.get_text()
        if not t: continue
        for m in re.finditer(r"\b0[.,]13\b|\b130\s*Wh\b|\b130\s*MWh/PB\b", t):
            print("0.13:", pdf, i+1, ctx(t, m))
        for m in re.finditer(r"(\d+(?:[.,]\d+)?)\s*(?:kWh\s*(?:/|per)\s*GB|MWh\s*/\s*PB)", t):
            print("point-value:", pdf, i+1, m.group(0), "|", ctx(t, m, 90, 90)[:260])
        for m in re.finditer(r"\b77[.,]2\b", t):
            print("77.2:", pdf, i+1, ctx(t, m))
