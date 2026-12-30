"""V-17: check the seal, then compare with the published part weights.   python3 validation/V-17_part-weights/score.py"""
import csv, hashlib, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
for l in (HERE / "sealed.txt").read_text().splitlines()[1:]:
    h, f = l.split("  "); print("seal", "holds " if hashlib.sha256((ROOT / f).read_bytes()).hexdigest() == h else "BROKEN", f)
P = json.loads((HERE / "prediction.json").read_text()); A = {}
for r in csv.DictReader(open(HERE / "published.csv")): A.setdefault(r["aircraft"], {})[r["group"]] = float(r["lb"]) * .45359237
LIMIT = dict(wing=15, body=15, gear=15, structure=8); out = {}
for n, p in P["blind"].items():
    a = A[n]; gs = [g for g in ("wing", "tail", "body", "gear") if g in a]; rows = {g: (p[g], a[g]) for g in gs}; rows["structure"] = (sum(p[g] for g in gs), sum(a[g] for g in gs)); out[n] = {}
    for g, (x, y) in rows.items():
        m = 100 * (x / y - 1); v = "" if g not in LIMIT else "pass" if abs(m) <= LIMIT[g] else "MISS"; out[n][g] = dict(predicted_kg=round(x), published_kg=round(y), miss_pct=round(m, 1), verdict=v); print(f"{n:8}{g:11}{x:7.0f}{y:7.0f}{m:+7.1f}%  {v}")
(HERE / "result.json").write_text(json.dumps(out, indent=1) + "\n")
