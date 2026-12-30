"""COPY of analysis/AP-005_closure/closure.py, taken 2026-12-29, with six small changes. Each is marked "AP-010".
Use integrate.py. This file still answers AP-005's own questions, and --self-check must still pass.

AP-005: does one aircraft pass every check at the same time?

    source tools/setup/activate.sh
    python analysis/AP-005_closure/closure.py                                   the concept as drawn
    python analysis/AP-005_closure/closure.py inputs/best_candidate.json        another aircraft
    python analysis/AP-005_closure/closure.py --self-check                      repeats the members' own numbers

One parameter file feeds the code of AP-001 (weight), AP-002 (takeoff), AP-003 (stability), models/layout (what
fits) and models/systems (electrical). Those files are imported and never changed. New here: floating at an
angle, flooding with trim and heel, engine-out climb, and the drag changes between shapes.
Screening only. Nothing here is approved for building or flying.
"""
import argparse, contextlib, importlib, io, json, math, pathlib, random, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / p) for p in ("models/concept", "models/layout", "models/systems", "analysis/AP-001_empty-weight",
                "analysis/AP-002_hull-and-takeoff", "analysis/AP-003_stability-and-loads", "validation/V-01_s40-hull")]
import concept as C, layout as L, stability as ST, takeoff as T, electrical_sizing as EL
from weights_v1 import calibrate
from weights_v2 import predict
G, KT, RHO0, B0 = 9.80665, .514444, 1.225, 22.9
ORIG = {n: getattr(C, n) for n in ("FORE", "AFT", "WING_X", "WING_Z", "ROOT", "TIP", "BOOM_Y", "ENGINE_Z", "PROP_X", "PROP_D", "STEP_X", "FLOAT_Y", "LIMIT_KG", "SPAN")}
TAIL0, FIN0 = ST.TAIL_C, list(ST.FIN)
A1 = json.load(open(ROOT / "analysis/AP-001_empty-weight/inputs/sea_duck.json"))
FACTORS, _ = calibrate()
BASE = json.load(open(HERE / "inputs/concept.json"))
# Dry kg, continuous kW, takeoff kW. EASA data sheets IM.E.078 issue 2 and IM.E.008 issue 6, opened 2026-12-29.
ENGINES = {"PT6A-60A": (221, 783, 783), "PT6A-65B": (225, 875, 875), "PT6A-67D": (233.5, 906, 954), "PT6A-67R": (233.6, 910, 1062), "PT6A-67F": (259.3, 1268, 1268)}
LOADS = {"463L pallet": L.PALLET, "three Euro pallets in a row": (2.4, 1.2, .144)}       # length, width, thickness, m
EMPTY_SD = .085            # AP-001: spread of misses on ten aircraft, share of takeoff weight


def load(path=None):
    p = dict(BASE)
    if path: p.update(json.load(open(path)))
    return p


# ------------------------------------------------------------------ shape
# Our own proposal: the rear hull runs 2.4 m further back and stays lower, to hold the tail up at rest. Same columns as concept.AFT.
LONG_LOW = [(.385, .0100, .067, .0310, .074, .104, .1410), (.450, .0170, .067, .0360, .074, .104, .1390), (.520, .0245, .066, .0420, .073, .104, .1360), (.580, .0340, .064, .0500, .071, .104, .1340),
            (.620, .0520, .060, .0640, .067, .105, .1310), (.650, .0780, .051, .0850, .058, .107, .1270), (.665, .0920, .045, .0980, .051, .108, .1240)]
HOOK = {}            # AP-010 change 1: integrate.py puts the members' weights, drag and positions here. Empty means AP-005's own sums
def set_shape(p):
    """Put one parameter set into the concept, layout and stability modules. In memory only."""
    for n, v in ORIG.items(): setattr(C, n, v)
    if p["stern"] == "long low": C.AFT = C.refine(LONG_LOW, 14)
    elif p["stern"] != "concept": L.reshape(p["stern"])
    b, k = p["span_m"], B0 / p["span_m"]; wf, df = p["hull_width_factor"], p["hull_depth_factor"]
    row = lambda r: (r[0] * k, r[1] * k * df, r[2] * k * wf, r[3] * k * df, r[4] * k * wf, r[5] * k * df, r[6] * k * df)
    C.FORE, C.AFT = [row(r) for r in C.FORE], [row(r) for r in C.AFT]
    cut = p["nose_cut_m"] / b; x0, x1 = .165 * k, .300 * k                  # take a slice out of the straight part ahead of the wing
    C.FORE = [(q[0] - cut * min(1, max(0, (q[0] - x0) / (x1 - x0))), *q[1:]) for q in C.FORE]; C.AFT = [(q[0] - cut, *q[1:]) for q in C.AFT]
    if p.get("hull_stations_m"):                                            # AP-010 change 2: AP-006 hull stations in metres
        rows = [tuple(v / b for v in q) for q in p["hull_stations_m"]]; st = p["hull_step_m"] / b
        C.FORE, C.AFT = [q for q in rows if q[0] <= st + 1e-9], [q for q in rows if q[0] > st + 1e-9]; C.AFT[0] = (st, *C.AFT[0][1:])
    C.SPAN, C.LIMIT_KG = b, p["takeoff_kg"]
    C.WING_X = (ORIG["WING_X"] * B0 + p["wing_shift_m"]) / b - cut
    C.PROP_X = (ORIG["PROP_X"] * B0 + p["wing_shift_m"] - p["engine_forward_m"]) / b - cut
    C.WING_Z *= k * p["wing_height_factor"]; C.ENGINE_Z *= k * p["wing_height_factor"]
    C.BOOM_Y, C.STEP_X = ORIG["BOOM_Y"] * k, (p["hull_step_m"] / b if p.get("hull_stations_m") else ORIG["STEP_X"] * k - cut)
    C.PROP_D = p["propeller_m"] / b
    unit = 2 * (C.BOOM_Y * ORIG["ROOT"] + (.5 - C.BOOM_Y) * (ORIG["ROOT"] + ORIG["TIP"]) / 2) * b * b
    C.ROOT, C.TIP = ORIG["ROOT"] * p["wing_area_m2"] / unit, ORIG["TIP"] * p["wing_area_m2"] / unit
    C.hand_volume = lambda b_: L.slices(0, C.AFT[-1][0] * b_, 0, 1e3, b_, 120, 60)      # same sum without CAD
    L.PALLET = LOADS[p["load"]]; L.INNER = (L.PALLET[1] + 2 * L.GAP, 1.60); L.HEADROOM, L.DOOR_H = p["standing_room_m"], p["side_door_height_m"]
    importlib.reload(ST)
    t = p["tail_factor"]; ST.TAIL_X = .80 * k - cut; ST.TAIL_C = TAIL0 * k * t
    zs = C.ENGINE_Z / ORIG["ENGINE_Z"]
    ST.FIN = [(z * zs, x * k - cut + c * k * (1 - t) / 2, c * k * t) for z, x, c in FIN0]
    ST.SH = b * b * ST.TAIL_C * 2 * (C.BOOM_Y * 1.05 + (.245 * k - C.BOOM_Y) * .925)
    fa = [(q[0] - a[0]) * (a[2] + q[2]) / 2 for a, q in zip(ST.FIN, ST.FIN[1:])]; ST.SV = 2 * b * b * sum(fa)
    ST.LH = (ST.TAIL_X - C.WING_X) * b
    ST.LV = (sum(w * (a[1] + .25 * a[2] + q[1] + .25 * q[2]) / 2 for w, a, q in zip(fa, ST.FIN, ST.FIN[1:])) / sum(fa) - C.WING_X) * b
    return b


