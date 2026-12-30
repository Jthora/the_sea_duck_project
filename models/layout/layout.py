"""Real-size things placed inside the concept shape, to find out what fits. Not a design to build.

The outer shape follows the wingspan. People, pallets, engines, wheels and doors never change size.
Axes as in models/concept: x from the nose toward the tail, y to the right wing, z up from the keel. Metres.

Run:  python models/layout/layout.py                 at the normal span, updates layout_items.csv
      python models/layout/layout.py --span 20.61    another size, writes output/layout_20.61/
      python models/layout/layout.py --checks-only   numbers only, a few seconds
      python models/layout/layout.py --try all       proposed outer shapes compared; the concept file is not touched

If something real no longer fits, the script prints why and stops with exit code 1 before writing a CSV.
A target that is missed, while everything still fits, is printed as MISS and does not stop it.
Add --draw-anyway to make the 3D files of a layout that does not fit, for looking at the problem.
"""
import argparse, csv, json, math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "models/concept"))
import concept as C

IN = .0254
# --- Real sizes. "est" marks our own estimate; numbered sources are in SOURCES at the end of this file. ---
PERSON = 1.80                                  # standing height asked for
SIT, EYE, SEAT_H, SHOULDER, REACH = .94, .82, .40, .52, 1.00   # est, about 0.52 of height for sitting height
HEADROOM = 1.90                                # est: 1.8 m person plus 0.1 m
PALLET = (108 * IN, 88 * IN, 2.25 * IN)        # [S3] 463L, long side fore and aft
PALLET_LOAD_H = 1.20                           # est: height of a 1,000 kg load on it
EURO = (1.2, .8, .144)                         # library report 1
LITTER = (2.27, .58, .17)                      # [S4]
ENGINE_L, ENGINE_D, ENGINE_KG = 1.831, .464, 221     # [S1] PT6A-60A, 783 kW (1,050 shp)
ENGINE_BOX = .70                               # est: square space with exhaust, mounts and accessories
PROP_D, PROP_RPM = 106 * IN, 1700              # [S2] five-blade King Air 350 propeller; speed [S1]
FLANGE, FIREWALL = .12, .15                    # est: propeller centre to engine flange; space behind engine
MAIN = (25.65 * IN, 8.7 * IN, 10.19 * IN, 8700, 110)    # [S5] 8.50-10, 14 ply: diameter, width, loaded radius, lb, psi
NOSE = (22.1 * IN, 6.65 * IN, 9.1 * IN, 3750, 80)       # [S5] 6.50-10, 8 ply
SOFT = (38.45 * IN, 12.75 * IN, 10600, 60)              # [S5] 12.50-16, 10 ply, for soft ground
DOOR_W, DOOR_H = 1.27, 1.42                    # [S6] Twin Otter left cabin door
HATCH = (36 * IN, 20 * IN)                     # est: overhead escape hatch
FUEL_KG, FUEL_DENSITY, TANK_USABLE = 1730, 800, .85     # sizing tool, 21% of 8,249 kg for 695 nm; est; est
# --- Rules of the layout ---
SKIN = .10                                     # est: frame and skin depth inside the outer surface
BEAM = .12                                     # est: floor beam depth
FLOOR_ABOVE_WATER = .15                        # est: least height of a floor that can drain overboard
SILL_ABOVE_WATER = .30                         # est target for the lowest cut in the skin
GROUND = .25                                   # est: keel above ground on its wheels
FRAME = .50                                    # blueprint report, section 3.3
CELL = 2.2                                     # est: longest underfloor watertight compartment
SPARS = (.15, .60)                             # est: front and rear spar, share of chord
GAP = .05                                      # est: least gap around things that move or roll
RAMP_ANGLE = 15.0                              # est target, degrees; the C-5 uses 13.5
INNER = (PALLET[1] + 2 * GAP, 1.60)            # inner door opening; taller would be wasted, the stern is lower than this
CG_FWD, CG_AFT, CG_Z = .22, .30, .105          # est: balance range as share of mean chord; height / span


def hull_at(x, b):
    rows = C.FORE if x <= C.STEP_X * b else C.AFT
    u = min(max(x / b, rows[0][0]), rows[-1][0])
    for p, q in zip(rows, rows[1:]):
        if u <= q[0]:
            t = (u - p[0]) / (q[0] - p[0])
            return [(i + t * (j - i)) * b for i, j in zip(p[1:], q[1:])]


def half(x, z, b):
    """Half width of the outer hull at a height. Zero outside it."""
    k, cy, cz, sy, sz, t = hull_at(x, b)
    if z <= k or z >= t: return 0.
    if z < cz: return cy * (z - k) / (cz - k)
    if z < sz: return cy + (sy - cy) * (z - cz) / (sz - cz)
    return sy * (1 - ((z - sz) / (t - sz)) ** 2) ** (1 / 2.6)


def bottom(x, y, b):
    k, cy, cz, *_ = hull_at(x, b)
    return k + (cz - k) * min(1, abs(y) / cy)


def spread(a, c, n=40): return [a + (c - a) * i / n for i in range(n + 1)]


def room(box, b, skin=SKIN):
    """Smallest sideways gap between a box and the inside of the hull structure. Negative means it pokes out."""
    x0, x1, y0, y1, z0, z1 = box; y = max(abs(y0), abs(y1))
    return min(half(x, z, b) - y for x in spread(x0, x1) for z in (z0 - skin, z1 + skin)) - skin


def solve(f, lo, hi):
    """Where f changes sign. f(lo) and f(hi) must differ in sign."""
    s = f(lo) > 0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > 0) == s else (lo, m)
    return (lo + hi) / 2


