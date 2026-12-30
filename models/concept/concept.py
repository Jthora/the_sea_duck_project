"""Concept shape of the aircraft, for pictures and discussion. Not a design to build.

Every size is a fraction of the wingspan, so changing SPAN rescales the aircraft.
Axes: x from the nose toward the tail, y to the right wing, z up from the keel. Metres.
Proportions come from docs/research/sea-duck-dimensions.md. Hull lines are our own sketch.

Run:  python models/concept/concept.py            (writes output/concept/)
"""
import argparse, json, math, pathlib
from build123d import (Axis, BuildLine, BuildSketch, Circle, Compound, Ellipse, Face, Line, Location,
                       Plane, Polyline, Pos, Rot, Solid, Spline, Wire, export_step, export_stl, loft, mirror)

SPAN = 22.9                       # m, wingspan
WING_X, WING_Z = 0.36, 0.137      # wing quarter-chord, height above keel
ROOT, TIP = 0.132, 0.0865         # wing chords
BOOM_Y = 0.155                    # half the distance between the booms
ENGINE_Z = 0.146
PROP_X, PROP_D, BLADES = 0.255, 0.145, 6
STEP_X = 0.385                    # hull step, just behind the balance point
FLOAT_Y = 0.39
LIMIT_KG = 8618                   # 19,000 lb normal-category limit

# x, keel z, chine y, chine z, shoulder y, shoulder z, top z     (all / span)
FORE = [(0.000, .0640, .002, .0655, .0025, .0670, .0690),
        (0.003, .0540, .012, .0605, .014, .0705, .0800),
        (0.014, .0370, .031, .0520, .034, .0760, .0935),
        (0.045, .0185, .050, .0410, .053, .0830, .1080),
        (0.088, .0065, .061, .0315, .064, .0880, .1185),
        (0.128, .0020, .065, .0275, .068, .0950, .1420),
        (0.165, .0003, .0665, .0255, .071, .1000, .1475),
        (0.220, .0000, .067, .0245, .073, .1030, .1470),
        (0.300, .0000, .067, .0235, .074, .1040, .1430),
        (STEP_X, .0000, .067, .0235, .074, .1040, .1410)]
AFT = [(STEP_X, .0100, .067, .0310, .074, .1040, .1410),
       (0.420, .0165, .067, .0370, .074, .1040, .1400),
       (0.460, .0280, .065, .0460, .072, .1040, .1380),
       (0.500, .0460, .059, .0600, .066, .1040, .1340),
       (0.535, .0700, .049, .0800, .055, .1060, .1270),
       (0.560, .0920, .036, .0980, .040, .1080, .1190)]


def refine(rows, n):
    """Add sections between the typed ones with a curve that cannot overshoot them."""
    from scipy.interpolate import PchipInterpolator
    x = [r[0] for r in rows]; f = PchipInterpolator(x, [r[1:] for r in rows])
    # Packed closer together near a blunt nose, where the shape changes fastest.
    u = [(i / n) ** (2 if x[0] == 0 else 1) for i in range(n + 1)]
    return [(x[0] + t * (x[-1] - x[0]), *f(x[0] + t * (x[-1] - x[0]))) for t in u]


FORE, AFT = refine(FORE, 34), refine(AFT, 12)


def station(s, b):
    x, k, cy, cz, sy, sz, t = s
    p = lambda y, z: (x * b, y * b, z * b)
    q = lambda f: (sy * f, sz + (t - sz) * math.sqrt(1 - f ** 2.6))
    roof = [p(sy, sz)] + [p(*q(f)) for f in (.94, .72, .4)] + [p(0, t)] + [p(-q(f)[0], q(f)[1]) for f in (.4, .72, .94)] + [p(-sy, sz)]
    edges = [Line(p(0, k), p(cy, cz)), Line(p(cy, cz), p(sy, sz)), Spline(*roof),
             Line(p(-sy, sz), p(-cy, cz)), Line(p(-cy, cz), p(0, k))]
    return Wire(edges)


