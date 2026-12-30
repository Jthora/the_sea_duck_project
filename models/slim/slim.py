"""The slimmer Sea Duck in 3D, with its wheels down, wing struts, inner door, rear deck and lifting cover.

    python models/slim/slim.py                 closed cover, writes output/slim/ (about 20 s)
    python models/slim/slim.py --open 50       cover lifted 50 degrees
    python models/slim/slim.py --checks-only   numbers only

Axes: x from the nose toward the tail, y to the right wing, z up from the keel. Metres. The ground is at z = -0.25.
Hull lines come from analysis/AP-006, sizes from AP-010, balance and wheel legs from AP-011. "est" marks our own estimate.
An outer shape for study. Not a design to build.
"""
import argparse, json, math, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "models/concept"), str(ROOT / "analysis/AP-011_slim-aircraft")]
import numpy as np
from build123d import Box, Compound, Cylinder, Face, Plane, Pos, Rot, Solid, Wire, export_step, export_stl
import concept as C, legs

DATA = json.load(open(ROOT / "analysis/AP-006_hull-shape/inputs/stern_deck.json")); STATIONS = DATA["hull_stations_m"]; STEP = DATA["hull_step_m"]
SPAN, ROOT_C, TIP_C, WING_X, WING_Z = 25.0, 2.784, 1.824, 7.544, 3.256        # AP-010 sizes; wing 0.10 m further forward (AP-011)
BOOM_Y, ENGINE_Z, PROP_X, PROP_D, BLADES = 3.55, 3.470, 5.139, 2.69, 5
TAIL_X, TAIL_C, TAIL_HALF, TAIL_Z = 17.22, 1.044, 5.61, 3.745
FINS = [(2.804, 17.353, 1.063), (3.470, 16.803, 1.795), (5.941, 17.449, 1.282), (6.369, 17.724, .916)]                  # height, front edge, chord
FLOOR, HOLD, DOOR_X, TAIL_END = 1.348, (4.13, 8.952), 9.152, 13.345
EDGE = FLOOR + .20                          # rear edge raised to 0.20 m above the deck (AP-011)
COVER_X = 10.00                             # est: the cover hinges behind the wing and flaps, so that it can lift
WHEEL_X, NOSE_X, GROUND = 8.54, 2.67, -.25  # AP-011
MAIN, NOSE = (.652, .221), (.561, .169)     # tyres 8.50-10 and 6.50-10: diameter, width
FLOAT_Y = 9.75


def row(x):
    r = np.array(STATIONS); i = [np.interp(x, r[:, 0], r[:, k]) for k in range(1, 7)]; return i


def half(x, z):
    k, cy, cz, sy, sz, t = row(x)
    if z <= k or z >= t: return 0.
    if z < cz: return cy * (z - k) / (cz - k)
    if z < sz: return cy + (sy - cy) * (z - cz) / (sz - cz)
    return sy * (1 - ((z - sz) / (t - sz)) ** 2) ** (1 / 2.6)


def poly(points): return Wire.make_polygon([tuple(map(float, p)) for p in points], close=True)
def hull_cut(s, lo=None, hi=None, n=7):
    """One hull section as a polygon with a fixed number of corners, so that every section matches its neighbours. lo and hi cut it off level."""
    x, k, cy, cz, sy, sz, t = s; right = []
    marks = [k] + list(np.linspace(k, cz, 4)[1:]) + list(np.linspace(cz, sz, 4)[1:]) + [sz + (t - sz) * math.sin(math.pi / 2 * i / n) for i in range(1, n)]
    y = lambda z: cy * (z - k) / (cz - k) if z < cz else cy + (sy - cy) * (z - cz) / (sz - cz) if z < sz else sy * max(0, 1 - ((z - sz) / (t - sz)) ** 2) ** (1 / 2.6)
    if hi is not None or lo is not None: a, b = lo if lo is not None else k, hi if hi is not None else t - .002; marks = list(np.linspace(a, b, 14))
    right = [(y(z), z) for z in marks]; right[0] = (max(right[0][0], .001), right[0][1])
    return poly([(x, a, z) for a, z in right] + [(x, .002, t)] * (hi is None) + [(x, -.002, t)] * (hi is None) + [(x, -a, z) for a, z in reversed(right)])


