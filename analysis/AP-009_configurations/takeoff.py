"""AP-002: can two 1,050 hp turboprops get the aircraft off calm water, and in what distance?

    source tools/setup/activate.sh && python analysis/AP-002_hull-and-takeoff/takeoff.py

Water drag comes from the 1933 tank test of the Sikorsky S-40 hull (NACA TN 512, Table II), scaled to our
beam and weight. The planing formulas in OpenPlaning are a second opinion near the hump only.
The same code first repeats NACA's own takeoff sum for the S-40 as a check.
"""
import argparse, csv, json, pathlib, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "validation/V-01_s40-hull"), str(ROOT / "models/concept")]
G, HP, KT, FT, LB = 9.80665, 745.7, .514444, .3048, 4.44822
WB3 = 63.5 * (17.86 / 12) ** 3                    # lb, model water weight for a cube of one beam
ROOT_GB = np.sqrt(32.174 * 17.86 / 12)            # ft/s

TANK = {}
for r in csv.DictReader(open(ROOT / "validation/V-01_s40-hull/tn512_table2.csv")):
    TANK.setdefault(float(r["trim_deg"]), {}).setdefault(float(r["load_lb"]) / WB3, []).append(
        (float(r["speed_fps"]) / ROOT_GB, float(r["resistance_lb"]) / WB3))


def curve(points, cv):
    """Drag coefficient along one tank curve. Below the first point it falls as speed squared."""
    x, y = np.array(sorted(points)).T
    if cv > x[-1] * 1.03: return np.nan
    if cv < x[0]: return y[0] * (cv / x[0]) ** 2 if x[0] < 1.4 else np.nan
    return np.interp(cv, x, y)


def tank_drag(trim, cd, cv):
    """Drag coefficient at a tested trim, or nan where the tank has no data."""
    pts = [(c, curve(p, cv)) for c, p in sorted(TANK[trim].items())]
    pts = [(c, r) for c, r in pts if np.isfinite(r)]
    if len(pts) < 2 or cd > pts[-1][0] * 1.05: return np.nan
    c, r = np.array(pts).T
    if cd < c[0]: return max(0, r[0] - (c[0] - cd) * (r[1] - r[0]) / (c[1] - c[0]))
    return np.interp(cd, c, r)


def thrust_2(v, shp, d, k, rho, engines=2):
    """Propeller thrust from momentum theory: k is the share of shaft power that reaches the air as ideal work."""
    area, p = np.pi * d ** 2 / 4, k * shp * HP; lo, hi = 0, 200
    for _ in range(50):
        w = (lo + hi) / 2
        lo, hi = (w, hi) if 2 * rho * area * (v + w) ** 2 * w < p else (lo, w)
    return engines * 2 * rho * area * (v + w) * w


def friction_ratio(v, beam):
    """Full-size skin friction over model friction (ITTC 1957 line, plus the usual 0.0004 for a rough painted hull)."""
    cf = lambda re: .075 / (np.log10(max(re, 1e5)) - 2) ** 2
    model_v = v * np.sqrt(.45364 / beam)
    return min(1, (cf(v * 2 * beam / 1.14e-6) + .0004) / cf(model_v * 2 * .45364 / 1.3e-6))


def run(weight_n, beam, area, cl_of, cd_of, thrust, v_off, rho_air, rho_water=1000, hull=1.0, dv=.25, best_by="water", scale=0.0):
    """Step up through the speeds. At each one use the tested trim with least drag. Returns rows of numbers."""
    w3 = rho_water * G * beam ** 3; rows = []; t = s = 0; v = dv / 2
    while v < v_off:
        q = .5 * rho_air * v * v; opts = []
        for trim in (3., 5., 7., 9.):
            load = max(0, weight_n - q * area * cl_of(trim)); r = tank_drag(trim, load / w3, v / np.sqrt(G * beam))
            r *= 1 - scale * (1 - friction_ratio(v, beam)) * max(0, 1 - load * np.tan(np.radians(trim)) / max(r * w3, 1))
            if np.isfinite(r): opts.append((r * w3 * hull, q * area * cd_of(trim), trim, load))
        if not opts: raise ValueError(f"no tank data at {v:.1f} m/s")
        water, air, trim, load = min(opts, key=lambda o: o[0] + (o[1] if best_by == "total" else 0))
        T = thrust(v); acc = (T - water - air) / (weight_n / G)
        rows.append((v, water, air, T, trim, load, t, s))
        if acc <= .02: return np.array(rows), None, None      # hung up: it never gets past this speed
        t += dv / acc; s += v * dv / acc; v += dv
    return np.array(rows), t, s


