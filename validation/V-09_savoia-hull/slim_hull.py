"""What V-09 means for our slim hull (AP-010 PROVEN): the same takeoff sum with two measured hulls. About 30 seconds.

The takeoff code and aircraft are AP-010's, unchanged. Only the hull drag table is swapped, in memory.
This is an estimate made after seeing the Savoia results, not a blind prediction.
"""
import csv, json, math, pathlib, sys
sys.dont_write_bytecode = True
import numpy as np, method as m
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(m.ROOT / "analysis/AP-010_light-airframe"))
import integrate as I, closure as K
T = K.T
rd = lambda p: list(csv.DictReader(open(p))); LIB = m.ROOT / "validation/library/T01_tn635-savoia-hull"; W3, RB = 63.5 * (14.24 / 12) ** 3, (32.174 * 14.24 / 12) ** .5
sav = np.array([(float(r["trim_deg"]) + 3.35, float(r["load_lb"]) / W3, float(r["speed_fps"]) / RB, float(r["resistance_lb"]) / float(r["load_lb"]))
                for h in ("practice", "held-back") for r in rd(LIB / f"sealed/{h}/results_fixed_trim.csv") if r["resistance_lb"]])
fit = m.Smooth(m.feat(*sav[:, :3].T), np.log(sav[:, 3])); err = []
for t, c in sorted({(a, b) for a, b in sav[:, :2]}):
    k = (sav[:, 0] == t) & (sav[:, 1] == c); err += list(np.exp(m.Smooth(m.feat(*sav[~k, :3].T), np.log(sav[~k, 3]), fit.t)(m.feat(*sav[k, :3].T))[0]) / sav[k, 3] - 1)
s40_drag = T.tank_drag; beyond = []


def savoia_drag(trim, cd, cv):
    """Drag coefficient of the Savoia hull with its front keel at the same angle as ours."""
    if cd <= 0: return 0.
    beyond.append(cd > .945 or cv > 9.1)
    c = max(cd, .047); lo = max(cv, .8); return float(np.exp(fit(m.feat(trim, c, lo))[0][0])) * min(1, cv / .8) ** 2 * cd


def main():
    p, b, *_ , f, keep, D = I.check("PROVEN"); f = 2.6                                   # drag area after the skeptic's report, docs/decisions.md
    beam, fore = 2.006, 8.016; same = lambda ratio: (beam * (fore / ratio) ** 2) ** (1 / 3)      # NACA family rule: equal width x front length^2
    out = dict(aircraft="AP-010 PROVEN, 8,618 kg, drag area 2.6 m2, hull factor 1.15 as in AP-010", savoia_smoother_error_pct_rms=round(100 * float(np.mean(np.square(err)) ** .5), 1), cases={})
    cases = {"S-40 tank, 2.50 m width (used in AP-010)": (s40_drag, 2.5), "Savoia tank, %.2f m width, same rule" % same(37.03 / 14.24): (savoia_drag, same(37.03 / 14.24)), "Savoia tank, real 2.01 m width": (savoia_drag, beam),
             "Savoia tank, real width, drag as tested (factor 1.0)": (savoia_drag, beam)}
    for n, (fn, w) in cases.items():
        T.tank_drag = fn; beyond.clear(); q = {**p, "planing_beam_m": w, "hull_drag_factor": 1.0 if "1.0" in n else p["hull_drag_factor"]}; t = K.takeoff(q, f, b)
        out["cases"][n] = dict({k: (round(float(v), 1) if v is not None and not isinstance(v, bool) else v) for k, v in t.items()}, load_coefficient_at_rest=round(8618 / 1000 / w ** 3, 2), share_of_lookups_beyond_tank_data=round(float(np.mean(beyond)), 2) if beyond else None)
    T.tank_drag = s40_drag; (HERE / "slim_hull.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); print(json.dumps(out, indent=1, default=str))


if __name__ == "__main__": main()