SKIN_FIX = 128.8 / 123.56      # AP-001's skin area from the 3D model over this flat-strip sum, which misses slopes and the step face
def inside(p):
    """Member 1's fit checks. They place the cockpit by span, so a longer wing on the same hull is checked at 22.9 m span."""
    if p["span_m"] == B0: return L.layout(B0)
    set_shape({**p, "span_m": B0}); out = L.layout(B0); set_shape(p); return out


def hull_size(b):
    """Skin area, width and depth from the station tables."""
    rows = C.FORE + C.AFT[1:]; a = 0; per = []
    for x, k, cy, cz, sy, sz, t in rows:
        roof = [(sy * (1 - u ** 2) ** (1 / 2.6), sz + (t - sz) * u) for u in np.linspace(0, 1, 40)]
        pts = [(0, k), (cy, cz), (sy, sz)] + roof[1:]
        per.append(2 * b * sum(math.dist(p, q) for p, q in zip(pts, pts[1:])))
    for r, s, p, q in zip(rows, rows[1:], per, per[1:]): a += (s[0] - r[0]) * b * (p + q) / 2
    a *= SKIN_FIX
    return a, 2 * b * max(r[4] for r in rows), b * max(r[6] for r in rows)


HULL0 = None
def drag_area(p, b):
    """Drag area relative to the 2.1 m2 concept. Every rate here is an estimate."""
    global HULL0
    if "drag" in HOOK: return HOOK["drag"](p, b)                           # AP-010 change 3
    wet = hull_size(b)[0]
    if HULL0 is None:
        keep = {n: getattr(C, n) for n in ("FORE", "AFT")}; C.FORE, C.AFT = ORIG["FORE"], ORIG["AFT"]; HULL0 = hull_size(B0)[0]
        for n, v in keep.items(): setattr(C, n, v)
    return (p["drag_area_m2"] + .0085 * (p["wing_area_m2"] - 61) + .0045 * (wet - HULL0) + .0085 * (ST.SH + ST.SV) * (1 - 1 / p["tail_factor"])
            + (.12 if p["braced"] else 0) + (.10 if p["stern"] != "concept" else 0))


# ------------------------------------------------------------------ weight and range
def groups(p, b):
    if "groups" in HOOK: return HOOK["groups"](p, b)                       # AP-010 change 4
    wet, w, d = hull_size(b); kg, cont, top = ENGINES[p["engine"]]
    a = {**A1["aircraft"], "mtow_kg": p["takeoff_kg"], "span_m": b, "wing_area_m2": p["wing_area_m2"], "braced": p["braced"], "body_width_m": w, "body_depth_m": d,
         "body_wet_m2": wet, "body_length_m": C.AFT[-1][0] * b, "htail_area_m2": ST.SH, "vtail_area_m2": ST.SV, "fuel_capacity_kg": p["fuel_capacity_kg"], "engine_dry_kg": kg, "engine_kw": top,
         "blades": p["blades"], "prop_m": p["propeller_m"], "freight_body": p["ramp"], "retracting_floats": p["retracting_floats"]}
    g = predict(a, FACTORS); g["salt_protection_paint_sealant"] = 40; g["electrical"] += 23.5 * p["extra_batteries"]
    return g


def fuel(p, f, b, nm, w0, reserves=True):
    """AP-001's step-by-step sum, with the idle fuel scaled to engine size. Fuel in kg."""
    M = A1["mission"]; v = p["cruise_kt"] * .5144; qd = .5 * M["air_density"] * v * v; full = M["full_power_kw"] * ENGINES[p["engine"]][1] / 783; i = M["idle_share"]
    slope = M["sfc_at_400kw"] * 400 / (i * M["full_power_kw"] + (1 - i) * 400)          # kg/h per kW on the maker's line
    w = w0; hrs = lambda n: n / (p["cruise_kt"] - M["headwind_kt"])
    for h in ([M["hold_hours"], hrs(M["alternate_nm"])] if reserves else []) + [hrs(nm * (1 + (M["contingency"] if reserves else 0)))]:
        for _ in range(40):
            d = qd * f + (w * 9.81) ** 2 / (qd * math.pi * b * b * M["span_efficiency"]); kw = d * v / M["prop_efficiency"] / 2000
            w += 2 * slope * (i * full + (1 - i) * kw) * h / 40
    return w / (1 - M["climb_taxi_share"]) - w0


def most_cargo(p, f, b, empty, nm):
    lo, hi = -4000., 4000.
    for _ in range(45):
        m = (lo + hi) / 2; z = empty + p["people_kg"] + m
        lo, hi = (m, hi) if z + fuel(p, f, b, nm, z) < p["takeoff_kg"] else (lo, m)
    return lo


def longest_trip(p, f, b, empty, cargo):
    z = empty + p["people_kg"] + cargo
    if z + fuel(p, f, b, 0, z) > p["takeoff_kg"]: return None
    lo, hi = 0., 3000.
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if z + fuel(p, f, b, m, z) < p["takeoff_kg"] else (lo, m)
    return lo