def loft(sections): return Solid.loft(sections, ruled=True)
def deck_z(x): return FLOOR + (EDGE - FLOOR) * (x - DOOR_X) / (TAIL_END - DOOR_X)          # the rear deck slopes up to its edge
def shell(s, lo, wall=.06, n=16):
    """One arch-shaped section: the skin above the deck, 6 cm deep with its frames."""
    x, *_, t = s; zs = lo + (t - .002 - lo) * np.sin(np.linspace(0, math.pi / 2, n)); out = [(half(x, z), z) for z in zs]; inn = [(max(y - wall, .01), max(lo, lo + (z - lo) * (t - wall - lo) / (t - lo))) for y, z in out]
    ring = lambda L: L + [(-y, z) for y, z in reversed(L)]; return poly([(x, y, z) for y, z in ring(out) + ring(inn)[::-1]])


def stations(x0, x1, step=.35):
    """Rows between two places, keeping the typed ones."""
    xs = sorted({round(x0, 4), round(x1, 4)} | {round(s[0], 4) for s in STATIONS if x0 < s[0] < x1}); return [(x, *row(x)) for x in xs]


def rod(a, b, d):
    a, b = np.array(a, float), np.array(b, float); v = b - a; return Solid.make_cylinder(d / 2, float(np.linalg.norm(v)), Plane(tuple(a), z_dir=tuple(v)))


def wheel(x, y, z, size): return Pos(x, y, z) * Rot(90, 0, 0) * Cylinder(size[0] / 2, size[1])
def foil(x, y, z, chord, thick, camber=0.): return C.section(lambda a, h: (x + a, y, z + h), chord, thick, camber)


