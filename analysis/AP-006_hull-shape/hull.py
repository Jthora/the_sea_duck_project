"""AP-006: hulls drawn from the inside out. How small and smooth can the skin be around real cargo?

    source tools/setup/activate.sh
    python analysis/AP-006_hull-shape/hull.py             every saved hull compared, about 10 s
    python analysis/AP-006_hull-shape/hull.py --test      the weight and drag methods tried on real hulls, 1 s
    python analysis/AP-006_hull-shape/hull.py --search    draw the hulls again, about 1 minute each

Metres, kilograms, x from the nose, z above the keel at the step. "est" marks our own estimate.
A hull is a list of stations in the same order as models/concept/concept.py:
x, keel z, chine y, chine z, shoulder y, shoulder z, top z.
Screening only. Nothing here is approved for building or flying.
"""
import argparse, json, math, pathlib, sys
import numpy as np
from scipy.interpolate import PchipInterpolator
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "models/concept"), str(ROOT / "analysis/AP-001_empty-weight")]
KG, NU, V = 8618, 1.86e-5, 130 * .514444       # takeoff kg; air viscosity m2/s near 3,000 m (est); cruise m/s
SKIN, BEAM = .10, .12                          # frame and skin depth, floor beam depth: est, same as models/layout
NOSE_K, LONG_K = 8618 / 1000 / .0810, 8618 / 1000 / .0268     # least beam x forebody^2 and beam x (bow to sternpost)^2, m3: NACA's hull family, TN 1686 fig. 1 at 75,000 lb (TN 1570)


# ------------------------------------------------------------------ geometry
def grid(rows, nx=60, nz=60):
    """Half widths on an x-z grid."""
    r = np.array(rows, float); x = np.linspace(r[0, 0], r[-1, 0], nx + 1); x = (x[1:] + x[:-1]) / 2
    k, cy, cz, sy, sz, t = (np.interp(x, r[:, 0], r[:, i])[:, None] for i in range(1, 7)); top = r[:, 6].max()
    z = (np.arange(nz) + .5) * top / nz; Z = z[None, :]
    h = np.where(Z < cz, cy * (Z - k) / np.maximum(cz - k, 1e-6), np.where(Z < sz, cy + (sy - cy) * (Z - cz) / np.maximum(sz - cz, 1e-6),
                 sy * np.maximum(1 - ((Z - sz) / np.maximum(t - sz, 1e-6)) ** 2, 0) ** (1 / 2.6)))
    return x, z, np.where((Z > k) & (Z < t), h, 0)


def half(rows, x, z):
    r = rows if isinstance(rows, np.ndarray) else np.array(rows, float); k, cy, cz, sy, sz, t = (np.interp(x, r[:, 0], r[:, i]) for i in range(1, 7))
    if z <= k or z >= t: return 0.
    if z < cz: return cy * (z - k) / (cz - k)
    if z < sz: return cy + (sy - cy) * (z - cz) / (sz - cz)
    return sy * (1 - ((z - sz) / (t - sz)) ** 2) ** (1 / 2.6)


U = np.linspace(0, 1, 40)
def girth(r):
    """Half girth of one station, split at the chine: bottom, side and roof."""
    x, k, cy, cz, sy, sz, t = r; y, z = sy * (1 - U ** 2) ** (1 / 2.6), sz + (t - sz) * U
    return math.hypot(cy, cz - k), math.hypot(sy - cy, sz - cz) + np.hypot(np.diff(y), np.diff(z)).sum(), (cy * (cz - k) + (cy + sy) * (sz - cz)) + 2 * -np.trapezoid(z - sz, y)


def measure(rows):
    """Skin, bottom skin, biggest cross-section, volume, length, width, depth. Slopes along the hull are included."""
    r = np.array(rows, float); g = np.array([girth(q) for q in r]); dx = np.diff(r[:, 0])
    w = 2 * g[:, 0] + 2 * g[:, 1]; slope = np.hypot(1, np.abs(np.diff(g[:, 2])) / np.maximum(dx, 1e-9) / np.maximum((w[1:] + w[:-1]) / 2, 1e-6)); slope[dx < 1e-6] = 0
    s = lambda q: float(((q[1:] + q[:-1]) / 2 * dx * slope).sum())
    return dict(skin=s(w), bottom=s(2 * g[:, 0]), front=float(g[:, 2].max()), volume=float(((g[1:, 2] + g[:-1, 2]) / 2 * dx).sum()), length=r[-1, 0], width=2 * r[:, 4].max(), beam=2 * r[:, 2].max(), depth=r[:, 6].max() - r[:, 1].min())


