"""V-10: compares the saved predictions with the tank, inside and outside the formulas' limits. Changes nothing. 3 seconds."""
import csv, json, pathlib
import numpy as np, predict as p
HERE = pathlib.Path(__file__).parent; T02 = HERE.parent / "library/T02_tn2876-planing-plate"
rd = lambda f: [r for r in csv.DictReader(l for l in open(f) if l[0] != "#")]
runs = {r["run"]: r for r in rd(T02 / "inputs/runs.csv")}; real = {r["run"]: r for h in ("practice", "held-back") for r in rd(T02 / f"sealed/{h}/results.csv")}
P = {k: {r["run"]: r for r in rd(HERE / f"predictions/{k}.csv")} for k in ("1_openplaning", "2_shuford")}; BAD = ("P001", "P005", "P089")   # the source contradicts itself on drag
f = lambda x: float(x) if x not in ("", None) else np.nan


def measured_lift(name, k):
    """Lift the formula gives at the wet length that was measured, over the real load."""
    t, V, L = f(runs[k]["trim_deg"]), f(runs[k]["speed_m_s"]), f(runs[k]["load_N"]); lam = f(real[k]["mean_wet_length_beams"]); keel = f(real[k]["keel_wet_length_beams"])
    return (p.boat(t, V, keel * p.B)["L"] if name[0] == "1" else p.shuford(t, V, lam)["L"]) / L if np.isfinite(lam) and np.isfinite(keel) else np.nan


def pct(e): e = e[np.isfinite(e).all(1)]; d = e[:, 0] - e[:, 1]; return dict(runs=len(e), typical_pct=round(100 * float((d ** 2).mean() ** .5 / e[:, 1].mean()), 1), mean_pct=round(100 * float(d.mean() / e[:, 1].mean()), 1)) if len(e) > 2 else dict(runs=len(e))
res = {"pass_marks_pct": dict(lift=15, centre_of_pressure=15, drag=10, wet_length=15)}
for n in P:
    for half in ("held-back", "practice"):
        for zone in ("inside", "outside"):
            ks = [k for k in real if runs[k]["set"] == half and k in P[n] and (P["1_openplaning"][k]["limits"] == zone)]
            col = lambda c, kk=ks: pct(np.array([(f(P[n][k][c]), f(real[k][c])) for k in kk]))
            res[f"{n}, {half}, {zone} limits"] = dict(drag=col("resistance_lb"), drag_without_doubtful=col("resistance_lb", [k for k in ks if k not in BAD]), mean_wet_length=col("mean_wet_length_beams"),
                centre_of_pressure=col("centre_of_pressure_from_stern_beams"), lift_at_measured_length=pct(np.array([(measured_lift(n, k), 1.) for k in ks])))
json.dump(res, open(HERE / "result.json", "w"), indent=1)
for k, v in res.items(): print(k); [print("   ", a, b) for a, b in v.items()]
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 3, figsize=(12.5, 4.2))
for a, c, t in zip(ax, ("resistance_lb", "mean_wet_length_beams", "centre_of_pressure_from_stern_beams"), ("Drag, lb", "Mean wet length, widths", "Centre of pressure, widths from the back edge")):
    for zone, col in (("inside", "#E8593B"), ("outside", "#0B5563")):
        ks = [k for k in real if P["1_openplaning"][k]["limits"] == zone and k not in BAD]; a.plot([f(real[k][c]) for k in ks], [f(P["1_openplaning"][k][c]) for k in ks], "o", ms=4, c=col, label=f"{zone} the formulas' limits")
    m = a.get_xlim()[1]; a.plot([0, m], [0, m], "k", lw=.8); a.fill_between([0, m], [0, .85 * m], [0, 1.15 * m], color="#999", alpha=.2, lw=0); a.set(title=t, xlabel="Measured", ylabel="Predicted by OpenPlaning"); a.grid(alpha=.3)
ax[0].legend(fontsize=8); fig.tight_layout(); fig.savefig(HERE / "comparison.png", dpi=110)
