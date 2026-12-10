import sys,time,json
sys.path.insert(0,"tools"); import verify_sources as vs
keys=["equinix-2025","telefonica-ar-2025","gsmai-going-green-4e-2025","cordella-2021","malmodin-ict-sector-2020-outcome"]
allk=vs.collect_keys()
for k in keys:
    if k not in allk: print(k,"NOT in keys"); continue
    t=time.time(); r=vs.verify_key(k); print(f"{k}: {time.time()-t:.1f}s verdict={r['verdict']} bytes={r.get('computed_bytes')} declared={r.get('declared_bytes')}")