def skin_centre(rows):
    r = np.array(rows, float); g = np.array([sum(girth(q)[:2]) for q in r]); a = (g[1:] + g[:-1]) / 2 * np.diff(r[:, 0]); return float((a * (r[1:, 0] + r[:-1, 0]) / 2).sum() / a.sum())


def wing_place(R, hip, hold_mid):
    """Wing quarter-chord position that puts the empty aircraft at 27% chord. Group weights and arms are AP-001's, on AP-005's best candidate:
    4,065 kg sits 0.91 m behind the quarter chord, 847 kg sits 0.85 m behind the pilots' hips, cargo floor 240 kg, skin 10.8 kg/m2."""
    g = [(847, hip + .85), (10.8 * SKIN_AREA(R), skin_centre(R)), (240, hold_mid + .8)]; M = 4065 + sum(m for m, _ in g)
    return (4065 * .91 + sum(m * x for m, x in g) - M * .05) / (M - 4065)


SKIN_AREA = lambda R: measure(R)["skin"]
def afloat(rows, tan, zg=2.4, kg=KG, G=None):
    """Water level at x = 0 for a fixed tail-down slope, and where the balance point must be for that to be the rest angle."""
    x, z, h = G or grid(rows, 44, 44); dx, dz = x[1] - x[0], z[1] - z[0]; lo, hi = -2., 4.
    for _ in range(22):
        m = (lo + hi) / 2; wet = np.clip((m + x[:, None] * tan - (z - dz / 2)) / dz, 0, 1); v = 2 * h * wet * dx * dz
        lo, hi = (m, hi) if v.sum() < kg / 1000 else (lo, m)
    V_ = v.sum(); xb, zb = (v.sum(1) * x).sum() / V_, (v.sum(0) * z).sum() / V_
    return lo, xb - (zg - zb) * tan


# ------------------------------------------------------------------ drag
def friction(length, v=V, nu=NU): return .455 / math.log10(v * length / nu) ** 2.58
def shape(f): return 1 + 1.5 / f ** 1.5 + 7 / f ** 3                 # Hoerner's body form factor, recalled
EXTRA = .277                                                         # fitted to NACA TN 1686 figure 6, see --test
def drag(m, rough=1.2, extra=EXTRA):
    """Hull drag area, m2: skin friction, plus the shape and step drag NACA measured on hulls, which falls with slimness."""
    f = m["length"] / math.sqrt(4 * m["front"] / math.pi)
    return friction(m["length"]) * rough * m["skin"] * shape(f) + extra * m["front"] / f


# ------------------------------------------------------------------ weight, two ways
def pressure(knots, deadrise): return .00213 * knots ** 2 / math.tan(math.radians(deadrise)) * 6894.76      # 14 CFR 25.533, keel, K2 = 1, Pa
def plate(p, gap, yield_=290e6): return gap * math.sqrt(p / (2 * yield_))                                  # flat plate between stringers, clamped, yield

def weight_parts(m, knots=67, deadrise=20):
    """PBY-5A hull list (data/group-weights.csv), each line scaled by what drives it. PBY sizes below."""
    P = dict(bottom=36., side=99.6, front=6.9, length=20.08, beam=3.11, kt=64, dead=21)                    # est from length, width and depth
    p = math.sqrt(pressure(knots, deadrise) / pressure(P["kt"], P["dead"])); s = m["skin"] - m["bottom"]; A, B = s / P["side"], m["bottom"] / P["bottom"]; w = m["width"] / P["beam"]
    g = {"bottom plating": 151.0 * B * p, "side and deck plating": 187.4 * A, "bottom stringers": 78 * B * p, "deck stringers": 72.5 * A,
         "watertight walls": 142.5 * m["front"] / P["front"], "other walls and frames": (112.4 + 127.4) * (A * P["side"] + B * P["bottom"]) / 135.6 * w ** .5,
         "keel, chine, step": (23.8 + 28.6 + 14.1 + 4.6) * m["length"] / P["length"], "paint, rivets": 54.8 * m["skin"] / 135.6,
         "wheel wells and nose door": 168.3 * .6, "doors, hatches, windows": 59.5}                         # wells: est 0.6 for smaller wheels
    # The published list leaves 399 kg unnamed, and its 85.6 kg of flooring is in our cargo floor group.
    return sum(g.values()) * (1 + 399.2 / 1311.0), g


