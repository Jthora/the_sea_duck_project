"""Skeptic's own drag prediction for two runs of the Savoia hull (library test T01). Plain Python, one second.

    python3 docs/research/virtual-lab/skeptic-checks/hull_prediction.py          # prints; never writes

Written without the project's method.py, OpenPlaning or any S-40 reading. Before writing it I had read the published
summary of V-09 (typical errors by speed range), but not the measured or predicted value of any single run.
Method: Savitsky's lift formula for a flat bottom (recalled, not looked up) gives the wet length that carries the load.
Drag = load x tan(keel trim) + skin friction. The whole load is put on the front hull. Rear hull, spray and air are left out.
Main run: R165, inside the range V-09 calls usable. Extra run: R170, in the fast range V-09 warns about.
"""
import math
G, RHO, NU, LB, FT = 9.80665, 1017.2, 9.80e-7, 4.44822, .3048      # m/s2; kg/m3 and m2/s from T01 conditions.csv
B, KEEL = .3617, 3.35                                               # widest beam, m; front keel to base line, degrees
RUNS = {"R165": (5, 60, 17.2), "R170": (5, 60, 34.8)}               # trim deg, load lb, speed ft/s, from T01 inputs


def drag(trim, load_lb, speed_fps):
    t, w, v = trim + KEEL, load_lb * LB, speed_fps * FT; q = .5 * RHO * v * v; cv2 = v * v / (G * B); need = w / (q * B * B) / t ** 1.1
    lo, hi = 1e-4, 10.
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if .0120 * m ** .5 + .0055 * m ** 2.5 / cv2 < need else (lo, m)
    cf = .455 / math.log10(max(v * lo * B / NU, 1e4)) ** 2.58       # Prandtl-Schlichting, all turbulent
    a = math.radians(t); lean, rub = w * math.tan(a), q * lo * B * B * cf / math.cos(a)
    return dict(Cv=cv2 ** .5, wet_length_widths=lo, lean_lb=lean / LB, friction_lb=rub / LB, drag_lb=(lean + rub) / LB)


if __name__ == "__main__":
    for k, r in RUNS.items(): print(k, {a: round(b, 3) for a, b in drag(*r).items()})