def build(open_deg=0.):
    P = {}; dz = lambda y: max(0, abs(y) - BOOM_Y) * math.tan(math.radians(2.5)); chord = lambda y: ROOT_C if abs(y) <= BOOM_Y else ROOT_C + (TIP_C - ROOT_C) * (abs(y) - BOOM_Y) / (SPAN / 2 - BOOM_Y)
    P["hull_front"] = loft([hull_cut(s) for s in STATIONS if s[0] <= STEP + 1e-9]); P["hull_rear"] = loft([hull_cut(s) for s in stations(STEP + .001, DOOR_X)])
    P["hull_stern"] = loft([hull_cut(s, hi=deck_z(s[0])) for s in stations(DOOR_X, TAIL_END)]); P["hull_roof"] = loft([shell(s, deck_z(s[0])) for s in stations(DOOR_X, COVER_X)])
    lid = loft([shell(s, deck_z(s[0])) for s in stations(COVER_X, TAIL_END)]); hz = row(COVER_X)[5]; P["cover"] = Pos(COVER_X, 0, hz) * Rot(0, -open_deg, 0) * Pos(-COVER_X, 0, -hz) * lid
    P["inner_door"] = Pos(DOOR_X + .03, 0, FLOOR + .76) * Box(.05, 1.40, 1.52); L = TAIL_END - DOOR_X - .1
    P["deck"] = Pos(DOOR_X + .05 + L / 2, 0, (FLOOR + EDGE) / 2 + .015) * Rot(0, -math.degrees(math.atan((EDGE - FLOOR) / (TAIL_END - DOOR_X))), 0) * Box(L, 1.36, .02)
    w = lambda y: foil(WING_X - .25 * chord(y), y, WING_Z + dz(y), chord(y) * (1 if abs(y) < SPAN / 2 - .01 else .8), .15, .03)
    P["wing_centre"] = loft([w(-BOOM_Y), w(BOOM_Y)])
    shift = PROP_X - .255 * 22.9; tube = lambda rows, y, sq=1.: C.tube([(x / 22.9, r / 22.9, z / 22.9) for x, r, z in rows], y / 22.9, 22.9, sq); arm = legs.arms()
    for n, s in (("right", 1), ("left", -1)):
        P[f"wing_{n}"] = loft([w(s * BOOM_Y), w(s * (SPAN / 2 - .4)), w(s * SPAN / 2)]); y = s * BOOM_Y
        P[f"nacelle_{n}"] = tube([(q * 22.9 + shift, r * 22.9, ENGINE_Z - d) for q, r, d in ((.266, .0275, 0), (.272, .0305, 0), (.295, .0325, .02), (.35, .0325, .07), (.42, .0275, .05), (.48, .0205, 0))], y)
        x0 = .48 * 22.9 + shift; P[f"boom_{n}"] = tube([(x0 - .3, .475, ENGINE_Z), (x0, .47, ENGINE_Z), (13.6, .35, ENGINE_Z + .05), (18.40, .16, ENGINE_Z + .15), (18.65, .05, ENGINE_Z + .15)], y)
        P[f"spinner_{n}"] = tube([(PROP_X - .48, .02, ENGINE_Z), (PROP_X - .40, .11, ENGINE_Z), (PROP_X - .18, .24, ENGINE_Z), (PROP_X + .25, .31, ENGINE_Z)], y)
        P[f"fin_{n}"] = loft([C.section(lambda a, h, x=x, z=z: (x + a, y + h, z), c, .11) for z, x, c in FINS])
        for i in range(BLADES):
            cuts = [C.section(lambda a, h, r=r, c=c, t=math.radians(tw): ((a - c / 2) * math.sin(t) + h * math.cos(t), (a - c / 2) * math.cos(t) - h * math.sin(t), r), c, .11) for r, c, tw in ((.25, .20, 62), (.60, .29, 45), (.98, .27, 31), (PROP_D / 2, .15, 23))]
            P[f"blade{i}_{n}"] = Pos(PROP_X, y, ENGINE_Z) * Rot(360 / BLADES * i, 0, 0) * loft(cuts)
        f = s * FLOAT_Y; P[f"float_{n}"] = tube([(q * 22.9 - .70, r * 22.9, 1.0378 * z * 22.9) for q, r, z in ((.300, .002, .064), (.312, .0095, .0615), (.345, .0150, .0590), (.385, .0160, .0580), (.430, .0120, .0610), (.467, .002, .0660))], f, 1.12)
        for i, x in enumerate((7.35, 8.35)): P[f"float_leg{i}_{n}"] = loft([C.section(lambda a, h, z=z, x=x: (x + a - .14, f + h, z), .28, .3) for z in (1.55, WING_Z + dz(f))])
        a, b = (7.50, s * 1.00, 1.05), (7.50, s * 5.50, WING_Z + dz(5.5) - .10); P[f"wing_strut_{n}"] = loft([C.section(lambda u, h, p=p: (p[0] + u - .15, p[1], p[2] + h), .40, .25) for p in (a, b)])
        lo, up = np.array(arm["lower_pivot"]), np.array(arm["upper_pivot"]); q1 = np.array([legs.TRACK_A / 2, legs.AXLE + .40]); q2 = q1 + up - lo; at = lambda p, dx=0: (WHEEL_X + dx, s * p[0], p[1])
        for nm, p, q, d in (("lower", lo, q1, .065), ("upper", up, q2, .065)):
            for j, dx in enumerate((-.3, .3)): P[f"leg_{nm}{j}_{n}"] = rod(at(p, dx), at(q), d)
        P[f"leg_shock_{n}"] = rod(at((.95, 1.90)), at(q1), .09); P[f"leg_upright_{n}"] = rod(at((q1[0] - .13, legs.AXLE)), at(q2), .10); P[f"wheel_{n}"] = wheel(WHEEL_X, s * legs.TRACK_A / 2, GROUND + .259, MAIN)
    P["nose_leg"] = rod((NOSE_X, 0, .95), (NOSE_X, 0, .20), .10); P["wheel_nose"] = wheel(NOSE_X, 0, GROUND + .231, NOSE)
    for j, y in enumerate((-.12, .12)): P[f"nose_fork{j}"] = rod((NOSE_X, y, .24), (NOSE_X, y, GROUND + .231), .05)
    t = lambda y, c: foil(TAIL_X - .25 * c, y, TAIL_Z, c, .11); P["tailplane"] = loft([t(-TAIL_HALF, TAIL_C * .8), t(-BOOM_Y, TAIL_C * 1.05), t(BOOM_Y, TAIL_C * 1.05), t(TAIL_HALF, TAIL_C * .8)])
    return P


