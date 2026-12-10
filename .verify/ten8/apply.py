import json, hashlib, pathlib

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
bieser_sha=sha(".verify/ten8/bieser.pdf"); cordella_sha=sha(".verify/ten8/cordella.pdf"); mytton_sha=sha(".verify/ten8/mytton.pdf")
print("bieser",bieser_sha, pathlib.Path(".verify/ten8/bieser.pdf").stat().st_size)
print("cordella",cordella_sha, pathlib.Path(".verify/ten8/cordella.pdf").stat().st_size)
print("mytton",mytton_sha, pathlib.Path(".verify/ten8/mytton.pdf").stat().st_size)

cordella_text=""
import fitz
d=fitz.open(".verify/ten8/cordella.pdf")
cordella_text="\n".join(d[i].get_text() for i in range(d.page_count))
# evidence text for p455 (pdf page 8)
p455=d[7].get_text()
print("p455 has 77.2", "77.2" in p455)

# --- update source cards front matter manually via python text replace ---
def edit(path, pairs):
    t=open(path).read()
    for a,b in pairs:
        if a not in t: print("MISS",path,a[:80])
        t=t.replace(a,b)
    open(path,"w").write(t)

edit("sources/cordella-2021.md",[
 ('status: metadata-only\nlink_status: "2026-12-09 the DOI resolves through doi.org (HTTP 200, Crossref metadata) to Cordella, Alfieri and Sanfelix, Journal of Industrial Ecology 25(2):448-464, 2021. The Wiley page opens in a browser and marks the article Open Access; a scripted client gets HTTP 403. Address correct and kept; no file taken."\nsha256: \nbytes: \npages: ',
  'status: downloaded\nlink_status: "2026-12-10 archived copy read: the Wayback Machine snapshot https://web.archive.org/web/20210717214941id_/https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119 (2021-07-17) of the publisher PDF-direct address serves the article PDF (801100 bytes, 17 pages, SHA-256 '+cordella_sha+'). The live DOI and Wiley PDF-direct addresses again returned HTTP 403 to a scripted client on 2026-12-10."\nfile_url: https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119\nsha256: '+cordella_sha+'\nbytes: 801100\npages: 17'),
])
edit("sources/bieser/bieser-2024.md",[
 ('status: metadata-only\nlink_status: "2026-12-09 the DOI resolves through doi.org (HTTP 200, Crossref metadata) to Bieser, Coroama and Bergmark, Journal of Industrial Ecology, 2024. The Wiley page opens in a browser with that title; a scripted client gets HTTP 403. Address correct and kept; no file taken."\nsha256: ""\nbytes: N/A\npages: N/A',
  'status: downloaded\nlink_status: "2026-12-10 archived copy read: the Wayback Machine snapshot https://web.archive.org/web/20240713200054id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524 (2024-07-13) of the publisher PDF address serves the article PDF (632575 bytes, 15 pages, SHA-256 '+bieser_sha+'). The live DOI and Wiley PDF addresses again returned HTTP 403 to a scripted client on 2026-12-10."\nfile_url: https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524\nsha256: '+bieser_sha+'\nbytes: 632575\npages: 15'),
])
edit("sources/mytton/mytton-network-energy-power-model-2024.md",[
 ('status: metadata-only\nlink_status: "2026-12-09 the Wiley address answers HTTP 200 in a browser and is the Mytton, Lunden and Malmodin article: title of Journal of Industrial Ecology 28(4):966-980, 2024, marked Open Access. A scripted client gets HTTP 403. Address correct and kept."\nsha256: ""',
  'status: downloaded\nlink_status: "2026-12-10 archived copy read: the Wayback Machine snapshot https://web.archive.org/web/20250213075443id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512 (2025-02-13) of the publisher PDF address serves the article PDF (903939 bytes, 15 pages, SHA-256 '+mytton_sha+'). The live DOI and Wiley PDF addresses again returned HTTP 403 to a scripted client on 2026-12-10."\nfile_url: https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512\nsha256: '+mytton_sha+'\nbytes: 903939\npages: 15'),
])

# Append archived-copy sections to the three cards (before final Access recheck if present, else append)
for path, block in [
 ("sources/cordella-2021.md", f"\n\n**Archived copy read on 2026-12-10.** The Wayback Machine snapshot of 2021-07-17 21:49:41 UTC at <https://web.archive.org/web/20210717214941id_/https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119> is an archived copy of the publisher's own PDF-direct file. It serves 801,100 bytes, 17 pages, SHA-256 `{cordella_sha}`. The figure in section 3.1.1 (printed p. 455, PDF p. 8, line 44) was read from this archived copy: \"A CF of 77.2 kg CO2,eq over 4.5 years (equivalent to 17.2 kg CO2,eq/year) was quantified.\"\n"),
 ("sources/bieser/bieser-2024.md", f"\n\n**Archived copy read on 2026-12-10.** The Wayback Machine snapshot of 2024-07-13 20:00:54 UTC at <https://web.archive.org/web/20240713200054id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524> is an archived copy of the publisher's own PDF file. It serves 632,575 bytes, 15 pages, SHA-256 `{bieser_sha}`. No numbers-ledger row cites this article with a unit-bearing quantity, so no row was changed by this recovery.\n"),
 ("sources/mytton/mytton-network-energy-power-model-2024.md", f"\n\n**Archived copy read on 2026-12-10.** The Wayback Machine snapshot of 2025-02-13 07:54:43 UTC at <https://web.archive.org/web/20250213075443id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512> is an archived copy of the publisher's own PDF file. It serves 903,939 bytes, 15 pages, SHA-256 `{mytton_sha}`. No numbers-ledger row cites this article with a unit-bearing quantity, so no row was changed by this recovery.\n"),
]:
    t=open(path).read()
    if "Archived copy read on 2026-12-10" not in t:
        t=t.rstrip()+"\n"+block
        open(path,"w").write(t)