def slices(x0, x1, z0, z1, b, n=240, m=80):
    """Hull volume inside an x and z range, by adding small slabs."""
    v = 0; dx = (x1 - x0) / n
    for i in range(n):
        x = x0 + (i + .5) * dx; h = hull_at(x, b); lo, hi = max(z0, h[0]), min(z1, h[5])
        if hi > lo: v += sum(2 * half(x, lo + (hi - lo) * (j + .5) / m, b) for j in range(m)) * (hi - lo) / m * dx
    return v


def layout(b):
    I, R, fits, targets = {}, {}, [], []       # items, results, and the two kinds of check
    def item(name, box, basis, shape="box"): I[name] = dict(box=tuple(box), basis=basis, shape=shape)
    def around(cx, cy, cz, l, w, h): return (cx - l / 2, cx + l / 2, cy - w / 2, cy + w / 2, cz - h / 2, cz + h / 2)
    def fit(name, value, least, why): fits.append((name, value, least, value >= least - 1e-6, why))
    def target(name, value, least, why): targets.append((name, value, least, value >= least - 1e-6, why))

    wl = C.still_water_draft(b, C.LIMIT_KG / 1000)
    root, tip = C.ROOT * b, C.TIP * b; le = C.WING_X * b - .25 * root
    front, rear = le + SPARS[0] * root, le + SPARS[1] * root
    y1, y2 = C.BOOM_Y * b, b / 2
    chord = lambda y: root if y <= y1 else root + (tip - root) * (y - y1) / (y2 - y1)
    ys = spread(0, y2, 400); mac = sum(chord(y) ** 2 for y in ys) / sum(chord(y) for y in ys)
    up, lo = C.airfoil(1, .15, .03, 60)
    def surf(pts, c):
        for p, q in zip(pts, pts[1:]):
            if p[0] <= c <= q[0]: return p[1] + (q[1] - p[1]) * (c - p[0]) / (q[0] - p[0])
    wing_low = C.WING_Z * b + min(p[1] for p in lo) * root
    ceiling = wing_low - .05                                   # est: lining and wing skin
    R.update(draft_m=wl, mean_chord_m=mac, wing_underside_above_keel_m=wing_low)

    # Hold floor: as high as possible, because height keeps the ramp dry. Standing room under the wing
    # and the height of the side door both limit it.
    floor = min(ceiling - HEADROOM, hull_at(C.PROP_X * b + .15, b)[4] + .10 - DOOR_H)
    fit("floor above still water", floor - wl, FLOOR_ABOVE_WATER, "the hold cannot have standing room and a floor above the waterline")
    wide = PALLET[1] / 2 + .10
    fit("floor beams above the hull bottom", floor - BEAM - bottom(.3 * b, wide, b), 0, "the floor is too low for its beams")

    # Cockpit. Eyes sit at the height of the painted windscreen.
    cfloor = .118 * b - EYE - SEAT_H; hip = .135 * b; bulk = hip + .50
    for n, s in (("left", -1), ("right", 1)):
        head = (hip - .15, hip + .15, s * .45 - .12, s * .45 + .12, cfloor + SEAT_H + SIT - .25, cfloor + SEAT_H + SIT)
        fit(f"pilot head to structure, {n}", room(head, b), GAP, "a 1.8 m pilot hits the cockpit roof or wall")
        sh = around(hip, s * .45, cfloor + SEAT_H + .55, .3, SHOULDER, .3)
        fit(f"pilot shoulder to structure, {n}", room(sh, b), GAP, "the cockpit is too narrow for two people side by side")
        ft = (hip - REACH, hip - REACH + .3, s * .45 - .12, s * .45 + .12, cfloor, cfloor + .3)
        fit(f"pilot feet to structure, {n}", room(ft, b), 0, "the nose is too small for the pilots' legs")
        item(f"pilot_{n}", (hip - REACH, hip + .15, s * .45 - SHOULDER / 2, s * .45 + SHOULDER / 2, cfloor, cfloor + SEAT_H + SIT), f"1.8 m person seated; body proportions est; seat {SEAT_H} m high", "sitting")
        item(f"seat_{n}", (hip - .30, hip + .25, s * .45 - .25, s * .45 + .25, cfloor, cfloor + 1.05), "crew seat space 0.55 x 0.50 x 1.05 m, est", "seat")
    item("cockpit_floor", (hip - REACH, bulk, -.75, .75, cfloor - .06, cfloor), "0.06 m thick, est; eye height set to the concept windscreen")
    I["cockpit_floor"]["trim"] = True

    # Ramp hinge: as far back as a pallet-wide floor still clears the hull bottom.
    hinge = solve(lambda x: floor - BEAM - bottom(x, wide, b), C.STEP_X * b * 1.0001, C.AFT[-1][0] * b)
    end = C.AFT[-1][0] * b; top_cut = hull_at(end, b)[4]
    keel = hull_at(hinge, b)[0]; door_x = hinge - .20
    slope = (top_cut - floor) / (end - hinge); cut = lambda x: floor + slope * (x - hinge)
    length = math.hypot(end - hinge, top_cut - floor)
    target("lowest cut in the skin above still water", keel - wl, SILL_ABOVE_WATER, "the ramp seal is in the water or too close to it, so the inner door must keep the sea out")
    # Open the ramp until its own V-shaped underside meets the ground.
    a0 = math.atan(slope); pts = [(x - hinge, hull_at(x, b)[0] - floor) for x in spread(hinge, end)] + [(end - hinge, top_cut - floor)]
    turn = lambda p, a: p[0] * math.sin(a) + p[1] * math.cos(a) + floor + GROUND       # height above ground
    drop = solve(lambda a: min(turn(p, -a) for p in pts), 0, math.radians(100))
    angle = math.degrees(drop - a0); lip = turn(pts[-1], -drop)
    toe = max(0, lip) / math.sin(math.radians(RAMP_ANGLE))
    simple = math.degrees(math.asin(min(1, (floor + GROUND) / length)))
    target("ramp no steeper than the target angle (spare degrees)", RAMP_ANGLE - simple, 0, "the ramp is steep; longer toe plates or a kneeling gear are needed")
    fit("ramp reaches the ground (spare degrees below level)", angle, 0, "the ramp underside meets the ground before the ramp slopes down")
    R.update(hold_floor_above_keel_m=floor, floor_above_still_water_m=floor - wl, ramp_skin_cut_above_still_water_m=keel - wl,
             ramp_length_m=length, ramp_angle_flat_panel_deg=simple, ramp_angle_keel_on_ground_deg=angle,
             ramp_lip_above_ground_m=lip, toe_plate_needed_m=toe, ramp_hinge_x_m=hinge)
    I["ramp"] = dict(box=(hinge, end, -wide, wide, keel, top_cut), basis="whole lower stern from hinge to tail; no thickness or latches yet", shape="ramp")

    # Largest load that rolls straight out over the open ramp.
    def tallest(w):
        h = 0
        while h < 2.5:
            z = floor + h + .02
            for x in spread(door_x, end):
                if z > hull_at(x, b)[5] - SKIN - GAP: return h
                if z > cut(x) and min(half(x, max(cut(x), hull_at(x, b)[2]), b), half(x, z + SKIN, b)) - SKIN - GAP < w / 2: return h
            h += .02
        return h
    R["ramp_trade"] = {f"hinge at x {x:.2f} m": {"skin_cut_above_water_m": hull_at(x, b)[0] - wl, "angle_deg": math.degrees(math.asin(min(1, (floor + GROUND) / math.hypot(end - x, top_cut - floor)))),
                                                  "floor_width_clear_of_hull_bottom_m": 2 * max([y for y in spread(0, hull_at(x, b)[1], 200) if bottom(x, y, b) + BEAM <= floor], default=0)}
                       for x in [hinge + d for d in (-1, -.5, 0, .5, 1) if hinge + d > C.STEP_X * b and hinge + d < end - .5]}
    R["rear_opening_tallest_load_m"] = {n: round(tallest(w), 2) for n, w in (("463L pallet, 2.24 m wide", PALLET[1]), ("1.60 m wide", 1.6), ("Euro pallet, 0.80 m wide", EURO[1]))}
    target("463L pallet with 1.2 m load through the rear opening", tallest(PALLET[1]) - PALLET[2], PALLET_LOAD_H, "a wide load must be lower, or the stern must be wider")

    # Landing gear. Wheels go into pockets in the hull sides.
    qc = C.WING_X * b; cg = lambda s: qc + (s - .25) * mac; cz = CG_Z * b
    mx = cg(CG_AFT) + (cz + GROUND) * math.tan(math.radians(15)); nx = .105 * b
    D, W, SR, load, psi = MAIN; axle = -GROUND + SR
    my = half(mx, hull_at(mx, b)[2], b) + .15 + W / 2
    pz = max(wl + .10, floor + .02) + D / 2 + .05
    outer = min(half(x, z, b) for x in (mx - D / 2 - .05, mx + D / 2 + .05) for z in (pz - D / 2 - .05, pz + D / 2 + .05)) - .03
    ry = outer - W / 2; inner = outer - W - .06 - .04
    fit("wheel pockets leave room for the pallet, each side", inner - PALLET[1] / 2, GAP, "the wheels and the pallet need the same space")
    fit("wheel pocket ahead of the inner door", door_x - (mx + D / 2 + .05), 0, "the wheel pocket runs into the ramp opening")
    fit("wheel pocket below the roof", hull_at(mx, b)[5] - SKIN - (pz + D / 2 + .05), 0, "the wheel pocket is too tall")
    for n, s in (("left", -1), ("right", 1)):
        item(f"main_wheel_{n}_down", around(mx, s * my, axle, D, W, D), "Goodyear 8.50-10 14 ply; 15 degrees behind the rear balance limit", "wheel")
        item(f"main_wheel_{n}_up", around(mx, s * ry, pz, D, W, D), "same wheel in a hull-side pocket", "wheel")
        item(f"main_leg_{n}_down", (mx - .06, mx + .06, *sorted((s * (outer - .05), s * (my - W / 2))), axle, pz - .1), "space only; folding mechanism not designed")
        item(f"wheel_pocket_{n}", (mx - D / 2 - .05, mx + D / 2 + .05, *sorted((s * (inner + .04), s * outer)), pz - D / 2 - .05, pz + D / 2 + .05), "watertight box around the wheel", "void")
    nose_a, nose_f = ((mx - cg(s)) / (mx - nx) for s in (CG_AFT, CG_FWD))
    main_lb = C.LIMIT_KG * (1 - nose_a) / 2 / .45359237; nose_lb = C.LIMIT_KG * nose_f / .45359237
    target("main tyre rating over static load", load / main_lb, 1, "a stronger tyre is needed")
    target("nose tyre rating over static load", NOSE[3] / nose_lb, 1, "a stronger tyre is needed")
    arm = math.sin(math.atan(my / (mx - nx))) * (cg(CG_FWD) - nx)
    over = math.degrees(math.atan((cz + GROUND) / arm))
    target("spare degrees before the 63 degree tip-over guide", 63 - over, 0, "wheels are too close together")
    nd, nw, nr = NOSE[:3]; pivot = cfloor - .06 - nd / 2 - .05; leg = pivot - (nr - GROUND)
    item("nose_wheel_down", around(nx, 0, nr - GROUND, nd, nw, nd), "Goodyear 6.50-10 8 ply", "wheel")
    item("nose_wheel_up", around(nx - leg, 0, pivot, nd, nw, nd), "leg swings forward under the cockpit floor", "wheel")
    item("nose_leg_down", (nx - .05, nx + .05, -.05, .05, nr - GROUND, pivot), "space only")
    well = (nx - leg - nd / 2 - .05, nx + .35, -.20, .20, hull_at(nx - leg - nd / 2, b)[0] + SKIN + .1, pivot + nd / 2 + .04)
    fit("nose wheel folded inside the bow", room((nx - leg - nd / 2, nx - leg + nd / 2, -nw / 2, nw / 2, pivot - nd / 2, pivot + nd / 2), b), GAP, "the bow is too small for the nose wheel")
    item("nose_wheel_well", well, "watertight box; its doors are in the wet bottom", "void")
    R.update(hold_clear_width_m=2 * inner, tip_over_angle_deg=over, nose_wheel_share_percent=[100 * nose_a, 100 * nose_f],
             wheelbase_m=mx - nx, track_m=2 * my, main_tyre_pressure_psi=psi, wheel_pocket_bottom_above_water_m=pz - D / 2 - .05 - wl,
             soft_ground_tyre_leaves_each_side_of_pallet_m=outer - SOFT[1] - .10 - PALLET[1] / 2)

    # Propellers and engines.
    ez, px = C.ENGINE_Z * b, C.PROP_X * b
    for tag, d in (("certified_2.69m", PROP_D), ("concept", C.PROP_D * b)):
        side = min(math.hypot(y1 - half(px, z, b), ez - z) for z in spread(hull_at(px, b)[0] + .001, hull_at(px, b)[5] - .001, 300)) - d / 2
        R[f"propeller_{tag}"] = {"diameter_m": d, "tip_to_still_water_m": ez - d / 2 - wl, "tip_to_ground_m": ez - d / 2 + GROUND, "tip_to_hull_m": side,
                                 "tip_speed_at_1700_rpm_m_s": math.pi * d * PROP_RPM / 60}
    P = R["propeller_certified_2.69m"]
    target("propeller tip above still water", P["tip_to_still_water_m"], 18 * IN, "14 CFR 25.925 asks 18 in of large aircraft; used here as a guide")
    target("propeller tip above ground", P["tip_to_ground_m"], 7 * IN, "14 CFR 25.925 guide for nose-wheel aircraft")
    fit("propeller tip to hull", P["tip_to_hull_m"], IN, "the propeller hits the hull")
    ex = px + FLANGE; back = ex + ENGINE_L
    target("engine and firewall ahead of the front spar", front - back - FIREWALL, 0, "move the engine forward, or shape the mount around the spar")
    R["engine_back_past_wing_leading_edge_m"] = back - le
    for n, s in (("left", -1), ("right", 1)):
        item(f"engine_{n}", around(ex + ENGINE_L / 2, s * y1, ez, ENGINE_L, ENGINE_D, ENGINE_D), f"PT6A-60A, {ENGINE_KG} kg dry, 1.831 m x 0.464 m, EASA IM.E.078", "tubex")
        item(f"engine_space_{n}", around(ex + ENGINE_L / 2, s * y1, ez, ENGINE_L, ENGINE_BOX, ENGINE_BOX), "space with exhaust and mounts, 0.70 m square, est", "void")
        item(f"propeller_{n}", around(px, s * y1, ez, .30, PROP_D, PROP_D), "2.69 m five-blade, King Air 350 size; disc only", "disc")

    # Fuel, outboard of the nacelles, between the spars.
    area = sum((surf(up, c) - surf(lo, c)) for c in spread(*SPARS, 60)) / 61 * (SPARS[1] - SPARS[0]) * .92   # est: 8% for skins
    t0, need = y1 + .0325 * b + .20, FUEL_KG / FUEL_DENSITY / TANK_USABLE / 2
    vol = lambda y: sum(area * chord(v) ** 2 for v in spread(t0, y, 200)) / 201 * (y - t0)
    limit = .45 * b
    fit("fuel room in each outer wing over need", vol(limit) / need, 1, "the wing cannot hold the fuel")
    t1 = solve(lambda y: need - vol(y), t0 + .01, limit) if vol(limit) > need else limit
    vy = spread(t0, t1, 200); wy = [chord(v) ** 2 for v in vy]; ty = sum(v * w for v, w in zip(vy, wy)) / sum(wy)
    tx = qc + (sum(SPARS) / 2 - .25) * chord(ty)
    dz = lambda y: C.WING_Z * b + max(0, y - y1) * math.tan(math.radians(2.5)); mid = (surf(up, .35) + surf(lo, .35)) / 2
    for n, s in (("left", -1), ("right", 1)):
        I[f"fuel_tank_{n}"] = dict(box=(qc + (SPARS[0] - .25) * chord(t0), qc + (SPARS[1] - .25) * chord(t0), *sorted((s * t0, s * t1)), dz(t0) - .2, dz(t1) + .25),
                                   basis=f"{FUEL_KG / 2:.0f} kg usable each; y {t0:.2f} to {t1:.2f} m; between 15% and 60% chord", shape="tank", centre=(tx, s * ty, dz(ty) + mid * chord(ty)), y=(t0, t1), spars=(front, rear))
    R["fuel"] = {"needed_m3_each_side": need, "tank_y_m": [t0, t1], "room_m3_each_side": vol(limit)}

    # Cargo. The pallet sits as far back as the inner door allows.
    pa1 = door_x - .10; pa0 = pa1 - PALLET[0]; h0 = bulk + .06
    item("pallet_463L", (pa0, pa1, -PALLET[1] / 2, PALLET[1] / 2, floor, floor + PALLET[2]), "463L master pallet, 108 x 88 x 2.25 in")
    item("cargo_load", (pa0 + .05, pa1 - .05, -PALLET[1] / 2 + .05, PALLET[1] / 2 - .05, floor + PALLET[2], floor + PALLET[2] + PALLET_LOAD_H), "1,000 kg load, 1.2 m tall, est")
    item("stretcher", (h0 + .10, h0 + .10 + LITTER[0], .55, .55 + LITTER[1], floor + .40, floor + .40 + LITTER[1] * .3), "NATO litter with poles, 2.27 x 0.58 m, on a 0.4 m stand")
    dx0 = px + .15                                       # door just behind the propeller disc
    item("side_door", (dx0, dx0 + DOOR_W, -half(dx0, floor + .7, b), -half(dx0, floor + .7, b) + .08, floor, floor + DOOR_H), "Twin Otter size, 1.27 x 1.42 m, left side")
    item("loader_standing", (dx0 + .2, dx0 + .5, -SHOULDER / 2, SHOULDER / 2, floor, floor + PERSON), "1.8 m person", "standing")
    item("roof_hatch", (h0 + .1, h0 + .1 + HATCH[0], -HATCH[1] / 2, HATCH[1] / 2, hull_at(h0 + .5, b)[5] - .06, hull_at(h0 + .5, b)[5]), "overhead escape hatch, 36 x 20 in, est")
    item("inner_door", (door_x - .04, door_x + .04, -INNER[0] / 2, INNER[0] / 2, floor, floor + INNER[1]), "2.34 x 1.60 m opening; watertight, two leaves opening aft so that water presses them shut; est")
    item("hold_floor", (h0, hinge, -1.30, 1.30, floor - .06, floor), "watertight deck, est"); I["hold_floor"]["trim"] = True
    for n in ("pallet_463L", "cargo_load", "stretcher", "loader_standing", "inner_door"):
        fit(f"{n} inside the hull structure", room(I[n]["box"], b), 0, f"the {n.replace('_', ' ')} pokes into the hull side")
    fit("side door in the hull side wall", hull_at(dx0, b)[4] + .10 - (floor + DOOR_H), 0, "the side door runs into the curved roof")
    fit("hold length for stretcher and pallet", pa0 - .05 - (h0 + .10 + LITTER[0]), 0, "the hold is too short")
    fit("clear door width with the pallet aboard", min(DOOR_W, pa0 - dx0), .61, "the pallet blocks the side door")
    fit("inner door leaves swing aft", min(half(x, z, b) for x in spread(door_x, door_x + INNER[0] / 2) for z in (max(cut(x), floor), floor + INNER[1])) - SKIN - INNER[0] / 2 - .08, 0, "the door leaves cannot fold back")
    def meet(p, q): return all(p[i] < q[i + 1] - 1e-6 and q[i] < p[i + 1] - 1e-6 for i in (0, 2, 4))
    hard = [n for n in I if I[n]["shape"] in ("box", "wheel", "void", "standing", "sitting", "tubex") and not n.endswith("_down") and "side_door" not in n]
    allowed = lambda a, c: any(a.startswith(p) and c.startswith(q) or c.startswith(p) and a.startswith(q) for p, q in
                               (("wheel_pocket", "main_wheel"), ("nose_wheel_well", "nose_wheel"), ("engine_space", "engine"), ("pilot", "seat"), ("wheel_pocket", "hold_floor")))
    hits = [f"{a} and {c}" for i, a in enumerate(hard) for c in hard[i + 1:] if meet(I[a]["box"], I[c]["box"]) and not allowed(a, c)]
    fit("no two items in the same place", -len(hits), 0, "overlap: " + "; ".join(hits))

    # Frames and watertight bulkheads.
    marks = {"bow bulkhead": well[0] - .03, "cockpit rear bulkhead": bulk + .03, "front wing frame": front, "step frame": C.STEP_X * b, "rear wing frame": rear, "ramp frame": hinge}
    frames = []
    pts_ = sorted(marks.values()); stops = [pts_[0]] + pts_[1:] + [end]
    for p, q in zip(stops, stops[1:]):
        n = max(1, math.ceil((q - p) / FRAME - 1e-9)); frames += [p + (q - p) * i / n for i in range(n)]
    solid = [marks["bow bulkhead"], marks["cockpit rear bulkhead"]]
    for m in (front, C.STEP_X * b, hinge):
        n = math.ceil((m - solid[-1]) / CELL); start = solid[-1]
        for i in range(1, n + 1):
            solid.append(m if i == n else min(frames, key=lambda f: abs(f - (start + (m - start) * i / n))))
    R.update(frames_x_m=[round(f, 2) for f in frames], watertight_bulkheads_x_m=[round(s, 2) for s in solid])
    edges = [0] + solid + [end]; big = 1e3
    # Cells: whole hull ahead of the hold and behind the hinge; under the floor in between; and the hold.
    cells = {}
    for i, (p, q) in enumerate(zip(edges, edges[1:])):
        cells["ramp space" if q == end else f"cell {i + 1}"] = (p, q, 0, floor if p >= solid[1] - 1e-6 and q <= hinge + 1e-6 else big)
    cells["hold"] = (solid[1], hinge, floor, big)
    names = list(cells)
    pairs = [(p, q) for p, q in zip(names[:-1], names[1:-1])] + [("hold", n) for n in names[1:-1]]
    def draft_with(lost):
        grid = [(x, d) for d in [.01 * b / 22.9] for x in spread(.01, end - .01, 160)]; step = (end - .02) / 161
        need_v, v, z, dz_ = C.LIMIT_KG / 1000, 0, 0, .01
        while v < need_v and z < .16 * b:
            zc = z + dz_ / 2
            v += sum(2 * half(x, zc, b) for x, _ in grid if not any(c[0] <= x <= c[1] and c[2] <= zc < c[3] for c in lost)) * step * dz_; z += dz_
        return z if v >= need_v else None
    dr = {f"{p} + {q}": draft_with([cells[p], cells[q]]) for p, q in pairs}
    worst = max(dr, key=lambda k: dr[k] or 99)
    R["flooding_level_only"] = {"worst_pair": worst, "draft_m": dr[worst], "roof_above_water_m": None if dr[worst] is None else hull_at(.3 * b, b)[5] - dr[worst],
                                "all_drafts_m": {k: None if v is None else round(v, 2) for k, v in dr.items()}}
    target("still floats, kept level, with any two neighbouring spaces flooded", 0 if dr[worst] is None else 1, 1, "too much of the hull floods at once")
    exit_z = I["roof_hatch"]["box"][5]
    target("roof hatch above water in the worst flooding case", -1 if dr[worst] is None else exit_z - dr[worst], .3, "no dry exit")
    R["side_door_sill_above_flooded_water_m"] = None if dr[worst] is None else floor - dr[worst]

    # Volumes, twice: slabs here, the 3D model in cad(), and a plain box anyone can check.
    R.update(hold_length_m=door_x - h0, hold_volume_gross_m3=slices(h0, door_x, floor, big, b), headroom_under_wing_m=ceiling - floor,
             headroom_ahead_of_wing_m=min(hull_at(x, b)[5] for x in spread(h0, le)) - SKIN - floor,
             hold_box_volume_m3=(door_x - h0) * 2 * inner * (ceiling - floor), hold_middle_behind_quarter_chord_m=(h0 + door_x) / 2 - qc,
             pallet_middle_behind_quarter_chord_m=(pa0 + pa1) / 2 - qc)
    return I, R, fits, targets, dict(h0=h0, door_x=door_x, floor=floor, end=end, hinge=hinge, solid=solid, frames=frames, cut=cut, wl=wl, px=px)