def s40_check(scale=0.0):
    """NACA's own example: 34,000 lb, 1,740 sq ft of wing, thrust read by eye from Figure 16."""
    a = [-4, -1.7, .6, 2.9, 5.4, 8, 10.6, 13.4, 17.4]; cl = np.arange(0, 1.61, .2)
    cd = [.046, .046, .049, .055, .065, .076, .092, .115, .156]
    th = lambda v: np.interp(v / FT, [0, 40, 80, 110, 130], [9800, 8700, 7600, 6800, 6250]) * LB
    rows, t, s = run(34000 * LB, 17.86 * 7 * .0254, 1740 * FT ** 2, lambda tr: np.interp(tr + 5.3, a, cl),
                     lambda tr: np.interp(tr + 5.3, a, cd), th, 110 * FT, 1.225, 1025, scale=scale)
    low = rows[(rows[:, 0] > 9) & (rows[:, 0] < 18)]; h = low[(low[:, 1] + low[:, 2]).argmax()]
    return dict(time_s=round(t, 1), naca_time_s=38, real_aircraft_time_s=40, run_ft=round(s / FT), naca_run_ft=2600,
                hump_drag_lb=round((h[1] + h[2]) / LB), naca_hump_drag_lb=6050, hump_speed_fps=round(h[0] / FT, 1), naca_hump_speed_fps=44)


# cl5 is wing lift at 5 degrees nose-up, flap 20 degrees, from AVL in AP-003. k, hull and flap are estimates.
BASE = dict(kg=8618, shp=1050, d=3.32, k=.70, clmax=1.9, cl5=1.26, scale=0.0, hull=1.15, f=2.1, flap=.02, rho=1.225, rho_water=1000, engines=2)


