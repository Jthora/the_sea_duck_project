"""V-09: compares the saved predictions with the tank, by speed range and at the best trim. Changes nothing in the method. 5 seconds."""
import csv, json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).parent; T01 = HERE.parents[0] / "library/T01_tn635-savoia-hull"
rd = lambda p: [r for r in csv.DictReader(l for l in open(p) if l[0] != "#")]
runs = {r["run"]: r for r in rd(T01 / "inputs/runs_fixed_trim.csv")}
real = {r["run"]: r for h in ("practice", "held-back") for r in rd(T01 / f"sealed/{h}/results_fixed_trim.csv")}
P = {k: {r["run"]: r for r in rd(HERE / f"predictions/{k}.csv")} for k in ("1_tank_plus_corrections", "2_plain_tank_scaling", "3_planing_formulas_only")}
cv = lambda k: float(runs[k]["speed_fps"]) / (32.174 * 14.24 / 12) ** .5; tr = lambda k: float(runs[k]["trim_deg"]); ld = lambda k: float(runs[k]["load_lb"])
BANDS = {"below the hump, Cv under 2": (0, 2), "hump, Cv 2 to 3.5": (2, 3.5), "skimming, Cv 3.5 to 5.5": (3.5, 5.5), "near takeoff, Cv over 5.5": (5.5, 99)}


def stats(name, keys, col="resistance_lb"):
    e = np.array([(float(P[name][k][col]), float(real[k][col])) for k in keys if k in P[name] and real[k][col]])
    if len(e) < 3: return dict(runs=len(e))
    d = e[:, 0] - e[:, 1]; out = dict(runs=len(e), mean_error=round(float(d.mean()), 2), typical_error=round(float((d ** 2).mean() ** .5), 2))
    if col[0] == "r": out.update(typical_pct_of_average=round(100 * float((d ** 2).mean() ** .5 / e[:, 1].mean()), 1), mean_pct=round(100 * float(d.mean() / e[:, 1].mean()), 1), within_15pct=int((abs(d) <= .15 * e[:, 1]).sum()))
    return out


res = {"pass_marks": dict(drag_pct=10, moment_lbft=10, free_trim_deg=1.5)}
for n in P:
    res[n] = {}
    for half in ("held-back", "practice"):
        ks = [k for k in real if runs[k]["set"] == half]; res[n][half] = {"all": stats(n, ks), "moment": stats(n, ks, "moment_lbft") if n[0] != "2" else None, **{b: stats(n, [k for k in ks if lo <= cv(k) < hi]) for b, (lo, hi) in BANDS.items()}}
# Drag at the best trim: what a takeoff sum uses. Runs within 1 ft/s of a common speed at one load.
best = []
for load in sorted({ld(k) for k in real}):
    for v in (13.5, 16, 17.4, 20, 25, 29.5, 34.8, 40, 44.5, 50):
        near = {}
        for k in real:
            if ld(k) == load and abs(float(runs[k]["speed_fps"]) - v) <= 1 and real[k]["resistance_lb"]: near.setdefault(tr(k), k)
        if len(near) >= 3:
            a = min(near, key=lambda t: float(real[near[t]]["resistance_lb"])); b = min(near, key=lambda t: float(P["1_tank_plus_corrections"][near[t]]["resistance_lb"]))
            ra, rb = float(real[near[a]]["resistance_lb"]), float(P["1_tank_plus_corrections"][near[b]]["resistance_lb"])
            best.append(dict(load_lb=load, speed_fps=v, cv=round(v / 6.179, 1), tank_best_trim=a, predicted_best_trim=b, tank_lb=ra, predicted_lb=rb, error_pct=round(100 * (rb / ra - 1))))
res["best_trim"] = best
free = rd(T01 / "sealed/held-back/results_free_to_trim.csv"); mine = rd(HERE / "predictions/4_free_to_pitch.csv"); mv = [float(r["speed_fps"]) for r in mine]; res["free_to_pitch"] = {}
F = {}
for q in ("resistance_lb", "trim_deg"):
    v, y = np.array([(float(r["speed_fps"]), float(r["value"])) for r in free if r["quantity"] == q]).T; p = np.interp(v, mv, [float(r[q]) for r in mine]); F[q] = (v, y)
    for nm, m in (("all", v > 0), ("up to 26 ft/s", v <= 26), ("faster", v > 26)):
        res["free_to_pitch"][f"{q}, {nm}"] = dict(readings=int(m.sum()), mean_error=round(float((p - y)[m].mean()), 2), typical_error=round(float(((p - y)[m] ** 2).mean() ** .5), 2), typical_pct=round(100 * float(((p - y)[m] ** 2).mean() ** .5 / y[m].mean()), 1))
json.dump(res, open(HERE / "result.json", "w"), indent=1); print(json.dumps(res, indent=1))

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 3, figsize=(13, 4.3)); C = {40: "#0B5563", 60: "#C58B00", 80: "#E8593B"}
for a, t in ((ax[0], 3), (ax[1], 1)):
    for L, c in C.items():
        ks = sorted((k for k in real if tr(k) == t and ld(k) == L and real[k]["resistance_lb"]), key=lambda k: float(runs[k]["speed_fps"])); x = [float(runs[k]["speed_fps"]) for k in ks]
        a.plot(x, [float(real[k]["resistance_lb"]) for k in ks], "o", ms=4, c=c, label=f"{L} lb, tank"); a.plot(x, [float(P["1_tank_plus_corrections"][k]["resistance_lb"]) for k in ks], "-", c=c, lw=1.3, label=f"{L} lb, from the S-40")
        f = [k for k in ks if k in P["3_planing_formulas_only"]]; a.plot([float(runs[k]["speed_fps"]) for k in f], [float(P["3_planing_formulas_only"][k]["resistance_lb"]) for k in f], ":", c=c, lw=1.6)
    a.set(title=f"Trim {t}° ({'held back' if t == 3 else 'practice half'})", xlabel="Model speed, ft/s (dotted: planing formulas)", ylabel="Drag, lb", ylim=(0, 22))
ax[0].legend(fontsize=7)
ax[2].plot(*F["resistance_lb"], "o", ms=4, c="#0B5563", label="Drag, tank, lb"); ax[2].plot(mv, [float(r["resistance_lb"]) for r in mine], "-", c="#0B5563", label="Drag, predicted, lb")
ax[2].plot(*F["trim_deg"], "s", ms=4, c="#E8593B", label="Trim, tank, degrees"); ax[2].plot(mv, [float(r["trim_deg"]) for r in mine], "-", c="#E8593B", label="Trim, predicted, degrees"); ax[2].set(title="Free to pitch, wings taking over", xlabel="Model speed, ft/s", ylim=(0, 22)); ax[2].legend(fontsize=7)
for a in ax: a.grid(alpha=.3)
fig.tight_layout(); fig.savefig(HERE / "comparison.png", dpi=110)
