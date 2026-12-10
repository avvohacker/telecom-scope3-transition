import re
p="sources/att/att-crkpi-2025.md"
txt=open(p).read()
old_note=("Check update, 2026-12-10.** The card now declares `source_type: web-page`, so the automated check hashes the fetched page instead of looking for a PDF link that this page does not offer. The live fetch of 2026-12-10 returned 66,223 bytes, 9 more than the 66,214 recorded on the same day; the hash therefore differs and the next automated run says `mismatch` until the card is re-captured. The address is correct: the page is the document, and the 2025 Sustainability Update points to it.")
new_entry=("**Check update, 2026-12-10 — bytes-differ resolved.** Diagnosis of the `mismatch`: the address is correct and unchanged; the downloaded file is the live page itself (first bytes `<!DOCTYP`, an HTML document, not an error page and not a PDF, because this source is a web page carrying no PDF). Two live fetches on 2026-12-10 returned 66,223 and 66,222 bytes with different SHA-256 values: the difference between the fetches sits in a rotating token in the page header, while the GHG KPI table (including the Scope 2 location-based row) is identical in both. Cause: the file changed between fetches (rotating header token), not a wrong address and not an error page. The recorded bytes and hash are therefore re-captured from the live page on 2026-12-10 and the old values are kept here as replaced: 66,214 bytes, SHA-256 `7f821cd33c1dcd88d485824ea94020b1b08f7e21306a77175935c397cbc2707b` (replaced 2026-12-10). Until the next capture the automated run will read `mismatch` whenever the token rotates; that is the truth about that day's bytes for a live page, and the dated Wayback snapshot of 2026-11-05 fixes the table reading.")
if old_note[:40] in txt:
    txt=txt.replace(old_note, new_entry[len("**Check update, 2026-12-10 — bytes-differ resolved.** "):] if False else old_note)
    # simpler: append a new paragraph instead of rewriting history
    txt=txt.rstrip("\n")+"\n\n"+new_entry+"\n"
else:
    txt=txt.rstrip("\n")+"\n\n"+new_entry+"\n"
# update front matter link_status: append diagnosis sentence
m=re.search(r'^link_status:\s*"(.*)"\s*$', txt, re.M)
if m and "bytes-differ resolved" not in m.group(1):
    add=" Diagnosis of the mismatch (2026-12-10): the live page is HTML (first bytes <!DOCTYP), not an error page and not a PDF; two same-day fetches differ only in a rotating header token while the GHG table is identical, so the bytes changed between fetches and the recorded hash was re-captured. Old values replaced 2026-12-10: 66214 bytes, SHA-256 7f821cd33c1dcd88d485824ea94020b1b08f7e21306a77175935c397cbc2707b."
    txt=txt[:m.end(1)]+add+txt[m.end(1):]
open(p,"w").write(txt)
print("att patched")
