"""AP-029: can the 17-tonne Sea Duck leave the water at 14,400 kg on a 30 C day?

    source tools/setup/activate.sh && python analysis/AP-029_leaving-the-water/takeoff.py          about a minute; writes results/ and takeoff.png

Water drag: NACA model 145, a tank-tested hull of nearly our proportions (validation/V-20_latecoere-hull/long_hulls.py), at its best nose angle.
Below its slowest test speed we use V-20's method. Thrust: the propeller method of V-13. The run steps up through the speeds, as AP-002 does.
"""
import csv, functools, json, math, pathlib, sys
import numpy as np
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "validation/V-13_propeller")); import our_propeller as PR
sys.modules.pop("method"); sys.path.pop(0)                              # V-13 and V-09 both have a file called method.py
sys.path.insert(0, str(ROOT / "validation/V-20_latecoere-hull")); import hull_drag as HD, long_hulls as LH
G, KT = 9.80665, .514444
HULL = dict(width=2.375, front=4.10, deadrise=20.1)                    # m across the lower edges, front length in widths, degrees: models/large (skeptic's our_hull.py)
PLANE = dict(S=103.03, b=35.16, clmax=1.9, cl5=1.26 + .0775 * 4, cl_per_deg=.10)      # generator2.json and AP-020; lift with the keel 5 degrees nose-up
K1 = dict(kw=1394., f=3.82, prop=3.589, blades=5); F2 = {**K1, "kw": 2308 * .95 * .97 / 2, "f": 4.12}      # F2: fuel cells less 5% electrical loss and 3% for cooling (AP-026)
KEEL = 1.3                                                             # degrees: model 145's front keel against its base line (ARR 3J23, page 4)
# Best nose angle of model 145 against speed (ft/s), read from figure 25
TRIM = {120: ([15, 20, 25.5], [6.05, 7.2, 5.9]), 100: ([15, 20, 24, 27.5, 31, 33.5, 36], [5.9, 6.5, 5.9, 5.3, 4.95, 4.83, 4.88]), 80: ([15, 20, 25, 28.5, 33, 37, 41], [5.6, 5.8, 5.2, 4.85, 4.66, 4.7, 4.83]),
        60: ([15, 18, 25, 31, 37.5, 41, 46], [5.3, 5.3, 4.75, 4.5, 4.6, 4.5, 4.2]), 40: ([17, 25, 32, 38, 45, 51], [4.9, 4.5, 4.26, 4.38, 4., 3.65]), 20: ([29, 36, 45, 55], [3.8, 4., 3.55, 2.95]), 10: ([34, 42.5, 55], [3.85, 3.3, 2.7]), 5: ([34, 42, 55], [3.3, 2.7, 2.2])}
WB3 = 63.5 * (14.24 / 12) ** 3; ROOTGB = math.sqrt(32.2 * 14.24 / 12); LOADS = sorted(TRIM)


def nose(cd, cv):
    """Best nose angle of the front keel, degrees."""
    lb = cd * WB3; return KEEL + float(np.interp(lb, LOADS, [np.interp(cv * ROOTGB, *TRIM[k]) for k in LOADS]))


# Drag of model 145 held at 8 degrees (front keel 9.3), lb against ft/s, read from figure 14. Measured, and never the best angle after the hump
AT8 = {120: ([18, 20, 22.5, 26], [24., 25.5, 24.5, 24.]), 100: ([18, 20, 25, 30, 35], [20.7, 20.4, 19.7, 20., 20.3]), 80: ([18, 20, 25, 30, 35, 40], [16.3, 15.9, 15.9, 16., 17.3, 17.9]), 60: ([17, 20, 25, 30, 35, 40, 45], [12.2, 11.9, 11.7, 12.3, 13.3, 17., 18.4]),
       40: ([20, 25, 30, 35, 40, 45, 50], [8.1, 8.6, 9.9, 11.8, 13.5, 15., 18.]), 20: ([29, 35, 40, 45, 50, 55], [7., 8.7, 10.8, 11.8, 13.8, 14.6]), 10: ([35, 40, 55], [7.2, 8., 8.])}      # at 10 lb the drag halves above 42 ft/s; we keep the higher branch
