import sys, json, time, urllib.request, urllib.error
sys.path.insert(0,"tools"); import verify_sources as vs
KEYS=['cordella-2021','belkhir-elmeligi-ict-footprint-2018','bieser-2024','radonjic-tompa-telecom-scope3-2018','freitag-ict-climate-critique-2021','malmodin-ict-sector-2020-outcome','lovehagen-user-devices-embodied-2023','iea-2025','ericsson-no-public-product-pcf','att-crkpi-2025','mytton-network-energy-power-model-2024','bt-ar-2026','bt-method-2025','bt-climate-transition-plan-2025','bt-crp-2025','bt-cdp-climate-response-2025','bt-scope3-2025','bt-esg-2025']
UA={"User-Agent": vs.USER_AGENT, "Accept":"application/pdf, text/html;q=0.9, */*;q=0.8"}
out={}
for k in KEYS:
    fp=vs.find_card_file(k); fm=vs.parse_front_matter(fp) if fp else {}
    url=(fm or {}).get("file_url") or (fm or {}).get("url")
    e={"card": fp.replace("sources/","") if fp else None, "url_in_card": url,
       "declared_sha": (fm or {}).get("sha256"), "declared_bytes": (fm or {}).get("bytes"),
       "status_card": None}
    # card status field
    if fp:
        import re
        m=re.search(r'^status\s*:\s*(\S+)', open(fp,encoding="utf-8",errors="replace").read(), re.M)
        e["status_card"]=m.group(1) if m else None
    try:
        req=urllib.request.Request(url, headers=UA)
        with vs.browser_opener().open(req, timeout=20) as r:
            body=r.read(200000)
            e["probe"]={"http": r.status, "ct": r.headers.get("Content-Type",""), "final": r.geturl(), "bytes_read": len(body), "head": body[:60].decode("latin-1","replace").replace("\n"," ")}
            # if landing html, list pdf links
            if b"<html" in body[:2000].lower() or b"<!doctype" in body[:2000].lower():
                import re as _re
                txt=body.decode("utf-8","replace")
                e["probe"]["pdf_links"]=_re.findall(r'https?://[^"\']+\.pdf', txt)[:5]
    except urllib.error.HTTPError as ex:
        e["probe"]={"http": ex.code, "ct": ex.headers.get("Content-Type","") if ex.headers else ""}
    except Exception as ex:
        e["probe"]={"error": type(ex).__name__+": "+str(ex)[:120]}
    out[k]=e
    print(k, e["probe"].get("http") or e["probe"].get("error"), "| card_url:", url, flush=True)
json.dump(out, open(".verify/ten12/probe18.json","w"), indent=1)
print("saved")
