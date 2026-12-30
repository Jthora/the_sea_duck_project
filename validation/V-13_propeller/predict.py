"""Predict the thrust of NACA TR 640's Clark Y propellers from their shape alone, before reading any measured thrust or power.

    python validation/V-13_propeller/predict.py [output file]       about 5 s
"""
import csv, sys
import numpy as np
import method as M

# Blade 5868-9, read by eye from the report's figure 2: station r/R, chord over diameter b/D, thickness over chord h/b.
BLADE = np.array([(.20, .0376, .45), (.25, .0455, .45), (.30, .0530, .36), (.35, .0613, .245), (.40, .0689, .180), (.45, .0740, .138), (.50, .0760, .119), (.55, .0755, .109), (.60, .0737, .102), (.65, .0706, .097), (.70, .0661, .093), (.75, .0613, .090), (.80, .0563, .087), (.85, .0510, .085), (.90, .0447, .0835), (.95, .0380, .082), (1.0, .0250, .082)])
D = 10 * .3048                                              # m
BODY = (43 * 38) ** .5 * .0254                              # m, round body with the same frontal area as the 43 x 38 in oval housing
CLARK_Y = .0343 / .117                                      # camber over thickness of the Clark Y section; thinner copies keep this ratio
RPM = 1000                                                  # held in most of the climb-range runs


def shape():
    """Activity factor and design lift coefficient, by the definitions in NASA CR-2066."""
    x = np.linspace(.2, 1, 801); f = lambda k: np.interp(x, BLADE[:, 0], BLADE[:, k])
    trap = lambda y: float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(x)))
    af = 1e5 / 16 * trap(f(1) * x ** 3)
    cl = CLARK_Y * np.minimum(f(2), .117 * 1.5) / .0552     # .0552 c of camber gives a design lift of 1 on the thin mean line of NACA 16-series blades
    return af, 4 * trap(cl * x ** 3)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else str(M.HERE / "prediction.csv"); af, cli = shape(); tip = np.pi * RPM / 60 * D
    print(f"activity factor {af:.1f} per blade, design lift {cli:.3f}, body {BODY:.3f} m, tip speed {tip:.0f} m/s")
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow("blades J CP CT_propeller_alone CT_predicted share_of_ideal_thrust inside_method_tables".split())
        for b in (2, 3, 4):
            for j in np.arange(0, 1.301, .1):
                for cp in np.arange(.02, .4001, .01):
                    c, inside = M.ct(b, af, cli, j, cp, j * RPM / 60 * D / 340, tip / 340); t = c * M.body(BODY, D, j)
                    w.writerow([b, f"{j:.1f}", f"{cp:.2f}", f"{c:.5f}", f"{t:.5f}", f"{M.share(j, cp, t):.4f}", int(inside)])
