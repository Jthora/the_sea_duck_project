"""Scores the laboratory's saved predictions again with separate code, and asks questions the cases did not ask. Plain Python, one second.

    python3 docs/research/virtual-lab/skeptic-checks/recompute.py

Everything here was worked out after the results were known. It changes no saved prediction.
"""
import csv, json, math, pathlib
V = pathlib.Path(__file__).resolve().parents[4] / "validation"; L = V / "library"
rd = lambda p: list(csv.DictReader(l for l in open(p, encoding="utf-8") if l[0] != "#")); f = float
rms = lambda e: (sum(x * x for x in e) / len(e)) ** .5; mean = lambda e: sum(e) / len(e)
def show(name, e, lim): print(f"  {name:58}{len(e):4} points, average {mean(e):+6.1f}%, typical {rms(e):5.1f}%, range {min(e):+.0f} to {max(e):+.0f}%, within {lim}%: {sum(abs(x) <= lim for x in e)}")

print("V-09 Savoia hull, each run's own error")
T = L / "T01_tn635-savoia-hull"; run = {r["run"]: r for r in rd(T / "inputs/runs_fixed_trim.csv")}; real = {r["run"]: r for h in ("practice", "held-back") for r in rd(T / f"sealed/{h}/results_fixed_trim.csv") if r["resistance_lb"]}
P = {n: {r["run"]: f(r["resistance_lb"]) for r in rd(V / f"V-09_savoia-hull/predictions/{k}.csv")} for n, k in (("S-40 data, corrected", "1_tank_plus_corrections"), ("S-40 data, only scaled", "2_plain_tank_scaling"), ("planing formulas alone", "3_planing_formulas_only"))}
b = 14.24 / 12; cv = lambda k: f(run[k]["speed_fps"]) / math.sqrt(32.174 * b); load = lambda k: f(run[k]["load_lb"]); err = lambda n, k: 100 * (P[n][k] / f(real[k]["resistance_lb"]) - 1)
for half in ("held-back", "practice"):
    k = [k for k in real if run[k]["set"] == half]; e = [P["S-40 data, corrected"][q] - f(real[q]["resistance_lb"]) for q in k]; print(f"  published score repeated, {half}: {100 * rms(e) / mean([f(real[q]['resistance_lb']) for q in k]):.1f}%")
for lo, hi in ((2, 3.5), (5.5, 99)):
    for n in P: show(f"Cv {lo} to {hi}, all trims, {n}", [err(n, k) for k in real if lo <= cv(k) < hi and k in P[n] and load(k) >= 40], 15)
print("  Best trim in the tank against best trim in the prediction, loads of 40 lb and over, same groups of runs for all methods")
for lo, hi in ((2, 3.5), (5.5, 99)):
    out = {n: [] for n in P}; full = {n: [] for n in P}
    for w in sorted({load(k) for k in real if load(k) >= 40}):
        for v in (13.5, 16, 17.4, 20, 25, 29.5, 34.8, 40, 44.5, 50):
            near = {}
            for k in real:
                if load(k) == w and abs(f(run[k]["speed_fps"]) - v) <= 1: near.setdefault(run[k]["trim_deg"], k)
            if len(near) < 3 or not lo <= v / math.sqrt(32.174 * b) < hi: continue
            best = min(f(real[k]["resistance_lb"]) for k in near.values()); have = all(any(k in P[n] for k in near.values()) for n in P)
            for n in P:
                q = [P[n][k] for k in near.values() if k in P[n]]
                if q: full[n].append(100 * (min(q) / best - 1))
                if q and have: out[n].append(100 * (min(q) / best - 1))
    for n in P: show(f"Cv {lo} to {hi}, best trim, {n}", out[n], 15)

print("\nV-10 planing plate, each run's own error (the case divides by the average drag, which favours heavy runs)")
T = L / "T02_tn2876-planing-plate"; run2 = {r["run"]: r for r in rd(T / "inputs/runs.csv")}; pr = {r["run"]: r for r in rd(V / "V-10_planing-plate/predictions/1_openplaning.csv")}; BAD = ("P001", "P005", "P089"); by = {}
for h in ("held-back", "practice"):
    for r in rd(T / f"sealed/{h}/results.csv"):
        if r["resistance_lb"] and r["run"] in pr and pr[r["run"]]["resistance_lb"] and r["run"] not in BAD: by.setdefault((h, pr[r["run"]]["limits"]), []).append((run2[r["run"]]["trim_deg"], 100 * (f(pr[r["run"]]["resistance_lb"]) / f(r["resistance_lb"]) - 1)))
