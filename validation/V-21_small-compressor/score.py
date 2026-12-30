"""V-21: compare the sealed prediction with NASA TM X-3552's measurements, read after the prediction was pushed (b02f722).

    python3 validation/V-21_small-compressor/score.py
"""
import hashlib, json, pathlib
import meanline as M
HERE = pathlib.Path(__file__).resolve().parent; P = json.load(open(HERE / "prediction.json"))
EFF = {"3.9": .785, "6.4": .779, "8.9": .774, "11.3": .773}      # figure 12, read to about 0.001. The text gives 0.785, 0.778 and "about 0.24 points for each 1%" up to 8.9%
PR = {"3.9": 6.15, "6.4": 6.03, "8.9": 5.95, "11.3": 5.90}      # figure 13 near peak efficiency, 0.98 to 1.0 kg/s, read to about 0.07. Its legend and figure 10's disagree on two symbols; figure 10's is used
ok = all(hashlib.sha256((HERE.parents[1] / n).read_bytes()).hexdigest() == s for s, n in (l.split() for l in open(HERE / "prediction.sha256")))
fit = lambda x, y: sum((a - sum(x) / len(x)) * (b - sum(y) / len(y)) for a, b in zip(x, y)) / sum((a - sum(x) / len(x)) ** 2 for a in x)
rows = {g: dict(predicted=P["points"][g]["eff"], measured=e, miss_points=round(100 * (P["points"][g]["eff"] - e), 1), pr_predicted=P["points"][g]["pr"], pr_measured=PR[g], pr_miss_pct=round(100 * (P["points"][g]["pr"] / PR[g] - 1), 1)) for g, e in EFF.items()}
e = [abs(r["miss_points"]) for r in rows.values()]; x = [float(g) for g in EFF]; measured = fit(x, [100 * v for v in EFF.values()]); s = P["slope_points_per_percent_gap"]
eff_ok = sum(e) / 4 <= 2 and max(e) <= 4; slope_ok = abs(s / measured - 1) <= .3; pr = sum(abs(r["pr_miss_pct"]) for r in rows.values()) / 4
imp = [P["points"][g]["eff_impeller"] for g in EFF]; imp_slope = fit(x, [100 * v for v in imp])
# not blind: a second NASA wheel, and the flow at which TM X-3552 really peaked
T = {c: M.stage(M.TP1091, gap=c / 100 * M.TP1091["b2"]) for c in (7.6, 20.7)}; late = M.stage(M.X3552, m=.98)
r = dict(passed=eff_ok and slope_ok, efficiency_passed=eff_ok, slope_passed=slope_ok, mean_points=round(sum(e) / 4, 2), worst_points=max(e), slope_predicted=s, slope_measured=round(measured, 3), slope_measured_to_8_9_percent=-.24, impeller_slope_predicted=round(imp_slope, 2), impeller_slope_measured=-.49, pr_mean_miss_pct=round(pr, 1), pr_within_5_pct=pr <= 5, sealed_ok=ok, rows=rows,
    not_blind={"TP-1091 at 7.6% gap": dict(predicted=round(T[7.6]["eff"], 3), measured=.765, pr_predicted=round(T[7.6]["pr"], 2), pr_measured=5.90), "TP-1091 slope, 7.6 to 20.7% gap": dict(predicted=round(100 * (T[20.7]["eff"] - T[7.6]["eff"]) / 13.1, 2), measured=round(100 * (.731 - .765) / 13.1, 2)), "TM X-3552 at 0.98 kg/s, 3.9% gap": dict(predicted=round(late["eff"], 3), measured=.785, pr_predicted=round(late["pr"], 2), pr_measured=6.15)})
json.dump(r, open(HERE / "result.json", "w"), indent=1); print(json.dumps(r, indent=1)); print("PASS" if r["passed"] else "MISS")
