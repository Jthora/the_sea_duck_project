"""AP-003, part 1: is the concept stable, and can the rudders hold it straight with one engine stopped?

    source tools/setup/activate.sh && python analysis/AP-003_stability-and-loads/stability.py

AVL handles the wing, tailplane and fins, all taken from models/concept/concept.py. AVL is not suited to
a fat hull, so the hull's effect is added with two textbook formulas and shown separately.
"""
import json, math, pathlib, re, shutil, subprocess, sys, tempfile, time
import numpy as np
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "models/concept"), str(ROOT / "analysis/AP-002_hull-and-takeoff"), str(ROOT / "validation/V-01_s40-hull")]
import concept as C
B = C.SPAN; G, KT, HP = 9.80665, .514444, 745.7
S = 2 * B * B * (C.BOOM_Y * C.ROOT + (.5 - C.BOOM_Y) * (C.ROOT + C.TIP) / 2)
_c = lambda y: np.where(y < C.BOOM_Y, C.ROOT, C.ROOT + (C.TIP - C.ROOT) * (y - C.BOOM_Y) / (.5 - C.BOOM_Y))
_y = np.linspace(0, .5, 2001); MAC = float((_c(_y) ** 2).sum() / _c(_y).sum() * B)
LE = C.WING_X * B - .25 * MAC                     # nose of the average chord; wing quarter-chord line is straight
TAIL_X, TAIL_C = .80, .057
FIN = [(.118, .800, .058), (C.ENGINE_Z, .772, .098), (.250, .803, .070), (.268, .817, .050)]
SH = B * B * TAIL_C * 2 * (C.BOOM_Y * 1.05 + (.245 - C.BOOM_Y) * .925)
SV = 2 * B * B * sum((b[0] - a[0]) * (a[2] + b[2]) / 2 for a, b in zip(FIN, FIN[1:]))
LH = (TAIL_X - C.WING_X) * B
_fa = [(b[0] - a[0]) * (a[2] + b[2]) / 2 for a, b in zip(FIN, FIN[1:])]
FIN_X = sum(w * ((a[1] + .25 * a[2]) + (b[1] + .25 * b[2])) / 2 for w, a, b in zip(_fa, FIN, FIN[1:])) / sum(_fa)
LV = (FIN_X - C.WING_X) * B


def avl_text(xcg, zcg, n=1, incidence=2.0, water=None, tail_set=-1.0):
    dih = lambda y: max(0, y - C.BOOM_Y) * math.tan(math.radians(2.5))
    sec = lambda x, y, z, c, a, foil, ctl="": f"SECTION\n{x*B:.4f} {y*B:.4f} {z*B:.4f} {c*B:.4f} {a}\n{foil}{ctl}"
    w4, sym = "NACA\n3415\n", "NACA\n0011\n"
    flap, ail = "CONTROL\nflap 1 0.72 0 1 0 1\n", "CONTROL\naileron 1 0.72 0 1 0 -1\n"
    wing = [(0, C.ROOT, flap), (C.BOOM_Y, C.ROOT, flap), (.33, float(_c(.33)), flap + ail), (.485, float(_c(.485)), ail), (.5, C.TIP * .8, "")]
    t = [f"concept\n0.0\n0 {1 if water is not None else 0} {water or 0}\n{S:.4f} {MAC:.4f} {B}\n{xcg:.4f} 0 {zcg:.4f}\n0.0"]
    t.append(f"SURFACE\nWing\n{8*n} 1.0 {24*n} 1.0\nYDUPLICATE\n0\nANGLE\n{incidence}")
    t += [sec(C.WING_X - .25 * c, y, C.WING_Z + dih(y), c, 0, w4, k) for y, c, k in wing]
    t.append(f"SURFACE\nTailplane\n{6*n} 1.0 {16*n} 1.0\nYDUPLICATE\n0\nANGLE\n{tail_set}")
    t += [sec(TAIL_X - .25 * c, y, C.ENGINE_Z + .012, c, 0, sym, "CONTROL\nelevator 1 0.62 0 1 0 1\n") for y, c in ((0, TAIL_C * 1.05), (C.BOOM_Y, TAIL_C * 1.05), (.245, TAIL_C * .8))]
    t.append(f"SURFACE\nFins\n{6*n} 1.0 {12*n} 1.0\nYDUPLICATE\n0")
    t += [sec(le, C.BOOM_Y, z, c, 0, sym, "CONTROL\nrudder 1 0.60 0 0 1 -1\n") for z, le, c in FIN]
    return "\n".join(t) + "\n"


