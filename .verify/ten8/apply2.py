import json, fitz
cordella_sha="a6cb960104c974a0043e39008e27753ff5bf832fb17e3ea542e26d76a29d21ca"
d=fitz.open(".verify/ten8/cordella.pdf")
p455=d[7].get_text()
quoted="A CF of 77.2 kg CO2,eq over 4.5 years (equivalent to 17.2 kg CO2,eq/year) was quantified."
# page_line by tool's page_line_of: lines are 1-based splitlines; quote is line 44 in fitz splitlines (verified earlier)
reason=("Read in the archived copy of the publisher PDF: Wayback snapshot 2021-07-17 of "
 "https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119 (801100 bytes, 17 pages, SHA-256 "+cordella_sha+"), "
 "printed p. 455 line 44: '"+quoted+"' The live DOI and Wiley addresses returned HTTP 403 on 2026-12-10; "
 "the archived publisher copy is the source read. See sources/cordella-2021.md.")

def patch(ledger_path, rid, evidence_path):
    dta=json.load(open(ledger_path))
    for r in dta["rows"]:
        if r["id"]==rid:
            # rebuild row preserving original key order, inserting new keys before reason/page area end
            r["verdict"]="matches"
            r["via"]="page"
            r["page"]="Cordella et al. 2021, Journal of Industrial Ecology, printed p. 455 (PDF p. 8), section 3.1.1, line 44"
            r["pdf_page"]=8
            r["page_line"]=44
            r["quoted_line"]=quoted
            r["source_value"]="77.2"
            r["evidence"]=rid+"-p455"
            r["reason"]=reason
    json.dump(dta, open(ledger_path,"w"), indent=2, ensure_ascii=False)
    open(ledger_path,"a").write("\n")
    # evidence file: keep indent=1 style by dumping indent=1 for evidence (check original)
    ev=json.load(open(evidence_path)) if evidence_path else {"schema_version":"1.0","entries":{}}
    ev["entries"][rid+"-p455"]={"page":8,"sha256":cordella_sha,"text":p455}
    json.dump(ev, open(evidence_path,"w"), indent=1, ensure_ascii=False)
    open(evidence_path,"a").write("\n")

patch("docs/numbers/cat11.json","c11-10","docs/numbers/cat11.evidence.json")
# cat11 ledger needs evidence key pointing to its evidence file
dta=json.load(open("docs/numbers/cat11.json"))
dta["evidence"]="docs/numbers/cat11.evidence.json"
json.dump(dta, open("docs/numbers/cat11.json","w"), indent=2, ensure_ascii=False); open("docs/numbers/cat11.json","a").write("\n")

patch("docs/numbers/verification.json","vr-22","docs/numbers/verification.evidence.json")
print("ok")
