"""Score the saved V-11 prediction. Written after the prediction was saved and before any result was opened.

    python3 validation/V-11_twin-boom-wing-tail/score.py practice
    python3 validation/V-11_twin-boom-wing-tail/score.py held-back        run once, after the practice half

Plain Python with numpy; add --plot for the graph (needs matplotlib).
"""
import csv, json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; LIB = HERE.parent / "library/T03_tn1649-twin-boom-wing-tail"
half = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
runs = {r["point"]: r for r in csv.DictReader(open(LIB / "inputs/runs.csv", encoding="utf-8"))}
load = lambda h: {r["point"]: float(r["value"]) for r in csv.DictReader(open(LIB / f"sealed/{h}/results.csv", encoding="utf-8")) if r["value"] != ""}
meas = load("practice") | (load("held-back") if half == "held-back" else {})
own = {p for p in meas if runs[p]["set"] == half}
low = lambda a: -3.5 <= a <= 8.1


def score(name):
    lines = open(HERE / name, encoding="utf-8").read().splitlines()[1:]; pred = {r["point"]: r for r in csv.DictReader(lines)}
    rows = [dict(p=p, a=float(r["angle_of_attack_deg"]), t=float(r["tail_angle_deg"]), f=float(r["flap_deg"]), k=r["propellers"], c=r["coefficient_wanted"],
                 m=meas[p], v=float(pred[p]["value"]), b=float(pred[p]["plus_or_minus"]), s=pred[p]["past_first_stall"] == "yes", own=p in own) for p, r in runs.items() if p in meas]
    pick = lambda **q: [r for r in rows if all(r[k] == v for k, v in q.items()) and low(r["a"]) and not r["s"]]
    out = {}
    for t, k in sorted({(r["t"], r["k"]) for r in rows if r["own"] and r["c"] == "lift" and r["f"] == 0}):
        q = pick(c="lift", t=t, k=k, f=0.0); a = [r["a"] for r in q]; sm, sv = (np.polyfit(a, [r[x] for r in q], 1)[0] for x in "mv")
        out[f"lift slope, tail {t}, {k}"] = dict(measured=sm, predicted=sv, error_pct=100 * (sv / sm - 1), limit=7)
        z = [abs(r["a"]) for r in q]; out[f"lift at zero angle, tail {t}, {k}"] = dict(measured=np.polyval(np.polyfit(a, [r["m"] for r in q], 1), 0), predicted=np.polyval(np.polyfit(a, [r["v"] for r in q], 1), 0))
        q2 = pick(c="pitching moment", t=t, k=k, f=0.0); d = [np.polyfit([r["a"] for r in q2], [r[x] for r in q2], 1)[0] / s for x, s in (("m", sm), ("v", sv))]
        out[f"neutral point behind moment centre, tail {t}, {k}, % chord"] = dict(measured=-100 * d[0], predicted=-100 * d[1], error_points=100 * (d[0] - d[1]), limit=5)
    q = [r for r in rows if r["own"] and r["c"] == "pitching moment" and r["k"] == "removed" and r["f"] == 0 and low(r["a"]) and not r["s"]]
    if len({r["t"] for r in q}) > 1:
        X = np.array([[r["t"], 1, r["a"], r["a"] ** 2] for r in q]); em, ev = (np.linalg.lstsq(X, np.array([r[x] for r in q]), rcond=None)[0][0] for x in "mv")
        out["tail effect on moment per degree"] = dict(measured=em, predicted=ev, error_pct=100 * (ev / em - 1), limit=15)
    q = [r for r in rows if r["own"] and r["c"] == "drag" and r["f"] == 0 and low(r["a"]) and not r["s"]]
    lift_at = lambda r: np.interp(r["a"], *zip(*sorted((x["a"], x["v"]) for x in rows if x["c"] == "lift" and x["t"] == r["t"] and x["k"] == r["k"] and x["f"] == 0)))
    for k in ("removed", "windmilling"):
        d = [r for r in q if r["k"] == k and lift_at(r) < .6]
        if d: out[f"drag at low lift, propellers {k}"] = dict(measured=np.mean([r["m"] for r in d]), predicted=np.mean([r["v"] for r in d]), error_pct=100 * np.mean([abs(r["v"] / r["m"] - 1) for r in d]), points=len(d), limit=15)
    for f in sorted({r["f"] for r in rows if r["own"] and r["f"] > 0}):
        base = sorted((r["a"], r["m"], r["v"]) for r in pick(c="lift", t=5.4, f=0.0)); q = pick(c="lift", t=5.4, f=f); A, M, V = zip(*base)
        dm, dv = np.mean([r["m"] - np.interp(r["a"], A, M) for r in q]), np.mean([r["v"] - np.interp(r["a"], A, V) for r in q])
        out[f"extra lift from {f:.0f} degrees of flap"] = dict(measured=dm, predicted=dv, error_pct=100 * (dv / dm - 1), limit=20)
        d = [r for r in rows if r["c"] == "drag" and r["f"] == f and low(r["a"]) and not r["s"]]
        if d: out[f"drag with {f:.0f} degrees of flap, no mark set"] = dict(measured=np.mean([r["m"] for r in d]), predicted=np.mean([r["v"] for r in d]))
    for s, w in ((False, "before the stall"), (True, "after the first predicted stall")):
        for c in ("lift", "drag", "pitching moment"):
            d = [r for r in rows if r["own"] and r["c"] == c and r["s"] == s]
            if d: out[f"all {c} points {w}"] = dict(points=len(d), average_error=np.mean([r["v"] - r["m"] for r in d]), typical_error=np.sqrt(np.mean([(r["v"] - r["m"]) ** 2 for r in d])),
                                                   inside_band_pct=100 * np.mean([abs(r["v"] - r["m"]) <= r["b"] for r in d]))
    for v in out.values():
        if "limit" in v: v["passed"] = bool(abs(v.get("error_pct", v.get("error_points"))) <= v["limit"])
        for k in v: v[k] = v[k] if isinstance(v[k], (bool, int)) else round(float(v[k]), 5)
    return out, rows