def avl(xcg, cmds, **k):
    exe = shutil.which("avl") or sys.exit("Run: source tools/setup/activate.sh")
    with tempfile.TemporaryDirectory() as d:
        (pathlib.Path(d) / "c.avl").write_text(avl_text(xcg, .125 * B, **k))
        out = subprocess.run([exe, "c.avl"], input=f"OPER\n{cmds}\nX\nST\n\n\nQUIT\n", capture_output=True, text=True, cwd=d, errors="replace").stdout
    out = re.sub(r"Clb Cnr / Clr Cnb.*", "", out)              # a ratio that would be mistaken for Cnb
    return {m[0]: float(m[1]) for m in re.findall(r"([A-Za-z]\w*(?:'?tot)?)\s*=\s*([-+]?\d*\.\d+(?:E[-+]\d+)?)", out)}


def hull_effect(downwash):
    """Multhopp's strip sum for pitch and Raymer's volume formula for yaw. Coefficients per radian.
    Formulas recalled from textbooks, not reopened: have an engineer confirm them."""
    rows = [(r[0], 2 * r[4], r[6] - r[1]) for r in C.FORE + C.AFT[1:]]
    x, w, h = (np.array(q) * B for q in zip(*rows)); f = np.empty_like(x); le = (C.WING_X - .25 * C.ROOT) * B; te = le + C.ROOT * B
    for i, xi in enumerate(x):
        if xi < le: d = (le - xi) / (C.ROOT * B); f[i] = 1 + .30 / (.3 + d) * .6          # upwash grows toward the wing (estimate)
        elif xi <= te: f[i] = 0
        else: f[i] = (xi - te) / (TAIL_X * B - te) * (1 - downwash)
    mid = lambda q: (q[1:] + q[:-1]) / 2
    cm = math.pi / 2 * float((mid(w ** 2 * f) * np.diff(x)).sum()) / (S * MAC)
    vol = C.hand_volume(B); cn = -1.3 * vol / (S * B) * float(h.max() / w.max())
    return cm, cn, vol


