import json
def load(p): return json.load(open(p))
def save(p,d): json.dump(d, open(p,"w"), indent=2, ensure_ascii=False); open(p,"a").write("\n")
# company: tef-05 literal formula (no Scope3-headline row), drop via (arithmetic rows: vz-07 has no via)
cf="docs/numbers/company-data-cards.json"; c=load(cf)
for r in c["rows"]:
    if r["id"]=="tef-05":
        r["formula"]="1970583 + {tef-04}"; r.pop("via",None)
        r["note"]=r["note"].replace("(1,970,583 tCO2e, via tef-01)","(1,970,583 tCO2e, the Scope 3 row of the p. 113 table)")
    if r["id"]=="bt-04":
        r.pop("via",None)
save(cf,c)
vf="docs/numbers/verification.json"; v=load(vf)
for r in v["rows"]:
    if r["id"]=="vr-21": r.pop("via",None)
save(vf,v); print("fixed")