def airfoil(chord, thick, camber=0.0, n=22):
    """Four-digit style section, nose at 0, as (along, up) pairs."""
    up, lo = [], []
    for i in range(n + 1):
        c = (1 - math.cos(math.pi * i / n)) / 2
        t = 5 * thick * (.2969 * c ** .5 - .126 * c - .3516 * c ** 2 + .2843 * c ** 3 - .1015 * c ** 4)
        m = camber / .16 * (.8 * c - c * c) if c < .4 else camber / .36 * (.2 + .8 * c - c * c)
        up.append((c * chord, (m + t) * chord)); lo.append((c * chord, (m - t) * chord))
    return up, lo


def section(place, chord, thick, camber=0.0):
    up, lo = airfoil(chord, thick, camber)
    a, z = [place(*p) for p in reversed(up)], [place(*p) for p in lo]
    return Wire([Spline(*a), Spline(*z), Line(z[-1], a[0])])


def solid(sections, ruled=False):
    return Solid.make_loft(sections, ruled=ruled)


def tube(rows, y, b, squash=1.0):
    """Round body from (x, radius, z) rows."""
    return solid(ruled=True, sections=[Wire(Ellipse(r * b, r * b * squash).face().located(Location(Plane((x * b, y * b, z * b), x_dir=(0, 1, 0), z_dir=(1, 0, 0)))).outer_wire().edges())
                  for x, r, z in refine(rows, 24)])


def build(b=SPAN):
    P = {}
    P["hull_fore"] = solid([station(s, b) for s in FORE], True)
    P["hull_aft"] = solid([station(s, b) for s in AFT], True)

    dihedral = lambda y: max(0, abs(y) - BOOM_Y) * math.tan(math.radians(2.5))
    def wing_cut(y, c):
        return section(lambda a, h: ((WING_X - .25 * c) * b + a, y * b, (WING_Z + dihedral(y)) * b + h), c * b, .15, .03)
    P["wing_centre"] = solid([wing_cut(-BOOM_Y, ROOT), wing_cut(BOOM_Y, ROOT)], True)
    for n, s in (("right", 1), ("left", -1)):
        P[f"wing_{n}"] = solid([wing_cut(s * BOOM_Y, ROOT), wing_cut(s * .485, TIP + .002), wing_cut(s * .5, TIP * .8)], True)
        y = s * BOOM_Y
        P[f"nacelle_{n}"] = tube([(.266, .0275, ENGINE_Z), (.272, .0305, ENGINE_Z), (.295, .0325, ENGINE_Z - .001), (.35, .0325, ENGINE_Z - .003),
                                  (.42, .0275, ENGINE_Z - .002), (.48, .0205, ENGINE_Z)], y, b)
        P[f"boom_{n}"] = tube([(.44, .0225, ENGINE_Z), (.55, .0170, ENGINE_Z + .002), (.70, .0130, ENGINE_Z + .004), (.858, .0095, ENGINE_Z + .006), (.8695, .004, ENGINE_Z + .006)], y, b)
        P[f"spinner_{n}"] = tube([(PROP_X - .021, .0008, ENGINE_Z), (PROP_X - .018, .005, ENGINE_Z), (PROP_X - .008, .0105, ENGINE_Z), (PROP_X + .011, .0135, ENGINE_Z)], y, b)
        def fin_cut(z, le, c):
            return section(lambda a, h: (le * b + a, y * b + h, z * b), c * b, .11)
        P[f"fin_{n}"] = solid([fin_cut(.118, .800, .058), fin_cut(ENGINE_Z, .772, .098), fin_cut(.250, .803, .070), fin_cut(.268, .817, .050)], True)
        fy = s * FLOAT_Y
        rows = [(.300, .002, .064), (.312, .0095, .0615), (.345, .0150, .0590), (.385, .0160, .0580), (.430, .0120, .0610), (.467, .002, .0660)]
        P[f"float_{n}"] = tube(rows, fy, b, 1.12)
        for i, x in enumerate((.352, .398)):
            P[f"strut{i}_{n}"] = solid([section(lambda a, h, z=z: (x * b + a - .006 * b, fy * b + h, z * b), .013 * b, .3) for z in (.066, WING_Z + dihedral(FLOAT_Y) + .001)], True)
        for i in range(BLADES):
            cuts = []
            for r, c, tw in ((.011, .009, 62), (.030, .0135, 45), (.052, .0125, 31), (PROP_D / 2, .007, 23)):
                t = math.radians(tw)
                cuts.append(section(lambda a, h, r=r, c=c, t=t: ((a - c * b / 2) * math.sin(t) + h * math.cos(t), (a - c * b / 2) * math.cos(t) - h * math.sin(t), r * b), c * b, .11))
            P[f"blade{i}_{n}"] = Pos(PROP_X * b, y * b, ENGINE_Z * b) * Rot(360 / BLADES * i, 0, 0) * solid(cuts, True)
    c = .057
    tail = lambda y, c: section(lambda a, h: ((.80 - .25 * c) * b + a, y * b, (ENGINE_Z + .012) * b + h), c * b, .11)
    P["tailplane"] = solid([tail(-.245, c * .8), tail(-BOOM_Y, c * 1.05), tail(BOOM_Y, c * 1.05), tail(.245, c * .8)], True)
    return P


