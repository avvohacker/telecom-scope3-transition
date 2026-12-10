import sys,time,json,collections
sys.path.insert(0,"tools"); import verify_sources as vs
keys=vs.collect_keys()
obs=vs.load_external_observations()
print("total keys",len(keys),"observations",len(obs))
out=[]; total=0.0; counts=collections.Counter()
WCAP=45.0
for i,k in enumerate(keys,1):
    t=time.time()
    try: r=vs.verify_key(k)
    except Exception as e: r={"verdict":"exception:"+type(e).__name__}
    dt=time.time()-t; total+=dt
    r=dict(r); r["key"]=k; r["_seconds"]=round(dt,2); out.append(r); counts[r["verdict"]]+=1
    print(f"[{i}/{len(keys)}] {k} {dt:.1f}s {r['verdict']} cum={total:.0f}s",flush=True)
    if total>WCAP*60:
        print("WALLCLOCK SPLIT POINT at",i,flush=True); break
json.dump(out,open(".verify/ten11/timing1.json","w"),indent=1)
print("elapsed",round(total,1),"counts",dict(counts))