S = json.load(open(ROOT / "analysis/AP-020_large-hull-water/inputs/published.json"))["porpoising"]      # NACA ARR 3I17


def stable(cd, cv, t):
    """Is this nose angle inside NACA's general bouncing limits? True where no bouncing is expected at all."""
    s = math.sqrt(max(cd, 1e-6)) / cv; return s > .25 or np.interp(s, S["s"], S["general_lower"]) <= t <= np.interp(s, S["s"], [min(x, 14) for x in S["general_upper"]])


@functools.lru_cache(None)
def slow(cd, cv): return float(HD.drag(cd, cv, HULL["width"], HULL["deadrise"], HULL["front"], HD.M.NU, HD.S40_PLATEAU)["r"])


def tank(cd, cv, model="145"):
    """Drag / weight of a cube of water, and where it came from. Ends of the tested range are stretched only as far as stated."""
    if model == "V-20 method": return slow(round(cd, 3), round(cv, 2)) * cd, "V-20 method"
    if model == "8 degrees":
        if cv * ROOTGB < 18: return slow(round(cd, 3), round(cv, 2)) * cd, "below tank speeds"
        return float(np.interp(cd * WB3, sorted(AT8), [np.interp(cv * ROOTGB, *AT8[k]) for k in sorted(AT8)])) / WB3 * min(1, cd * WB3 / 10), "tank"
    lo, hi = min(LH.DATA[model]), max(LH.DATA[model]); v0 = LH.DATA[model][hi][0][0]
    if cv < v0: return slow(round(cd, 3), round(cv, 2)) * cd, "below tank speeds"
    if cd < lo:                                                        # lighter than 5 lb on the model: straight line through the 5 and 10 lb curves
        a, b = LH.drag(model, lo, min(cv, 8.8)) * lo, LH.drag(model, 2 * lo, min(cv, 8.8)) * 2 * lo; return max(0, a - (lo - cd) / lo * (b - a)), "lighter than tested"
    if cd > hi:
        if cd > 1.1 * hi: return None, "too heavy"
        r = LH.drag(model, hi, cv); return (r and r * hi * (cd / hi) ** 1.3), "up to 10% heavier than tested"
    r = LH.drag(model, cd, cv, .35)
    if r is None: return slow(round(cd, 3), round(cv, 2)) * cd, "between tank curves, V-20 method"
    return r * cd, "tank"


def friction_ratio(v, w, w_model=.3617):
    """Full-size skin friction over model friction: ITTC 1957 line, plus the usual 0.0004 for a rough painted hull."""
    cf = lambda re: .075 / (math.log10(max(re, 1e5)) - 2) ** 2
    return min(1, (cf(v * 1.5 * w / .85e-6) + .0004) / cf(v * math.sqrt(w_model / w) * 1.5 * w_model / .98e-6))


@functools.lru_cache(None)
def thrust_table(kw, d, blades, degC, case):
    """Two propellers, N, every 4 m/s. case: 'mid', 'low' or 'high' of V-13's range; 'low' also takes 5% off the engines."""
    rho, a = PR.air(0, degC - 15); V = np.arange(0, 49, 4.); P = kw * (.95 if case == "low" else 1); pick = lambda q: dict(mid=q[0][1], low=q[1], high=q[2])[case]
    return V, np.array([2 * pick(PR.spread(1, PR.MISS["climb" if v >= 45 else "slow"], blades, d, P, v, rho, a)) for v in V]), rho


DRAG = {"low": (1.0, 1), "middle": (1.15, 0), "high": (1.35, 0)}         # multiple of tank drag; 1 = friction scaled to full size