def ours(p):
    b, S, beam = 22.9, p.get("area", 61.0), p.get("beam", 2 * .067 * 22.9)                # models/concept/concept.py
    h = .12; ground = (16 * h) ** 2 / (1 + (16 * h) ** 2)   # wing about 0.12 spans above the water
    cl = lambda tr: p["cl5"] + .10 * (tr - 5)
    cd = lambda tr: p["f"] / S + p["flap"] + ground * cl(tr) ** 2 / (np.pi * .8 * b * b / S)
    vs = np.sqrt(2 * p["kg"] * G / (p["rho"] * S * p["clmax"])); th = lambda v: thrust_2(v, p["shp"], p["d"], p["k"], p["rho"], p["engines"])
    rows, t, s = run(p["kg"] * G, beam, S, cl, cd, th, 1.1 * vs, p["rho"], p["rho_water"], p["hull"], best_by="total", scale=p["scale"])
    v, R = rows[:, 0], rows[:, 1] + rows[:, 2]; m = (v > 6) & (v < 20); i = np.flatnonzero(m)[R[m].argmax()]
    spare = 100 * (rows[:, 3] / R - 1); late = v > 20
    out = dict(stall_kt=round(vs / KT, 1), liftoff_kt=round(1.1 * vs / KT, 1), hump_speed_kt=round(v[i] / KT, 1), hump_drag_kN=round(R[i] / 1000, 1),
               thrust_at_hump_kN=round(rows[i, 3] / 1000, 1), spare_thrust_at_hump_pct=round(spare[i], 0),
               least_spare_after_hump_pct=round(spare[late].min(), 0) if late.any() else None,
               time_s=t and round(t, 1), run_m=s and round(s))
    return rows, out


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--samples", type=int, default=300); n = a.parse_args().samples
    res = {"check_on_real_S40": s40_check(), "same_with_friction_scaled": {k: v for k, v in s40_check(1.0).items() if "naca" not in k}}
    rows, res["base"] = ours(BASE)
    cases = {"target weight 7,938 kg": dict(kg=7938), "hull drag as tested (x1.00)": dict(hull=1.0), "hull drag x1.35": dict(hull=1.35),
             "750 hp engines": dict(shp=750), "2.69 m propellers": dict(d=2.69), "3.0 m propellers": dict(d=3.0), "2.6 m planing width": dict(beam=2.6), "50 m2 wing": dict(area=50.0), "hot day at 1,500 m lake": dict(rho=1.225 * .80, shp=1050 * .80),
             "one engine stopped": dict(engines=1), "no takeoff flap": dict(clmax=1.5, cl5=.80, flap=0),
             "less wing lift on the water (1.0)": dict(cl5=1.0), "wing set 2 deg higher": dict(cl5=1.42), "wing set 4 deg higher": dict(cl5=1.57),
             "friction scaled to full size": dict(scale=1.0), "wing 2 deg higher and friction scaled": dict(cl5=1.42, scale=1.0),
             "narrow hull, 50 m2 wing, 2.69 m propellers": dict(beam=2.6, area=50.0, d=2.69), "2.69 m propellers, wing 4 deg higher": dict(d=2.69, cl5=1.57),
             "2.69 m propellers, wing 4 deg higher, 7,938 kg": dict(d=2.69, cl5=1.57, kg=7938),
             "wing 4 deg higher and friction scaled": dict(cl5=1.57, scale=1.0),
             "wing 2 deg higher, friction scaled, 1,200 hp, flap to 2.1": dict(cl5=1.52, scale=1.0, shp=1200, clmax=2.1, flap=.025)}
    res["cases"] = {k: ours({**BASE, **c})[1] for k, c in cases.items()}
    rng = np.random.default_rng(1); mc = []
    lim = dict(k=(.62, .78), clmax=(1.7, 2.1), cl5=(1.05, 1.45), scale=(0, 1), hull=(1.0, 1.35), f=(1.78, 2.25), flap=(.01, .03))
    for _ in range(n): mc.append(ours({**BASE, **{k: rng.uniform(*v) for k, v in lim.items()}})[1])
    got = [m for m in mc if m["run_m"]]; pc = lambda k: [round(float(x), 1) for x in np.percentile([m[k] for m in got], (10, 50, 90))]
    res["spread_10_50_90"] = dict(samples=n, failed_to_take_off=n - len(got), **{k: pc(k) for k in ("run_m", "time_s", "spare_thrust_at_hump_pct", "least_spare_after_hump_pct", "hump_drag_kN")},
        share_with_25pct_spare_at_hump=round(np.mean([m["spare_thrust_at_hump_pct"] >= 25 for m in mc]), 2),
        share_with_25pct_spare_everywhere=round(np.mean([min(m["spare_thrust_at_hump_pct"], m["least_spare_after_hump_pct"] if m["least_spare_after_hump_pct"] is not None else -99) >= 25 for m in mc]), 2))
    # Second opinion: planing formulas with our own beam and V angle.
    from run import predict
    import concept
    step = concept.FORE[-1]; dead = np.degrees(np.arctan((step[3] - step[1]) / step[2])); fore = concept.STEP_X * 22.9; sav = []
    for v, water, air, T, trim, load, *_ in rows:
        c = v / np.sqrt(G * 3.069); p = predict(trim, load / LB, v / FT, 3.069, dead, .7, 2.3, 1000, 1.14e-6) if 1.5 < c < 6 else None
        ok = p and p["keel"] <= fore and p["lam"] <= 4; sav.append(p["R"] if ok else np.nan)
    sav = np.array(sav); v = rows[:, 0]; near = (v > 11) & (v < 17) & np.isfinite(sav)
    res["planing_formula_over_scaled_tank_near_hump"] = round(float(np.mean(sav[near] / (rows[near, 1] / BASE["hull"]))), 2)
    res["hull_comparison"] = dict(deadrise_ours_deg=round(dead, 1), deadrise_s40_deg=22, forebody_over_beam_ours=round(fore / 3.069, 2), forebody_over_beam_s40=2.82,
        load_coefficient_ours=round(8618 / (1000 * 3.069 ** 3), 3), load_coefficient_s40=round(34000 / (64 * (17.86 * 7 / 12) ** 3), 3))
    (HERE / "result.json").write_text(json.dumps(res, indent=2) + "\n"); print(json.dumps(res, indent=2))
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(9.5, 5.6)); k = v / KT; W = rows[:, 1]
    ax.fill_between(k, (W / 1.15 + rows[:, 2]) / 1e3, (W / 1.15 * 1.35 + rows[:, 2]) / 1e3, color="#0B5563", alpha=.15, label="Range: hull 0 to 35% worse than the S-40")
    ax.plot(k, (W + rows[:, 2]) / 1e3, c="#0B5563", lw=2, label="Water and air drag, base case"); ax.plot(k, rows[:, 2] / 1e3, "--", c="#0B5563", lw=1, label="Air drag alone")
    ax.plot(k, rows[:, 3] / 1e3, c="#E8593B", lw=2, label="Thrust, two engines"); ax.plot(k, [thrust_2(x, 1050, 3.32, .70, 1.225, 1) / 1e3 for x in v], ":", c="#E8593B", label="Thrust, one engine")
    ax.plot(k, (sav + rows[:, 2]) / 1e3, "-.", c="#C58B00", label="Planing formulas, where they apply")
    ax.axvspan(3 * np.sqrt(G * 3.069) / KT, k[-1], color="#999", alpha=.13); ax.text(3 * np.sqrt(G * 3.069) / KT + .6, 34.5, "Planing formulas fail\nin this range (V-01)", fontsize=8)
    ax.set(xlabel="Speed through the water, knots", ylabel="Force, kN", xlim=(0, k[-1]), ylim=(0, None), title="Takeoff from calm fresh water at 8,618 kg: estimate"); ax.grid(alpha=.3); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(HERE / "takeoff.png", dpi=120)
    with open(HERE / "takeoff.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow("speed_m_s water_drag_N air_drag_N thrust_N trim_deg load_on_water_N time_s distance_m".split()); w.writerows(np.round(rows, 2))


if __name__ == "__main__":
    main()
