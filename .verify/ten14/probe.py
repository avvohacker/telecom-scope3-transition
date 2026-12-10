import hashlib, urllib.request, time, sys
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
def fetch(url, timeout=20, accept="*/*"):
    req=urllib.request.Request(url, headers={"User-Agent":UA,"Accept":accept})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body=r.read(); return r.status, r.geturl(), r.headers.get("Content-Type"), body
    except urllib.error.HTTPError as e:
        return e.code, url, e.headers.get("Content-Type") if e.headers else None, b""
    except Exception as e:
        return "ERR:"+type(e).__name__, url, None, b""
targets = {
 "freitag": ("https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8441580/fullTextXML", "text/xml"),
 "iea-2025": ("https://www.iea.org/data-and-statistics/data-product/emissions-factors-2025", "text/html"),
 "ericsson-product": ("https://www.ericsson.com/en/ran/accelerate-5g-everywhere", "text/html"),
 "bt-ar2026": ("https://www.bt.com/content/dam/bt-plc/assets/documents/investors/financial-reporting-and-news/annual-reports/2026/2026-bt-group-annual-report.pdf", "application/pdf"),
 "cordella-doi": ("https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119", "application/pdf"),
 "bieser-doi": ("https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524", "application/pdf"),
}
for name,(url,acc) in targets.items():
    st,final,ct,body=fetch(url, accept=acc)
    print(name, st, "ct=",ct, "bytes=",len(body), "head=",body[:4], "final=",final[:90], flush=True)
    if body: open(f".verify/ten14/probe-{name}.bin","wb").write(body)
