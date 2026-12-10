import json, fitz, hashlib, pathlib, collections

def load(p): return json.load(open(p,encoding="utf-8"))
def save(p,d):
    with open(p,"w",encoding="utf-8") as f: json.dump(d,f,ensure_ascii=False,indent=2); f.write("\n")

# ---------- evidence ----------
sha_ar="b68e120db966bca8030fa59c7ea556a00edd089683e30cb753006e752a774450"
doc=fitz.open(".verify/ten10/consolidated-management-report.pdf")
assert hashlib.sha256(pathlib.Path(".verify/ten10/consolidated-management-report.pdf").read_bytes()).hexdigest()==sha_ar
t105=doc[104].get_text()
assert "together amounted to 17,830 tCO2e in 2025." in t105.splitlines()[5]
evp="docs/numbers/company-data-cards.evidence.json"
ev=load(evp)
ev["entries"]["tef-ar2025-105"]={"page":105,"sha256":sha_ar,"text":t105}
save(evp,ev); print("evidence tef-ar2025-105 added, page_line 6")

# ---------- company ledger ----------
p="docs/numbers/company-data-cards.json"; d=load(p)
rows={r["id"]:r for r in d["rows"]}
# tef-06 via page in AR2025 p105
r=rows["tef-06"]
r.update({
 "document":"Telefonica - Consolidated Annual Report 2025",
 "page":"Telefonica - Consolidated Annual Report 2025, printed p. 105 (PDF page 105), non-significant categories paragraph",
 "card":"telefonica-ar-2025","evidence":"tef-ar2025-105","pdf_page":105,"page_line":6,
 "quoted_line":"together amounted to 17,830 tCO2e in 2025.",
 "source_value":"17830","verdict":"matches",
 "note":"Read in the Consolidated Annual Report 2025 (card telefonica-ar-2025), printed p. 105 (PDF page 105) line 6, which prints the subtotal as one line: 'Category 5. Waste', 'Category 12. End-of-life treatment of sold products' and 'Category 14. Franchises', which together amounted to 17,830 tCO2e in 2025. The AENOR statement (printed p. 9) prints the three addends separately and no total, so the value is read in the different document of the same company, as recorded here. See docs/decisions/2026-12-10-seven-remnant-rows-second-pass.md."
})
for k in ("reason","cloud_page"): r.pop(k,None)
# tef-08 derived from tef-07 (matches) + tef-06
r=rows["tef-08"]
r.update({
 "kind":"arithmetic","origin":"derived",
 "document":"Telefonica - AENOR verification statement 2025 plus Consolidated Annual Report 2025",
 "page":"Telefonica - AENOR verification statement 2025, printed p. 9 (PDF page 10), Gross Scope 1, market-based Scope 2 and Gross Scope 3 rows (via tef-07), plus Consolidated Annual Report 2025, printed p. 105 (via tef-06)",
 "card":"telefonica-aenor-2025","formula":"{tef-07} + {tef-06}","verdict":"matches",
 "note":"Gross Scope 3 from the AENOR statement (2,817,938.96 tCO2e, via tef-07, matches) plus the Categories 5, 12 and 14 subtotal printed in the Consolidated Annual Report 2025, printed p. 105 (17,830 tCO2e, via tef-06, matches) gives 2,835,768.96 tCO2e, which with Gross Scope 1 (80,176.83) and market-based Scope 2 (49,255.10) totals 2,947,370.89 tCO2e, the 2,947,371 tCO2e kept in the corpus. Equivalently the Annual Report prints the headline market-based total 2,929,541 tCO2e on printed p. 103 (Scope 1 80,177 + market-based Scope 2 49,255 + significant Scope 3 2,800,109) and states the non-significant categories are disclosed separately; 2,929,541 + 17,830 = 2,947,371. The row is derived from its printed addends; the AENOR Gross Scope 3 (2,817,938.96) already contains the 17,830. See docs/decisions/2026-12-10-seven-remnant-rows-second-pass.md."
})
for k in ("reason","cloud_page","via"): r.pop(k,None)
# eq-18: append attempts to reason/page (verdict unchanged)
r=rows["eq-18"]
r["reason"]="page 3 was read: it says only that due to rounding some totals and breakouts may differ, and prints no figure for the rounding precision, so the nearest 100 tCO2e recorded in the corpus is not settled by this page. Second pass 2026-12-10: the official 2025 Sustainability Report (card equinix-report-2025) was read in full (70 pages) and prints no rounding or nearest-100 statement (its Scope 1, market-based Scope 2 and Scope 3 values on printed p. 14 are given to the tonne: 30,161, 234,018 and 1,623,917 tCO2e); the dated archived copy of the same official PDF (Wayback 2026-04-28, https://web.archive.org/web/20260428115744id_/https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:116e6fc1-6217-4132-8fcf-1dc7096396df/Equinix-Inc_2025_Sustainability-Report.pdf) is the identical file (17,677,510 bytes, SHA-256 65220ceaf02f0bbd5b4a443495d4dc9ac6eaff8b96d123ddae0af230a8934dca); the official document centre (https://www.equinix.com/about/sustainability/document-center, HTTP 200 on 2026-12-10) is the catalogue and prints no precision. Three routes tried (official PDF, archived copy, catalogue); none prints nearest 100 tCO2e, so the row stays not verifiable. No third-party copy was used."
r["page"]="Equinix - 2025 Sustainability Data Summary, p. 3 (read; the value is not on it); Equinix - 2025 Sustainability Report (read in full; no rounding precision printed); see reason"
save(p,d); print("company ledger updated")

