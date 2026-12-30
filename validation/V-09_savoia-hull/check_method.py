"""Tests the smoother on the S-40 readings alone, before any Savoia result is opened. 1 minute."""
import json, numpy as np, method as m
d = m.tank_rows(); full = m.Tank(); th = (full.drag.t, full.lever.t); ok = d[:, 5] == 0
def score(keep, test, name):
    t = m.Tank(d[keep], th); f = m.feat(*d[test, :3].T); e = np.exp(t.drag(f)[0]) / d[test, 3] - 1; l = (t.lever(f)[0] - d[test, 4])[ok[test]]
    return name, dict(readings=int(test.sum()), drag_error_mean_pct=round(100 * e.mean(), 1), drag_error_rms_pct=round(100 * (e ** 2).mean() ** .5, 1), lever_error_rms_widths=round((l ** 2).mean() ** .5, 3))
out, parts = [], []
for t, c in sorted({(a, b) for a, b in d[:, :2]}):
    test = (d[:, 0] == t) & (d[:, 1] == c); T = m.Tank(d[~test], th); f = m.feat(*d[test, :3].T)
    parts += list(zip(np.exp(T.drag(f)[0]) / d[test, 3] - 1, T.lever(f)[0] - d[test, 4]))
p = np.array(parts); res = {"each curve predicted from the others": dict(readings=len(p), drag_error_mean_pct=round(100 * p[:, 0].mean(), 1), drag_error_rms_pct=round(100 * (p[:, 0] ** 2).mean() ** .5, 1))}
res.update([score(d[:, 1] < .3, d[:, 1] > .37, "heavy loads (80 to 120 lb) from light ones"), score(d[:, 0] < 8, d[:, 0] > 8, "9 and 11 degrees from 2 to 7"),
            score(d[:, 0] != 5, d[:, 0] == 5, "5 degrees from its neighbours")])
old = m.s40(); lo = d[(d[:, 2] < .9) & ok]
res["floating lever minus measured, slowest readings, widths"] = [round(old.floating_lever(r[0], r[1]) - r[4], 3) for r in lo]
json.dump(res, open(m.pathlib.Path(__file__).with_name("check_method.json"), "w"), indent=1); print(json.dumps(res, indent=1)); print(th)
