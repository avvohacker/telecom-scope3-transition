import json, collections

def load(p):
    with open(p) as f: return json.load(f)
def dump(p,d):
    with open(p,"w") as f: json.dump(d,f,ensure_ascii=False,indent=2); f.write("\n")

# ---------- company-data-cards ----------
p="docs/numbers/company-data-cards.json"; d=load(p)
for r in d["rows"]:
    if r["id"]=="eq-07":
        r["row_label"]="Equinix - Subtotal Scope 1 + Scope 2 market-based as printed, 2023"
        r["corpus_text"]="2,536,000 tCO2e includes Scope 1+2 market 273,970 tCO2e"  # placeholder fixed below
        r["corpus_value"]="273970"; r["verdict"]="matches"; r["source_value"]="273970"
        r["note"]="The Data Summary prints 273,970 tCO2e as 'Subtotal Scope 1 + Scope 2 (market-based)' for 2023 (p. 3, line 12); the card now states that printed subtotal. The old value 274,000 tCO2e was the sum of the two components rounded to the nearest 100 tCO2e: see docs/decisions/2026-12-10-equinix-printed-scope-12-subtotals-and-total.md."
        r["page_line"]=12
    elif r["id"]=="eq-08":
        r["row_label"]="Equinix - Subtotal Scope 1 + Scope 2 market-based as printed, 2024"
        r["corpus_value"]="273263"; r["verdict"]="matches"; r["source_value"]="273263"
        r["note"]="The Data Summary prints 273,263 tCO2e as 'Subtotal Scope 1 + Scope 2 (market-based)' for 2024 (p. 3, line 12); the card now states that printed subtotal. The old value 273,200 tCO2e was the sum of the two rounded components: see docs/decisions/2026-12-10-equinix-printed-scope-12-subtotals-and-total.md."
        r["page_line"]=12
    elif r["id"]=="eq-09":
        r["row_label"]="Equinix - Subtotal Scope 1 + Scope 2 market-based as printed, 2025"
        r["corpus_value"]="264179"; r["verdict"]="matches"; r["source_value"]="264179"
        r["note"]="The Data Summary prints 264,179 tCO2e as 'Subtotal Scope 1 + Scope 2 (market-based)' for 2025 (p. 3, line 12); the card now states that printed subtotal. The old value 264,200 tCO2e was the sum of the two rounded components: see docs/decisions/2026-12-10-equinix-printed-scope-12-subtotals-and-total.md."
        r["page_line"]=12
    elif r["id"]=="eq-11":
        r["row_label"]="Equinix - Total emissions as printed, 2024"
        r["corpus_value"]="1715200"; r["verdict"]="matches"; r["source_value"]="1715200"
        r["note"]="The Data Summary prints 1,715,200 tCO2e as 'Total emissions (Scope 1 + Scope 2 [market-based] + Scope 3 [market-based])' for 2024 (p. 3, lines 14-15); the card now states that printed total. The old value 1,715,100 tCO2e, marked derived, was built from the rounded components: see docs/decisions/2026-12-10-equinix-printed-scope-12-subtotals-and-total.md."
        r["quoted_line"]="[market-based]) 1,655,800 1,508,100 1,715,200 1,888,100"
        r["page_line"]=15
    elif r["id"]=="eq-17":
        r["row_label"]="Equinix - Gap between the printed subtotal and the sum of the rounded Scope 1 and Scope 2 components, 2024"
        r["corpus_value"]="100000"  # replaced below: withdrawn, see remove
    elif r["id"]=="eq-12":
        pass
# eq-07 corpus_text must be an exact substring of company-data-cards.md after corpus edits; set to the table string used below
patch={"eq-07":"| 2023 | 1,234,100 | 273,970 |",
       "eq-08":"| 2024 | 1,441,900 | 273,263 |",
       "eq-09":"| 2025 | 1,623,900 | 264,179 |",
       "eq-11":"1,715,200 tCO2e"}
for r in d["rows"]:
    if r["id"] in patch: r["corpus_text"]=patch[r["id"]]
# remove eq-17 row (difference no longer stated)
d["rows"]=[r for r in d["rows"] if r["id"]!="eq-17"]
# eq-12 corpus_text contains old 273,200 in table line; update to new table line
for r in d["rows"]:
    if r["id"]=="eq-12": r["corpus_text"]="| 2024 | 1,441,900 | 273,263 |"
dump(p,d)
print("company", collections.Counter(r["verdict"] for r in d["rows"]), len(d["rows"]))

# ---------- verification ----------
p="docs/numbers/verification.json"; d=load(p)
new_rows=[]
for r in d["rows"]:
    if r["id"]=="vr-02":
        r["row_label"]="UK grid electricity, consumed, as printed in the methodology paper"
        r["kind"]="source"; r["origin"]="autonomous"
        r["card"]="desnz-2026-methodology"; r["via"]="page"
        r["file"]=".verify/sources/desnz-methodology.pdf"
        r["file_sha256"]="e15e575e3d54c75a723e32b7aebcbd4e294abe39267d585d6daa231fc5cbd7d7"
        r["evidence"]="desnz-meth-35"; r["pdf_page"]=35; r["page_line"]=220
        r["quoted_line"]="0.14227 0.00074 0.00095 0.14396 15.5%"
        r["source_value"]="0.14396"; r["verdict"]="matches"
        r["page"]="DESNZ 2026 methodology paper, PDF page 35, historical table, 2025 row, total under 'For electricity CONSUMED (includes grid losses)'; the workbook prints no consumed cell (UK electricity!E25 = 0.13096 plus Transmission and distribution!E22 = 0.01299 = 0.14395)"
        r["note"]="Read on the page, not in a workbook cell: the methodology paper prints 0.14396 as the total under 'For electricity CONSUMED' (PDF p. 35, 2025 row; the same total on PDF p. 150) and defines consumed as generated plus losses on PDF p. 34. The two workbook cells sum to 0.14395, so the printed total carries the last digit the sum does not. The corpus value is unchanged; the row now names the page that prints it: see docs/decisions/2026-12-10-desnz-consumed-electricity-methodology-page.md."
        r.pop("chain",None)
    elif r["id"]=="vr-09":
        continue  # removed: corpus no longer states 0.16591 as a current factor
    elif r["id"]=="vr-24":
        continue  # removed: 100 tCO2e gap no longer stated
    new_rows.append(r)
d["rows"]=new_rows
dump(p,d)
print("verification", collections.Counter(r["verdict"] for r in d["rows"]), len(d["rows"]))
