"""V-14: compare the frozen predictions with the published empty weights.   python3 score.py   (writes result.json)"""
import csv, hashlib, json, statistics as st
from inputs import AIRCRAFT
from predict import HERE
root = HERE.parents[1]; ok = all(hashlib.sha256((root / l[66:]).read_bytes()).hexdigest() == l[:64] for l in (HERE / "frozen.txt").read_text().splitlines() if len(l) > 66 and l[64:66] == "  ")
P = {r["aircraft"]: r for r in csv.DictReader(open(HERE / "predictions.csv"))}; out = {}
print("frozen files unchanged:", ok); print(f"{'':24}{'gross':>8}{'predicted':>10}{'published':>10}{'miss, points':>13}  result")
for r in csv.DictReader(open(HERE / "published.csv")):
    n, p = r["aircraft"], P[r["aircraft"]]; W, e = AIRCRAFT[n]["mtow_kg"], float(p["predicted_empty_kg"])
    if not r["published_empty_kg"]: print(f"{n:24}{W:8.0f}{e:10.0f}{'':10}{'':13}  not scored: no usable figure"); continue
    m = 100 * (e - float(r["published_empty_kg"])) / W; out[n] = dict(group=p["group"], gross_kg=round(W), predicted_kg=e, published_kg=float(r["published_empty_kg"]), miss_points=round(m, 1), passed=abs(m) <= 3); print(f"{n:24}{W:8.0f}{e:10.0f}{float(r['published_empty_kg']):10.0f}{m:+13.1f}  {'pass' if abs(m) <= 3 else 'MISS'}, {p['group']}")
m = [v["miss_points"] for v in out.values() if v["group"] == "main"]; a = [v["miss_points"] for v in out.values()]
print(f"main group: {sum(abs(x) <= 3 for x in m)} of {len(m)} within 3 points, average {st.mean(m):+.1f}, spread {st.stdev(m):.1f}; all: average {st.mean(a):+.1f}, spread {st.stdev(a):.1f} points")
(HERE / "result.json").write_text(json.dumps(dict(frozen_files_unchanged=ok, scores=out, main_average=round(st.mean(m), 1), main_spread=round(st.stdev(m), 1), all_average=round(st.mean(a), 1), all_spread=round(st.stdev(a), 1)), indent=1) + "\n")