def weight_formula(m):
    """AP-001's hull group and cargo floor group for this shape."""
    from weights_v1 import calibrate; from weights_v2 import predict
    a = json.load(open(ROOT / "analysis/AP-001_empty-weight/inputs/sea_duck.json"))["aircraft"]
    g = predict({**a, "body_width_m": m["width"], "body_depth_m": m["depth"], "body_wet_m2": m["skin"], "body_length_m": m["length"]}, calibrate()[0])
    return g["body"], g["cargo_body"]


# ------------------------------------------------------------------ drawing a hull around its contents
CARGO = {"three Euro pallets": dict(long=2.4, half=.60, high=1.344), "463L pallet": dict(long=2.743, half=1.118, high=1.26)}   # 1.2 m load on the pallet
HOLD, SIDE, STAND = 4.70, .85, 1.70            # hold length; half width for stretchers both sides of a 0.5 m aisle; standing room
def make(q, o):
    """Stations from the search variables."""
    nose, bc, bs, step, post, hinge, tail, floor, zs, hold, rest = q; roof = floor + o["stand"] + SKIN; dead = math.tan(math.radians(20)); zn = floor + .25
    bow = lambda u, m, n: (1 - (1 - np.clip(u, 0, 1)) ** m) ** (1 / n); fx = np.concatenate([nose * np.linspace(0, 1, 15) ** 1.8, np.linspace(nose, step, 5)[1:]]); rows = []
    for x in fx:
        u = x / nose; k = zn * (1 - min(u, 1)) ** 3.2; cy = bc * bow(u, 2.2, 1.9); rise = cy * dead * (1 + 1.6 * (1 - min(u, 1)) ** 1.5); sy = max(bs * bow(u, 2.2, 1.9), cy)
        cz = min(k + rise, zn + .05 * (1 - u) if u < 1 else 9); t = zn + .03 + (roof - zn - .03) * bow(u * 1.15, 1.9, 1.35); s = cz + (zs - cz) * min(1, bow(u, 2, 1.5)) if u < 1 else zs
        rows.append((x, k, cy + .01, cz + .005, sy + .012, min(max(s, cz + .01), t - .02), t))
    h = .085 * 2 * bc; rise = math.tan(math.radians(6)); kp = h + (post - step) * rise; ax = sorted({round(float(v), 3) for v in np.r_[np.linspace(step + .001, post, 7), hinge, np.linspace(max(hinge, post), tail, 6)]}); aft = []
    if o["stern"] == "ramp":                   # the bottom sweeps up behind the sternpost, and the rear part of it is the ramp
        cut = lambda x: floor - .02 + (x - hinge) * (zs + .02 - floor) / (tail - hinge); keel = lambda x: h + (x - step) * rise if x <= post else np.interp(x, [post, max(hinge, post + .01), tail], [kp, floor - .05, zs - .05])
        top = lambda x: np.interp(x, [step, hinge, tail], [roof, roof, zs + .40])
    else:                                      # low stern deck: the bottom stays down for buoyancy, the roof comes down, and the cover above the deck lifts
        keel = lambda x: h + (x - step) * rise if x <= post else np.interp(x, [post, tail], [kp, floor - .15]); top = lambda x: roof if x <= hinge else roof - (roof - floor - .30) * ((x - hinge) / (tail - hinge)) ** 1.25
    for x in ax:
        u = np.clip((x - hinge) / (tail - hinge), 0, 1); v = np.clip((x - step) / (tail - step), 0, 1); w = o["end"]; cy = bc * (1 - .25 * v ** 2) if o["stern"] != "ramp" else bc + (min(w, bc) - bc) * u
        sy = bs + (w - bs) * u ** 1.6; k = float(keel(x)); t = float(top(x)); flat = 1 - .75 * max(0, (x - post) / (tail - post)) if tail > post else 1
        cz = k + cy * dead * flat; s = max(min(zs, t - .06 - .35 * (t - floor) * u), cz + .02); t = max(t, s + .03); aft.append((x, k, cy, cz, max(sy, cy), s, t))
    return rows + [tuple(map(float, r)) for r in aft]


