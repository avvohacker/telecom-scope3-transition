import json, fitz, collections, os
ROOT="."
def load(p): return json.load(open(p))
def save(p,d): json.dump(d, open(p,"w"), indent=2, ensure_ascii=False); open(p,"a").write("\n")

# --- evidence: tef-114 from telefonica-ar-2023 p114 ---
evf="docs/numbers/company-data-cards.evidence.json"
ev=load(evf)
doc=fitz.open(".verify/ten/telefonica-ar-2023.pdf")
text=doc[113].get_text()  # PDF p114
import hashlib
sha=hashlib.sha256(open(".verify/ten/telefonica-ar-2023.pdf","rb").read()).hexdigest()
ev["entries"]["tef-114"]={"page":"114","sha256":sha,"text":text}
lines=text.split("\n")
quote=[l for l in lines if "35,060" in l][0]
ln=lines.index(quote)+1
print("tef-114 quote line",ln,repr(quote))

# verification evidence file exists?
vf="docs/numbers/verification.evidence.json"
if os.path.exists(vf):
    vev=load(vf); print("verification evidence entries", len(vev.get("entries",{})))
else:
    print("no verification evidence file")

# --- company ledger updates ---
cf="docs/numbers/company-data-cards.json"
c=load(cf)
DEC="docs/decisions/2026-12-10-not-verifiable-remnant-decisions.md"
DISC="docs/decisions/2026-12-10-alternate-document-readings.md"
for r in c["rows"]:
    if r["id"]=="tef-04":
        r.update({
          "document":"Telefonica - Annual Report 2023",
          "page":"Telefonica - Annual Report 2023, p. 114, Category 15 paragraph (the value was read there, not on p. 113)",
          "card":"telefonica-ar-2023","via":"page","evidence":"tef-114","pdf_page":114,
          "page_line":ln,"quoted_line":quote,"source_value":"35060","verdict":"matches",
          "note":("Read in another place of the same document than the place first cited: p. 113 names the material "
                   "categories and prints no Category 15 value, while p. 114 prints 'Category 15. Investments', which in 2023 "
                   f"amounted to 35,060 tCO2e' (line {ln}). The source is therefore a different page of the document first expected, "
                   f"and the row records that difference. See {DISC}.")
        })
        r.pop("reason",None); r.pop("cloud_page",None)
    if r["id"]=="tef-05":
        r.update({
          "kind":"arithmetic","origin":"derived",
          "page":"Telefonica - Annual Report 2023, p. 113 Scope 3 row plus p. 114 Category 15 value",
          "card":"telefonica-ar-2023","via":"page",
          "formula":"{tef-01} + {tef-04}",
          "verdict":"matches",
          "note":("The printed p. 113 Scope 3 headline (1,970,583 tCO2e, via tef-01) excludes Category 15; the Category 15 "
                   "value (35,060 tCO2e) is printed on p. 114 (via tef-04, matches). Their sum is 2,005,643 tCO2e. "
                   "The total including Category 15 is not printed as one line anywhere in the report, so the row is "
                   f"derived from its two printed addends. See {DISC}.")
        })
        for k in ("source_value","evidence","pdf_page","page_line","quoted_line","reason","cloud_page"): r.pop(k,None)
    if r["id"]=="bt-04":
        r.update({
          "document":"BT Group - CDP Corporate Questionnaire 2025",
          "page":"BT Group 2025 CDP Corporate Questionnaire, PDF page 158 (Category 1) and PDF page 159 (Category 2), question 7.8.2",
          "card":"bt-cdp-climate-response-2025","via":"page",
          "kind":"arithmetic","origin":"derived",
          "formula":"{bt-02} + {bt-03}",
          "verdict":"matches",
          "note":("The combined Category 1+2 total is not printed as one number in the documents held. Each addend is printed "
                   "in the CDP response of the reporting year ended 30 March 2025 (Category 1 on PDF p. 158, via bt-02; "
                   "Category 2 on PDF p. 159, via bt-03), a different document from the Carbon Reduction Plan first expected, "
                   "whose pp. 7-8 print no category value. Their sum is 2,087,363 tCO2e. "
                   f"See {DISC} and {DEC}.")
        })
        for k in ("source_value","evidence","pdf_page","page_line","quoted_line","reason","cloud_page"): r.pop(k,None)
save(cf,c); save(evf,ev); print("company ledger + evidence updated")
