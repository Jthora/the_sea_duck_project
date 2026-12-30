"""AP-021: fuel and power of a turboprop at height and part load, fitted to a real handbook.

    source tools/setup/activate.sh
    python analysis/AP-021_engine-and-altitude/engine.py       a second or two; prints the fit and its checks, writes results/engine_check.json

Fuel per hour = A * pressure^m * temperature^n + B * power * temperature^k. The first part is what the engine burns just to keep turning.
The second part grows with the power sent to the propeller. Pressure and temperature are ratios to a standard day at sea level.
Fitted to 52 points of the PC-12/47E handbook (PT6A-67P). Other engines keep the shape and take their own published fuel use.
"""
import csv, json, math, pathlib
import numpy as np
from scipy.optimize import least_squares
HERE = pathlib.Path(__file__).resolve().parent; HP = .7457; LB = .45359
T = lambda c: (c + 273.15) / 288.15
TROPIC = 14.5                                                     # C hotter than standard over San Cristobal at 700 to 400 hPa: 14.3, 16.1, 16.0 (winds.py)


def air(m, dev):
    """Pressure ratio, temperature ratio and density (kg/m3) at a pressure height in metres."""
    t = 288.15 - .0065 * m; p = (t / 288.15) ** 5.25588; th = (t + dev) / 288.15; return p, th, 1.225 * p / th


def fit():
    r = list(csv.DictReader(open(HERE / "inputs/pc12_points.csv"))); a = np.array([[*air(float(x["pressure_alt_ft"]) * .3048, float(x["isa_dev_c"]))[:2], float(x["torque_psi"]) / 44.34 * 1200 * HP, float(x["fuel_kg_h"])] for x in r]); p, th, kw, w = a.T
    s = least_squares(lambda c: (c[0] * p ** c[2] * th ** c[3] + c[1] * kw * th ** c[4]) / w - 1, [120, .21, .85, 1, 0], x_scale=[100, .2, 1, 1, 1]); hot = np.array([x["table"] == "MAX_TEMP" for x in r])
    c, *_ = np.linalg.lstsq(np.c_[np.ones(hot.sum()), np.log(p[hot]), np.log(th[hot])], np.log(kw[hot]), rcond=None)
    return s.x, 100 * s.fun, (math.exp(c[0]), c[1], c[2])


F, ERR, L = fit(); PT6_FULL = 895 * T(50) ** -L[2]; PT6_IDLE = F[0] / PT6_FULL      # kg/h of keep-turning fuel per kW the engine could give at 15 C
CRUISE = L[0] * T(44) ** L[2] / 895                                # the handbook's cruise setting over the certificate's continuous power, both temperature limited
T700 = ((911.1, 476.3), (552.6, 349.3), (302.6, 267.7))            # hp and lb/h at sea level, NASA TM-100991 table B.1
b7, a7 = np.polyfit(*zip(*T700), 1); T700_SHARE = a7 / (a7 + b7 * 1536)      # 1,536 hp full power is est; the NASA report's own test engine gave 1,577
PT6_SHARE = F[0] / (F[0] + F[1] * PT6_FULL); INSTALLED = 1.05      # est: air inlet, bleed air and generator


class Engine:
    """kw at take-off to flat_c; cont kW to cont_c; sfc in lb per hp-hour at take-off (None = PT6A line); share = keep-turning part of full fuel flow."""
    def __init__(s, name, kw, flat_c, cont, cont_c, kg, sfc=None, share=None, installed=INSTALLED):
        s.name, s.kw, s.flat, s.cont, s.cont_c, s.kg = name, kw, flat_c, cont, cont_c, kg; s.full = kw * T(flat_c) ** -L[2]
        if sfc is None: s.a, s.b = PT6_IDLE * s.full, F[1]
        else: w = sfc * LB / HP * kw * installed; k = share / (1 - share) * s.full; s.b = w / (k + kw); s.a = k * s.b
    def fuel(s, kw, p, th): return s.a * p ** F[2] * th ** F[3] + s.b * kw * th ** F[4]
    def most(s, p, th, setting=1.): return min(s.cont, setting * s.cont * p ** L[1] * (th / T(s.cont_c)) ** L[2])
    def takeoff(s, c): return min(s.kw, .97 * s.kw * (T(c) / T(s.flat)) ** L[2])      # est: 3% lost to the installation once temperature sets the limit


if __name__ == "__main__":
    out = dict(status="estimate, not approved for any use", fit=[round(float(x), 4) for x in F], fit_rms_pct=round(float((ERR ** 2).mean() ** .5), 2), fit_worst_pct=round(float(abs(ERR).max()), 2), power_fit=[round(float(x), 3) for x in L], cruise_setting=round(CRUISE, 3), pt6_share=round(PT6_SHARE, 3), t700_share=round(float(T700_SHARE), 3))
    c = Engine("CT7-9D", 1305, 41, 1305, 41, 365, .461, T700_SHARE, 1.); p, th, _ = air(4572, 0); kw = 1411 * .96 * HP      # est: 4% of the equivalent power is exhaust push
    out["ct7_9d_15000ft"] = dict(published_sfc_lb_per_ehp_h=.413, predicted=round(c.fuel(kw, p, th) / LB / 1411, 3))
    e = Engine("PT6A-67P", 895, 50, 895, 44, 251.2); out["same_power_390kW"] = {str(h): round(e.fuel(390, *air(h, TROPIC)[:2]), 1) for h in (3000, 4500, 5400, 6000)}
    old = lambda kw, rho: .353 * 400 / (.24 * 626 + .76 * 400) * (.24 * 626 * 895 / 783 * rho / .905 + .76 * kw); out["same_power_390kW_generator"] = {"3000": round(old(390, .905), 1), "6000": round(old(390, .660), 1)}
    (HERE / "results").mkdir(exist_ok=True); (HERE / "results/engine_check.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