for k, e in by.items(): show(", ".join(k) + " the formulas' limits", [x for _, x in e], 10)
for t in ("2", "4", "6", "12"): show(f"trim {t} degrees", [x for e in by.values() for q, x in e if q == t], 10)

print("\nV-04 flutter, what is left after lowering each speed by 15%")
D = V / "V-04_weighted-wing-flutter"; p, m = rd(D / "prediction.csv"), rd(D / "measured.csv"); g = lambda x: f(x) if x else 9e9
e = [(100 * (min(g(a["sdpm_flutter_fps"]), g(a["sdpm_divergence_fps"])) / f(c["speed_fps"]) - 1), c) for a, c in zip(p, m)]; free = [(x, c) for x, c in e if "end plate" not in c["note"]]
show("86 comparable runs", [x for x, _ in free], 15); show("all 96, with the 10 end-plate runs", [x for x, _ in e], 15)
u = [(round(100 * (.85 * (1 + x / 100) - 1)), c["run"], c["event"]) for x, c in free if .85 * (1 + x / 100) > 1]; print(f"  still too high after the 15% cut: {len(u)} of {len(free)}:", u)

print("\nV-13 propeller"); c = rd(V / "V-13_propeller/comparison.csv")
for name, q in (("scored points", lambda r: r["group"] == "scored"), ("scored, inside the method's tables", lambda r: r["group"] == "scored" and r["inside_method_tables"] == "True"), ("loaded harder", lambda r: r["group"] == "loaded harder"), ("slow", lambda r: r["group"] == "slow")): show(name, [100 * (f(r["CT_predicted"]) / f(r["CT_measured"]) - 1) for r in c if q(r)], 5)
s = [f(r["share_measured"]) for r in c if r["group"] == "scored"]; w = mean(s); show(f"no method at all: always say {w:.2f} of ideal thrust", [100 * (w / x - 1) for x in s], 5)

print("\nV-05b small twin: the 4% mark written as a share of the parts themselves")
for n, pred, act, share in (("Cessna 414A", 592, 673, .027), ("Cessna 441", 716, 933, .049), ("Cessna T303", 419, 449, .013), ("Twin Otter", 1189, 1483, .052)): print(f"  {n:14} parts {100 * (pred / act - 1):+.0f}% off; takeoff weight about {(act - pred) / share:,.0f} kg, so 4% of it is {100 * .04 * (act - pred) / share / act:.0f}% of the parts")

print("\nV-05 beams, CalculiX"); T = L / "T04_tn2662-shear-web-beams"; pc = {r["beam"]: r for r in rd(V / "V-05_thin-web-beams/prediction_calculix.csv")}; R = [r for h in ("practice", "held-back") for r in rd(T / f"sealed/{h}/results.csv")]; er = lambda r: 100 * (f(pc[r["beam"]]["highest_load_kip"]) / f(r["highest_load_kip"]) - 1)
show("web really failed first", [er(r) for r in R if r["failure_seen"].strip() == "web"], 10); show("CalculiX SAYS the web fails first", [er(r) for r in R if pc[r["beam"]]["failure_seen"] == "web"], 10); show("CalculiX says something else", [er(r) for r in R if pc[r["beam"]]["failure_seen"] != "web"], 10)

print("\nV-15 and V-16: are fuel, range and climb always too pessimistic?")
for part in ("fuel", "climb", "drag"):
    for r in json.loads((V / "V-15_generator-vs-real-aircraft/results/score.json").read_text()).get(part, []):
        if isinstance(r["published"], (int, float)): print(f"  V-15 {part:6}{100 * (r['predicted'] / r['published'] - 1):+6.0f}%  {r['how'][:12]:13}{r['case'][:95]}")

print("\nOur 17-tonne hull against the hulls that were tested (sizes from AP-024 inputs and AP-020)")
q = json.loads((V.parent / "analysis/AP-024_long-wing/inputs/generator2.json").read_text())["rows"]["long"]; lam = q["length_scale"]; tk = json.loads((V.parent / "analysis/AP-020_large-hull-water/results/takeoff.json").read_text())["aircraft"]; print("  AP-020 at 13.9 t:", {k: round(v, 2) for k, v in tk.items() if "beam" in k or "kg" in k})