def cad(I, G, b, out):
    """3D solids, and checks that need them."""
    from build123d import Box, CenterOf, Compound, Cylinder, Face, Plane, Polyline, Pos, Rot, Solid, Sphere, Wire, export_step, export_stl
    P = C.build(b); hull = [P["hull_fore"], P["hull_aft"]]; end = G["end"]
    vol = lambda s: 0 if s is None else sum(o.volume for o in s) if isinstance(s, (list, tuple)) else s.volume
    def block(q): x0, x1, y0, y1, z0, z1 = q; return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)
    def inside(q):
        s = [h & block(q) for h in hull]; s = [i for i in s if vol(i) > 1e-6]; return s[0] if len(s) == 1 else Compound(children=[c for i in s for c in i.solids()])
    S = {}
    for n, it in I.items():
        x0, x1, y0, y1, z0, z1 = q = it["box"]; mid = Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); yc = (y0 + y1) / 2
        k = it["shape"]
        if k == "box": S[n] = inside(q) if it.get("trim") else block(q)
        elif k == "void": it["volume"] = (x1 - x0) * (y1 - y0) * (z1 - z0)
        elif k == "wheel": S[n] = mid * Rot(90, 0, 0) * Cylinder((x1 - x0) / 2, y1 - y0)
        elif k == "tubex": S[n] = mid * Rot(0, 90, 0) * Cylinder((z1 - z0) / 2, x1 - x0)
        elif k == "disc": S[n] = mid * Rot(0, 90, 0) * Cylinder((z1 - z0) / 2, .03)
        elif k == "seat": S[n] = block((x0, x1 - .1, y0, y1, z0 + .28, z0 + SEAT_H - .02)) + block((x1 - .12, x1, y0, y1, z0 + .28, z1))
        elif k in ("standing", "sitting"):
            h = z1 - z0; ball = lambda x, z: Pos(x, yc, z) * Sphere(.115)
            def limb(p, q_, r):
                d = [j - i for i, j in zip(p, q_)]; L = math.sqrt(sum(v * v for v in d))
                return Solid.make_cylinder(r, L, Plane(p, z_dir=d))
            if k == "standing":
                x = (x0 + x1) / 2; parts = [ball(x, z1 - .115), block((x - .12, x + .12, yc - .20, yc + .20, z0 + .85, z1 - .27))]
                parts += [limb((x, yc + s * .11, z0), (x, yc + s * .11, z0 + .88), .075) for s in (-1, 1)] + [limb((x, yc + s * .23, z0 + .75), (x, yc + s * .23, z1 - .30), .045) for s in (-1, 1)]
            else:
                x = x1 - .15; seat = z0 + SEAT_H
                parts = [ball(x, z1 - .115), block((x - .11, x + .12, yc - .20, yc + .20, seat + .02, z1 - .27))]
                for s in (-1, 1):
                    y = yc + s * .11; knee = (x - .55, y, seat + .12)
                    parts += [limb((x, y, seat + .09), knee, .08), limb(knee, (x0 + .12, y, z0 + .06), .06), limb((x, yc + s * .23, z1 - .35), (x - .45, yc + s * .2, seat + .30), .045)]
            S[n] = Compound(children=parts)
        elif k == "tank":
            up, lo = C.airfoil(1, .15, .03, 60); s = 1 if y0 > 0 else -1; secs = []
            for y in it["y"]:
                c = (C.ROOT if y <= C.BOOM_Y * b else C.ROOT + (C.TIP - C.ROOT) * (y / b - C.BOOM_Y) / (.5 - C.BOOM_Y)) * b
                zz = C.WING_Z * b + max(0, y - C.BOOM_Y * b) * math.tan(math.radians(2.5)); xq = C.WING_X * b - .25 * c
                at = lambda f, c_: next((c_, p[1] + (q[1] - p[1]) * (c_ - p[0]) / (q[0] - p[0])) for p, q in zip(f, f[1:]) if p[0] <= c_ <= q[0])
                line = lambda f: [at(f, SPARS[0])] + [p for p in f if SPARS[0] < p[0] < SPARS[1]] + [at(f, SPARS[1])]
                ring = line(up) + line(lo)[::-1]
                mz = .012
                secs.append(Wire(Polyline(*[(xq + p[0] * c, s * y, zz + (p[1] * .92 + mz * .08) * c) for p in ring], close=True).edges()))
            S[n] = Solid.loft(secs, ruled=True)
        elif k == "ramp":
            f, h, c = G["floor"], G["hinge"], G["cut"]
            wedge = Solid.extrude(Face(Wire(Polyline((h, -3, f), (end + .1, -3, c(end + .1)), (end + .1, -3, -1), (h, -3, -1), close=True).edges())), (0, 6, 0))
            S[n] = hull[1] & wedge; m = S[n].center(CenterOf.MASS); it["centre"] = (m.X, 0, m.Z)
    bulk_h = lambda x: 9 if x < G["h0"] or x > G["hinge"] - .01 else G["floor"]
    for i, x in enumerate(G["solid"]):
        x_ = min(x, G["hinge"] - .02); S[f"bulkhead_{i + 1}"] = inside((x_ - .01, x_ + .01, -3, 3, 0, 9 if i < 2 else G["floor"]))
        I[f"bulkhead_{i + 1}"] = dict(box=(x_ - .01, x_ + .01, -1.5, 1.5, 0, 0), basis="watertight; full height" if i < 2 else "watertight; keel to hold floor", shape="bulkhead")
    hold = inside((G["h0"], G["door_x"], -3, 3, G["floor"], 9)); extra = {"hold_volume_from_3d_model_m3": vol(hold)}
    if hasattr(hold, "solids"): extra["hold_volume_from_3d_model_m3"] = sum(s.volume for s in hold.solids())
    sp = vol(S["fuel_tank_right"]); extra["fuel_tank_volume_from_3d_model_m3"] = sp
    e = block(I["engine_space_right"]["box"]); nac = P["nacelle_right"]; e_in = block((nac.bounding_box().min.X, *I["engine_space_right"]["box"][1:]))
    out_v = vol(e_in) - vol(e_in & nac); extra["engine_space_outside_nacelle_m3"] = round(out_v, 4)
    extra["engine_overlaps_wing_m3"] = round(vol(S["engine_right"] & P["wing_centre"]), 4) + round(vol(S["engine_right"] & P["wing_right"]), 4)
    poke = {}                                              # second look at "does it fit", with the 3D shapes themselves
    for n in ("pallet_463L", "cargo_load", "stretcher", "inner_door", "nose_wheel_up", "main_wheel_left_up", "main_wheel_right_up"):
        poke[n] = vol(S[n]) - sum(sum(i.volume for i in c.solids()) for c in (S[n] & h for h in hull) if c is not None and hasattr(c, "solids"))
    extra["items_outside_3d_hull_m3"] = {n: round(v, 4) for n, v in poke.items()}
    bad = [n for n, s in S.items() if not s.is_valid]; extra["invalid_solids"] = bad
    (out / "stl").mkdir(parents=True, exist_ok=True)
    for f in (out / "stl").glob("*.stl"): f.unlink()
    for n, s in S.items(): export_stl(s, str(out / "stl" / f"{n}.stl"), tolerance=.003, angular_tolerance=.2); s.label = n
    for n, s in P.items():
        if not n.startswith("blade"): export_stl(s, str(out / "stl" / f"shape_{n}.stl"), tolerance=.004, angular_tolerance=.16); s.label = "shape_" + n
    export_step(Compound(children=list(S.values()) + [s for n, s in P.items() if not n.startswith("blade")]), str(out / "layout.step"))
    # Shell parts: the middle of the surface, which is where the weight of a thin skin sits.
    skins = {}
    for n, s in P.items():
        if n.startswith(("blade", "spinner")): continue
        # Leave out faces that only join two solids: at the hull step and the wing joints.
        join = lambda c: n.startswith("hull") and abs(c.X - C.STEP_X * b) < .001 or n.startswith("wing") and abs(abs(c.Y) - C.BOOM_Y * b) < .001
        fs = [f for f in s.faces() if not join(f.center(CenterOf.MASS))]; A = sum(f.area for f in fs); skins[n] = [sum(f.area * getattr(f.center(CenterOf.MASS), a) for f in fs) / A for a in "XYZ"] + [A]
    a = {n: skins.pop(n) for n in ("hull_fore", "hull_aft")}; A = sum(v[3] for v in a.values())
    skins["hull"] = [sum(v[i] * v[3] for v in a.values()) / A for i in range(3)] + [A]
    return extra, skins, S


