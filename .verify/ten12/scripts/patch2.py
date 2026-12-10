import re
# --- verify_sources.py: web-page declared-file branch (hash compare) before the served-only branch
p="tools/verify_sources.py"; s=open(p,encoding="utf-8").read()
old='''    if fm.get("source_type") == "web-page":
        page_headers = dict(DOWNLOAD_HEADERS)'''
new='''    if fm.get("source_type") == "web-page" and declared_sha and declared_bytes:
        # A web page whose card declares the bytes it hashed is checked as a
        # file: the fetch is hashed and compared. A page that changes every
        # day then answers `mismatch`, which is the truth about that day's
        # bytes; a page whose card declares nothing is only asked to answer.
        page_headers = dict(DOWNLOAD_HEADERS)
        page_headers["Accept"] = fm.get("accept") or "text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.8"
        try:
            req = urllib.request.Request(file_url, headers=page_headers)
            with browser_opener().open(req, timeout=timeout) as resp:
                page_data = resp.read()
        except Exception:
            return {
                "key": key_name, "title": title, "url": file_url,
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": None, "computed_bytes": None,
                "computed_pages": None,
                "verdict": "unreachable",
                "pages_missing": declared_pages is None,
            }
        computed_sha = hashlib.sha256(page_data).hexdigest()
        computed_bytes = len(page_data)
        return {
            "key": key_name, "title": title, "url": file_url,
            "declared_sha": declared_sha, "declared_bytes": declared_bytes,
            "declared_pages": declared_pages,
            "computed_sha": computed_sha, "computed_bytes": computed_bytes,
            "computed_pages": None,
            "verdict": decide_verdict(declared_sha, declared_bytes, computed_sha, computed_bytes),
            "pages_missing": declared_pages is None,
        }

    if fm.get("source_type") == "web-page":
        page_headers = dict(DOWNLOAD_HEADERS)'''
assert old in s; s=s.replace(old,new,1)
open(p,"w",encoding="utf-8").write(s)

# --- AT&T card: mark as web page, declare the Accept header the capture used
p="sources/att/att-crkpi-2025.md"; s=open(p,encoding="utf-8").read()
s=s.replace("verification_method: direct-fetch","verification_method: direct-fetch\nsource_type: web-page\naccept: \"text/html, charset=utf-8\"",1)
# append a dated note to the body (last section) - insert before final newline run: simply append
note = ("\n**Check update, 2026-12-10.** The card now declares `source_type: web-page`, so the automated "
        "check hashes the fetched page instead of looking for a PDF link that this page does not offer. "
        "The live fetch of 2026-12-10 returned 66,223 bytes, 9 more than the 66,214 recorded on the same day; "
        "the hash therefore differs and the next automated run says `mismatch` until the card is re-captured. "
        "The address is correct: the page is the document, and the 2025 Sustainability Update points to it.\n")
if "Check update, 2026-12-10" not in s: s = s.rstrip("\n") + "\n" + note
open(p,"w",encoding="utf-8").write(s)
print("patched verify_sources + att card")
