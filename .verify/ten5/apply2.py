import json, collections
def load(p):
    with open(p) as f: return json.load(f)
def dump(p,d):
    with open(p,"w") as f: json.dump(d,f,ensure_ascii=False,indent=2); f.write("\n")

# company: add via page to eq-07..09,11; dedupe eq-04..06 & eq-10 now duplicate corpus values; remove eq-04,05,06,10
p="docs/numbers/company-data-cards.json"; d=load(p)
d["rows"]=[r for r in d["rows"] if r["id"] not in ("eq-04","eq-05","eq-06","eq-10")]
for r in d["rows"]:
    if r["id"] in ("eq-07","eq-08","eq-09","eq-11"):
        r["via"]="page"
dump(p,d); print("company", collections.Counter(r["verdict"] for r in d["rows"]), len(d["rows"]))

# verification: add via page to vr-18..20; remove vr-09 restoral? keep vr-09 differs (history). Remove vr-53 (100 matches without check) and handle 100 tokens:
p="docs/numbers/verification.json"; d=load(p)
d["rows"]=[r for r in d["rows"] if r["id"]!="vr-53"]
for r in d["rows"]:
    if r["id"] in ("vr-18","vr-19","vr-20"):
        r["via"]="page"
dump(p,d); print("verification", collections.Counter(r["verdict"] for r in d["rows"]), len(d["rows"]))

# company: remove eq-18 (100) - will handle corpus tokens by wording? eq-18 currently matches with source 100 but page_line_carries_value radius around line12 window lines9-15 has no 100... actually numbers there include ... no 100 exact. So remove eq-18 and change corpus "nearest 100 tCO2e" phrasing? Scanner token is 100 tCO2e - any occurrence must be covered. Keep eq-18 but fix quoted_line to line 5? evidence text lines: line5 is title, rounding note is line4? print earlier: line? search