def still_water_draft(b, volume):
    """Level draft in metres that displaces a volume in m3, from the station tables alone.

    CAD cuts through these smooth hulls sometimes fail silently, so this uses plain sums.
    """
    def wet_area(s, d, n=200):
        x, k, cy, cz, sy, sz, t = (v * b for v in s)
        a, dz = 0, (d - k) / n
        for i in range(n if d > k else 0):
            z = k + (i + .5) * dz
            y = cy * (z - k) / (cz - k) if z < cz else cy + (sy - cy) * min(1, (z - cz) / (sz - cz))
            a += 2 * y * dz
        return a
    def displaced(d):
        return sum((q[0] - p[0]) * b * (wet_area(p, d) + wet_area(q, d)) / 2
                   for hull in (FORE, AFT) for p, q in zip(hull, hull[1:]))
    lo, hi = 0, .1 * b
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if displaced(m) < volume else (lo, m)
    return lo


def hand_volume(b):
    """Hull volume from section areas, to catch a CAD shape that bulges or folds."""
    return sum((q[0] - p[0]) * b * (a + c) / 2 for h in (FORE, AFT)
               for p, q, a, c in ((p, q, Face(station(p, b)).area, Face(station(q, b)).area) for p, q in zip(h, h[1:])))


def checks(P, b):
    """Simple sums that show whether the shape is sensible. Estimates, not design results."""
    hull = P["hull_fore"].volume + P["hull_aft"].volume
    area = 2 * b * b * (BOOM_Y * ROOT + (.5 - BOOM_Y) * (ROOT + TIP) / 2)
    draft = still_water_draft(b, LIMIT_KG / 1000)
    prop = [P[f"blade{i}_right"] for i in range(BLADES)]
    return {"span_m": b, "wing_area_m2": round(area, 1), "hull_volume_m3": round(hull, 1),
            "hull_volume_differs_from_hand_sum_percent": round(100 * (hull / hand_volume(b) - 1), 2),
            "draft_fresh_water_at_weight_limit_m": round(draft, 2),
            "watertight_volume_over_displacement": round(hull * 1000 / LIMIT_KG, 1),
            "propeller_tip_above_still_water_m": round((ENGINE_Z - PROP_D / 2) * b - draft, 2),
            "propeller_tip_to_hull_m": round(min(P["hull_fore"].distance_to(p) for p in prop), 2)}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--span", type=float, default=SPAN, help="wingspan in metres")
    a.add_argument("--out", default="output/concept")
    o = a.parse_args(); out = pathlib.Path(o.out); (out / "stl").mkdir(parents=True, exist_ok=True)
    parts = build(o.span)
    bad = [n for n, p in parts.items() if not p.is_valid or p.volume <= 0]
    for n, p in parts.items():
        export_stl(p, str(out / "stl" / f"{n}.stl"), tolerance=.003 * o.span / 22.9, angular_tolerance=.14)
        p.label = n
    export_step(Compound(children=list(parts.values())), str(out / "concept.step"))
    r = checks(parts, o.span); r["parts"] = len(parts); r["invalid_parts"] = bad
    (out / "checks.json").write_text(json.dumps(r, indent=2)); print(json.dumps(r, indent=2))
