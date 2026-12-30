"""V-22: predict the pressure rise in NASA's 4.89 m3 flightweight hydrogen tank before opening the measured rates.

    python validation/V-22_sealed-hydrogen-tank/predict.py        about 30 s; writes prediction.json. Needs numpy.

Inputs read from NASA TM-103804 (1991) and TM-105411 (1992): shape, size, mass, wall thickness, heat flux, fill level, starting state, and the
pressure window over which each rate was averaged. Rates, figures, conclusions and abstracts were hidden by a script.

A second set checks the heat flux of our own tank, about 55 W/m2: small steel spheres in NASA TN D-5196 (1969, 55.9 cm across) and TN D-4171 (1967,
22.9 cm). Inputs are the filling and the heat fluxes to wet and dry wall in TN D-5196, table I, with its result columns blanked out.
"""
import json, math, pathlib
import numpy as np
from tankmodel import Tank, ellipsoid, mixed_rate
HERE = pathlib.Path(__file__).resolve().parent
CASES = [(.35, .83, 121, 128), (2., .83, 159, 172), (3.5, .83, 186, 200), (2., .49, 145, 159), (3.5, .49, 186, 200), (2., .29, 159, 172), (3.5, .29, 186, 200)]      # W/m2, fill, kPa from, kPa to

def nasa_tank(q, fill): return Tank(ellipsoid(2.2, 1.2, 4.89), fill, 103e3, q, wall_kg_m2=2.08e-3 * 2840, wall_t=2.08e-3, lid=(50, .93))      # 50 kg for lid and flange: est from 149 kg in all
def rate(q, fill, p1, p2, settle_h=24, isothermal=False):
    """kPa per hour, averaged from p1 to p2 kPa. The vent is open for settle_h hours first, then closed at 103 kPa."""
    t = nasa_tank(q, fill)
    for i in range(3 if isothermal else settle_h * 12): t.step(60 if i < 60 else 300, vent=True)
    e0, t0 = t.energy(), t.t; a = None; k = 0
    while t.P < p2 * 1e3 and k < 5000:
        t.step(60 if k < 60 else 300); k += 1
        if a is None and t.P >= p1 * 1e3: a = t.t - (t.P - p1 * 1e3) / t.rate
    b = t.t - (t.P - p2 * 1e3) / t.rate
    return dict(kPa_per_h=round((p2 - p1) / (b - a) * 3600, 3), hours_to_end=round((b - t0) / 3600, 1), heat_kept=round(float((t.energy() - e0) / (q * t.S * (t.t - t0))), 3))

SMALL = [(.559, 1, .316, 70, 43), (.559, 3, .798, 71, 64), (.559, 4, .542, 264, 131), (.229, 1, .346, 63, 49), (.229, 2, .514, 63, 52), (.229, 3, .349, 253, 144), (.229, 4, .489, 254, 154), (.229, 5, .765, 254, 171),
         (.229, 6, .368, 466, 235), (.229, 7, .507, 450, 247), (.229, 8, .772, 447, 308)]      # diameter m, test number, fill, W/m2 on wet wall, W/m2 on dry wall
def small_rate(d, fill, wet, dry, steel=None):
    """kPa per minute from 101 to 689 kPa, or over 45 minutes if that comes first. Steel wall 0.254 mm on the small sphere (report) and 0.5 mm on the larger (est)."""
    steel = steel or (2.54e-4 if d < .3 else 5e-4); sh = ellipsoid(d, 1., math.pi * d ** 3 / 6); V = np.concatenate([[0], np.cumsum((sh["A"][1:] + sh["A"][:-1]) / 2 * np.diff(sh["z"]))]); zi = np.interp(fill * V[-1], V, sh["z"]) / sh["z"][-1]
    t = Tank(sh, fill, 101.3e3, lambda x: wet if x < zi else dry, wall_kg_m2=steel * 7900, wall_t=steel, wall_k=.12, first=1e-3, dmax=.02)      # steel conducts 2.4 W/m/K at 20 K (est)
    for i in range(24 if d < .3 else 120): t.step(5, vent=True)
    t0, P3 = t.t, None
    while t.P < 689.5e3 and t.t - t0 < 2700:
        t.step(5)
        if P3 is None and t.P > 300e3: P3 = (t.t - t0) / 60
    return dict(kPa_per_min=round((t.P - 101.3e3) / (t.t - t0) * .06, 2), minutes=round((t.t - t0) / 60, 1), minutes_to_300_kPa=round(P3, 1) if P3 else None)

if __name__ == "__main__":
    out = []
    for q, f, a, b in CASES:
        r = rate(q, f, a, b); r.update(heat_flux_W_m2=q, fill=f, from_kPa=a, to_kPa=b, mixed_kPa_per_h=round(float(mixed_rate(4.89, f, 103e3, q * 14.0, a * 1e3, b * 1e3)) * 3.6, 3)); out.append(r); print(r)
    iso = {f"{q} W/m2, 83% full, started at one temperature": rate(q, .83, a, b, isothermal=True)["kPa_per_h"] for q, a, b in ((2., 159, 172), (3.5, 186, 200))}; print(iso)
    small = []
    for d, n, f, w, dry in SMALL: r = dict(diameter_m=d, test=n, fill=f, wet_W_m2=w, dry_W_m2=dry, **small_rate(d, f, w, dry)); small.append(r); print(r)
    json.dump(dict(pass_mark="Each set is scored by itself. Average size of error 25% or less, and no case off by more than a factor of 1.6", saved_before_opening=True,
        seen_beforehand=["the statement that pressure rose several times faster than a mixed sum", "that the warm layer in one test was about 5 cm deep", "that the 29% full tests were not quite steady", "small spheres: filling changes the rate only slightly; tests 1 and 2 of the larger one ended before 100 psia; test 2 rate (9.7 kPa/min) slipped through a search, so it is left out", "an AI may have met these public reports in training; no rate was recalled"],
        cases=out, small_spheres=small, not_scored=iso), open(HERE / "prediction.json", "w"), indent=1)