def run(kg, plane=K1, drag="middle", thrust="mid", degC=30, dv=.25, w=None, model="145", clmax=None, one=False):
    fac, scale = DRAG[drag]; w = w or HULL["width"]; w3 = 1000 * G * w ** 3; V, Th, rho = thrust_table(plane["kw"], plane["prop"], plane["blades"], degC, thrust); S, b = PLANE["S"], PLANE["b"]
    W = kg * G; voff = 1.1 * math.sqrt(2 * W / (rho * S * (clmax or PLANE["clmax"]))); ge = 1.92 ** 2 / (1 + 1.92 ** 2); rows = []; v = dv / 2; t = s = 0
    while v < voff:
        q = .5 * rho * v * v; cv = v / math.sqrt(G * w); load = W
        for _ in range(12): tr = (8 + KEEL if model == "8 degrees" else nose(load / w3, cv)) if cv > 1.5 else 3 + KEEL; cl = PLANE["cl5"] + PLANE["cl_per_deg"] * (tr - 5); load = max(0, W - q * S * cl)
        cd = load / w3; R, src = tank(cd, cv, model)
        if R is None: return dict(kg=kg, lifts_off=False, note=f"{src} at {v / KT:.0f} kt"), np.zeros((0, 10))
        R *= w3
        if scale: lean = min(R, load * math.tan(math.radians(tr))); R = lean + (R - lean) * friction_ratio(v, w) if cv > 1.5 else R
        R *= fac; air = q * S * (plane["f"] / S + .02 + ge * cl ** 2 / (math.pi * .8 * b * b / S)); T = float(np.interp(v, V, Th)) * (.5 if one else 1); acc = (T - R - air) / kg
        rows.append((v, R, air, T, tr, load, cd, cv, t, s, src))
        if acc <= .02: break
        t += dv / acc; s += v * dv / acc; v += dv
    a = np.array([r[:10] for r in rows]); sp = 100 * (a[:, 3] / (a[:, 1] + a[:, 2]) - 1); m = a[:, 0] > 6; hump = m & (a[:, 7] < 4.2); late = a[:, 7] > 5; done = v >= voff; i = np.flatnonzero(m)[sp[m].argmin()]; j = np.flatnonzero(hump)[sp[hump].argmin()] if hump.any() else 0
    src = [r[10] for r in rows if r[0] > 6]; calm = np.mean([stable(r[6], r[7], r[4]) for r in rows if r[0] > 6])
    return dict(kg=kg, lifts_off=bool(done), load_coefficient_at_rest=round(W / w3, 3), liftoff_kt=round(voff / KT, 1), least_spare_pct=round(float(sp[i]), 1), least_at_kt=round(float(a[i, 0]) / KT, 1), hump_spare_pct=round(float(sp[j]), 1), hump_at_kt=round(float(a[j, 0]) / KT, 1), hump_water_drag_kN=round(float(a[j, 1]) / 1e3, 1),
                hump_thrust_kN=round(float(a[j, 3]) / 1e3, 1), late_spare_pct=round(float(sp[late].min()), 1) if late.any() else None, late_at_kt=round(float(a[late, 0][sp[late].argmin()]) / KT, 1) if late.any() else None, time_s=round(t, 1) if done else None, run_m=round(s) if done else None,
                share_from_tank_data=round(src.count("tank") / len(src), 2), share_inside_bouncing_limits=round(float(calm), 2), other_sources=sorted({x for x in src if x != "tank"})), a


def heaviest(target=25., **k):
    """Heaviest weight with the wanted spare thrust all the way, kg. The search stops at 16,500 kg, near the heaviest load tested. None below 9,000 kg."""
    ok = lambda kg: (r := run(kg, dv=.5, **k)[0])["lifts_off"] and r["least_spare_pct"] >= target
    lo, hi = 9000., 16500.
    if not ok(lo): return None
    if ok(hi): return hi
    while hi - lo > 25: mid = (lo + hi) / 2; lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return round(lo, -1)


