"""V-23: predict published liquid hydrogen spills and save the answers before opening the measurements.
    python validation/V-23_hydrogen-spill/predict.py        about 20 s; writes prediction.json"""
import json, math, pathlib, itertools
from spill import *
HERE = pathlib.Path(__file__).resolve().parent; NOZZLE = math.pi / 4 * .0254 ** 2
# FFI report 20/03101, tables 2.1 to 2.8: kg/min, minutes, wind at 10 m (m/s), air degC, release direction, wind blew towards the first sensor row
FFI = {1: (13.5, 13, 3.2, 1.0, "down"), 2: (28.2, 8, 4.1, 1.5, "down"), 3: (43.8, 15, 5.8, 2.9, "down"), 4: (49.7, 6, 6.7, 3.3, "along"), 5: (42.9, 6, 5.2, 3.7, "down"), 6: (49.9, 3, 2.7, 3.8, "along"), 7: (9.7, 8, 6.5, 3.2, "down")}


def ffi(n, rh=.95, cls="D", z0=.02, alpha=.11):
    kgmin, mins, u, tc, way = FFI[n]; e = kgmin / 60; air = Air(273.15 + tc, rh); push = e * e / (RHO_L * NOZZLE)      # jet push if the pipe runs full of liquid
    return plume(e, air, u, cls, z0, thrust=push, along=way == "along", height=.5 if way == "along" else 0., alpha=alpha, floor=.005)


def at(rows, x, col=9 - 1): return float(np.interp(x, rows[:, 0], rows[:, col])) if x <= rows[-1, 0] else 0.


def big(kg, secs, u, tk, rh, cls, ground="sand", r_max=4.55, push=70.):
    p = pool(kg, secs, ground, r_max=r_max); boiled = float(p[-1, 0]); rate = kg / boiled; r = plume(rate, Air(tk, rh), u, cls, .02, thrust=push); return p, r, boiled, rate


def tail(rows, x): k = rows[:, 0] <= x; return float(np.sum(np.diff(rows[k, 0]) / np.maximum(rows[k, 7][1:], .05)))


if __name__ == "__main__":
    out = {"ffi": {}, "note": "Shares are % by volume. 'mean' is averaged over time; short gusts are taken as twice the mean, the usual LFL/2 convention."}
    for n in FFI:
        r = ffi(n); d2 = [reach(ffi(n, *v), .02, 8) for v in itertools.product((.75, 1.), ("C", "D", "E"), (.005, .05), (.08, .14))]
        out["ffi"][n] = dict(flammable_gusts_reach_m=round(reach(r, .02, 8), 1), range_m=[round(min(d2)), round(max(d2))], mean_4pct_reach_m=round(reach(r, .04, 8), 1), gust_share_pct={x: round(min(100, 200 * at(r, x)), 1) for x in (30, 50, 100)}, centre_height_at_50m=round(at(r, 50, 1), 1))
    p, r, boiled, rate = big(5.11 * RHO_L, 38, 2.2, 288, .29, "C"); x2, x4 = reach(r, .02, 8), reach(r, .04, 8)
    out["nasa_test_6"] = dict(inputs="5.11 m3 in 38 s, pond 9.1 m across; wind 2.2 m/s, 15 degC and 29% humidity recalled from memory", boil_off_s=round(boiled, 1), pool_radius_m=round(float(p[:, 1].max()), 1), flammable_gusts_reach_m=round(x2), mean_4pct_reach_m=round(x4),
                              flammable_for_s=round(boiled + tail(r, x2)), height_of_flammable_top_m=round(float(max(a[1] + a[2] / 2 * math.sqrt(max(0, 2 * math.log(max(a[4], .02) / .02))) for a in r if a[4] >= .02))))
    q = pool(3e-3 * RHO_L, .5, "macadam", dt=.01); t0 = float(q[-1, 0]); life, f = calm(3e-3 * RHO_L, t0, Air(288.15, .5), liquid=False, floor=.04, dilution=1.)
    out["ri5707_3_litres"] = dict(boil_off_s=round(t0, 1), flammable_for_s=round(t0 + life, 1), flammable_top_m=round(float((f[:, 2] + f[:, 3]).max()), 1))
    w = pool(.005 * 62 * RHO_L, 62, "water"); out["juelich_water"] = dict(inputs="5 litres/s for 62 s on water", largest_radius_m=round(float(w[:, 1].max()), 2), radius_at_40_s_m=round(float(np.interp(40, w[:, 0], w[:, 1])), 2), gone_after_s=round(float(w[-1, 0]), 1))
    out["pass_mark"] = ["MAIN TEST, distance: for the five tests without fire (1, 2, 3, 4, 7) flammable_gusts_reach_m is within a factor of 2 of the farthest point where a sensor ever read 4%, in at least 4 of 5. The measured point is found by a straight line in log(share) against log(distance) between the 30, 50 and 100 m rows, using the highest reading in each row. If no sensor reached 4%, the measured distance is only known to be under 30 m and a prediction up to 45 m passes. If the 100 m row reached 4%, a prediction of 50 m or more passes. Tests 5 and 6 are scored the same way if the report gives readings from before ignition, and shown separately.",
        "SECOND TEST, duration: flammable_for_s for the 3 litre spill within a factor of 2. The NASA large spill is scored too, but we remembered parts of its answer, so it is not blind.",
        "Boil-off time means 95% of the liquid gone. Humidity of 95% (FFI) and 50% (3 litres) are estimates.", "V-23 passes only if both the distance test and the 3 litre duration test pass. Pool radius on water, heights and NASA test 6 are reported, not counted."]
    out["seen_before_sealing"] = ["FFI tests 1, 2 and 3: the lowest air temperatures in the 30 m row (-2.9, -7.6 and -8.0 degC) slipped past the hiding script. They hint at the gas share there. Tests 4 and 7 were fully hidden.", "The FFI closed room filled with nearly pure hydrogen within seconds (test 8).",
        "NASA test 6: recalled from memory as about 160 m downwind, 64 m high and about 90 s. A search result said that ground clouds in fast spills travelled 50 to 100 m. The handbook text gave 43 s for boil-off.", "Handbook text gave typical boiling rates of 0.4 to 0.8 mm/s, and 62.9 s as the end of the pool on water. Our film-boiling formula gives about 2 mm/s and was left unchanged."]
    (HERE / "prediction.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1)[:3300])
