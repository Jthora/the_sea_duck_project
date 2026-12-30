"""Freeze the method and the predictions, or check that nothing changed.  python3 freeze.py [--write]"""
import hashlib, json, pathlib, sys, time
import drag as D
H = D.HERE; NAMES = "pby-5a twin-otter skyvan cl-215 dc-3 c-119 c-130 c-212".split()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
now = {"files": {f: sha(H / f) for f in ["drag.py"] + [f"inputs/{n}.json" for n in NAMES]}, "predicted_CD0": {}}
for n in NAMES:
    a = json.load(open(H / f"inputs/{n}.json")); _, t, s = D.drag(a); now["predicted_CD0"][n] = {"with_wash": round(t / a["wing_area_m2"], 4), "no_wash": round(s / a["wing_area_m2"], 4)}
f = H / "results/frozen.json"
if "--write" in sys.argv: now["time"] = time.strftime("%Y-%m-%d %H:%M:%S %Z"); json.dump(now, open(f, "w"), indent=1); print("frozen", now["time"])
else:
    old = json.load(open(f)); bad = [k for k in now["files"] if now["files"][k] != old["files"][k]]; moved = [n for n in NAMES if now["predicted_CD0"][n] != old["predicted_CD0"][n]]
    print("frozen", old["time"], "| changed files:", bad or "none", "| changed predictions:", moved or "none")
