import urllib.request, urllib.parse, hashlib
headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36","Accept":"text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8","Accept-Language":"en-US,en;q=0.9"}
candidates=[
 ("bieser-doi","https://doi.org/10.1111/jiec.13524"),
 ("bieser-wiley","https://onlinelibrary.wiley.com/doi/10.1111/jiec.13524"),
 ("bieser-pdf","https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524"),
 ("bieser-pdfdirect","https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13524"),
 ("cordella-doi","https://doi.org/10.1111/jiec.13119"),
 ("cordella-pdf","https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13119"),
 ("cordella-pdfdirect","https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119"),
 ("mytton-doi","https://doi.org/10.1111/jiec.13512"),
 ("mytton-pdf","https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13512"),
 ("mytton-pdfdirect","https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13512"),
 ("malmodin-sd","https://www.sciencedirect.com/science/article/pii/S0308596123002124"),
 ("malmodin-doi","https://doi.org/10.1016/j.telpol.2023.102701"),
 ("malmodin-elsevier","https://api.elsevier.com/content/article/pii/S0308596123002124"),
 ("radonjic-sd","https://www.sciencedirect.com/science/article/pii/S136403211830666X"),
 ("radonjic-doi","https://doi.org/10.1016/j.rser.2018.09.018"),
 ("radonjic-elsevier","https://api.elsevier.com/content/article/pii/S136403211830666X"),
]
for name,u in candidates:
    try:
        req=urllib.request.Request(u,headers=headers)
        with urllib.request.urlopen(req,timeout=30) as r:
            data=r.read(200000)
            print(name, r.status, r.geturl()[:120], r.headers.get_content_type(), len(data), data[:15], "sha256full?", hashlib.sha256(data).hexdigest()[:12])
            if data.startswith(b"%PDF"):
                open(f".verify/ten8/{name}.pdf","wb").write(data)
    except urllib.error.HTTPError as e:
        print(name, "HTTP", e.code, e.headers.get_content_type() if e.headers else "")
    except Exception as e:
        print(name,"ERR",repr(e)[:200])