# ---------- bib ----------
p="docs/numbers/bib.json"; d=load(p); rows={r["id"]:r for r in d["rows"]}
r=rows["bib-02"]
r["reason"]="page 3 was read: it says only that due to rounding some totals and breakouts may differ, and prints no figure for the rounding precision, so the nearest 100 tCO2e recorded in the corpus is not settled by this page. Second pass 2026-12-10: the official 2025 Sustainability Report (card equinix-report-2025) was read in full (70 pages) and prints no rounding or nearest-100 statement (its Scope 1, market-based Scope 2 and Scope 3 values on printed p. 14 are given to the tonne: 30,161, 234,018 and 1,623,917 tCO2e); the dated archived copy of the same official PDF (Wayback 2026-04-28, https://web.archive.org/web/20260428115744id_/https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:116e6fc1-6217-4132-8fcf-1dc7096396df/Equinix-Inc_2025_Sustainability-Report.pdf) is the identical file (17,677,510 bytes, SHA-256 65220ceaf02f0bbd5b4a443495d4dc9ac6eaff8b96d123ddae0af230a8934dca); the official document centre (https://www.equinix.com/about/sustainability/document-center, HTTP 200 on 2026-12-10) is the catalogue and prints no precision. Three routes tried (official PDF, archived copy, catalogue); none prints nearest 100 tCO2e, so the row stays not verifiable. No third-party copy was used."
r["page"]="Equinix - 2025 Sustainability Data Summary, p. 3 (read; the value is not on it); Equinix - 2025 Sustainability Report (read in full; no rounding precision printed); see reason"
save(p,d); print("bib updated")

# ---------- GSMA rows ----------
attempts=(" Second pass 2026-12-10, three routes tried and all closed: (1) the official publisher PDF is private asset 63350 '040325 Going Green' on the official catalogue page; the asset addresses answer HTTP 403 (https://www.gsmaintelligence.com/api/v1/media-assets/63350/download, application/json, 75 bytes; https://media-assets-prod.gsmaintelligence.com/private/040325%20Going%20Green.pdf, application/xml, 243 bytes) and the guessed download path https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition/download answers HTTP 404; (2) the dated archived copy https://web.archive.org/web/20250323043559id_/https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition (HTTP 200, text/html, 163,055 bytes) is the catalogue page only and says 'Please sign in or register for a free public account to access this report' - no PDF snapshot exists; (3) the official catalogue page (HTTP 200, text/html, 188,728 bytes on 2026-12-10) is the same locked page. No account was created and no third-party copy was used, so the row stays not verifiable; the report owner must sign in with a free GSMA Intelligence account, download the PDF and lodge it with its hash.")
for p,rid in [("docs/numbers/bib.json","bib-01"),("docs/numbers/net12.json","c12-05"),("docs/numbers/verification.json","vr-23")]:
    d=load(p); rows={r["id"]:r for r in d["rows"]}; r=rows[rid]
    if "Second pass 2026-12-10" not in r["reason"]: r["reason"]+=attempts
    r["page"]="cited: gsmai-going-green-4e-2025; the file was not read (official page requires a free account); second pass 2026-12-10: official asset HTTP 403, archived catalogue copy has no PDF, catalogue locked; see reason"
    if rid=="c12-05" and "same quantity not found" not in r["page"]:
        r["page"]+="; same quantity not found in any other held GSMA document (2026-12-10 search, see reason)"
    save(p,d); print(p,rid,"updated")