def area_of(s): return Face(hull_cut(s)).area
def checks(P, open_deg):
    """Simple sums and clearances. Estimates."""
    r = STATIONS; hull = P["hull_front"].volume + loft([hull_cut(s) for s in STATIONS if s[0] > STEP]).volume; hand = sum((q[0] - p[0]) * (area_of(p) + area_of(q)) / 2 for p, q in zip(r, r[1:]))
    lid = stations(COVER_X, TAIL_END); girth = lambda s: 2 * sum(math.dist(a, b) for a, b in zip(*(lambda L: (L, L[1:]))([(half(s[0] - 1e-6, z), z) for z in np.linspace(deck_z(s[0]), s[6] - .001, 40)]))); skin = sum((q[0] - p[0]) * (girth(p) + girth(q)) / 2 for p, q in zip(lid, lid[1:]))
    fold_y = legs.HULL_WELL; room = min(half(x, z) for x in (WHEEL_X - .33, WHEEL_X + .33) for z in (fold_y - .33, fold_y + .33)) - .03 - (.87 + .11)
    others = [P[k] for k in ("wing_centre", "tailplane", "boom_right", "nacelle_right")]; blade = [P[f"blade{i}_right"] for i in range(BLADES)]
    return dict(span_m=SPAN, length_m=round(FINS[-1][1] + FINS[-1][2], 1), hull_volume_m3=round(hull, 1), hull_volume_differs_from_hand_sum_percent=round(100 * (hull / hand - 1), 2), cover_open_deg=open_deg, cover_skin_m2=round(skin, 1), cover_kg_estimate=round(skin * 5.5 + 12),
                cover_to_nearest_part_m=round(min(P["cover"].distance_to(o) for o in others), 2), height_under_fixed_roof_at_cover_hinge_m=round(row(COVER_X)[5] - .10 - deck_z(COVER_X), 2), propeller_tip_to_hull_m=round(min(P["hull_front"].distance_to(q) for q in blade), 2),
                propeller_tip_above_ground_m=round(ENGINE_Z - PROP_D / 2 - GROUND, 2), spare_width_for_folded_wheel_m=round(room, 3), deck_edge_above_ground_m=round(EDGE - GROUND, 2), distance_between_main_wheels_m=legs.TRACK_A)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("--open", type=float, default=0); a.add_argument("--checks-only", action="store_true"); a = a.parse_args()
    parts = build(a.open); r = checks(parts, a.open); r["parts"] = len(parts); r["invalid_parts"] = [n for n, p in parts.items() if not p.is_valid or p.volume <= 0]
    out = ROOT / "output/slim"; (out / "stl").mkdir(parents=True, exist_ok=True); print(json.dumps(r, indent=1)); (out / "checks.json").write_text(json.dumps(r, indent=1) + "\n")
    if not a.checks_only:
        for f in (out / "stl").glob("*.stl"): f.unlink()
        for n, p in parts.items(): export_stl(p, str(out / "stl" / f"{n}.stl"), tolerance=.004, angular_tolerance=.15); p.label = n
        export_step(Compound(children=list(parts.values())), str(out / "slim.step"))