def place(q, o, R):
    """Where people, load, wheels and water end up. Returns gaps in metres that must all be zero or more."""
    nose, bc, bs, step, post, hinge, tail, floor, zs, hold, rest = q; TAN = math.tan(math.radians(rest)); H = lambda x, z: half(R, x, z) - SKIN; load = CARGO[o["load"]]
    lev, cg = afloat(R, TAN); water = lambda x: lev + x * TAN; end = hinge - .20; h0 = end - hold; hip = h0 - .56; qc = wing_place(R, hip, (h0 + end) / 2); cf = floor + .12; wheel = cg + .10 + 2.65 * math.tan(math.radians(15))
    box = lambda x0, x1, y, z0, z1: min(H(x, z) for x in np.linspace(x0, x1, 5) for z in (z0, z1 + SKIN)) - y
    keel = lambda x: np.interp(x, R[:, 0], R[:, 1]); bottom = lambda x, y: keel(x) + (np.interp(x, R[:, 0], R[:, 3]) - keel(x)) * min(1, y / np.interp(x, R[:, 0], R[:, 2])); wide = load["half"] + .10
    need = {"spray: beam x forebody squared": (2 * bc * step ** 2 - NOSE_K) / 40, "water drag: beam x length squared": (2 * bc * post ** 2 - LONG_K) / 60, "step 0.15 to 0.9 m behind the balance point": min(step - cg - .15, cg + .9 - step),
            "pilot heads": box(hip - .15, hip + .15, .57, cf + 1.09, cf + 1.34), "pilot shoulders": box(hip - .15, hip + .15, .71, cf + .8, cf + 1.1), "pilot feet": box(hip - 1., hip - .7, .57, cf, cf + .3),
            "nose wheel folded": min(half(R, hip - .9 + s, floor - .50) for s in (-.28, .28)) - .10 - SKIN, "nose wheel above the keel": floor - .80 - SKIN - keel(hip - 1.18),
            "hold sides for stretchers": box(h0, end, max(o["side"], load["half"] + .05), floor, floor + 1.30), "standing room": box(h0, end, .25, floor, floor + o["stand"] - .02),
            "wheels beside the load": min(half(R, x, z) for x in (wheel - .38, wheel + .38) for z in (floor - .03, floor + .77)) - (load["half"] + .05 + .10 + .221 + .03), "wheel ahead of the rear door": end - wheel - .38,
            "load centre can sit 0.3 m behind the balance point": end - .10 - load["long"] / 2 - cg - .3, "load centre can sit at the balance point": cg - h0 - load["long"] / 2,
            "floor 0.15 m above water": floor - max(water(h0), water(end)) - .15, "opening 0.30 m above water": floor + .10 - water(max(hinge, tail if o["stern"] == "deck" else 0)) - .33, "wing sits where it balances": .10 - abs(qc - .10 - cg), "floor beams above the bottom": min(floor - BEAM - bottom(x, wide) for x in (h0, end)),
            "side door in the side wall": zs + .10 - floor - 1.22}
    if o["stern"] == "ramp": need.update({"upsweep 25 degrees or less": (math.radians(25) - math.atan((zs - floor) / (tail - hinge))) * 2, "ramp behind the sternpost": hinge - post, "opening wide enough": min(half(R, x, max(floor + .15, np.interp(x, R[:, 0], R[:, 3]))) for x in np.linspace(hinge, tail, 4)) - load["half"] - .10,
                                         "1.3 m tall load through the rear": np.interp(hinge + .6, R[:, 0], R[:, 6]) - floor - 1.40})
    elif o["stern"] == "deck": need.update({"roof falls 20 degrees or less": (math.radians(20) - math.atan((floor + o["stand"] - floor - .2) / (tail - hinge))) * 2, "cover hinge behind the wing and flaps, 1.3 m load passes": np.interp(cg + 2.4, R[:, 0], R[:, 6]) - floor - 1.40, "deck wide enough": min(half(R, x, floor - .03) for x in np.linspace(hinge, tail - .3, 4)) - load["half"] - .05, "tail behind the sternpost": tail - post - .5, "deck rail": .1})
    return need, dict(water=water, cg=cg, qc=qc, hold=(h0, end), hip=hip, cockpit_floor=cf, wheel_x=wheel, rest=rest, floor=floor, hinge=hinge, post=post, step=step, tail=tail)