# ------------------------------------------------------------------ water takeoff and climb
def takeoff(p, f, b, empty_scale=1):
    """AP-002's sum, with our own span and drag area. Lift on the water rises 0.0775 per degree of wing angle (AVL, AP-003)."""
    S, W = p["wing_area_m2"], p["takeoff_kg"] * G; beam = p["planing_beam_m"] or 2 * .067 * B0 * p["hull_width_factor"]
    cl5 = p.get("cl5", 1.26) + .0775 * p["wing_angle_extra_deg"]; h = .12; ground = (16 * h) ** 2 / (1 + (16 * h) ** 2)
    cl = lambda tr: cl5 + .10 * (tr - 5); cd = lambda tr: f / S + .02 + ground * cl(tr) ** 2 / (math.pi * .8 * b * b / S)
    vs = math.sqrt(2 * W / (RHO0 * S * p["clmax_takeoff"])); shp = ENGINES[p["engine"]][2] / .7457
    try: rows, t, s = T.run(W, beam, S, cl, cd, lambda v: T.thrust_2(v, shp, p["propeller_m"], p["propeller_quality"], RHO0), 1.1 * vs, RHO0, 1000, p["hull_drag_factor"], best_by="total", scale=p["friction_scaling"])
    except ValueError: return dict(lifts_off=None, liftoff_kt=1.1 * vs / KT)
    v, R = rows[:, 0], rows[:, 1] + rows[:, 2]; spare = 100 * (rows[:, 3] / R - 1); m = v > 6
    hump = np.flatnonzero(m & (v < 20))[R[m & (v < 20)].argmax()]
    return dict(lifts_off=t is not None, liftoff_kt=1.1 * vs / KT, hump_spare=spare[hump], least_spare=spare[m].min() if t else min(0, spare[m].min()), least_at_kt=v[m][spare[m].argmin()] / KT, run_m=s, time_s=t)


def climb_one_engine(p, f, b, quality=None):
    """Best climb gradient in percent on one engine: sea level, 15 C, wheels up, approach flap, at 1.2 times stall or faster."""
    S, W = p["wing_area_m2"], p["takeoff_kg"] * G; vs = math.sqrt(2 * W / (RHO0 * S * p["clmax_takeoff"])); best = -99
    for r in np.arange(1.2, 1.8, .05):
        v = r * vs; q = .5 * RHO0 * v * v; disc = math.pi * p["propeller_m"] ** 2 / 4
        th = T.thrust_2(v, ENGINES[p["engine"]][2] / .7457, p["propeller_m"], quality or p["climb_propeller_quality"], RHO0, 1)
        d = q * (f + .015 * S + .06 * disc) * 1.03 + W * W / (q * math.pi * b * b * .75)     # est: flap, feathered propeller, 3% for rudder and lean
        best = max(best, 100 * (th - d) / W)
    return best


# ------------------------------------------------------------------ floating
class Float:
    """Hull cut into small blocks, so it can be floated at an angle with some spaces open to the sea."""
    def __init__(s, b, nx=150, nz=150):
        end, top = C.AFT[-1][0] * b, b * max(r[6] for r in C.FORE); s.dx, s.dz = end / nx, top / nz
        s.x, s.z = (np.arange(nx) + .5) * s.dx, (np.arange(nz) + .5) * s.dz
        s.h = np.array([[L.half(x, z, b) for z in s.z] for x in s.x])
    def at(s, d, tan, xg, lost=()):
        """Volume, centre and waterplane for a water level d at the balance point. Positive tan = tail down."""
        h = s.h.copy()
        for x0, x1, z0, z1 in lost: h[np.ix_((s.x > x0) & (s.x < x1), (s.z > z0) & (s.z < z1))] = 0
        lev = d + (s.x - xg) * tan; wet = np.clip((lev[:, None] - (s.z - s.dz / 2)) / s.dz, 0, 1); v = 2 * h * wet * s.dx * s.dz; V = v.sum()
        j = np.clip((lev / s.dz).astype(int), 0, len(s.z) - 1); hw = np.where((lev > 0) & (lev < s.z[-1]), h[np.arange(len(s.x)), j], 0)
        return V, (v.sum(1) * s.x).sum() / max(V, 1e-9), (v.sum(0) * s.z).sum() / max(V, 1e-9), (2 / 3 * hw ** 3).sum() * s.dx
    def balance(s, kg, xg, zg, lost=()):
        """Level, tail-down angle in degrees and roll stiffness (metacentric height, m). None if it sinks."""
        need = kg / 1000
        def level(tan):
            lo, hi = -3., 6.
            for _ in range(36): m = (lo + hi) / 2; lo, hi = (m, hi) if s.at(m, tan, xg, lost)[0] < need else (lo, m)
            return lo
        def arm(tan): V, xb, zb, _ = s.at(level(tan), tan, xg, lost); return (xb - xg) - (zg - zb) * tan
        if s.at(9, 0, xg, lost)[0] < need: return None
        lo, hi = -.45, .45                                              # about 24 degrees each way
        if arm(lo) > 0 or arm(hi) < 0: return None
        for _ in range(26): m = (lo + hi) / 2; lo, hi = (m, hi) if arm(m) < 0 else (lo, m)
        d = level(lo); V, xb, zb, I = s.at(d, lo, xg, lost)
        return dict(level=d, tan=lo, deg=math.degrees(math.atan(lo)), gm=zb + I / V - zg)


def tip_float(p, b, bal, kg, xg):
    """Righting moment of one fully sunk side float over the tipping moment at that lean. Old rule of thumb asks 1.5 (recalled)."""
    rows = [(.300, .002), (.312, .0095), (.345, .0150), (.385, .0160), (.430, .0120), (.467, .002)]
    vol = sum((q[0] - a[0]) * B0 * math.pi * 1.12 * B0 ** 2 * (a[1] ** 2 + a[1] * q[1] + q[1] ** 2) / 3 for a, q in zip(rows, rows[1:]))
    y = C.FLOAT_Y * b; top = (.058 + .016 * 1.12) * B0 * p["wing_height_factor"]; lean = math.atan(max(.02, top - bal["level"]) / y)
    push = -bal["gm"] * math.sin(lean) * kg
    return dict(volume_m3=vol, lean_deg=math.degrees(lean), ratio=99. if push <= 0 else vol * 1000 * y * math.cos(lean) / push)


