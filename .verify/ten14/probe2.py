import hashlib, urllib.request, urllib.error
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
def fetch(url, timeout=25, accept="*/*"):
    req=urllib.request.Request(url, headers={"User-Agent":UA,"Accept":accept,"Accept-Language":"en-GB,en;q=0.9"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body=r.read(); return r.status, r.geturl(), r.headers.get("Content-Type"), body
    except urllib.error.HTTPError as e:
        return e.code, url, None, b""
    except Exception as e:
        return "ERR:"+type(e).__name__, url, None, b""
tests=[
 ("freitag-xml", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8441580/fullTextXML", "application/xml"),
 ("freitag-xml2", "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8441580/fullTextXML", "text/xml;q=0.9, */*;q=0.1"),
 ("ericsson", "https://www.ericsson.com/en/ran/accelerate-5g-everywhere", "text/html"),
 ("bt-ar2026", "https://www.bt.com/content/dam/bt-plc/assets/documents/investors/financial-reporting-and-news/annual-reports/2026/2026-bt-group-annual-report.pdf","application/pdf"),
 ("bt-esg", "https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-bt-group-plc-esg-addendum.pdf","application/pdf"),
]
for name,url,acc in tests:
    st,final,ct,body=fetch(url, accept=acc)
    print(name, st, ct, len(body), body[:4], final[:80], flush=True)
    if body:
        print("  sha", hashlib.sha256(body).hexdigest()[:16], "saved", f".verify/ten14/{name}.bin")
        open(f".verify/ten14/{name}.bin","wb").write(body)
