import subprocess, sys, json, glob
keys=["att-crkpi-2025","bt-ar-2026","bt-cdp-climate-response-2025","bt-climate-transition-plan-2025","bt-crp-2025","bt-esg-2025","bt-method-2025","bt-scope3-2025","belkhir-elmeligi-ict-footprint-2018","bieser-2024","cordella-2021","ericsson-no-public-product-pcf","freitag-ict-climate-critique-2021","iea-2025","lovehagen-user-devices-embodied-2023","malmodin-ict-sector-2020-outcome","mytton-network-energy-power-model-2024","radonjic-tompa-telecom-scope3-2018"]
for k in keys:
    p=subprocess.run([sys.executable,"tools/verify_sources.py","--only",k,"--timeout","15","--output-report",f".verify/ten14/rerun-{k}.json"],capture_output=True,text=True,timeout=180)
    try:
        d=json.load(open(f".verify/ten14/rerun-{k}.json")); r=d["rows"][0]
        print(k, r["verdict"], r["reason"], "exit", p.returncode, flush=True)
    except Exception as e:
        print(k, "NO_REPORT", type(e).__name__, "exit", p.returncode, flush=True)