# Closed cards: append three-attempt record and update link_status date
for path, block in [
 ("sources/malmodin/malmodin-ict-sector-2020-outcome.md",
  "\n\n**Recovery attempts, 2026-12-10.** All three admissible routes were tried and none serves a readable publisher file. (1) Publisher address: `https://www.sciencedirect.com/science/article/pii/S0308596123002124` returned HTTP 403 to a scripted client, and `https://doi.org/10.1016/j.telpol.2023.102701` resolves only to the Elsevier linking hub page (2,699 bytes of HTML, no file). (2) Archived copy: the Wayback Machine holds no snapshot of the ScienceDirect article page (its captures of 2024-03-29 and 2024-11-27 are HTTP 403 pages) and no snapshot of the DOI or the Elsevier API address; the availability API returns no archived snapshot. (3) Catalogue page: Crossref and OpenAlex list the article metadata only, with no publisher PDF URL (`pdf_url` is null) and no open licence; the Elsevier API address `https://api.elsevier.com/content/article/pii/S0308596123002124` returned HTTP 406. The article is behind the publisher subscription and stays closed; no third-party or mirror copy was used.\n"),
 ("sources/radonjic/radonjic-tompa-telecom-scope3-2018.md",
  "\n\n**Recovery attempts, 2026-12-10.** All three admissible routes were tried and none serves a readable publisher file. (1) Publisher address: `https://www.sciencedirect.com/science/article/pii/S136403211830666X` returned HTTP 403 to a scripted client, and `https://doi.org/10.1016/j.rser.2018.09.018` resolves only to the Elsevier linking hub page (2,750 bytes of HTML, no file). (2) Archived copy: the Wayback Machine holds no snapshot of the ScienceDirect article page (its captures are HTTP 301/302 redirects only) and no snapshot of the DOI or the Elsevier API address; the availability API returns no archived snapshot. (3) Catalogue page: Crossref and OpenAlex list the article metadata only, with no publisher PDF URL (`pdf_url` is null) and no open licence; the Elsevier API address `https://api.elsevier.com/content/article/pii/S136403211830666X` returned HTTP 406. The article is behind the publisher subscription and stays closed; no third-party or mirror copy was used.\n"),
]:
    t=open(path).read()
    if "Recovery attempts, 2026-12-10" not in t:
        t=t.rstrip()+"\n"+block
        open(path,"w").write(t)

# --- ledgers: cordella rows -> matches via page ---
quoted="A CF of 77.2 kg CO2,eq over 4.5 years (equivalent to 17.2 kg CO2,eq/year) was quantified."
for p, eid in [("docs/numbers/cat11.json","c11-10"),("docs/numbers/verification.json","vr-22")]:
    d=json.load(open(p))
    for r in d["rows"]:
        if r["id"]==eid:
            r["verdict"]="matches"
            r["via"]="page"
            r["page"]="Cordella et al. 2021, Journal of Industrial Ecology, printed p. 455 (PDF p. 8), section 3.1.1, line 44"
            r["pdf_page"]=8
            r["page_line"]=44
            r["quoted_line"]=quoted
            r["source_value"]="77.2"
            r["evidence"]=eid+"-p455"
            r["reason"]="Read in the archived copy of the publisher PDF: Wayback snapshot 2021-07-17 of https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119 (801100 bytes, 17 pages, SHA-256 "+cordella_sha+"), printed p. 455 line 44: 'A CF of 77.2 kg CO2,eq over 4.5 years (equivalent to 17.2 kg CO2,eq/year) was quantified.' The live DOI and Wiley addresses returned HTTP 403 on 2026-12-10; the archived publisher copy is the source read. See sources/cordella-2021.md."
            r.pop("file",None)
    json.dump(d, open(p,"w"), indent=1, ensure_ascii=False)
    open(p,"a").write("\n")

# evidence entries
d=json.load(open("docs/numbers/verification.evidence.json"))
d["entries"]["vr-22-p455"]={"page":8,"sha256":cordella_sha,"text":p455}
json.dump(d, open("docs/numbers/verification.evidence.json","w"), indent=1, ensure_ascii=False)
open("docs/numbers/verification.evidence.json","a").write("\n")

# cat11 has no evidence file; create? check if tool expects it. Create cat11.evidence.json mirroring shape.
import os
if not os.path.exists("docs/numbers/cat11.evidence.json"):
    json.dump({"schema_version":"1.0","entries":{"c11-10-p455":{"page":8,"sha256":cordella_sha,"text":p455}}}, open("docs/numbers/cat11.evidence.json","w"), indent=1, ensure_ascii=False)
    open("docs/numbers/cat11.evidence.json","a").write("\n")
print("done")
