"""V-20, second test: the same frozen method (hull_drag.py) on two long hulls, NACA models 145 and 146 (NACA ARR 3J23).

    source tools/setup/activate.sh && python validation/V-20_latecoere-hull/predict_long.py          prints; --save never replaces a saved file

Only the hull sizes change. The rear plateau is the S-40's 0.68 b^2: these hulls also have a V bottom and a rear that rises
5.5 degrees, but a deeper step (7 to 8% of width). Written after scoring the Latecoere and before opening any graph of this report.
"""
import json, sys, time
import hull_drag as X
import numpy as np
HULLS = {"145": dict(width_in=14.24, front_in=56.02, length_beam=6.54), "146": dict(width_in=13.00, front_in=61.36, length_beam=7.84)}


def main():
    out = {}
    for n, h in HULLS.items():
        b = h["width_in"] * .0254
        out[n] = dict(h, rows=[dict(cd=cd, cv=float(cv), drag_over_load=round(float(q["r"]), 4), s40_only=round(float(q["s40"]), 4), formulas_only=q["front"] and round(float(q["front"]), 4)) for cd in (.1, .2, .3, .4, .5, .6, .7, .8, .9, 1., 1.1, 1.2, 1.4) for cv in np.arange(1.5, 8.6, .25) for q in [X.drag(cd, cv, b, 20., h["front_in"] / h["width_in"], X.M.NU, X.S40_PLATEAU)]])
    f = X.HERE / "prediction_long.json"
    if "--save" in sys.argv:
        if f.exists(): sys.exit("already saved; not replaced")
        f.write_text(json.dumps(dict(saved=time.strftime("%Y-%m-%d %H:%M:%S %Z"), hulls=out), indent=0) + "\n"); print("saved")
    for n in out:
        for cd in (.2, .4, .6, .8, 1., 1.2): print(n, cd, [(r["cv"], r["drag_over_load"]) for r in out[n]["rows"] if r["cd"] == cd and r["cv"] % .5 == 0])


if __name__ == "__main__": main()