BOUNDS = [(2.2, 7.0), (.60, 1.5), (.95, 1.75), (5.5, 9.5), (8., 15.), (7., 15.), (10., 18.), (.85, 1.6), (1.6, 3.2), (HOLD, 10.5), (1., 6.)]             # the last one is the resting angle, degrees tail-down
OPT = dict(load="three Euro pallets", side=SIDE, stand=STAND, stern="ramp", end=.80, narrow=None)
FAMILIES = {   # name: options. "narrow" limits the planing width, m. The first four are designs, the rest show what one feature costs
    "slim": dict(narrow=2.05), "narrow_bottom": dict(narrow=1.60, stern="deck", end=.62), "short_wide": dict(wide=2.80), "stern_deck": dict(stern="deck", end=.62),
    "deck_with_wide_pallet": dict(stern="deck", load="463L pallet", end=1.16), "deck_without_rear_door": dict(stern="deck", end=.12, plain=True),
    "deck_with_1.9m_room": dict(stern="deck", end=.62, stand=1.90), "deck_with_1.45m_room": dict(stern="deck", end=.62, stand=1.45),
    "contents_only": dict(stern="deck", end=.62, dry=True)}      # ignores the spray and water drag rules: the floor that no water aid can beat

START = dict(deck=[4.1, 1.01, 1.03, 7.57, 12.6, 8.55, 13.3, 1.33, 2.5, 4.75, 2.5], ramp=[4.1, 1.01, 1.03, 7.57, 12.6, 12.65, 15.4, 1.36, 2.5, 8.9, 5.])      # a first guess for the search
def cost(m, d): return 11 * m["skin"] + 500 * d        # est: 11 kg per m2 of skin (AP-001 concept), 500 kg of fuel per m2 of drag over 600 nm
def search(name, seed=2, rounds=220):
    from scipy.optimize import differential_evolution
    o = {**OPT, **FAMILIES[name]}; b = list(BOUNDS)
    if o["narrow"]: b[1] = (.6, o["narrow"] / 2)
    if o.get("wide"): b[1] = (o["wide"] / 2, 1.75); b[2] = (o["wide"] / 2, 1.75)
    if o["narrow"] == 1.60: b[2] = (1.05, 1.75)
    def f(q):
        if q[2] < q[1] or q[4] < q[3] + 1 or q[6] < max(q[4], q[5]) + .6 or q[0] > q[3] - .3: return 1e5 + 1e4 * (max(0, q[1] - q[2]) + max(0, q[3] + 1 - q[4]) + max(0, max(q[4], q[5]) + .6 - q[6]) + max(0, q[0] + .3 - q[3]))
        R = np.array(make(q, o)); need = place(q, o, R)[0]
        if o.get("plain"): need = {k: v for k, v in need.items() if not k.startswith(("deck", "cover"))}
        if o.get("dry"): need = {k: v for k, v in need.items() if not k.startswith(("spray", "water drag"))}
        m = measure(R); return cost(m, drag(m)) + 6000 * sum(max(0, .004 - v) for v in need.values())
    r = differential_evolution(f, b, popsize=12, maxiter=rounds, seed=seed, tol=1e-5, x0=[min(max(v, i + 1e-4), j - 1e-4) for v, (i, j) in zip(START[o["stern"]], b)], polish=False, init="sobol"); q = [round(float(v), 3) for v in r.x]
    return q, o


def redraw(n): q, o = search(n); return n, q, o


def outcome(rows, d=None):
    m = measure(rows); wf, floor = weight_formula(m); wp = weight_parts(m)[0]; return dict(**m, drag=drag(m), drag_ap005=.0045 * m["skin"], kg_formula=wf, kg_parts=wp, kg_floor=floor)