result = {n: score(n)[0] for n in ("prediction.csv", "prediction-no-allowance.csv", "prediction-other-centre.csv")}
(HERE / f"result-{half}.json").write_text(json.dumps(result, indent=1) + "\n")
for n, o in result.items():
    print("==", n)
    for k, v in o.items(): print("  ", k, v)
if "--plot" in sys.argv:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    rows = score("prediction.csv")[1]; fig, ax = plt.subplots(1, 3, figsize=(14, 5.2))
    N, C, V5, G, D = "#0B5563", "#E8593B", "#7A5CA8", "#B8860B", "#444444"
    def draw(a, c, sets, unit):
        for t, f, k, lab, col in sets:
            q = sorted((r for r in rows if r["c"] == c and r["t"] == t and r["f"] == f and r["k"] == k), key=lambda r: r["a"])
            if not q: continue
            A = np.array([r["a"] for r in q]); V = np.array([r["v"] for r in q]); B = np.array([r["b"] for r in q]); ok = np.array([not r["s"] for r in q]); n = len(ok) if ok.all() else int(np.argmin(ok))
            a.plot(A, [r["m"] for r in q], "o", ms=4, c=col); a.plot(A[:n], V[:n], "-", c=col, label=lab); a.plot(A[max(n - 1, 0):], V[max(n - 1, 0):], ":", lw=1, c=col); a.fill_between(A[:n], (V - B)[:n], (V + B)[:n], color=col, alpha=.12, lw=0)
        a.set(xlabel="Angle to the air, degrees", ylabel=unit, title=c.capitalize()); a.grid(alpha=.3); a.legend(fontsize=8)
    W, R = "windmilling", "removed"
    draw(ax[0], "lift", [(0., 0., R, "no flap", N), (5.4, 15., W, "flap 15", C), (5.4, 30., W, "flap 30", V5), (5.4, 40., W, "flap 40", G)], "Lift coefficient")
    draw(ax[1], "drag", [(0., 0., R, "no flap, no propellers", N), (5.4, 0., W, "no flap, windmilling", D), (5.4, 15., W, "flap 15", C), (5.4, 30., W, "flap 30", V5), (5.4, 40., W, "flap 40", G)], "Drag coefficient")
    draw(ax[2], "pitching moment", [(-3.2, 0., R, "tail -3.2", N), (0., 0., R, "tail 0", C), (1.8, 0., R, "tail 1.8", V5), (5.8, 0., R, "tail 5.8", G)], "Pitching-moment coefficient (nose-up positive)")
    fig.suptitle("Lines: prediction saved first, with its error band (dotted after the first stall). Dots: wind tunnel, NACA TN 1649"); fig.tight_layout(); fig.savefig(HERE / "comparison.png", dpi=110)