def reshape(name):
    """Change the concept in memory only. Each entry is a proposal to test, not a decision."""
    stern, wing, wide = {"longer stern": (1, 0, 0), "raised wing": (0, 1, 0), "wider, shallower stern": (0, 0, 1), "longer and wider stern": (1, 0, 1), "same, wing up 0.2 m": (1, .45, 1), "all, wing up 0.46 m": (1, 1, 1)}[name]
    s0, e0 = C.STEP_X, C.AFT[-1][0]; C_AFT = []
    for x, k, cy, cz, sy, sz, t in C.AFT:
        u = (x - s0) / (e0 - s0)                                # 0 at the step, 1 at the tail
        if wide:                                                # the V flattens and the sides stay wide toward the tail
            cy += u * (.058 - .036); sy += u * (.062 - .040); k += .014 * math.sin(math.pi * min(1, u * 1.2)); cz = max(k + .006, cz)
        C_AFT.append((x + stern * u * .05, k, cy, cz, sy, sz + wing * .02, t + wing * .02))
    C.AFT = C_AFT
    if wing:
        C.FORE = [(x, k, cy, cz, sy, sz + wing * .02 * min(1, x / .128), t + wing * .02 * min(1, x / .128)) for x, k, cy, cz, sy, sz, t in C.FORE]
        C.WING_Z += wing * .02; C.ENGINE_Z += wing * .02