# ------------------------------------------------------------------ comparison
KNEEL, NOSE_UP = .20, .25                      # est: main legs drop the hull to 5 cm off the ground, nose leg pushes the bow up
def ramp(floor, x_sill, wheel, nose_wheel, keel=None):
    """Height of the loading sill above ground, standing and kneeling, and the ramp length for 15 degrees."""
    up = floor + .25; down = up - KNEEL - (KNEEL + NOSE_UP) / (wheel - nose_wheel) * (x_sill - wheel); L15 = math.sin(math.radians(15)); return up, down, up / L15, down / L15


def saved(name):
    z = json.load(open(HERE / "results" / f"shape_{name}.json")); q, o = z["variables"], z["options"]; R = np.array(make(q, o)); need, w = place(q, o, R); return R, need, w, o


def compare(names=("slim", "narrow_bottom", "short_wide", "stern_deck", "deck_with_wide_pallet", "deck_with_1.9m_room", "deck_without_rear_door", "contents_only")):
    import closure_run as B
    con, best = B.concept_rows()[0], B.best_rows()[0]; out = {}; head = ("skin", "bottom", "front", "volume", "length", "width", "beam", "depth", "drag", "drag_ap005", "kg_formula", "kg_parts", "kg_floor")
    for n, R in (("concept", con), ("best_candidate", best), *((n, saved(n)[0]) for n in names)): out[n] = {k: round(float(v), 2) for k, v in outcome(R).items()}
    for n, sill, wheel, nose, floor in (("concept", 10.30, 9.09, 2.40, 1.04), ("best_candidate", 11.75, 8.65, 1.80, 1.29)): out[n]["ramp"] = [round(v, 2) for v in ramp(floor, sill, wheel, nose)]     # AP-005 and layout.py results
    for n in names:
        R, need, w, o = saved(n); sill = w["tail"] if o["stern"] == "deck" else w["hinge"]
        out[n].update(floor=round(w["floor"], 2), rest_deg=w["rest"], water_at_balance_point=round(float(w["water"](w["cg"])), 2), sill_above_water=round(float(w["floor"] + .10 - w["water"](sill)), 2), balance_point=round(w["cg"], 2), wing_quarter_chord=round(w["qc"], 2), ramp=[round(v, 2) for v in ramp(w["floor"], sill, w["wheel_x"], w["hip"] - .7)],
                      track_needed=round(2 * 2.65 / math.tan(math.radians(63)) / .86, 2), step_height=round(.17 * w.get("beam", out[n]["beam"]) / 2, 2), tightest={k: round(float(v), 3) for k, v in sorted(need.items(), key=lambda i: i[1])[:4]})
    text = [f"{'hull':24}" + "".join(f"{h[:9]:>10}" for h in head)] + [f"{n:24}" + "".join(f"{r[h]:10.2f}" if r[h] < 100 else f"{r[h]:10.0f}" for h in head) for n, r in out.items()]
    text += ["", f"{'hull':24}{'floor m':>9}{'rest deg':>9}{'water m':>9}{'opening above water m':>22}{'sill up m':>10}{'kneeling m':>11}{'15 deg ramp m, standing / kneeling':>36}"] + [f"{n:24}{r.get('floor', 0):9.2f}{r.get('rest_deg', 0):9.1f}{r.get('water_at_balance_point', 0):9.2f}{r.get('sill_above_water', 0):22.2f}{r['ramp'][0]:10.2f}{r['ramp'][1]:11.2f}{r['ramp'][2]:18.1f} / {r['ramp'][3]:.1f}" for n, r in out.items() if n in names or n]
    c = out["concept"]; text += ["", "Against the concept: hull kg by formula, hull kg by parts, drag m2 by the NACA fit, drag m2 by skin alone"] + [f"{n:24}{r['kg_formula'] - c['kg_formula']:+8.0f}{r['kg_parts'] - c['kg_parts']:+8.0f}{r['drag'] - c['drag']:+8.2f}{r['drag_ap005'] - c['drag_ap005']:+8.2f}" for n, r in out.items() if n != "concept"]
    s = out["stern_deck"]; f = s["length"] / math.sqrt(4 * s["front"] / math.pi); text += ["", f"Friction-only limit for the stern_deck hull: {friction(s['length']) * 1.2 * s['skin'] * shape(f):.2f} m2, so {EXTRA * s['front'] / f:.2f} m2 is step and shape drag",
             f"Wind tunnel or pool models at 1/10 scale and 3.5 million Reynolds number: drag ratio stern_deck / concept = {model_ratio(out):.2f}; skin-only rate says {s['skin'] / c['skin']:.2f}"]
    c, x, gm, V_ = 2.5, 2.2, -1.25, KG / 1000; I = 2 * c * (x ** 3 - 1.04 ** 3) / 3; plan = 2 * c * (x - 1.04) * 1.0      # gm from AP-005 for stern_deck; sponsons 2.5 m long, out to 2.2 m from the centreline (est)
    sp_kg, sp_f = 2.1 * plan * 9 + 20, friction(c) * 1.2 * 1.3 * 2.1 * plan + .03; v = 13.4; foil = .5 * KG * 9.81 / (.5 * 1000 * v * v * .6)
    text += ["", "Add-ons tried on stern_deck (hand sums, est)", f"Side sponsons instead of tip floats: {sp_kg:.0f} kg and {sp_f:.2f} m2 against 136 kg of retracting floats; upright stiffness {gm:+.2f} becomes {gm + I / V_:+.2f} m while both touch the water",
             f"Hydrofoil carrying half the weight at the 26 kt hump: {foil:.1f} m2 of foil, 120 to 200 kg with legs. The hull it allows (contents_only) saves {s['kg_parts'] - out['contents_only']['kg_parts']:.0f} kg" if "contents_only" in out else ""]
    print("\n".join(text)); (HERE / "results/hulls.txt").write_text("\n".join(text) + "\n"); (HERE / "results/hulls.json").write_text(json.dumps(dict(status="estimate, not approved for any use", hulls=out), indent=1) + "\n"); return out


