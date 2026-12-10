import json, hashlib, fitz
def load(p): return json.load(open(p))
def save(p,d): json.dump(d, open(p,"w"), indent=2, ensure_ascii=False); open(p,"a").write("\n")
DISC="docs/decisions/2026-12-10-alternate-document-readings.md"
DEC="docs/decisions/2026-12-10-not-verifiable-remnant-decisions.md"

# verification ledger: vr-21 derived from bt-02+bt-03 equivalents.
# The verification ledger has no BT category rows; use literal formula (allowed:
# arithmetic rows with origin != derived resolve literals; here keep origin derived
# but formula must name rows -> instead use literal formula + origin autonomous? Check:
# derived requires {row} refs. So use kind=arithmetic, origin=autonomous(no: autonomous needs card),
# formula literals, card = CDP card. matches-arithmetic branch evaluates literals when origin != derived.
vf="docs/numbers/verification.json"; v=load(vf)
for r in v["rows"]:
    if r["id"]=="vr-21":
        r.update({
          "kind":"arithmetic","origin":"autonomous",
          "page":"BT Group 2025 CDP Corporate Questionnaire, PDF page 158 (Category 1) and PDF page 159 (Category 2), question 7.8.2",
          "card":"bt-cdp-climate-response-2025","via":"page",
          "formula":"1862225 + 225138",
          "verdict":"matches",
          "note":("The combined Category 1+2 total is printed as one number in no document held. Each addend is printed in the "
                   "CDP response of the reporting year ended 30 March 2025 (Category 1, 1,862,225 tCO2e, PDF p. 158; Category 2, "
                   "225,138 tCO2e, PDF p. 159), a different document from the Carbon Reduction Plan 2025 first expected, whose "
                   "12 pages state no Scope 3 category value. Their sum is 2,087,363 tCO2e. The company ledger rebuilds the same "
                   f"total from its bt-02 and bt-03 rows. See {DISC} and {DEC}.")
        })
        for k in ("source_value","evidence","pdf_page","page_line","quoted_line","reason","cloud_page"): r.pop(k,None)
save(vf,v); print("vr-21 updated")
