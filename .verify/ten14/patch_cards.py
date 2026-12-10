import glob, re, json, os
DATE="2026-12-10"
OUT_DIR=".verify/ten14"
note_bt = ("2026-12-10 publisher access check: the official address is unchanged and correct; "
  "BT answers a scripted client with HTTP 403 (bot challenge) while the file serves in a real browser, "
  "so the document is reachable only with a browser access. No address change: publisher access, not a wrong address.")
note_sd = ("2026-12-10 publisher access check: the ScienceDirect address is unchanged and correct; "
  "Elsevier answers a scripted client with HTTP 403 while the article page serves in a real browser, "
  "with the full text behind the subscription, so the document is reachable only with an access. "
  "No address change: publisher access, not a wrong address.")
note_wiley = ("2026-12-10 publisher access check: the Wiley address is unchanged and correct; "
  "Wiley answers a scripted client with HTTP 403 (bot challenge) while the article serves in a real browser, "
  "so the document is reachable only with an access. The bytes and hash recorded here were read from the "
  "dated Wayback snapshot named above. No address change: publisher access, not a wrong address.")
notes={
 "bt-ar-2026": note_bt, "bt-cdp-climate-response-2025": note_bt, "bt-climate-transition-plan-2025": note_bt,
 "bt-crp-2025": note_bt, "bt-esg-2025": note_bt, "bt-method-2025": note_bt, "bt-scope3-2025": note_bt,
 "belkhir-elmeligi-ict-footprint-2018": note_sd, "lovehagen-user-devices-embodied-2023": note_sd,
 "malmodin-ict-sector-2020-outcome": note_sd, "radonjic-tompa-telecom-scope3-2018": note_sd,
 "bieser-2024": note_wiley, "cordella-2021": note_wiley, "mytton-network-energy-power-model-2024": note_wiley,
 "iea-2025": ("2026-12-10 publisher access check: the IEA product address is unchanged and correct; "
   "the IEA answers a scripted client with HTTP 403 (Cloudflare check) while the page serves in a real browser, "
   "so the product page is reachable only with a browser access. No address change: publisher access, not a wrong address."),
 "ericsson-no-public-product-pcf": ("2026-12-10 publisher access check: the Ericsson address is unchanged and correct; "
   "Ericsson answers a scripted client with HTTP 403 while the page serves in a real browser, "
   "so the page is reachable only with a browser access. The card's claim stands: the page publishes relative "
   "reductions only and no absolute per-product footprint. No address change: publisher access, not a wrong address."),
 "freitag-ict-climate-critique-2021": ("2026-12-10 retrievability check: the Europe PMC address is unchanged and correct; "
   "the Europe PMC full-text service did not answer within the check wait on 2026-12-10 (slow service, not a wrong address, "
   "not a publisher block). The same document is the open-access full text at PubMed Central "
   "(https://pmc.ncbi.nlm.nih.gov/articles/PMC8441580/), the publisher's open-access deposit. "
   "The recorded XML hash and byte count were measured on a full answer from the Europe PMC service. No address change."),
}
for key, note in notes.items():
    p=glob.glob(f"sources/**/{key}.md", recursive=True)[0]
    txt=open(p).read()
    if note[:30] in txt: print(key,"already"); continue
    m=re.search(r'^link_status:\s*"(.*)"\s*$', txt, re.M)
    if m:
        old=m.group(1).rstrip()
        new=(old+" "+note) if old else note
        txt=txt[:m.start(1)]+new+txt[m.end(1):]
    else:
        # insert link_status after status: line in front matter
        fm_end=txt.find("\n---",3)
        head,rest=txt[:fm_end],txt[fm_end:]
        esc=note.replace('"','\\"')
        head=re.sub(r'^(status:.*)$', r'\1\nlink_status: "'+esc+'"', head, count=1, flags=re.M)
        txt=head+rest
    # dated body note at end (outside front matter)
    entry=f"\n\n**Address and access check, {DATE}.** {note}\n"
    if entry.strip()[:60] not in txt: txt=txt.rstrip("\n")+entry
    open(p,"w").write(txt)
    print(key,"patched", p)
print("done")
