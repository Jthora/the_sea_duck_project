"""V-20: predict NACA model 83 (Latecoere 521 hull, NACA TN 836) before opening its results.

    source tools/setup/activate.sh && python validation/V-20_latecoere-hull/predict.py          prints; --save never replaces a saved file
"""
import json, sys
import hull_drag as X
import numpy as np
IN = .0254
HULL = dict(width_in=17.72, front_length_in=54.53, rear_length_in=26.37, step_keel_in=.37, step_chine_in=.84, rear_keel_angle_deg=2.18, deadrise_deg=20., load_rest_lb=87.4, getaway_fps=37.5, cd_rest=.428, cv_getaway=5.50)
# Rear hull bottom: mean half width 7.9 in (Table I), over cos 20 deg. Fully wet that is 1.41 b^2. The S-40's plateau is 0.68 b^2.
# This hull has the shallowest step (2.1% of width; S-40 3.2%, Savoia 4.2%) and the flattest rear (2.2 deg; S-40 6.3, Savoia 4.6),
# so its rear should stay wetter than either. We take the middle between the S-40 and fully wet.
FULL = 26.37 * 2 * 7.9 / .94 / 17.72 ** 2; PLATEAU = round((X.S40_PLATEAU + FULL) / 2, 2)
b = HULL["width_in"] * IN; ratio = HULL["front_length_in"] / HULL["width_in"]
clean = lambda **k: {a: (float(v) if isinstance(v, np.floating) else v) for a, v in k.items()}
go = lambda cd, cv, p=PLATEAU: X.drag(cd, cv, b, HULL["deadrise_deg"], ratio, X.M.NU, p)
unload = lambda cv: HULL["cd_rest"] * (1 - (cv / HULL["cv_getaway"]) ** 2)
fmt = lambda cd, cv, q: clean(cd=round(cd, 4), cv=round(cv, 2), CR=round(q["r"] * cd, 5), drag_over_load=round(q["r"], 4), how=q["how"], s40_only=round(q["s40"], 4), formulas_only=q["front"] and round(q["front"], 4), s40_trim_deg=q["s40_trim"], formula_trim_deg=q["front_trim"])


def main():
    line = [fmt(unload(v), v, go(unload(v), v)) for v in np.arange(1., 5.26, .25)]
    grid = [fmt(c, v, go(c, v)) for c in (.025, .05, .1, .15, .2, .25, .3, .35, .4, .5, .6) for v in np.arange(2., 8.01, .5)]
    out = dict(test="NACA model 83, with tail extension, best nose angle, NACA TN 836", hull=HULL, rear_plateau_b2=PLATEAU, rear_fully_wet_b2=round(FULL, 2),
               design_line=line, fixed_loads=grid)
    for r in line: print(r)
    for c in (.05, .1, .2, .3, .4, .6): print(c, [(r["cv"], r["CR"]) for r in grid if r["cd"] == c])
    f = X.HERE / "prediction.json"
    if "--save" in sys.argv:
        if f.exists(): sys.exit("already saved; not replaced")
        f.write_text(json.dumps(out, indent=1, default=float) + "\n"); print("saved")
    return out


if __name__ == "__main__": main()