# ------------------------------------------------------------------ balance
def positions(p, I, which):
    """Where each weight group sits. 'AP-001' is member 2's table, 'layout' uses member 1's model where it has the part."""
    if "positions" in HOOK: return HOOK["positions"](p, I, which)          # AP-010 change 5
    pos = {n: list(v) for n, v in A1["positions_m"].items() if n != "about"}; s = p["wing_shift_m"]; zf = p["wing_height_factor"]
    mid = lambda n, i=0: (I[n]["box"][2 * i] + I[n]["box"][2 * i + 1]) / 2
    if p["stern"] != "concept": pos["body"][0] += .6                                                                                # est: a longer stern moves the hull's weight back
    if which == "layout":
        for n, x in dict(wing=8.89, tail=18.79, body=6.47, booms=14.16, nacelles=8.35, floats=8.69).items(): pos[n][0] = x + (.6 if n == "body" and p["stern"] != "concept" else 0)       # middle of each skin, layout_items.csv
        cut = p["nose_cut_m"]; pos["gear"][0] = cut + .82 * mid("main_wheel_right_up") + .18 * mid("nose_wheel_up") - s                                         # est: nose gear 18% of gear weight
        pos["cargo_body"][0] = cut + .5 * mid("hold_floor") + .35 * mid("ramp") + .15 * mid("inner_door")                                # est shares
        pos["engines"][0], pos["propellers"][0] = (mid(n) + cut - s + p["engine_forward_m"] for n in ("engine_right", "propeller_right"))
    for n in ("wing", "engines", "propellers", "propulsion_systems", "fuel_system", "nacelles", "floats", "gear"): pos[n][0] += s
    pos["booms"][0] += s / 2
    for n in pos: pos[n][0] -= p["nose_cut_m"] * dict(instruments=0, avionics=0, mooring=0, furnishings=0, electrical=.5, body=.5).get(n, 1)
    for n in ("engines", "propellers"): pos[n][0] -= p["engine_forward_m"]
    for n in ("wing", "engines", "propellers", "propulsion_systems", "fuel_system", "nacelles", "booms", "tail"): pos[n][2] *= zf
    return pos


def balance(p, g, empty, I, R, which, trip_fuel, rear_stable):
    if "balance" in HOOK: return HOOK["balance"](p, g, empty, trip_fuel, rear_stable, which)      # AP-010 change 6
    pos = positions(p, I, which); tot = sum(g.values()); mid = lambda n: (I[n]["box"][0] + I[n]["box"][1]) / 2
    xe, ze = (sum(v * pos[n][i] for n, v in g.items()) / tot for i in (0, 2)); s = p["wing_shift_m"]
    fx = (I["fuel_tank_right"]["centre"][0] if which == "layout" else A1["loads"]["fuel_x"] + s - p["nose_cut_m"]); crew = mid("pilot_left") + .25 if which == "layout" else A1["loads"]["crew_x"]
    E, W, F = (empty, xe, ze), (p["people_kg"], crew, 2.0), lambda m: (m, fx, 3.3 * p["wing_height_factor"]); floor = R["hold_floor_above_keel_m"]
    load = lambda x: (p["cargo_kg"], x, floor + .6); full = max(0, min(p["fuel_capacity_kg"], p["takeoff_kg"] - empty - p["people_kg"])); trip = max(0, min(full, trip_fuel))
    def cg(*it): m = sum(i[0] for i in it); x, z = (sum(i[0] * i[j] for i in it) / m for j in (1, 2)); return dict(kg=m, x=x, z=z, pct=100 * (x - ST.LE) / ST.MAC)
    low = A1["loads"]["low_fuel_kg"]; b0 = cg(E, W, F(low)); wheel = mid("main_wheel_right_down")
    zone = lambda pc: ((b0["kg"] + p["cargo_kg"]) * (ST.LE + pc / 100 * ST.MAC) - b0["kg"] * b0["x"]) / p["cargo_kg"]
    limit = lambda z: min(rear_stable, 100 * (wheel - (z + L.GROUND) * math.tan(math.radians(15)) - ST.LE) / ST.MAC)
    back = p["load_centre_m"] or mid("pallet_463L")
    if back == "auto":                                                    # put the load where the balance is best, inside the hold
        h0 = mid("inner_door") - R["hold_length_m"]; back = min(max(zone((12 + limit(2.6)) / 2) + .5, h0 + L.PALLET[0] / 2 + 1.1), mid("inner_door") - L.PALLET[0] / 2 - .1)
    out = {"empty": cg(E), "crew only": cg(E, W), "crew, full tanks": cg(E, W, F(full)), "cargo in place, trip fuel": cg(E, W, F(trip), load(back)), "cargo in place, low fuel": cg(E, W, F(low), load(back)),
           "cargo 1 m further forward, low fuel": cg(E, W, F(low), load(back - 1))}
    return out, limit(max(c["z"] for c in out.values())), zone, back


# ------------------------------------------------------------------ stability
def stability(p, b, exact=True):
    """AP-003's AVL runs on the present shape, or a hand estimate scaled from them (used only while searching)."""
    S, MAC, LE = ST.S, ST.MAC, ST.LE; pct = lambda x: 100 * (x - LE) / MAC; W = p["takeoff_kg"] * G; x0 = C.WING_X * b
    if exact:
        a, lo, hi = (ST.avl(x0, f"A A {d}") for d in (2, 0, 4)); cla = (hi["CLtot"] - lo["CLtot"]) / math.radians(4)
        cmh, cnh, _ = ST.hull_effect(2 * cla / (math.pi * .9 * b * b / S)); np_ = pct(a["Xnp"]) - 100 * cmh / cla
        r = ST.avl(x0, "A C 1.9\nD1 D1 20"); front = pct(x0 + (-.85 * 20 * abs(r["Cmd03"]) - r["Cmtot"] - cmh * math.radians(r["Alpha"])) / 1.9 * MAC)
        cnb, rud, zero = a["Cnb"] + cnh, abs(a["Cnd04"]), lo["CLtot"]
    else:
        vh, vv = ST.SH * ST.LH / (S * MAC), ST.SV * ST.LV / (S * b); cla = 5.58; cmh, cnh, _ = ST.hull_effect(.21)
        np_ = 25 + 57.4 * vh - 100 * cmh / cla; front = None; cnb, rud, zero = .2149 * vv / .093 + cnh, .00305 * vv / .093, None
    v = 1.1 * math.sqrt(2 * W / (RHO0 * S * p["clmax_takeoff"])); q = .5 * RHO0 * v * v; disc = math.pi * p["propeller_m"] ** 2 / 4
    th = T.thrust_2(v, ENGINES[p["engine"]][2] / .7457, p["propeller_m"], p["climb_propeller_quality"], RHO0, 1)
    need = lambda k: (th + k * q * disc) * C.BOOM_Y * b / (q * S * b) / rud / .85
    out = dict(neutral_pct=np_, rear_pct=np_ - 10, front_pct=front, yaw=cnb, rudder_deg=need(.06), rudder_windmill_deg=need(.35), at_kt=v / KT)
    if zero is not None:                                                # hull angle in cruise; the wing is built 2 degrees nose-up (AP-003)
        qc = .5 * A1["mission"]["air_density"] * (p["cruise_kt"] * KT) ** 2; out["hull_angle_cruise_deg"] = math.degrees((.95 * W / (qc * S) - zero) / cla) - p["wing_angle_extra_deg"]
    return out


