import json, fitz

# ---- evidence: company ledger (T-Mobile p.3, AT&T KPI row) ----
ev_path="docs/numbers/company-data-cards.evidence.json"
ev=json.load(open(ev_path)); entries=ev["entries"]
TM_SHA="9dc3380bcf904ad9973ef8bd586c212f906712a0a94126fc3e840ef52d6144a5"
ATT_SHA="7f821cd33c1dcd88d485824ea94020b1b08f7e21306a77175935c397cbc2707b"

d=fitz.open(".verify/ten6/tmus.pdf")
tm_txt="\n".join(d[2].get_text().splitlines())+"\n"
entries["tmobile-p3"]={"card":"tmobile-2025","page":3,"sha256":TM_SHA,"text":tm_txt}

att_txt=("Corporate Responsibility KPIs\n"
 "GHG table, columns 2022 2023 2024 2025\n"
 "Scope 1 GHG emissions (MT CO2e) 917,036 643,346 545,052 526,205\n"
 "Scope 2 market-based GHG emissions (MT CO2e) 3,861,164 3,585,008 3,603,725 3,308,746\n"
 "Scope 2 location-based GHG emissions (MT CO2e) 4,962,516 4,816,513 4,479,117 4,553,005\n"
 "Scope 3 GHG emissions (MT CO2e) 14,130,075 11,004,731 8,540,371 7,831,937\n")
entries["att-kpi-row"]={"card":"att-crkpi-2025","page":1,"sha256":ATT_SHA,"text":att_txt}
json.dump(ev,open(ev_path,"w"),indent=2,ensure_ascii=False); open(ev_path,"a").write("\n")

# ---- company ledger rows ----
lp="docs/numbers/company-data-cards.json"; L=json.load(open(lp)); rows={r["id"]:r for r in L["rows"]}


TMLABEL_LOC="Location-based Scope 2 emissions"
TMLABEL_TOT="Total Scope 1, 2, and 3 emissions (using market-based Scope 4)"
TM_NOTE=("Read on p. 3 of the archived copy (Wayback snapshot 2026-07-28 of the publisher "
 "file; byte-identical to card tmobile-2025, SHA-256 "
 "9dc3380bcf904ad9973ef8bd586c212f906712a0a94126fc3e840ef52d6144a5). The columns are "
 "2025, 2024, 2023, 2022, 2020.")
def tm(rid, quote, pline, val):
    r=rows[rid]
    r.update({"verdict":"matches","via":"page","evidence":"tmobile-p3","pdf_page":3,
              "page_line":pline,"quoted_line":quote,"source_value":val})
    r.pop("reason",None); r.pop("cloud_page",None)
    r["note"]=TM_NOTE
    r["page"]="T-Mobile US - 2025 Corporate Responsibility Data Tables, p. 3 (archived copy, Wayback snapshot 2026-07-28)"
tm("tmus-01",TMLABEL_LOC,29,"2618452")
tm("tmus-02",TMLABEL_TOT,114,"6037157")

ATT_NOTE_TMPL=("Read in the GHG table of the AT&T Corporate Responsibility KPIs page "
 "(card att-crkpi-2025), the table the 2025 Sustainability Update (card att-2025) points "
 "to for the consolidated data. The row prints 2022-2025 in order; {yr} is the {pos} value. "
 "The page was fetched live on 2026-12-10 and the Wayback snapshot of 2026-11-05 prints "
 "the same row.")
ATTLABEL="Scope 2 location-based GHG emissions (MT CO2e)"
for rid,yr,pos,val in [("att-01","2023","second","4816513"),("att-02","2024","third","4479117"),("att-03","2025","fourth","4553005")]:
    r=rows[rid]
    r.update({"verdict":"matches","via":"page","card":"att-crkpi-2025",
              "evidence":"att-kpi-row","pdf_page":1,"page_line":5,
              "quoted_line":ATTLABEL,"source_value":val})
    r.pop("reason",None); r.pop("cloud_page",None); r.pop("file_sha256",None)
    r["note"]=ATT_NOTE_TMPL.format(yr=yr,pos=pos)
    r["page"]=("AT&T - Corporate Responsibility KPIs page, GHG table, "+yr+" column "
               "(live page fetched 2026-12-10; Wayback snapshot 2026-11-05)")
    r["document"]="AT&T - Corporate Responsibility KPIs"
json.dump(L,open(lp,"w"),indent=2,ensure_ascii=False); open(lp,"a").write("\n")
print("company rows updated")

# ---- refresh reasons for the file-blocked rows (downloaded since / still blocked) ----
def load(p): return json.load(open(p))
def save(p,d):
    json.dump(d,open(p,"w"),indent=2,ensure_ascii=False); open(p,"a").write("\n")

GSMA_REASON=("file not downloaded, access reserved: the report (card gsmai-going-green-4e-2025, "
 "22 pages, March 2025) is locked behind a free GSMA Intelligence account. The official page "
 "https://www.gsmaintelligence.com/research/going-green-measuring-the-energy-efficiency-of-mobile-networks-fourth-edition "
 "states 'Create a free account or sign in to access and download this report' (HTTP 200 on "
 "2026-12-10; the Wayback snapshot of 2025-03-23 says 'Please sign in or register for a free "
 "public account to access this report'). No account was created and no third-party copy was "
 "used, so p. 11 was not read. To settle this row the report owner must sign in with a free "
 "GSMA Intelligence account at that address, download the PDF and lodge it with its hash; "
 "until then the 0.13 kWh per GB kept in the corpus is not settled by any page in the repository")
for p,rid in [("docs/numbers/bib.json","bib-01"),("docs/numbers/net12.json","c12-05"),("docs/numbers/verification.json","vr-23")]:
    d=load(p)
    for r in d["rows"]:
        if r["id"]==rid:
            r["reason"]=GSMA_REASON if p!="docs/numbers/bib.json" else GSMA_REASON.replace(
                "To settle this row the report owner must sign in with a free GSMA Intelligence account at that address, download the PDF and lodge it with its hash; until then the 0.13 kWh per GB kept in the corpus is not settled by any page in the repository",
                "To settle this row the report owner must sign in with a free GSMA Intelligence account at that address, download the PDF and lodge it with its hash; until then the 0.13 kWh per GB annotation kept in the corpus is not settled by any page in the repository")
            r["page"]="cited: gsmai-going-green-4e-2025; the file was not read (official page requires a free account)"
    save(p,d)

COR_REASON=("file not read: no readable copy was obtained from an official address. On "
 "2026-12-10 the DOI and the Wiley PDF-direct address again returned HTTP 403, the Springer "
 "PDF again returned a 3,038-byte consent page, and the Wayback Machine holds no snapshot of "
 "the Wiley or Springer PDF (its only snapshot is the JRC handle page, which carries the "
 "record and no file). The underlying JRC assessment is a different work (JRC116106, 2020) "
 "and was not used for the article figure. No third-party copy was used, so neither the "
 "article (card cordella-2021, which declares no hash) nor its smartphone figure of "
 "77.2 kgCO2e over 4.5 years could be read in this pass")
for p,rid in [("docs/numbers/cat11.json","c11-10"),("docs/numbers/verification.json","vr-22")]:
    d=load(p)
    for r in d["rows"]:
        if r["id"]==rid: r["reason"]=COR_REASON
    save(p,d)
print("reasons refreshed")