def plot(keep):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8.4, 4.8)); mid, lo, hi, weak = (keep["K1", *k] for k in (("middle", "mid"), ("low", "mid"), ("high", "mid"), ("middle", "low"))); kt = np.linspace(2, mid[-1, 0] / KT, 200)
    at = lambda a, y: np.interp(kt * KT, a[:, 0], y); D = lambda a: a[:, 1] + a[:, 2]; V, up, _ = thrust_table(K1["kw"], K1["prop"], K1["blades"], 30, "high")
    ax.fill_between(kt, at(weak, weak[:, 3]) / 1e3, np.interp(kt * KT, V, up) / 1e3, color="#E8593B", alpha=.15, lw=0); ax.plot(kt, at(mid, mid[:, 3]) / 1e3, c="#E8593B", lw=2.2)
    ax.fill_between(kt, at(lo, D(lo)) / 1e3, at(hi, D(hi)) / 1e3, color="#0B5563", alpha=.18, lw=0); ax.plot(kt, at(mid, D(mid)) / 1e3, c="#0B5563", lw=2.2); ax.plot(kt, 1.25 * at(mid, D(mid)) / 1e3, c="#0B5563", lw=1, ls="--")
    ax.text(47, 45.5, "Thrust, two propellers", color="#B8401F", fontsize=9); ax.text(40, 17.6, "Drag, water and air", color="#0B5563", fontsize=9); ax.text(46, 28.8, "Middle drag plus the wanted 25%", color="#0B5563", fontsize=8)
    ax.set(xlabel="Speed, knots", ylabel="Force, kN", xlim=(0, 76), ylim=(0, 56), title="Leaving the water at 14,400 kg on a 30 °C day, kerosene version"); ax.grid(alpha=.25); [ax.spines[k].set_visible(False) for k in ("top", "right")]
    fig.tight_layout(); fig.savefig(HERE / "takeoff.png", dpi=110)


def main():
    out = dict(status="estimate, not approved for any use", at_14400={}, heaviest_with_25pct={}); keep = {}
    for name, p in (("K1", K1), ("F2", F2)):
        for d in DRAG:
            for th in ("mid", "low"):
                r, a = run(14400, p, d, th); out["at_14400"][f"{name}, {d} drag, {th} thrust"] = r; keep[name, d, th] = a; out["heaviest_with_25pct"][f"{name}, {d} drag, {th} thrust"] = h = heaviest(plane=p, drag=d, thrust=th)
                print(name, d, th, {k: r.get(k) for k in ("least_spare_pct", "least_at_kt", "hump_spare_pct", "hump_at_kt", "hump_water_drag_kN", "hump_thrust_kN", "late_spare_pct", "late_at_kt", "time_s", "run_m", "share_from_tank_data")}, "heaviest", h)
    extra = {"nose held at 8 degrees after the start": dict(model="8 degrees"), "drag from model 146": dict(model="146"), "drag from the V-20 method": dict(model="V-20 method"), "15 C": dict(degC=15), "highest lift 1.7": dict(clmax=1.7), "15,100 kg": dict(kg=15100), "one engine stopped at the start": dict(plane={**K1, "kw": 1394.}, one=True)}
    out["changes_K1_middle"] = {}
    for n, k in extra.items(): r = run(**{"kg": 14400, **k})[0]; out["changes_K1_middle"][n] = r; print(n, r)
    out["leaving_island"] = {f"{n}, {kg} kg, {d} drag, {th} thrust": run(kg, pl, d, th)[0] for n, kg, pl in (("K1", 13966, K1), ("K1", 12831, K1), ("F2", 13380, F2), ("F2", 12264, F2)) for d, th in (("middle", "mid"), ("high", "mid"), ("high", "low"))}
    for n, r in out["leaving_island"].items(): print(n, r["least_spare_pct"])
    out["fixes_K1_high_drag_low_thrust"] = {}
    for n, k in {"as designed": {}, "hull 5% wider": dict(w=2.375 * 1.05), "hull 10% wider": dict(w=2.375 * 1.10), "hull 20% wider": dict(w=2.375 * 1.20), "propeller 3.9 m": dict(plane={**K1, "prop": 3.9}), "propeller 4.2 m": dict(plane={**K1, "prop": 4.2})}.items():
        r = run(14400, **{"plane": K1, "drag": "high", "thrust": "low", **k})[0]; h = heaviest(**{"plane": K1, "drag": "high", "thrust": "low", **k}); out["fixes_K1_high_drag_low_thrust"][n] = dict(r, heaviest_with_25pct=h); print(n, r["least_spare_pct"], h)
    plot(keep)
    (HERE / "results").mkdir(exist_ok=True); (HERE / "results/takeoff.json").write_text(json.dumps(out, indent=1) + "\n")
    with open(HERE / "results/takeoff.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow("case speed_m_s water_drag_N air_drag_N thrust_N keel_nose_up_deg load_on_water_N load_coefficient speed_coefficient time_s distance_m".split())
        for k, a in keep.items():
            if k[2] == "mid": w.writerows([[" ".join(k), *np.round(r, 3)] for r in a[::2]])
    return keep


if __name__ == "__main__": main()