# ------------------------------------------------------------------ everything together
def quick(p):
    """Weight, range, takeoff and climb only. For searching."""
    b = set_shape(p); f = drag_area(p, b); g = groups(p, b); e = sum(g.values()) * (1 + p["growth"])
    return b, f, g, e


def weight_mixes(p, g):
    r = random.Random(1); a = sum(g.values()); return sorted((a + r.gauss(0, EMPTY_SD * p["takeoff_kg"])) * (1 + r.triangular(0, .10, .05)) for _ in range(20000))


HEAVY = lambda p, g: weight_mixes(p, g)[18000]          # 10% chance of being heavier


def chance(p, f, b, g, n=300, seed=1):
    """Share of random mixes of the uncertain inputs that pass. Ranges: AP-001 for weight, AP-002 for the rest."""
    r = random.Random(seed); u = r.uniform; N = dict(cargo=0, light=0, off=0, spare=0, climb=0, all=0); added = sum(g.values()); W = p["takeoff_kg"]; pay = []
    for _ in range(n):
        e = (added + r.gauss(0, EMPTY_SD * W)) * (1 + r.triangular(0, .10, .05)); fd = f * u(1.78, 2.25) / 2.1
        q = {**p, "propeller_quality": u(.62, .78), "climb_propeller_quality": u(.70, .82), "clmax_takeoff": u(1.7, 2.1), "cl5": u(1.05, 1.45), "friction_scaling": u(0, 1), "hull_drag_factor": u(1.0, 1.35)}
        t = takeoff(q, fd, b); m = most_cargo(p, fd, b, e, p["range_nm"]); pay.append(m); c = climb_one_engine(q, fd, b) >= 2
        a = m >= p["cargo_kg"]; s = bool(t["lifts_off"]) and t["least_spare"] >= 25
        N["cargo"] += a; N["off"] += bool(t["lifts_off"]); N["spare"] += s; N["climb"] += c; N["all"] += a and s and c
    pay.sort(); return {k: v / n for k, v in N.items()}, (pay[n // 10], pay[n // 2], pay[9 * n // 10])


def evaluate(p, samples=300, fast=False):
    b, f, g, empty = quick(p); W, X = p["takeoff_kg"], p["cargo_kg"]; rows, notes, D = [], [], {}
    def row(area, what, value, target, ok, margin, trust): rows.append(dict(area=area, check=what, value=value, target=target, result="PASS" if ok else "MISS" if ok is not None else "UNKNOWN", margin=margin, confidence=trust))
    P, spread = chance(p, f, b, g, samples) if samples else ({}, None); pc = lambda k: f"{P[k]:.0%} of mixes pass" if P else "one run"
    # Weight and range
    z = empty + p["people_kg"] + X; need_f = fuel(p, f, b, p["range_nm"], z); tow = z + need_f; m600 = most_cargo(p, f, b, empty, p["range_nm"]); far = longest_trip(p, f, b, empty, X)
    row("Weight", f"Takeoff weight for {X:,} kg over {p['range_nm']} nm", f"{tow:,.0f} kg", f"{W:,} kg or less", tow <= W, f"{W - tow:+,.0f} kg", pc("cargo") + "; low")
    row("Range", f"Longest trip with {X:,} kg and full reserves", "none" if far is None else f"{far:.0f} nm", f"{p['range_nm']} nm", far is not None and far >= p["range_nm"], "cannot carry it" if far is None else f"{far - p['range_nm']:+.0f} nm", "low")
    row("Cargo", f"Most cargo over {p['range_nm']} nm", f"{m600:,.0f} kg", f"{X:,} kg", m600 >= X, f"{m600 - X:+,.0f} kg", f"80% range {spread[0]:,.0f} to {spread[2]:,.0f} kg" if spread else "low")
    row("Cargo", "Same trip at the heavy end of the weight range", f"{most_cargo(p, f, b, HEAVY(p, g), p['range_nm']):,.0f} kg", f"{X:,} kg", most_cargo(p, f, b, HEAVY(p, g), p["range_nm"]) >= X, "the threshold member 5 proposes", "low")
    if (X, p["range_nm"]) != (1000, 600): row("Cargo", "Original goal: most cargo over 600 nm (GOAL-4)", f"{most_cargo(p, f, b, empty, 600):,.0f} kg", "1,000 kg", most_cargo(p, f, b, empty, 600) >= 1000, f"{most_cargo(p, f, b, empty, 600) - 1000:+,.0f} kg", "low")
    row("Cargo", "Fuel for the trip fits the tanks", f"{need_f:,.0f} kg", f"{p['fuel_capacity_kg']:,} kg", need_f <= p["fuel_capacity_kg"], f"{p['fuel_capacity_kg'] - need_f:+,.0f} kg", "medium")
    # What fits
    I, R, fits, targets, geo = inside(p); bad = [x for x in fits if not x[3]]
    row("Layout", "People, load, wheels, engines and doors fit", f"{len(fits) - len(bad)} of {len(fits)} checks", "all", not bad, "; ".join(x[0] for x in bad) or "all fit", "medium")
    long, up = R["ramp_length_m"], R["hold_floor_above_keel_m"] + L.GROUND; steep = math.degrees(math.asin(min(1, up / long)))
    row("Layout", "Built-in ramp slope on the ground", f"{steep:.0f} deg, {long:.1f} m long" if up < long else f"too short: {long:.1f} m for a {up:.1f} m high floor", "15 deg", steep <= 15, f"a 15 deg ramp must be {up / math.sin(math.radians(15)):.1f} m long", "medium")
    for n, v, least, ok, why in targets:
        if n.startswith(("463L", "main tyre", "nose tyre", "spare degrees", "engine and")): row("Layout", n.replace("463L pallet with 1.2 m load", "Tallest load, " + p["load"]).replace("spare degrees before the 63 degree tip-over guide", "Spare degrees before tipping sideways, 63 deg guide"), f"{v:.2f}", f"{least:.2f}", ok, f"{v - least:+.2f}", "medium")
    # Balance, once with each member's positions
    st = stability(p, b, not fast); two = {w: balance(p, g, empty, I, R, w, need_f, st["neutral_pct"] - 10) for w in ("AP-001", "layout")}
    for w, (cases, tip, zone, place) in two.items():
        rear = tip; front = max(12, st["front_pct"] or 0); lo, hi = min(cases.values(), key=lambda c: c["pct"]), max(cases.values(), key=lambda c: c["pct"])
        name = lambda c: next(n for n, v in cases.items() if v is c); ok = lo["pct"] >= front and hi["pct"] <= rear
        heavy = [n for n, c in cases.items() if c["kg"] > W + 1]
        row("Balance", f"Every loading inside the limits, {w} positions", f"{lo['pct']:.1f} to {hi['pct']:.1f}% chord", f"{front:.0f} to {rear:.0f}%", ok, f"front {lo['pct'] - front:+.1f} ({name(lo)}), rear {rear - hi['pct']:+.1f} ({name(hi)})", "low: positions good to about 4 points")
        D["balance " + w] = dict(loadings={n: dict(kg=round(c["kg"]), pct=round(c["pct"], 1), x=round(c["x"], 2)) for n, c in cases.items()}, over_weight_limit=heavy, tip_limit_pct=round(tip, 1), load_centre_m=round(place, 2), load_centre_may_lie_between_m=[round(zone(front), 2), round(zone(rear), 2)])
        if heavy: notes.append(f"{w} positions: over the weight limit in {', '.join(heavy)}")
    row("Stability", "Rear balance point ahead of the neutral point", f"{st['neutral_pct'] - max(c['pct'] for t in two.values() for c in t[0].values()):.0f}% chord", "10% or more", st["neutral_pct"] - 10 >= max(c["pct"] for t in two.values() for c in t[0].values()), f"{st['neutral_pct'] - 10 - max(c['pct'] for t in two.values() for c in t[0].values()):+.0f} points", "medium: AVL plus a recalled hull formula")
    row("Stability", "Points straight into the wind (yaw)", f"{st['yaw']:.3f} per rad", "above 0.05 (est)", st["yaw"] > .05, f"{st['yaw'] - .05:+.3f}", "low")
    row("Engine out", f"Rudder needed at {st['at_kt']:.0f} kt, propeller feathered / not", f"{st['rudder_deg']:.0f} / {st['rudder_windmill_deg']:.0f} deg", "20 deg of 25", st["rudder_windmill_deg"] <= 20, f"{20 - st['rudder_windmill_deg']:+.0f} deg", "medium")
    c1, c2 = climb_one_engine(p, f, b), climb_one_engine(p, f, b, .82)
    row("Engine out", "Climb on one engine, 15 C at sea level (AC-4)", f"{c1:.1f}% ({c2:.1f}% with a better propeller)", "2.0%", c1 >= 2, f"{c1 - 2:+.1f} points", pc("climb") + "; hot day not run")
    # Water at rest
    F = Float(b, 70, 90) if fast else Float(b); case = two["layout"][0]["cargo in place, trip fuel"]; xg, zg = case["x"], case["z"]; rest = F.balance(W, xg, zg); hinge = R["ramp_hinge_x_m"]; V = F.at(99, 0, 0)[0]
    water = lambda q, x: q["level"] + (x - xg) * q["tan"]; keel = L.hull_at(hinge, b)[0]; door = geo["door_x"]; high = p["rear_opening"] == "above the floor"; cutz = R["hold_floor_above_keel_m"] + p["sill_lip_m"] if high else keel; sill = cutz - water(rest, hinge)
    row("Floating", "Reserve buoyancy (AC-5)", f"{100 * (V / (W / 1000) - 1):.0f}%", "80%", V / (W / 1000) >= 1.8, f"{100 * (V / (W / 1000) - 1.8):+.0f} points", "high for this shape"); D["rest_deg"] = rest["deg"]
    row("Floating", "Deepest point in fresh water, and rest angle", f"{rest['level']:.2f} m at the balance point, {rest['deg']:+.1f} deg", "none set", None, "", "medium")
    row("Floating", "Lowest edge of the rear opening above still water", f"{sill:.2f} m (if it floated level: {cutz - R['draft_m']:.2f})", "0.30 m", sill >= .30, f"{sill - .30:+.2f} m", "medium")
    row("Floating", "Hold floor at the inner door above still water", f"{R['hold_floor_above_keel_m'] - water(rest, door):.2f} m", "0.15 m", R["hold_floor_above_keel_m"] - water(rest, door) >= .15, f"{R['hold_floor_above_keel_m'] - water(rest, door) - .15:+.2f} m", "medium")
    fl = tip_float(p, b, rest, W, xg); row("Floating", "Side float strength against tipping", f"{fl['ratio']:.1f} times" if fl["ratio"] < 90 else "hull alone is stable", "1.5 (recalled)", fl["ratio"] >= 1.5, f"{fl['ratio'] - 1.5:+.1f}" if fl["ratio"] < 90 else "", "low")
    # Two flooded spaces
    solid = R["watertight_bulkheads_x_m"]; floor = R["hold_floor_above_keel_m"]; end = C.AFT[-1][0] * b; ed = [0] + solid + [end]; cells = {}
    for i, (q, r_) in enumerate(zip(ed, ed[1:])): cells["ramp space" if r_ == end else f"space {i + 1}"] = (q, r_, 0, floor if q >= solid[1] - 1e-6 and r_ <= hinge + .01 else 99)
    names = list(cells); cells["hold"] = (solid[1], hinge, floor, 99); hatch = I["roof_hatch"]["box"]; hx = (hatch[0] + hatch[1]) / 2; fall = {}
    for a, c in list(zip(names, names[1:])) + [("hold", n) for n in names[1:]]:
        q = F.balance(W, xg, zg, (cells[a], cells[c]))
        if q is None: fall[f"{a} + {c}"] = None; continue
        tf = tip_float(p, b, q, W, xg); dry = lambda z_, x: z_ - water(q, x)
        fall[f"{a} + {c}"] = dict(deg=round(q["deg"], 1), hatch_m=round(dry(hatch[5], hx), 2), inner_door_m=round(dry(floor, door), 2), front_wall_of_hold_m=round(dry(floor, solid[1]), 2), float_ratio=round(tf["ratio"], 1))
        if fast: break
    sunk = [k for k, v in fall.items() if v is None]; alive = {k: v for k, v in fall.items() if v}
    worst = min(alive, key=lambda k: alive[k]["hatch_m"]) if alive else None; roll = min(alive, key=lambda k: alive[k]["float_ratio"]) if alive else None
    row("Flooding", "Two neighbouring spaces flooded: finds a floating position", f"{len(alive)} of {len(fall)} pairs", "all", not sunk, "fails: " + ", ".join(sunk) if sunk else f"worst angle {max(alive.values(), key=lambda v: abs(v['deg']))['deg']:+.0f} deg", "medium: calm water, sealed doors")
    if worst: row("Flooding", "Roof hatch stays dry (AC-14)", f"{alive[worst]['hatch_m']:.2f} m in pairs that float", "0.30 m", not sunk and alive[worst]["hatch_m"] >= .3, f"{alive[worst]['hatch_m'] - .3:+.2f} m ({worst})", "medium")
    if roll: row("Flooding", "Side float still holds it upright", f"{alive[roll]['float_ratio']:.1f} times" if alive[roll]["float_ratio"] < 90 else "yes", "1.0", alive[roll]["float_ratio"] >= 1, roll, "low")
    # Takeoff
    t = takeoff(p, f, b)
    row("Takeoff", "Spare thrust at the hump (P9)", f"{t.get('hump_spare', float('nan')):.0f}%", "25%", t.get("hump_spare", 0) >= 25, f"{t.get('hump_spare', 0) - 25:+.0f} points", "medium: one tank-tested hull")
    row("Takeoff", "Spare thrust all the way to liftoff", f"{t.get('least_spare', 0):.0f}% near {t.get('least_at_kt', 0):.0f} kt", "25%", t.get("least_spare", 0) >= 25, f"{t.get('least_spare', 0) - 25:+.0f} points", pc("spare"))
    row("Takeoff", "Leaves calm water", f"{t['run_m']:.0f} m, {t['time_s']:.0f} s" if t["lifts_off"] else "no", "yes", bool(t["lifts_off"]), f"liftoff {t['liftoff_kt']:.0f} kt", pc("off"))
    mach = math.hypot(math.pi * p["propeller_m"] * p["propeller_rpm"] / 60, t["liftoff_kt"] * KT) / 340.3
    row("Takeoff", "Propeller tip speed at liftoff", f"Mach {mach:.2f}", "0.80 (est)", mach <= .80, f"{.80 - mach:+.2f}", "high for this diameter and rpm")
    tip = C.ENGINE_Z * b - p["propeller_m"] / 2 - water(rest, C.PROP_X * b); row("Takeoff", "Propeller tip above still water", f"{tip:.2f} m", "0.46 m", tip >= .457, f"{tip - .457:+.2f} m", "medium; spray unknown")
    # Electrical
    e = EL.solve(); amps = e["generator"]["amps_needed_with_growth"]; room = .8 * p["generator_a"]
    row("Electrical", "One generator carries night flight in ice", f"{amps} A", f"{room:.0f} A", amps <= room, f"{room - amps:+.0f} A", "low: 6% of watts have data")
    lowb = round(EL.minutes_on_battery(EL.loads(), ["main A", "main B"] + ["main A"] * p["extra_batteries"], 5, EL.GROWTH)); row("Electrical", "Batteries run essentials for 2 h, loads 25% higher", f"{lowb} min", "120 min", lowb >= 120, f"{lowb - 120:+d} min", "low: 25% of watts have data")
    for w in ("Spray, waves and bouncing on the water", "Flutter of the whole aircraft", "Structure of hull, wing and joints at this weight", "Icing, noise, stall and spin"): row("Not run", w, "", "", None, "no whole-aircraft calculation yet", "none")
    D.update(name=p["name"], drag_area_m2=round(f, 2), empty_kg=round(empty), empty_share_pct=round(100 * empty / W, 1), groups_kg={k: round(v) for k, v in g.items()}, trip_fuel_with_reserves_kg=round(need_f), chance=P, flooding=fall, stability={k: round(v, 3) for k, v in st.items() if v is not None},
             float_volume_m3=round(fl["volume_m3"], 2), roll_stiffness_at_rest_m=round(rest["gm"], 2), hull=dict(zip(("skin_m2", "width_m", "depth_m"), (round(v, 2) for v in hull_size(b)))), layout_targets_missed=[f"{n}: {v:.2f}, target {least:.2f}" for n, v, least, ok, _ in targets if not ok],
             hold=dict(length_m=round(R["hold_length_m"], 2), clear_width_m=round(R["hold_clear_width_m"], 2), standing_room_m=round(R["headroom_under_wing_m"], 2), tallest_load_through_ramp_m={k: v for k, v in R["rear_opening_tallest_load_m"].items()}))
    return rows, D, notes


def mission_table(p):
    """Cargo by distance at the light, best and heavy ends of AP-001's weight range, and the takeoff weight that would do the full mission."""
    b, f, g, e = quick(p); W = p["takeoff_kg"]; mix = weight_mixes(p, g); R = (50, 100, 200, 300, 400, 600)
    out = {n: dict(empty_kg=round(x), cargo_kg=[round(most_cargo(p, f, b, x, m)) for m in R], range_with_1000kg_nm=longest_trip(p, f, b, x, 1000)) for n, x in (("light end", mix[2000]), ("best estimate", e), ("heavy end", mix[18000]))}
    grow = None
    for w in range(7000, 16000, 100):                                   # bigger weight limit, same shape, engine fixed at 1,268 kW
        q = {**p, "takeoff_kg": w, "engine": "PT6A-67F"}; bb, ff, gg, ee = quick(q)
        if most_cargo(q, ff, bb, ee, 600) >= 1000: grow = w; break
    need = 8000.
    for _ in range(30): need = W - p["people_kg"] - 1000 - fuel(p, f, b, 600, need + p["people_kg"] + 1000)
    set_shape(p); return dict(distances_nm=R, **out, takeoff_weight_for_1000kg_600nm=grow, empty_weight_needed_for_1000kg_600nm=round(need))


def show_missions(m):
    print("\nCARGO IN KG BY DISTANCE\n  " + f"{'':16}{'empty kg':>10}" + "".join(f"{n:>7} nm" for n in m["distances_nm"]))
    for n in ("light end", "best estimate", "heavy end"): print(f"  {n:16}{m[n]['empty_kg']:>10,}" + "".join(f"{v:>10,}" for v in m[n]["cargo_kg"]))
    print(f"  1,000 kg over 600 nm needs an empty weight of {m['empty_weight_needed_for_1000kg_600nm']:,} kg, or this shape at a takeoff weight of about {m['takeoff_weight_for_1000kg_600nm']} kg with 1,268 kW engines")


def disagreements(p):
    """Same question, two members' inputs, both answers."""
    out = []; b, f, g, e = quick(p)
    for d, who in ((3.32, "concept, used by AP-001 to AP-003"), (3.0, "member 2's lighter option"), (2.69, "member 1, sold for this engine")):
        t = takeoff({**p, "propeller_m": d}, f, b); q = {**p, "propeller_m": d}
        out.append(("Propeller size", f"{d} m ({who})", f"least spare thrust {t['least_spare']:.0f}%, climb on one engine {climb_one_engine(q, f, b):.1f}%, tip {math.pi * d * 1700 / 60:.0f} m/s"))
    I, R, *_ = inside(p); a2 = A1["loads"]
    out += [("Hold position", "member 2", f"{a2['hold_front_x']} to {a2['hold_back_x']} m from the nose"), ("Hold position", "member 1", f"{R['ramp_hinge_x_m'] - .2 - R['hold_length_m']:.2f} to {R['ramp_hinge_x_m'] - .2:.2f} m")]
    out += [("Rear balance limit", "member 2, tipping on the wheels", "27% chord"), ("Rear balance limit", "member 1, wheels placed for", "30%"), ("Rear balance limit", "member 3, stability only", "52%")]
    el = sum(v for k, v in g.items() if k == "electrical")
    out += [("Electrical weight", "member 2, formula", f"{el:.0f} kg"), ("Electrical weight", "member 4, parts found so far", "136 kg (generators 28, batteries 70.5, main copper 37)")]
    out += [("Engine-out climb", "earlier red team, 80% propeller assumed [their figure: 660 kW needed]", "passes at 783 kW"), ("Engine-out climb", "this script, member 3's propeller estimate", f"{climb_one_engine(p, f, b):.1f}% against 2%")]
    for k, who in ((.70, "takeoff.py"), (.74, "stability.py")): out.append(("Propeller quality near 74 kt", who, f"{k:.2f}, giving {T.thrust_2(38, 1050, 3.32, k, RHO0) / 1000:.1f} kN from both"))
    return out


def self_check():
    """Repeat the members' published numbers with this file's own code. Stops if one has drifted."""
    p = load(); b, f, g, e = quick(p); r1 = json.load(open(ROOT / "analysis/AP-001_empty-weight/results/sea_duck.json")); r2 = json.load(open(ROOT / "analysis/AP-002_hull-and-takeoff/result.json")); r3 = json.load(open(ROOT / "analysis/AP-003_stability-and-loads/stability.json"))
    t = takeoff(p, f, b); s = stability(p, b); h = stability(p, b, False); F = Float(b)
    lev = lambda kg: next(d for d in np.arange(.3, 2, .002) if F.at(d, 0, 0)[0] >= kg / 1000)
    ch = [("empty weight, kg", e, r1["empty_central"], 1.0), ("cargo at 600 nm, kg", most_cargo(p, f, b, e, 600), r1["payload_kg"]["central"][4], 15), ("takeoff run, m", t["run_m"], r2["base"]["run_m"], 15), ("spare thrust at hump, %", t["hump_spare"], r2["base"]["spare_thrust_at_hump_pct"], 1),
          ("neutral point, % chord", s["neutral_pct"], r3["neutral_point"]["with_hull_pct_chord"], .3), ("rudder, one engine stopped, deg", s["rudder_deg"], r3["one_engine_stopped"]["1.1 x stall, takeoff flap"]["rudder_deg_wings_level"], .3),
          ("hull skin, m2 (scaled to match)", hull_size(b)[0], 128.8, .1), ("level draft, m", lev(8618), C.still_water_draft(b, 8.618), .01), ("hull volume, m3", F.at(99, 0, 0)[0], L.slices(0, C.AFT[-1][0] * b, 0, 1e3, b), .3), ("quick stability estimate, % chord", h["neutral_pct"], s["neutral_pct"], 2)]
    # Floating at an angle: a plain box has a textbook answer, and the hull's level centre of buoyancy can be summed another way.
    B = Float.__new__(Float); B.dx, B.dz = .05, .02; B.x, B.z = ((np.arange(200) + .5) * k for k in (B.dx, B.dz)); B.h = np.full((200, 200), 1.5); q = B.balance(30000, 5.3, 1.5)
    wl = C.still_water_draft(b, 8.618); xs = np.linspace(0, C.AFT[-1][0] * b, 61); v = [L.slices(i, j, 0, wl, b, 4, 40) for i, j in zip(xs, xs[1:])]; lcb = sum(k * (i + j) / 2 for k, i, j in zip(v, xs, xs[1:])) / sum(v)
    ch += [("box 10 x 3 m, off-centre load, deg", q["deg"], math.degrees(math.atan(.3 / (.5 + 1000 * 3 / 12 / 30 - 1.5))), .05), ("centre of buoyancy level, m", F.at(wl, 0, 0)[1], lcb, .05)]
    bad = 0
    for n, a, c, tol in ch: ok = abs(a - c) <= tol; bad += not ok; print(f"  {'ok  ' if ok else 'FAIL'} {n:36}{a:10.2f}  compared with {c:10.2f}  (allowed {tol})")
    sys.exit(bool(bad))


def show(rows, D, notes):
    """Print the table. A PASS means the sum came out right, not that the aircraft is safe."""
    n = lambda r: sum(x["result"] == r for x in rows)
    print(f"\n{D['name']}\nEmpty {D['empty_kg']:,} kg ({D['empty_share_pct']}% of takeoff weight), drag area {D['drag_area_m2']} m2, hull {D['hull']['width_m']} m wide and {D['hull']['depth_m']} m deep\n")
    last = ""
    for r in rows:
        if r["area"] != last: print(r["area"].upper()); last = r["area"]
        print(f"  {r['result']:8}{r['check']:62}{r['value']:46}target {r['target']}\n{'':10}margin: {r['margin'] or '-'} | confidence: {r['confidence']}")
    print(f"\n{n('PASS')} pass, {n('MISS')} miss, {n('UNKNOWN')} unknown" + "".join(f"\nNote: {x}" for x in notes))


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("params", nargs="?"); a.add_argument("--self-check", action="store_true"); a.add_argument("--samples", type=int, default=300)
    o = a.parse_args()
    if o.self_check: self_check()
    path = o.params and (pathlib.Path(o.params) if pathlib.Path(o.params).exists() else HERE / o.params); p = load(path); rows, D, notes = evaluate(p, o.samples); show(rows, D, notes); D["missions"] = mission_table(p); show_missions(D["missions"])
    if not path:
        print("\nWHERE MEMBERS DISAGREE"); dis = disagreements(p); [print(f"  {q:30}{w:62}{v}") for q, w, v in dis]; D["disagreements"] = dis
    out = HERE / "results" / f"{path.stem if path else 'concept'}.json"; out.write_text(json.dumps(dict(status="estimate, not approved for any use", checks=rows, details=D, notes=notes), indent=1, default=float) + "\n")
