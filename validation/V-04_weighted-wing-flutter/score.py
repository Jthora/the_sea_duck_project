"""Compare the saved V-04 prediction with NACA TN 1594's measurements.

    source tools/setup/activate.sh && python validation/V-04_weighted-wing-flutter/score.py
"""
import csv, json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
rows = lambda p: list(csv.DictReader(l for l in open(HERE / p, encoding="utf-8") if not l.startswith("#")))
pred, meas, runs = rows("prediction.csv"), rows("measured.csv"), rows("inputs/runs.csv"); f = lambda x: float(x) if x else np.inf
out, data = {}, {}
free = [i for i, m in enumerate(meas) if "end plate" not in m["note"]]          # the end plate was not in the inputs, so those runs are scored apart
for name in ("sdpm", "strip", "endless"):
    v = np.array([min(f(p[f"{name}_flutter_fps"]), f(p[f"{name}_divergence_fps"])) for p in pred]); kind = np.array(["flutter" if f(p[f"{name}_flutter_fps"]) < f(p[f"{name}_divergence_fps"]) else "divergence" for p in pred])
    m = np.array([float(x["speed_fps"]) for x in meas]); e = 100 * (v / m - 1); data[name] = (v, m, e, kind); real = np.array([x["event"] for x in meas]); o = {}
    for label, use in (("all runs without end plate", free), ("runs that fluttered", [i for i in free if real[i] == "flutter"]), ("runs that diverged", [i for i in free if real[i] == "divergence"]), ("end-plate runs", [i for i in range(len(meas)) if i not in free])):
        o[label] = dict(runs=len(use), average_error_pct=round(e[use].mean(), 1), average_size_of_error_pct=round(abs(e[use]).mean(), 1), within_15pct=round(100 * (abs(e[use]) <= 15).mean(), 1),
                        too_high_by_over_15pct=[meas[i]["run"] for i in use if e[i] > 15], too_low_by_over_15pct=[meas[i]["run"] for i in use if e[i] < -15], worst_pct=round(e[use][abs(e[use]).argmax()], 1), right_event=f"{(kind[use] == real[use]).sum()} of {len(use)}")
    q = [i for i in free if meas[i]["frequency_Hz"] and kind[i] == "flutter"]; fe = [100 * (float(pred[i][f"{name}_flutter_Hz"]) / float(meas[i]["frequency_Hz"]) - 1) for i in q]
    o["flutter frequency"] = dict(runs=len(q), average_error_pct=round(np.mean(fe), 1), average_size_of_error_pct=round(np.mean(np.abs(fe)), 1), worst_pct=round(max(fe, key=abs), 1)); a = o["all runs without end plate"]
    o["speed_mark_met"] = bool(a["average_size_of_error_pct"] <= 15 and a["within_15pct"] >= 80); o["frequency_mark_met"] = bool(o["flutter frequency"]["average_size_of_error_pct"] <= 15); out[name] = o
c = [(100 * (float(p["mode1_Hz"]) / float(r["first_bending_Hz"]) - 1), r["run"]) for p, r in zip(pred, runs) if r["first_bending_Hz"]]; t = []
for p, r in zip(pred, runs):                                                      # the twisting mode is matched to the nearer of modes 2 and 3
    if r["first_torsion_Hz"]: t.append(min((100 * (float(p[k]) / float(r["first_torsion_Hz"]) - 1) for k in ("mode2_Hz", "mode3_Hz")), key=abs))
c = [x for x, _ in c]; out["still-air frequencies"] = {n: dict(runs=len(x), average_error_pct=round(np.mean(x), 1), average_size_of_error_pct=round(np.mean(np.abs(x)), 1), worst_pct=round(max(x, key=abs), 1)) for n, x in (("first bending", c), ("first twisting", t))}
(HERE / "result.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(12, 5.2)); v, m, e, kind = data["sdpm"]
for ev, col, mk in (("flutter", "#E8593B", "o"), ("divergence", "#0B5563", "^")):
    i = [k for k in free if meas[k]["event"] == ev]; ax[0].plot(m[i], v[i], mk, c=col, ms=5, alpha=.8, label=f"{ev} in the tunnel", ls="")
i = [k for k in range(len(meas)) if k not in free]; ax[0].plot(m[i], v[i], "s", c="#888", ms=4, mfc="none", ls="", label="with an end plate (not modelled)")
x = np.array([140, 430]); ax[0].plot(x, x, c="k", lw=1); ax[0].fill_between(x, .85 * x, 1.15 * x, color="k", alpha=.07, lw=0, label="within 15%"); ax[0].set(xlabel="Measured speed, ft/s", ylabel="Predicted speed, ft/s", title="All 96 runs, SDPM", xlim=x, ylim=x); ax[0].legend(fontsize=8); ax[0].grid(alpha=.3)
for w, col in (("7a", "#0B5563"), ("7f", "#E8593B"), ("5", "#7A5CA8")):
    s = sorted((float(r["station_in"]), m[k], v[k]) for k, r in enumerate(runs) if r["weight"] == w and k in free); s = np.array(s); off = {"7a": "ahead of", "7f": "behind", "5": "behind"}[w]
    ax[1].plot(s[:, 0], s[:, 1], "o", c=col, ms=5); ax[1].plot(s[:, 0], s[:, 2], "-", c=col, label=f"weight {w}, {off} the elastic axis")
ax[1].set(xlabel="Weight's distance from the wing root, inches", ylabel="Speed, ft/s", title="Where the weight sits matters (dots measured, lines predicted)", ylim=(150, 430)); ax[1].legend(fontsize=8); ax[1].grid(alpha=.3)
fig.tight_layout(); fig.savefig(HERE / "comparison.png", dpi=110)
