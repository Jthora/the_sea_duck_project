"""V-05: compares the frozen predictions with the measured results and draws comparison.png.
    python compare.py practice      then, once,      python compare.py held-back
It refuses to open results before both prediction files exist and match prediction.sha256."""
import csv, hashlib, json, pathlib, sys, time
HERE = pathlib.Path(__file__).resolve().parent; T = HERE.parent / "library/T04_tn2662-shear-web-beams"; part = sys.argv[1]
for l in (HERE / "prediction.sha256").read_text().splitlines():
    h, n = l.split(); assert hashlib.sha256((HERE / n).read_bytes()).hexdigest() == h, n + " has changed since it was frozen"
def load(f): return {r["beam"]: r for r in csv.DictReader(open(f).read().splitlines()[1:])}
P = {k: load(HERE / f"prediction_{k}.csv") for k in ("calculix", "hand")}; out = {"compared": time.strftime("%Y-%m-%d %H:%M %Z")}
real = {r["beam"]: r for r in csv.DictReader(open(T / f"sealed/{part}/results.csv"))}
rows = []
for k, p in P.items():
    e = {n: 100 * (float(p[n]["highest_load_kip"]) / float(r["highest_load_kip"]) - 1) for n, r in real.items() if r["highest_load_kip"]}; ok = {n: p[n]["failure_seen"] == r["failure_seen"].strip() for n, r in real.items()}
    v = list(e.values()); out[k] = dict(beams=len(v), average_size_of_error_percent=round(sum(map(abs, v)) / len(v), 1), average_error_percent=round(sum(v) / len(v), 1), rms_percent=round((sum(x * x for x in v) / len(v))**.5, 1), largest_percent=round(max(v, key=abs), 1), right_failure=f"{sum(ok.values())} of {len(ok)}")
    out[k]["pass"] = out[k]["average_size_of_error_percent"] <= 10 and abs(out[k]["largest_percent"]) <= 25 and sum(ok.values()) >= .75 * len(ok)
    rows.append((e, ok))
print(f"{'beam':11}{'measured':>9}{'kN':>8}  {'failure seen':18}{'CalculiX':>9}{'':7}{'':18}{'hand':>8}")
for n, r in real.items(): c, h = P["calculix"][n], P["hand"][n]; print(f"{n:11}{float(r['highest_load_kip']):9.2f}{4.44822*float(r['highest_load_kip']):8.1f}  {r['failure_seen']:18}{float(c['highest_load_kip']):9.2f}{rows[0][0][n]:+6.0f}% {c['failure_seen']:18}{float(h['highest_load_kip']):8.2f}{rows[1][0][n]:+6.0f}% {h['failure_seen']}")
print(json.dumps(out, indent=1)); f = HERE / f"result_{part}.json"
if not f.exists(): f.write_text(json.dumps(out, indent=1) + "\n")