def main():
    t0 = time.time(); x0 = C.WING_X * B; q = lambda **k: avl(x0, "A A 2", **k)
    a, a2 = q(), q(n=2); grid = 100 * abs(a2["Xnp"] - a["Xnp"]) / MAC
    lo, hi = avl(x0, "A A 0"), avl(x0, "A A 4")
    cla = (hi["CLtot"] - lo["CLtot"]) / math.radians(4)
    d_eps = 2 * cla / (math.pi * .9 * B * B / S)     # how fast the wing's downwash grows with angle
    cmh, cnh, vol = hull_effect(d_eps); np_avl = a["Xnp"]; np_all = np_avl - cmh / cla * MAC
    pct = lambda x: 100 * (x - LE) / MAC
    # Balance range. Back: 5% margin, plus 5% held back for propeller effects AVL cannot see (estimate).
    aft = np_all - .05 * MAC; aft_power = aft - .05 * MAC
    # Front: the elevator, at 20 degrees and 85% of its AVL power, must hold the nose up at lift 1.9 with flap.
    r = avl(x0, "A C 1.9\nD1 D1 20"); cm0 = r["Cmtot"] + cmh * math.radians(r["Alpha"])
    x_front = x0 + (-.85 * 20 * abs(r["Cmd03"]) - cm0) / 1.9 * MAC
    beta = avl(x0, "A A 2"); cnb, clb = beta["Cnb"], beta["Clb"]
    # One engine stopped at liftoff speed.
    from takeoff import thrust_2, BASE
    vs = math.sqrt(2 * 8618 * G / (1.225 * S * 1.9)); cn_dr = abs(a["Cnd04"]); oei = {}
    for name, v in (("1.1 x stall, takeoff flap", 1.1 * vs), ("1.3 x stall", 1.3 * vs)):
        T = thrust_2(v, 1050, BASE["d"], .74, 1.225, 1); dyn = .5 * 1.225 * v * v
        drag = .06 * dyn * math.pi * BASE["d"] ** 2 / 4              # feathered propeller, estimate
        cn = (T + drag) * C.BOOM_Y * B / (dyn * S * B); oei[name] = dict(speed_kt=round(v / KT, 1), thrust_kN=round(T / 1e3, 1), yaw_coefficient=round(cn, 4),
            rudder_deg_wings_level=round(cn / cn_dr / .85, 1), rudder_deg_with_windmilling_propeller=round((T + .35 * dyn * math.pi * BASE["d"] ** 2 / 4) * C.BOOM_Y * B / (dyn * S * B) / cn_dr / .85, 1))
    T = lambda v: thrust_2(v, 1050, BASE["d"], .74, 1.225, 1)
    for v in np.arange(25, 60, .1):
        dyn = .5 * 1.225 * v * v
        if (T(v) + .06 * dyn * math.pi * BASE["d"] ** 2 / 4) * C.BOOM_Y * B / (dyn * S * B) <= cn_dr * .85 * 25: break
    # Lift during the water run with the wing close to the water. Real flaps give about 65% of AVL's ideal gain (estimate).
    water = lambda ang, inc: (lambda o, f: round(o + .65 * (f - o), 2))(*(avl(x0, f"A A {ang}\nD1 D1 {d}", water=.6, incidence=inc)["CLtot"] for d in (0, 20)))
    ground = {f"wing set {i:.0f} deg": {f"{t} deg nose-up": water(t, i) for t in (3, 5, 7)} for i in (0.0, 2.0, 4.0)}
    res = dict(geometry=dict(wing_area_m2=round(S, 1), average_chord_m=round(MAC, 2), chord_nose_from_bow_m=round(LE, 2), tailplane_area_m2=round(SH, 1), fins_area_m2=round(SV, 1),
                   tail_arm_m=round(LH, 2), fin_arm_m=round(LV, 2), horizontal_tail_volume=round(SH * LH / (S * MAC), 2), vertical_tail_volume=round(SV * LV / (S * B), 3)),
        neutral_point=dict(avl_no_hull_m=round(np_avl, 2), avl_no_hull_pct_chord=round(pct(np_avl), 1), hull_shift_pct_chord=round(-100 * cmh / cla, 1),
                   with_hull_m=round(np_all, 2), with_hull_pct_chord=round(pct(np_all), 1), change_with_twice_the_panels_pct_chord=round(grid, 2)),
        balance_range=dict(rear_limit_5pct_margin_pct=round(pct(aft), 1), rear_limit_with_power_allowance_pct=round(pct(aft_power), 1), rear_limit_with_power_m=round(aft_power, 2),
                   front_limit_elevator_20deg_pct=round(pct(x_front), 1), front_limit_m=round(x_front, 2), step_m=round(C.STEP_X * B, 2), step_pct_chord=round(pct(C.STEP_X * B), 1)),
        lift_slope_per_rad=round(cla, 2), yaw_stability=dict(avl_per_rad=round(cnb, 4), hull_per_rad=round(cnh, 4), total_per_rad=round(cnb + cnh, 4), total_per_deg=round((cnb + cnh) * math.pi / 180, 5)),
        roll_from_sideslip_per_rad=round(clb, 4), rudder_power_per_deg=round(cn_dr, 5), one_engine_stopped=oei, slowest_speed_25deg_rudder_kt=round(v / KT, 1),
        lift_coefficient_in_water_run_flap20=ground, seconds=round(time.time() - t0, 1))
    (HERE / "stability.json").write_text(json.dumps(res, indent=2) + "\n"); (HERE / "concept.avl").write_text(avl_text(x0, .125 * B)); print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