def model_ratio(out, re=3.5e6):
    d = []
    for n in ("stern_deck", "concept"):
        r = out[n]; f = r["length"] / math.sqrt(4 * r["front"] / math.pi); d.append(.455 / math.log10(re) ** 2.58 * r["skin"] * shape(f) + EXTRA * r["front"] / f)
    return d[0] / d[1]


def picture():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, closure_run as B
    hulls = [("Concept", B.concept_rows()[0], None), ("AP-005 best candidate", B.best_rows()[0], None)] + [(t, *saved(n)[::2]) for n, t in (("slim", "Slim, ramp in the upswept tail"), ("narrow_bottom", "Narrow bottom, wider body"), ("stern_deck", "Low stern deck, lifting cover"))]
    fig, ax = plt.subplots(len(hulls), 2, figsize=(11, 10.5), gridspec_kw=dict(width_ratios=(5, 1.3)), sharex="col", sharey=True); ink, blue = "#222222", "#0B5563"
    for (name, R, w), (a, c) in zip(hulls, ax):
        a.fill_between(R[:, 0], R[:, 1], R[:, 6], color="#E9EEF0"); [a.plot(R[:, 0], R[:, i], color=ink, lw=1.4 if i in (1, 6) else .6) for i in (1, 3, 5, 6)]; m = measure(R)
        if w:
            x = np.array([0, 17.]); a.plot(x, [w["water"](v) for v in x], color=blue, lw=1.2); a.text(16.9, w["water"](16.9) + .08, "water at rest", color=blue, ha="right", fontsize=8); h0, h1 = w["hold"]; a.plot([h0, h1, h1, h0, h0], [w["floor"], w["floor"], w["floor"] + 1.7, w["floor"] + 1.7, w["floor"]], color="#B4532A", lw=1); a.text((h0 + h1) / 2, w["floor"] + .8, "hold", color="#B4532A", ha="center", fontsize=8)
            if "deck" in name: a.plot([w["hinge"], w["tail"]], [w["floor"]] * 2, color="#B4532A", lw=1); a.text((w["hinge"] + w["tail"]) / 2, w["floor"] + .1, "deck under the cover", color="#B4532A", ha="center", fontsize=8)
        a.set_title(f"{name}: skin {m['skin']:.0f} m², hull drag area {drag(m):.2f} m² (calculated)", loc="left", fontsize=10); a.set_aspect("equal"); a.set_ylim(-.3, 4.2); a.set_ylabel("m")
        r = R[np.argmax([girth(q)[2] for q in R])]; k, cy, cz, sy, sz, t = r[1:]; y = np.r_[0, cy, sy, sy * (1 - U ** 2) ** (1 / 2.6)]; z = np.r_[k, cz, sz, sz + (t - sz) * U]; c.fill(np.r_[y, -y[::-1]], np.r_[z, z[::-1]], color="#E9EEF0"); c.plot(np.r_[y, -y[::-1]], np.r_[z, z[::-1]], color=ink, lw=1.4); c.set_aspect("equal"); c.set_xlim(-2, 2)
        for q in (a, c): q.spines[["top", "right"]].set_visible(False)
    ax[-1][0].set_xlabel("metres from the nose"); ax[-1][1].set_xlabel("widest section, m"); fig.tight_layout(); fig.savefig(HERE / "results/hulls.png", dpi=110)


