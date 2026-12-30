"""V-20, second test: score prediction_long.json against models 145 and 146. Writes result_long.json."""
import json, sys
sys.dont_write_bytecode = True
import numpy as np, long_hulls as H
P = json.load(open(H.HERE / "prediction_long.json"))["hulls"]; out = {}; rms = lambda e: round(float(np.sqrt(np.mean(np.square(e)))), 1)
for n in P:
    rows = [(r["cd"], r["cv"], *(100 * (r[k] / m - 1) if r[k] else np.nan for k in ("drag_over_load", "s40_only", "formulas_only"))) for r in P[n]["rows"] if (m := H.drag(n, r["cd"], r["cv"], 0))]
    a = np.array(rows, float); out[n] = {}
    for name, sel in {"hump, speed 2 to 3.5, load 0.6 and over": (a[:, 1] <= 3.5) & (a[:, 1] >= 2) & (a[:, 0] >= .6), "middle, 3.5 to 5.5": (a[:, 1] > 3.5) & (a[:, 1] <= 5.5), "fast, over 5.5": a[:, 1] > 5.5}.items():
        q = a[sel]
        if len(q): out[n][name] = dict(cases=len(q), typical_error_pct=rms(q[:, 2]), average_pct=round(float(q[:, 2].mean()), 1), lowest_pct=round(float(q[:, 2].min()), 1), highest_pct=round(float(q[:, 2].max()), 1), s40_only_typical=rms(q[:, 3]), formulas_only_typical=rms(q[~np.isnan(q[:, 4]), 4]) if (~np.isnan(q[:, 4])).any() else None)
(H.HERE / "result_long.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