def compare(b):
    """Table of the main numbers for each proposed shape."""
    keep = {n: getattr(C, n) for n in ("FORE", "AFT", "WING_Z", "ENGINE_Z")}; rows = []
    for name in ("concept", "longer stern", "raised wing", "wider, shallower stern", "longer and wider stern", "same, wing up 0.2 m", "all, wing up 0.46 m"):
        for n, v in keep.items(): setattr(C, n, v)
        if name != "concept": reshape(name)
        _, R, fits, targets, _ = layout(b)
        rows.append((name, R["hold_floor_above_keel_m"], R["ramp_skin_cut_above_still_water_m"], R["ramp_length_m"], R["ramp_angle_flat_panel_deg"],
                     R["rear_opening_tallest_load_m"]["463L pallet, 2.24 m wide"], R["hold_length_m"], slices(0, C.AFT[-1][0] * b, 0, 1e3, b), "; ".join(f[0] for f in fits if not f[3]) or "fits"))
    for n, v in keep.items(): setattr(C, n, v)
    print(f"{'shape':24}{'floor':>7}{'cut':>7}{'ramp':>7}{'angle':>7}{'load':>7}{'hold':>7}{'hull m3':>9}  fit\n{'':24}{'m':>7}{'m':>7}{'m':>7}{'deg':>7}{'m':>7}{'m':>7}")
    for r_ in rows: print(f"{r_[0]:24}" + "".join(f"{v:7.2f}" for v in r_[1:7]) + f"{r_[7]:9.1f}  {r_[8]}")
    print("cut = lowest cut in the skin above still water; load = tallest load on a 463L pallet, pallet included")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--span", type=float, default=C.SPAN); p.add_argument("--checks-only", action="store_true"); p.add_argument("--draw-anyway", action="store_true")
    p.add_argument("--try", dest="shapes", choices=["all"], help="compare proposed shapes")
    o = p.parse_args(); b = o.span
    if o.shapes: return compare(b)
    normal = abs(b - C.SPAN) < 1e-9
    out = ROOT / "output" / ("layout" if normal else f"layout_{b:g}"); out.mkdir(parents=True, exist_ok=True)
    I, R, fits, targets, G = layout(b)
    r = lambda v: round(v, 3) if isinstance(v, float) else [r(i) for i in v] if isinstance(v, (list, tuple)) else {k: r(i) for k, i in v.items()} if isinstance(v, dict) else v
    bad = [f for f in fits if not f[3]]; missed = [t for t in targets if not t[3]]
    print(f"\nSPAN {b:g} m, weight {C.LIMIT_KG} kg\n\nFITS")
    for n, v, least, ok, why in fits: print(f"  {'ok  ' if ok else 'FAIL'} {n}: {v:.2f} (needs {least:.2f})")
    print("\nTARGETS")
    for n, v, least, ok, why in targets: print(f"  {'ok  ' if ok else 'MISS'} {n}: {v:.2f} (target {least:.2f})" + ("" if ok else f"  {why}"))
    R["fit_failures"] = [f"{n}: {why}" for n, _, _, _, why in bad]; R["missed_targets"] = [f"{n}: {why}" for n, _, _, _, why in missed]
    skins = None
    if (not bad or o.draw_anyway) and not o.checks_only:
        extra, skins, _ = cad(I, G, b, out); R.update(extra)
        if extra["engine_space_outside_nacelle_m3"] > .001: bad.append(("engine space inside the nacelle", 0, 0, False, "the engine does not fit its nacelle")); R["fit_failures"].append("engine outside nacelle")
    R["span_m"] = b; R["ramp_hinge_z_m"], R["ramp_swing_deg"] = G["floor"], math.degrees(math.atan2(G["cut"](G["end"]) - G["floor"], G["end"] - G["hinge"])) + R["ramp_angle_keel_on_ground_deg"]
    R["step_x_m"], R["main_wheel_up_x_z_m"] = C.STEP_X * b, [I["main_wheel_right_up"]["box"][0] + MAIN[0] / 2, I["main_wheel_right_up"]["box"][4] + MAIN[0] / 2]
    R["side_door_box_m"] = I["side_door"]["box"]
    (out / "layout.json").write_text(json.dumps(r(R), indent=2)); print("\nRESULTS\n" + json.dumps(r(R), indent=1))
    if bad:
        sys.exit(f"\nSTOPPED: at {b:g} m span the layout does not fit.\n" + "\n".join(f"  - {n}: {why}." for n, _, _, _, why in bad))
    if skins:
        dest = (HERE if normal else out) / "layout_items.csv"
        with open(dest, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n"); w.writerow(["item", "x", "y", "z", "basis"])
            row = lambda n, c, t: w.writerow([n, *(f"{v + 0:.3f}" for v in c), t])
            for n, it in I.items():
                x0, x1, y0, y1, z0, z1 = it["box"]; c = it.get("centre", ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
                if it["shape"] == "bulkhead": c = (c[0], 0, (hull_at(c[0], b)[0] + (hull_at(c[0], b)[5] if "full" in it["basis"] else G["floor"])) / 2)
                row(n, c, it["basis"])
            for n, (x, y, z, A) in sorted(skins.items()): row(f"skin_{n}", (x, y, z), f"middle of the outer surface, {A:.1f} m2, from the 3D model")
        print(f"\nwrote {dest.relative_to(ROOT)} and {out.relative_to(ROOT)}/layout.step")


SOURCES = """
[S1] EASA type-certificate data sheet IM.E.078 issue 02, 17 March 2022: PT6A-60A length 1,831 mm, diameter 464 mm, 221 kg dry, 783 kW, 1,700 rpm. easa.europa.eu/en/downloads/7669/en
[S2] Hartzell and Raisbeck five-blade propeller for the King Air 350, 106 in. hartzellprop.com/?p=16647
[S3] 463L master pallet, 88 x 108 x 2.25 in. en.wikipedia.org/wiki/463L_master_pallet
[S4] Army and NATO litter with poles, 227 x 58 x 17 cm, from a search extract of a military table. Page not opened.
[S5] Goodyear Aviation Data Section 2022, largest inflated sizes. goodyearaviation.com/resources/pdf/Data-Section-2022.pdf
[S6] De Havilland Twin Otter Series 400 page, left cabin door 1.27 x 1.42 m, from a search extract. dehavilland.com/twin-otter
"""

if __name__ == "__main__":
    main()
