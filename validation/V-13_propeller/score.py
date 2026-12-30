"""Compare the sealed prediction with the measured charts, by the rules in pass-mark.md. Writes comparison.csv, result.json and comparison.svg.

    python validation/V-13_propeller/score.py        2 s
"""
import csv, hashlib, json, re
import numpy as np
import method as M
H = M.HERE; AF100 = .81
seal = dict(re.findall(r"\| `(\S+)` \| `([0-9a-f]{64})` \|", (H / "pass-mark.md").read_text()))
assert hashlib.sha256((H / "prediction.csv").read_bytes()).hexdigest() == seal["prediction.csv"], "prediction.csv is not the sealed file"
pred = {}
for r in csv.DictReader(open(H / "prediction.csv")): pred.setdefault((int(r["blades"]), float(r["J"])), []).append((float(r["CP"]), float(r["CT_predicted"]), int(r["inside_method_tables"])))
rows = []
for r in csv.DictReader(open(H / "measured.csv")):
    b, ang, j, ct, cp = int(r["blades"]), int(r["blade_angle_deg"]), float(r["J"]), float(r["CT_measured"]), float(r["CP_measured"]); t = np.array(pred[b, j]); load, per = cp / j ** 3, cp / (b * AF100)
    p = float(np.interp(cp, t[:, 0], t[:, 1])); inside = bool(np.interp(cp, t[:, 0], t[:, 2]) == 1); hard = per > .07
    group = "cruise-like, added later" if j >= 1 else "scored" if .5 <= j <= .9 and .29 <= load <= 1.57 and not hard else "slow" if j < .5 and not hard else "loaded harder" if hard else "other"
    rows.append(dict(blades=b, blade_angle_deg=ang, J=j, CP=cp, CT_measured=ct, CT_predicted=round(p, 4), error_pct=round(100 * (p / ct - 1), 1), share_measured=round(M.share(j, cp, ct), 3), share_predicted=round(M.share(j, cp, p), 3), efficiency_measured=round(j * ct / cp, 3), power_loading_CP_J3=round(load, 2), CP_per_blade_area=round(per, 3), inside_method_tables=inside, group=group))
with open(H / "comparison.csv", "w", newline="") as fh: w = csv.DictWriter(fh, rows[0]); w.writeheader(); w.writerows(rows)
R = {}
for g in ("scored", "slow", "loaded harder", "other", "cruise-like, added later"):
    for b in (3, 4, None):
        e = [r["error_pct"] for r in rows if r["group"] == g and b in (None, r["blades"])]; s = [(r["share_measured"], r["share_predicted"]) for r in rows if r["group"] == g and b in (None, r["blades"])]
        if e: R[f"{g}, {'3 and 4' if b is None else b} blades"] = dict(points=len(e), average_size_pct=round(float(np.mean(np.abs(e))), 1), signed_average_pct=round(float(np.mean(e)), 1), worst_pct=max(e, key=abs), share_measured=round(float(np.mean([x[0] for x in s])), 3), share_predicted=round(float(np.mean([x[1] for x in s])), 3))
k = R["scored, 3 and 4 blades"]; R["verdict"] = "passed" if k["average_size_pct"] <= 5 and abs(k["worst_pct"]) <= 10 else "missed"
(H / "result.json").write_text(json.dumps(R, indent=1) + "\n"); print(json.dumps(R, indent=1))
for r in rows:
    if r["group"] in ("scored", "cruise-like, added later"): print(*[r[k] for k in ("blades", "blade_angle_deg", "J", "CP", "CT_measured", "CT_predicted", "error_pct", "share_measured", "share_predicted", "inside_method_tables")])