# ------------------------------------------------------------------ tests on real hulls
NACA = [(6, 4540, 226, 110.19, .0054), (9, 4581, 182, 116.65, .0045), (12, 4554, 150, 121.78, .00405), (15, 4760, 130, 126.12, .00366)]    # L/b, skin in2, front in2, length in, drag / skin (read from figure 6)
def test():
    print("DRAG: four NACA hulls in a wind tunnel, hull alone (TN 1686). Same job, growing slimmer.\n  L/b  slimness  measured  skin-only rate  model B, frozen first  model C, fitted after")
    base = None; ks = []
    for lb, S, A, L, c in NACA:
        f = L / math.sqrt(4 * A / math.pi); re = 2.5e6 * L / 16.0; cf = .455 / math.log10(re) ** 2.58       # chord 16 in at 1/10 scale, est
        ks.append((c - cf * shape(f)) * S / A * f); meas = c * S; a, b = .0045 * S, .00275 * S * (1 + 1.5 / f ** 1.5 + 7 / f ** 3) + .0266 * A; cc = cf * shape(f) * S + EXTRA * A / f
        base = base or (meas, a, b, cc); print(f"  {lb:3}{f:9.2f}" + "".join(f"{100 * (x / y - 1):+14.0f}%" for x, y in zip((meas, a, b, cc), base)) + f"   C/measured {cc / meas:.3f}")
    print(f"  extra drag x slimness / frontal area: {', '.join(f'{k:.3f}' for k in ks)}; mean {np.mean(ks):.3f}, used {EXTRA}")
    print("\nWEIGHT: PBY-5A hull skin thickness from the water pressure rule. Not blind: the list had been seen")
    p = pressure(64, 21); t = plate(p * .875 * .6, .15); print(f"  keel pressure {p / 1000:.0f} kPa at 64 kt; bottom {1000 * t:.2f} mm x 36 m2 = {t * 2780 * 36:.0f} kg, listed 151 kg ({100 * (t * 2780 * 36 / 151 - 1):+.0f}%)")
    print(f"  sides and deck at 0.8 mm x 100 m2 = {.0008 * 2780 * 99.6:.0f} kg, listed 187 kg ({100 * (.0008 * 2780 * 99.6 / 187.4 - 1):+.0f}%)")
    m = dict(skin=135.6, bottom=36., front=6.9, length=20.08, width=3.11); w = weight_parts(m, 64, 21)[0]; print(f"  whole list put back together: {w:.0f} kg against 1,710 kg without armour and flooring (it is built from that list; wheel wells were cut by 40%)")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("--test", action="store_true"); a.add_argument("--search", nargs="*"); z = a.parse_args()
    if z.test: test(); sys.exit()
    if z.search is not None:
        from multiprocessing import Pool
        with Pool(3) as p:
            for n, q, o in p.imap(redraw, z.search or list(FAMILIES)): print(n, q, flush=True); json.dump(dict(name=n, options=o, variables=q), open(HERE / "results" / f"shape_{n}.json", "w"), indent=1)
        sys.exit()
    compare(); picture()
