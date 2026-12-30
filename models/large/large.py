"""The larger Sea Duck, drawn from a few numbers. Any runway weight from 12 to 20 tonnes.

    source tools/setup/activate.sh
    python models/large/large.py                      17 t with the 35.2 m wing, writes output/large/ and the STEP file
    python models/large/large.py --wing short         17 t with the 32.5 m wing
    python models/large/large.py --tonnes 14          another size, from the first generator
    python models/large/large.py --checks-only        numbers only, no 3D
    python models/large/large.py --open 55            rear cover raised
    python models/large/large.py --version fuel_cell  hydrogen version F2 of AP-026, or hydrogen_turbine for H1 (versions.py)

The 17-tonne sizes, engine and propeller come from the second generator (analysis/AP-022), frozen in analysis/AP-024_long-wing/inputs/generator2.json.
Other sizes, and the 17-tonne aircraft exactly as AP-019 checked it (--wing ap019), come from the first one: analysis/AP-019_large-aircraft/inputs/generator.json.
People, pallets, tyres, doors and engines keep their real size. Everything is then placed and measured again.
Axes: x from the nose toward the tail, y to the right wing, z up from the keel. Metres. "est" marks our own estimate.
An outer shape and a space plan for study. Not a design to build.
"""
import argparse, json, math, pathlib, sys
import numpy as np
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
FROZEN = ROOT / "analysis/AP-019_large-aircraft/inputs/generator.json"
FROZEN2 = ROOT / "analysis/AP-024_long-wing/inputs/generator2.json"
SLIM = np.array(json.load(open(ROOT / "analysis/AP-006_hull-shape/inputs/stern_deck.json"))["hull_stations_m"])      # hull lines of the slim aircraft, m
SLIM_W, SLIM_DOOR, SLIM_TAIL, SLIM_STEP, SLIM_FLOOR = 2.082, 9.152, 13.345, 8.016, 1.348

# ---- real sizes, m and kg
SIT, SEAT, SHOULDER, REACH, PERSON = .94, .40, .52, 1.00, 1.80        # models/layout, est
FRAME, BEAM, GAP = .10, .12, .05                                     # frame depth, floor beam depth, least gap: models/layout, est
TYRES = [dict(name="6.50-10, 14 ply", d=.561, w=.169, loaded=.231, kg=3510, kt=160), dict(name="8.50-10, 14 ply", d=.652, w=.221, loaded=.259, kg=3946, kt=104), dict(name="8.50-10, 16 ply", d=.652, w=.221, loaded=.259, kg=4491, kt=104)]
# Goodyear 2022 data section, largest inflated sizes: 22.1 x 6.65 in and 25.65 x 8.70 in; rated 7,738, 8,700 and 9,900 lb. The 14 ply is rated to 120 mph.
EURO = (1.20, .80, .144); P463 = (2.743, 2.235, .057)                 # Euro pallet; 463L pallet, 108 x 88 in
SIDE_DOOR = (1.27, 1.42); HATCH = (.914, .508)                        # Twin Otter cabin door; 36 x 20 in roof hatch
ENGINES = [dict(name="PT6A-67 size", kw=1268, l=1.87, w=.47, h=.70, kg=259), dict(name="PW121", kw=1603, l=2.13, w=.635, h=.79, kg=423), dict(name="PW127 size", kw=2051, l=2.13, w=.72, h=.84, kg=481)]
CERTIFIED = {"CT7-9C": dict(name="GE CT7-9C", kw=1394, l=2.438, w=.660, h=.737, kg=365.1)}      # EASA IM.E.010 issue 10, sections 4 and 5: size with its propeller gearbox, dry weight
# PW121: length, width, weight and power from EASA IM.E.041. Its height, and most of the other two rows, are recalled.
CARS = {"Small four-wheel-drive car": (3.65, 1.65, 1.73, 1135), "Small hatchback": (3.65, 1.64, 1.55, 1000), "Kei pickup truck": (3.40, 1.48, 1.77, 720), "Farm utility vehicle": (2.95, 1.57, 1.90, 700)}   # recalled, rounded; no mirrors


def solve(f, lo, hi):
    s = f(lo) > 0
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if (f(m) > 0) == s else (lo, m)
    return (lo + hi) / 2


def inputs(kg, wing=None):
    """Read or interpolate the generator's numbers for this weight. wing: "long" or "short" for AP-022's aircraft, None for AP-018's."""
    if wing:
        q = json.load(open(FROZEN2))["rows"][wing]
        if kg != q["run_kg"]: raise SystemExit(f"The {wing} wing is only frozen at {q['run_kg']} kg.")
        return q
    rows = json.load(open(FROZEN))["rows"]; w = [r["run_kg"] for r in rows]
    if not w[0] <= kg <= w[-1]: raise SystemExit(f"Choose a weight between {w[0]} and {w[-1]} kg.")
    j = max(0, min(len(w) - 2, sum(x <= kg for x in w) - 1)); a, b = rows[j], rows[j + 1]; t = (kg - w[j]) / (w[j + 1] - w[j])
    def mix(p, q):
        if isinstance(p, dict): return {k: mix(p[k], q[k]) for k in p}
        if isinstance(p, list): return [mix(u, v) for u, v in zip(p, q)] if p and not isinstance(p[0], str) else p
        return p + t * (q - p)
    return mix(a, b)


class Large:
    """One aircraft. wing_forward and wheel_pct move the wing and the main wheels; hull_width overrides the generator.

    engine_up raises the engines and propellers above the booms, engine_forward moves them ahead, strip is the depth of the spray strips. All in metres."""
    version = "kerosene"                                             # hydrogen versions are added afterwards by versions.py
    def __init__(s, kg=17000, wing_forward=0., wheel_pct=36., track=4.1, hull_width=None, step_back=0., roof_back=False, lip=.20, wing=None, engine_up=0., engine_forward=0., strip=0.):
        q = s.q = inputs(kg, wing); s.kg = kg; L = s.L = q["length_scale"]; s.width = hull_width or q["hull_width_m"]; wide = s.width / SLIM_W
        s.st = SLIM * np.array([L, L, wide, L, wide, L, L]); s.step, s.door, s.tail = SLIM_STEP * L, SLIM_DOOR * L, SLIM_TAIL * L; s.top = float(s.st[:, 6].max()); s.ground = -.25
        s.floor = SLIM_FLOOR * L; s.edge = s.floor + lip * L
        # wing
        s.b, s.root, s.tip, s.wz = q["span_m"], q["root_m"], q["tip_m"], q["wing_z_m"]; s.by, s.ez = q["boom_y_m"], q["engine_z_m"]; s.wx = q["wing_x_m"] - wing_forward; s.px = q["prop_x_m"] - wing_forward - engine_forward; s.pz = s.ez + engine_up; s.pd = q["prop_m"]; s.strip = strip
        y = np.linspace(0, s.b / 2, 2001); c = s.chord(y); s.area = 2 * float(np.trapezoid(c, y) if hasattr(np, "trapezoid") else np.trapz(c, y)); s.mac = float((c ** 2).sum() / c.sum()); s.le = s.wx - .25 * s.mac; s.dz = lambda y: np.maximum(0, abs(y) - s.by) * math.tan(math.radians(2.5))
        s.under = s.wz - .058 * s.root                                 # lowest point of a 15% thick, 3% cambered section
        s.cover = max(10.0 * L, s.wx + .75 * s.root + .12)             # the lifting cover hinges behind the wing and flaps
        s.engine = CERTIFIED[q["engine"]] if "engine" in q else next(e for e in ENGINES if e["kw"] >= q["kw"] * .999); s.nac_r = max(s.engine["h"], s.engine["w"]) / 2 + .22      # est: 0.22 m for mounts, exhaust and cowling
        s.reshape(step_back, roof_back)
        # tail: the generator's areas and arm
        s.tx, s.tc, s.th, s.tz = q["tail_x_m"], q["tail_chord_m"], .245 * 22.9 * L, s.ez + .27 * L; s.fins = q["fin_rows"]
        s.length = max(x + c for z, x, c in s.fins)
        # cockpit: as far forward as real people fit
        s.ceiling = min(s.under, s.top - FRAME) - .03; s.cockpit(); s.h0 = s.bulk + .06
        # wheels: two tyres in line on each side, folded under the hold floor
        s.tyre = next(y for y in TYRES if y["kg"] >= .87 * kg / 4); s.wheel_pct, s.track = wheel_pct, track * L / 1.1642; s.cgz = 2.90 * L / 1.164; s.gx = s.le + wheel_pct / 100 * s.mac + (s.cgz - s.ground) * math.tan(math.radians(15)); s.pitch = s.tyre["d"] + .10; s.axle = s.ground + s.tyre["loaded"]
        s.wheels(); s.nose_wheel(); s.float_y = q["float_y_m"]

    def reshape(s, back, roof):
        """Two changes to the generator's hull: the step moved back, and the roof kept at full height as far as the cover's hinge."""
        old = s.st.copy(); f = lambda x, k: float(np.interp(x, old[:, 0], old[:, k])); s0, s1 = s.step, s.step + back; fore = old[old[:, 0] <= s0 + 1e-6]
        if back: rows = [list(r) for r in fore] + [[s1, *fore[-1][1:]], [s1 + .001] + [f(s1 + .001, k) for k in range(1, 7)]] + [list(r) for r in old if r[0] > s1 + .01]; s.st = np.array(rows); s.step = s1
        if roof:
            xc, top = s.cover + .05, s.top; st = [list(r) for r in s.st]; st = sorted(st + [[xc] + [float(np.interp(xc, s.st[:, 0], s.st[:, k])) for k in range(1, 7)]]); t0, t1 = float(np.interp(xc, old[:, 0], old[:, 6])), old[-1, 6]
            for r in st:
                if r[0] > s.door: lift = (top - t1) / (t0 - t1) if r[0] > xc else None; new = top if lift is None else t1 + (r[6] - t1) * lift; r[5] += .6 * (new - r[6]); r[6] = new
            s.st = np.array(st)

    # ---- hull shape
    def row(s, x): return [float(np.interp(x, s.st[:, 0], s.st[:, k])) for k in range(1, 7)]
    def half(s, x, z):
        k, cy, cz, sy, sz, t = s.row(x)
        if z <= k or z >= t: return 0.
        if z < cz: return cy * (z - k) / (cz - k)
        if z < sz: return cy + (sy - cy) * (z - cz) / (sz - cz)
        return sy * (1 - ((z - sz) / (t - sz)) ** 2) ** (1 / 2.6)
    def bottom(s, x, y): k, cy, cz, *_ = s.row(x); return k + (cz - k) * min(1, abs(y) / cy)
    def chord(s, y): y = np.abs(y); return np.where(y <= s.by, s.root, s.root + (s.tip - s.root) * (y - s.by) / (s.b / 2 - s.by))
    def deck_z(s, x): return s.floor + (s.edge - s.floor) * (x - s.door) / (s.tail - s.door)
    def room(s, x0, x1, y, z0, z1, skin=FRAME):
        """Smallest gap between a box and the inside of the frames. Negative means that it pokes out."""
        return min(s.half(x, z) for x in np.linspace(x0, x1, 25) for z in (z0 - skin, z1 + skin)) - skin - y

    # ---- people
    def cockpit(s, view=15.):
        """Seat two people as far forward as they fit, then lower the nose in front of the windscreen until they see 15 degrees down over it (est)."""
        for hip in np.arange(1.6, 6, .02):
            head = next((z for z in np.arange(s.row(hip)[5] - FRAME, 1.5, -.01) if s.room(hip - .15, hip + .15, .45 + .12, z - .25, z) >= GAP), None)
            if head is None: continue
            cf = head - SIT - SEAT; feet = s.room(hip - REACH, hip - REACH + .3, .45 + .12, cf, cf + .3); sh = s.room(hip - .15, hip + .15, .45 + SHOULDER / 2, cf + SEAT + .4, cf + SEAT + .7); under = cf - .06 - max(s.bottom(x, .3) for x in (hip - REACH, hip))
            if feet >= 0 and sh >= GAP and under >= .60: break
        else: raise SystemExit("two people do not fit in the nose")
        s.hip, s.cf, s.head, s.eye, s.bulk = float(hip), float(cf), float(head), float(head - .12), float(hip) + .50; s.view = view; lo, hi = s.hip - 1.05, s.hip - .30      # foot and top of the windscreen
        old = s.st.copy(); f = lambda x, k: float(np.interp(x, old[:, 0], old[:, k])); xs = sorted(set(old[:, 0]) | set(np.linspace(lo, hi, 4))); line = lambda x: s.eye - math.tan(math.radians(view)) * (s.hip - x); new = []
        for x in xs:
            r = [x] + [f(x, k) for k in range(1, 7)]; top = r[6] if x >= hi else min(r[6], line(x)) if x <= lo else min(r[6], line(lo) + (f(hi, 6) - line(lo)) * (x - lo) / (hi - lo)); r[6] = top; r[5] = min(r[5], top - .02) if x < .3 else min(r[5], top - .12); new.append(r)
        s.nose_cut = max(o - n[6] for o, n in ((f(n[0], 6), n) for n in new)); s.st = np.array(new); s.glass = (lo, hi)

    # ---- wheels
    def wheels(s):
        """Main wheels folded under the hold floor. The swing arms stand just ahead of the step, where the hull is deepest."""
        r, w = s.tyre["d"] / 2, s.tyre["w"]; s.bay_x = (s.gx - s.pitch / 2 - r - GAP, s.gx + s.pitch / 2 + r + GAP); s.bay_top = s.floor - BEAM; s.arm_x = min(s.step - .08, s.gx + .15), min(s.step - .08, s.gx + .15) - .30; s.arm = s.fold_arms()
        s.up_y, s.up_z = s.arm["folded"] if s.arm else (.9, s.bay_top - .36); s.tilt = s.arm["tilt_deg"] if s.arm else 0.; s.bay_z = (s.up_z - r - GAP, s.bay_top); s.bay_y = (.55, s.up_y + w / 2 + .04)
        s.bay_room_under = min(s.up_z - r - s.bottom(x, s.up_y) for x in np.linspace(*s.bay_x, 9))

    def fold_arms(s, n=1000000, seeds=6):
        """Search for two arms that carry the wheels from the ground to a space under the floor, staying inside the hull.

        Each arm end moves between two known places, so its hinge must lie on the line halfway between them. We try many ends and keep the
        pair with the best angles between arm and leg. Then the whole swing is followed in small steps. Pin positions only: no strength check.
        """
        s.arm_choices = 0; good = [m for m in (s._fold(n, k) for k in range(seeds)) if m]; return min(good, key=lambda m: -m["least_angle_deg"] + .5 * abs(m["tilt_deg"])) if good else None

    def _fold(s, n, seed):
        g = np.random.default_rng(seed); u = lambda a, b: g.uniform(a, b, n); r, w, T = s.tyre["d"] / 2, s.tyre["w"], s.track / 2; bay = np.linspace(s.gx - s.pitch / 2 - r, s.gx + s.pitch / 2 + r, 7); zz = np.linspace(.2, 1.9, 171)
        at = lambda xs: np.array([min(s.half(x, z) for x in xs) for z in zz]); arm_w, bay_w = at(s.arm_x), at(bay); inside = lambda P: np.interp(P[:, 1], zz, arm_w) - P[:, 0]; phi = np.radians(u(-8, 20)); c, i = np.cos(phi), np.sin(phi); turn = lambda v: np.stack([c * v[:, 0] - i * v[:, 1], i * v[:, 0] + c * v[:, 1]], 1)
        D, U = np.array([T, s.axle]), np.stack([u(.70 * s.width / 2, .84 * s.width / 2), u(s.bay_top - r - .09, s.bay_top - r - .03)], 1); a, b = (np.stack([-u(.14, .30), u(-.05, .45)], 1) for _ in range(2)); ok = np.linalg.norm(a - b, axis=1) > .16
        for y, z in ((-1, -1), (-1, 1), (1, -1), (1, 1)): p = turn(np.tile([y * w / 2, z * r], (n, 1))) + U; ok &= (p[:, 1] < s.bay_top - .03) & (p[:, 0] < np.interp(p[:, 1], zz, bay_w) - .03)
        under = np.max([[s.bottom(x, v) for v in np.linspace(.6, 1.2, 25)] for x in bay], axis=0); ok &= U[:, 1] - r * np.abs(c) - w / 2 * np.abs(i) > np.interp(U[:, 0], np.linspace(.6, 1.2, 25), under) + .03
        A1, A2, B1, B2 = D + a, turn(a) + U, D + b, turn(b) + U; ok &= (A2[:, 1] < s.bay_top - .04) & (B2[:, 1] < s.bay_top - .04)
        def hinge(p, q): m, d = (p + q) / 2, q - p; k = np.stack([-d[:, 1], d[:, 0]], 1) / np.linalg.norm(d, axis=1)[:, None]; k *= -np.sign(k[:, :1]); return m + u(0, .9)[:, None] * k
        PA, PB = hinge(A1, A2), hinge(B1, B2)
        for P in (PA, PB): ok &= (inside(P) > .06) & (P[:, 0] > .3) & (P[:, 1] > .25) & (P[:, 1] < s.bay_top - .04)
        ok &= PB[:, 1] - PA[:, 1] > .14
        def sine(p, q, v, z): d, e = q - p, z - v; return (d[:, 0] * e[:, 1] - d[:, 1] * e[:, 0]) / np.linalg.norm(d, axis=1) / np.linalg.norm(e, axis=1)
        t = [sine(PA, A1, A1, B1), sine(PA, A2, A2, B2), sine(PB, B1, A1, B1), sine(PB, B2, A2, B2)]; best = np.min(np.abs(t), 0); ok &= (np.sign(t[0]) == np.sign(t[1])) & (np.sign(t[2]) == np.sign(t[3])) & (best > .30); s.arm_choices += int(ok.sum())
        for j in sorted(np.where(ok)[0], key=lambda j: -best[j] + .5 * abs(phi[j]))[:40]:
            path = s.follow(PA[j], PB[j], A1[j], B1[j], A2[j], D)
            if path is None: continue
            top = max(y[1] + r * abs(math.cos(f)) + w / 2 * abs(math.sin(f)) for y, f in path)
            if top < s.bay_top - .005: return dict(lower_hinge=PA[j].tolist(), upper_hinge=PB[j].tolist(), lower_end_down=A1[j].tolist(), upper_end_down=B1[j].tolist(), lower_end_up=A2[j].tolist(), upper_end_up=B2[j].tolist(), lower_arm_m=float(np.linalg.norm(A1[j] - PA[j])), upper_arm_m=float(np.linalg.norm(B1[j] - PB[j])), folded=U[j].tolist(), tilt_deg=float(np.degrees(phi[j])), least_angle_deg=float(np.degrees(np.arcsin(best[j]))), gap_to_floor_beams_in_swing_m=float(s.bay_top - top), path=[[round(float(y[0]), 3), round(float(y[1]), 3), round(math.degrees(f), 1)] for y, f in path])
        return None

    @staticmethod
    def follow(PA, PB, A1, B1, A2, D, steps=40):
        """Turn the lower arm in small steps and find the leg each time. None if the arms lock on the way or miss the folded place."""
        LA, LB, C = np.linalg.norm(A1 - PA), np.linalg.norm(B1 - PB), np.linalg.norm(B1 - A1); th0, th1 = (math.atan2(*(p - PA)[::-1]) for p in (A1, A2)); B = B1; out = []; rel = D - A1; a0 = math.atan2(*(B1 - A1)[::-1])
        for k in range(steps + 1):
            th = th0 + (th1 - th0) * k / steps; A = PA + LA * np.array([math.cos(th), math.sin(th)]); d = PB - A; L = np.linalg.norm(d)
            if L > C + LB or L < abs(C - LB): return None
            x = (C * C - LB * LB + L * L) / (2 * L); h = math.sqrt(max(0, C * C - x * x)); e = d / L; opts = [A + x * e + m * h * np.array([-e[1], e[0]]) for m in (1, -1)]; B = min(opts, key=lambda q: np.linalg.norm(q - B)); f = math.atan2(*(B - A)[::-1]) - a0; f = (f + math.pi) % (2 * math.pi) - math.pi
            out.append((A + np.array([math.cos(f) * rel[0] - math.sin(f) * rel[1], math.sin(f) * rel[0] + math.cos(f) * rel[1]]), f))
        return out

    def nose_wheel(s):
        """One main-size tyre. The leg folds forward under the cockpit floor."""
        r, w = s.tyre["d"] / 2, s.tyre["w"]; s.nose = None
        for nx in np.arange(1.5, s.bulk + .8, .02):
            pivot = min(s.cf, s.floor if nx > s.bulk else s.cf) - .06 - r - GAP; leg = pivot - s.axle; x = nx - leg
            if x - r < .15: continue
            gap = s.room(x - r, x + r, w / 2, pivot - r, pivot + r, .05)
            if gap >= GAP: s.nose = dict(x=float(nx), pivot=float(pivot), leg=float(leg), folded_x=float(x), gap_m=gap); return

    # ---- what fits
    def load_room(s, w, x0, x1, aft=False):
        """Tallest box of width w that passes from the hold out over the rear deck (or stays in the hold)."""
        for h in np.arange(2.4, 0, -.01):
            if aft: ok = all(s.half(x, z) - FRAME - GAP >= w / 2 for x in np.linspace(s.door, s.cover, 7) for z in (s.deck_z(x) + .06, s.deck_z(x) + h + FRAME))
            else: ok = s.floor + h + GAP <= s.ceiling and all(s.half(x, z) - FRAME - GAP >= w / 2 for x in np.linspace(x0, x1, 5) for z in (s.floor + .02, s.floor + h + FRAME))
            if ok: return round(float(h), 2)
        return 0.
    def hold(s):
        L = s.door - s.h0; z = np.linspace(s.floor + .05, s.floor + 1.2, 12); wmin = 2 * (min(s.half(x, v) for x in np.linspace(s.h0, s.door, 9) for v in z) - FRAME); xs = np.linspace(s.h0, s.door, 61); hs = np.linspace(s.floor, s.top, 81)
        area = lambda x: 2 * float(np.mean([max(0, s.half(x, v) - FRAME) if v < s.row(x)[5] - FRAME else 0 for v in hs])) * (s.top - s.floor); vol = float(np.mean([area(x) for x in xs])) * L
        pack = {"one crossways plus one lengthways": (2.0 + 3 * GAP, int((L - .6) // .85) + int((L - .6) // 1.25)), "two lengthways": (1.6 + 3 * GAP, 2 * int((L - .6) // 1.25)), "one row crossways": (1.2 + 2 * GAP, int((L - .6) // .85))}      # 0.6 m left clear by the crew door
        how = max((k for k in pack if pack[k][0] <= wmin + 1e-6), key=lambda k: pack[k][1]); fits = {}
        for n, (l, w, h, kg) in {**CARS, "463L pallet with a 1.2 m load": (*P463[:2], P463[2] + 1.2, 3000), "Euro pallet with a 1.5 m load": (*EURO[:2], EURO[2] + 1.5, 750)}.items():
            a, b = s.load_room(w, s.door - l - .1, s.door), s.load_room(w, 0, 0, True); fits[n] = dict(length_m=l, width_m=w, height_m=round(h, 2), kg=kg, tallest_in_hold_m=a, tallest_through_rear_m=b, fits=bool(min(a, b) >= h and l + .7 <= L))
        return dict(length_m=round(L, 2), clear_width_m=round(wmin, 2), headroom_m=round(s.ceiling - s.floor, 2), volume_m3=round(vol, 1), euro_pallets=pack[how][1], euro_pattern=how, fits=fits)
    def tank(s, kg, density=800, front=.15, rear=.60):
        """Where the fuel sits: between the spars, starting just outside the hull. 85% usable, 8% lost to skins (est)."""
        xs = np.linspace(front, rear, 40); t = 5 * .15 * (.2969 * xs ** .5 - .126 * xs - .3516 * xs ** 2 + .2843 * xs ** 3 - .1015 * xs ** 4) * 2; a = float(t.mean()) * (rear - front) * .92; y = np.linspace(s.width / 2 + .15, .47 * s.b, 800)
        cut = np.abs(y - s.by) > .3; dv = np.where(cut, a * s.chord(y) ** 2, 0) * (y[1] - y[0]) * .85; V = np.cumsum(dv); need = kg / density / 2; j = int(np.searchsorted(V, need)); m = slice(0, max(j, 1)); c = s.chord(y[m]); wt = dv[m] / dv[m].sum()
        return dict(room_kg=2 * float(V[-1]) * density, out_to_y=float(y[min(j, len(y) - 1)]), x=float((wt * (s.wx + (front + rear) / 2 * c - .25 * c)).sum()), z=float(s.wz + .02 * s.root + (wt * s.dz(y[m])).sum()))
    def clear(s):
        r = s.pd / 2; z = np.linspace(s.row(s.px)[0] + .001, s.row(s.px)[5] - .001, 300); side = min(math.hypot(s.by - s.half(s.px, v), s.pz - v) for v in z) - r
        return dict(propeller_to_hull_m=side, propeller_to_ground_m=s.pz - r - s.ground, propeller_tips_apart_m=2 * (s.by - r), propeller_to_wing_front_m=s.wx - .25 * s.root - s.px - .15, tail_strike_deg=math.degrees(math.atan((s.row(s.tail)[0] - s.ground) / (s.tail - s.gx))), cover_to_wing_m=s.cover - (s.wx + .75 * s.root), fin_bottom_above_ground_m=s.fins[0][0] - s.ground, engine_back_to_front_spar_m=s.wx - .10 * s.root - (s.px + .15 + s.engine["l"]))


# ------------------------------------------------------------------ 3D, only needed for the pictures and the STEP file
def build(s, open_deg=0., wheels="down", inside=True):
    sys.path[:0] = [str(ROOT / "models/concept")]
    from build123d import Box, Cylinder, Plane, Pos, Rot, Solid, Wire
    import concept as C
    P = {}; L = s.L; poly = lambda pts: Wire.make_polygon([tuple(map(float, p)) for p in pts], close=True); loft = lambda c: Solid.loft(c, ruled=True)
    def cut(x, lo=None, hi=None):
        k, cy, cz, sy, sz, t = s.row(x); m = [k] + list(np.linspace(k, cz, 3)[1:]) + list(np.linspace(cz, sz, 3)[1:]) + [sz + (t - sz) * math.sin(math.pi / 2 * i / 7) for i in range(1, 7)]
        if hi is not None: m = list(np.linspace(k, hi, 10))
        y = lambda z: cy * (z - k) / (cz - k) if z < cz else cy + (sy - cy) * (z - cz) / (sz - cz) if z < sz else sy * max(0, 1 - ((z - sz) / (t - sz)) ** 2) ** (1 / 2.6)
        R = [(max(y(z), .001), z) for z in m]; return poly([(x, a, z) for a, z in R] + ([(x, .002, t), (x, -.002, t)] if hi is None else []) + [(x, -a, z) for a, z in reversed(R)])
    def shell(x, wall=.06, n=12):
        t = s.row(x)[5]; lo = s.deck_z(x); zs = lo + (t - .002 - lo) * np.sin(np.linspace(0, math.pi / 2, n)); o = [(s.half(x, z), z) for z in zs]; i = [(max(y - wall, .01), max(lo, lo + (z - lo) * (t - wall - lo) / (t - lo))) for y, z in o]; ring = lambda q: q + [(-y, z) for y, z in reversed(q)]; return poly([(x, y, z) for y, z in ring(o) + ring(i)[::-1]])
    xs = lambda a, b: sorted({round(a, 4), round(b, 4)} | {round(v, 4) for v in s.st[:, 0] if a + .01 < v < b - .01})
    P["hull_front"] = loft([cut(x) for x in xs(0, s.step)]); P["hull_rear"] = loft([cut(x) for x in xs(s.step + .001, s.door)]); P["hull_stern"] = loft([cut(x, hi=s.deck_z(x)) for x in xs(s.door, s.tail)]); P["hull_roof"] = loft([shell(x) for x in xs(s.door, s.cover)])
    hz = s.row(s.cover)[5]; P["cover"] = Pos(s.cover, 0, hz) * Rot(0, -open_deg, 0) * Pos(-s.cover, 0, -hz) * loft([shell(x) for x in xs(s.cover, s.tail)])
    foil = lambda x, y, z, c, t, camber=0.: C.section(lambda a, h: (x + a, y, z + h), c, t, camber); w = lambda y, k=1.: foil(s.wx - .25 * float(s.chord(y)), y, s.wz + float(s.dz(y)), float(s.chord(y)) * k, .15, .03); P["wing_centre"] = loft([w(-s.by), w(s.by)])
    tube = lambda rows, y, sq=1.: C.tube([(x / 22.9, r / 22.9, z / 22.9) for x, r, z in rows], y / 22.9, 22.9, sq)
    def rod(a, b, d): a, b = np.array(a, float), np.array(b, float); v = b - a; return Solid.make_cylinder(d / 2, float(np.linalg.norm(v)), Plane(tuple(a), z_dir=tuple(v)))
    wheel = lambda x, y, z: Pos(x, y, z) * Rot(90, 0, 0) * Cylinder(s.tyre["d"] / 2, s.tyre["w"]); down = wheels == "down"; ex = s.px + .15 + s.engine["l"]; tail0 = s.tx + .9 * s.tc
    for n, q in (("right", 1), ("left", -1)):
        P[f"wing_{n}"] = loft([w(q * s.by), w(q * (s.b / 2 - .5)), w(q * s.b / 2, .8)]); y = q * s.by; r = s.nac_r
        P[f"nacelle_{n}"] = tube([(s.px + .22, .62 * r, s.pz), (s.px + .5, .86 * r, s.pz), (s.px + 1.1, r, s.pz - .03), (ex, r, s.pz - .08), (s.wx + .25 * s.root, .85 * r, s.ez - .06), (s.wx + .8 * s.root, .50 * L, s.ez)], y)
        P[f"boom_{n}"] = tube([(s.wx + .8 * s.root - .3, .48 * L, s.ez), (s.wx + .8 * s.root, .47 * L, s.ez), ((s.wx + .8 * s.root + tail0) / 2, .33 * L, s.ez + .05 * L), (tail0, .16 * L, s.ez + .15 * L), (tail0 + .25, .05, s.ez + .15 * L)], y)
        P[f"spinner_{n}"] = tube([(s.px - .55, .02, s.pz), (s.px - .45, .13, s.pz), (s.px - .2, .28, s.pz), (s.px + .25, .36, s.pz)], y)
        P[f"fin_{n}"] = loft([C.section(lambda a, h, x=x, z=z: (x + a, y + h, z), c, .11) for z, x, c in s.fins])
        for i in range(5):
            R = s.pd / 2; cuts = [C.section(lambda a, h, r=r, c=c, t=math.radians(tw): ((a - c / 2) * math.sin(t) + h * math.cos(t), (a - c / 2) * math.cos(t) - h * math.sin(t), r), c, .11) for r, c, tw in ((.28, .24, 62), (.45 * R, .33, 45), (.73 * R, .31, 31), (R, .17, 23))]; P[f"blade{i}_{n}"] = Pos(s.px, y, s.pz) * Rot(72 * i, 0, 0) * loft(cuts)
        f = q * s.float_y; F = s.float_size if hasattr(s, "float_size") else L; x0 = s.wx - 1.15 * F; P[f"float_{n}"] = tube([(x0 + a * F, r * F, s.float_z + h * F) for a, r, h in ((-.68, .045, .14), (-.40, .22, .08), (.35, .345, .02), (1.27, .37, 0), (2.30, .275, .07), (3.14, .045, .19))], f, 1.12)
        for i, dx in enumerate((-.35, .75)): P[f"float_leg{i}_{n}"] = loft([C.section(lambda a, h, z=z, x=s.wx + dx: (x + a - .16, f + h, z), .32, .3) for z in (s.float_z + .15, s.wz + float(s.dz(f)))])
        a, b = (s.wx + .15 * s.root, q * (s.half(s.wx, s.floor + .08) - .03), s.floor + .08), (s.wx + .15 * s.root, q * s.strut_y, s.wz + float(s.dz(s.strut_y)) - .10); P[f"wing_strut_{n}"] = loft([C.section(lambda u, h, p=p: (p[0] + u - .2, p[1], p[2] + h), .46, .25) for p in (a, b)])
        yw, zw = (s.track / 2, s.axle) if down else (s.up_y, s.up_z); lean = 0 if down else s.tilt
        for i, dx in enumerate((-s.pitch / 2, s.pitch / 2)): P[f"wheel{i}_{n}"] = Pos(s.gx + dx, q * yw, zw) * Rot(90 + q * lean, 0, 0) * Cylinder(s.tyre["d"] / 2, s.tyre["w"])
        if s.arm:
            m, k = s.arm, "down" if down else "up"; lo, hi = m[f"lower_end_{k}"], m[f"upper_end_{k}"]; xa = sum(s.arm_x) / 2
            for i, x in enumerate(s.arm_x): P[f"leg_low{i}_{n}"] = rod((x, q * m["lower_hinge"][0], m["lower_hinge"][1]), (x, q * lo[0], lo[1]), .09); P[f"leg_high{i}_{n}"] = rod((x, q * m["upper_hinge"][0], m["upper_hinge"][1]), (x, q * hi[0], hi[1]), .08)
            P[f"leg_cross_low_{n}"] = rod((s.arm_x[1], q * lo[0], lo[1]), (s.arm_x[0], q * lo[0], lo[1]), .09); P[f"leg_cross_high_{n}"] = rod((s.arm_x[1], q * hi[0], hi[1]), (s.arm_x[0], q * hi[0], hi[1]), .08); hub = yw - .19
            P[f"leg_upright_{n}"] = rod((xa, q * hi[0], hi[1] + .02), (s.gx, q * hub, zw), .11); P[f"leg_beam_{n}"] = rod((s.gx - s.pitch / 2, q * hub, zw), (s.gx + s.pitch / 2, q * hub, zw), .11)
            for i, dx in enumerate((-s.pitch / 2, s.pitch / 2)): P[f"leg_axle{i}_{n}"] = rod((s.gx + dx, q * hub, zw), (s.gx + dx, q * yw, zw), .07)
    if s.strip:                                                      # thin vertical plates under the lower hull corners, from the nose to the step
        for n, q in (("right", 1), ("left", -1)):
            c = []
            for x in np.linspace(STRIP_FROM * s.step, s.step - .02, 14): k, cy, cz, *_ = s.row(x); c.append(poly([(x, q * (cy - .025), cz + .02), (x, q * (cy - .005), cz + .02), (x, q * (cy - .005), cz - s.strip), (x, q * (cy - .025), cz - s.strip)]))
            P[f"strip_{n}"] = loft(c)
    N = s.nose; P["wheel_nose"] = wheel(N["x"], 0, s.axle) if down else wheel(N["folded_x"], 0, N["pivot"])
    if down:
        P["leg_nose"] = rod((N["x"], 0, N["pivot"]), (N["x"], 0, .42), .12)
        for i, y in enumerate((-.16, .16)): P[f"leg_nosefork{i}"] = rod((N["x"], y, .44), (N["x"], y, s.axle), .05)
        P["leg_nosetop"] = rod((N["x"], -.16, .44), (N["x"], .16, .44), .07)
    t = lambda y, c: foil(s.tx - .25 * c, y, s.tz, c, .11); P["tailplane"] = loft([t(-s.th, s.tc * .8), t(-s.by, s.tc * 1.05), t(s.by, s.tc * 1.05), t(s.th, s.tc * .8)])
    if s.version != "kerosene":                                      # pod, pylon and radiators
        import versions as V
        if open_deg > V.COVER_STOP[s.version]: raise SystemExit(f"The rear cover would touch the pod. Open it no further than {V.COVER_STOP[s.version]:g} degrees.")
        P.update(V.parts(s, inside))
    if inside:
        def box(x0, x1, y0, y1, z0, z1): return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)
        for i, (x, y, l, wd) in enumerate(s.pallets()): P[f"load_pallet{i}"] = box(x, x + l, y, y + wd, s.floor, s.floor + 1.3)
        for q in (1, -1): P[f"load_pilot{q}"] = box(s.hip - .15, s.hip + .15, q * .45 - .22, q * .45 + .22, s.cf + SEAT, s.head)
    return P


def pallets(s, n=99):
    """Places for Euro pallets, filled from the back. (x, y, length, width)"""
    h = s.hold(); out = []; x1 = s.door - .10; x0 = s.h0 + .5
    if h["euro_pattern"].startswith("one crossways plus"):
        x = x1
        while x - .8 >= x0: out.append((x - .8, -1.025, .8, 1.2)); x -= .85
        x = x1
        while x - 1.2 >= x0: out.append((x - 1.2, .225, 1.2, .8)); x -= 1.25
    else:
        x = x1
        while x - 1.2 >= x0: out += [(x - 1.2, -.825, 1.2, .8), (x - 1.2, .025, 1.2, .8)]; x -= 1.25
    return sorted(out, reverse=True)[:n]
Large.pallets = pallets


def chosen(kg=17000, **over):
    """The layout that AP-019 settled on. Its README explains each number."""
    s = Large(kg, **{**CHOICE, **over}); s.strut_y, s.float_z, s.float_size = 5.5 * s.L, 1.40 * s.L, s.L * FLOAT_GROW; return s
STRIP_FROM = .10                                                     # the spray strips start this share of the way from the nose to the step, est


def current(wing="long", version="kerosene", shared=False, pod=None, **over):
    """The 17-tonne aircraft of AP-022, laid out by AP-024. wing: "long" (35.2 m) or "short" (32.5 m).

    version: "kerosene", or "fuel_cell" and "hydrogen_turbine" from versions.py. shared=True puts the wing and wheels of the kerosene aircraft where all versions balance; hydrogen versions always use those places."""
    if version == "kerosene" and not shared: return chosen(17000, **{**CURRENT, "wing": wing, **over})
    import versions as V
    s = chosen(17000, **{**CURRENT, **V.SHARED, "wing": wing, **over}); return s if version == "kerosene" else V.fit(s, version, **(pod or {}))
CURRENT = dict(engine_forward=.25, wheel_pct=37., strip=.076)      # the CT7-9C is 0.3 m longer than the engine of AP-019. Spray strips 0.032 of the hull width deep, as in NACA ACR L5F07
CHOICE = dict(wing_forward=0., wheel_pct=35., track=4.3, step_back=.25, roof_back=True); FLOAT_GROW = .85; FOAM_SHARE, FOAM_KG_M3 = .5, 30.      # half of each space behind the wheels is sealed with closed-cell foam, est weight


def walls(s):
    """Watertight walls, x in metres: nose, nose wheel, cockpit, then under the floor, the wheel bays, and the stern."""
    return [0, s.nose["folded_x"] - s.tyre["d"] / 2 - .06, s.bulk + .03, 3.95 * s.L, 5.41 * s.L, 6.70 * s.L, s.bay_x[0] - .02, s.bay_x[1] + .02, 10.48 * s.L, 11.85 * s.L, s.tail]
FOAMED = (7, 8, 9)                                                   # counted from 0: the three spaces behind the wheel bays


def float_volume(s):
    """One tip float as drawn, m3."""
    F = s.float_size; r = [(-.68, .045), (-.40, .22), (.35, .345), (1.27, .37), (2.30, .275), (3.14, .045)]; return sum((q[0] - p[0]) * math.pi * 1.12 * (p[1] ** 2 + p[1] * q[1] + q[1] ** 2) / 3 for p, q in zip(r, r[1:])) * F ** 3


def report(s):
    def tidy(v):
        if isinstance(v, dict): return {k: tidy(q) for k, q in v.items()}
        if isinstance(v, (list, tuple)): return [tidy(q) for q in v]
        return round(float(v), 3) if isinstance(v, (float, np.floating)) else v
    return tidy(dict(status="estimate, not approved for any use", runway_kg=s.kg, water_kg=s.q["water_kg"], span_m=s.b, length_m=s.length, wing_m2=s.area, hull_m=[s.tail, s.width, s.top], engine=s.engine["name"], power_kw=s.q["kw"], propeller_m=s.pd, engines_raised_m=s.pz - s.ez, spray_strip_m=s.strip, average_chord_m=s.mac, average_chord_front_x=s.le, pilots_x=s.hip, cockpit_floor_z=s.cf, view_over_nose_deg=s.view, hold=s.hold(),
                  hold_x=[s.h0, s.door], floor_z=s.floor, rear_edge_z=s.edge, main_wheels=dict(x=s.gx, track=s.track, folded_y=s.up_y, folded_z=s.up_z, bay_x=s.bay_x, bay_z=s.bay_z, room_under_folded_wheel=s.bay_room_under, arm=s.arm), nose_wheel=s.nose, tyre=s.tyre, step_x=s.step, cover_hinge_x=s.cover, watertight_walls_x=walls(s), tip_float_m3=float_volume(s), fuel=s.tank(s.q["trip"]["fuel_kg"]), nacelle_radius_m=s.nac_r, clearances=s.clear()))


def measure(s, P):
    """Hull volume two ways, and gaps between finished solids with the wheels up and down."""
    vol = sum(P[k].volume for k in ("hull_front", "hull_rear", "hull_stern")); xs, zs = np.linspace(0, s.tail, 401), np.linspace(0, s.top, 201); xm, zm = (xs[1:] + xs[:-1]) / 2, (zs[1:] + zs[:-1]) / 2
    hand = sum(2 * s.half(x, z) for x in xm for z in zm if x < s.door or z < s.deck_z(x)) * (xs[1] - xs[0]) * (zs[1] - zs[0]); near = lambda a, b: round(min(P[i].distance_to(P[j]) for i in P for j in P if i.startswith(a) and j.startswith(b) and i.endswith("right")), 3)
    up = build(s, 0, "up", False); fold = [k for k in up if k.startswith("wheel") and k.endswith("right") or k == "wheel_nose"]; hull = [up["hull_front"], up["hull_rear"], up["hull_stern"]]
    sticks = {k: round(1 - sum((lambda c: 0 if c is None else sum(o.volume for o in c) if isinstance(c, (list, tuple)) else c.volume)(h & up[k]) for h in hull) / up[k].volume, 3) for k in fold}
    raised = build(s, 55 if s.version == "kerosene" else __import__("versions").COVER_STOP[s.version], "down", False)["cover"]
    return round(vol, 2), round(float(hand), 2), dict(propeller_to_wing=near("blade", "wing"), wheel_down_to_hull=near("wheel", "hull"), strut_to_wheel=near("wing_strut", "wheel"), strut_to_nacelle=near("wing_strut", "nacelle"), raised_cover_to_wing=round(raised.distance_to(P["wing_centre"]), 3), raised_cover_to_tailplane=round(raised.distance_to(P["tailplane"]), 3), raised_cover_to_boom=round(raised.distance_to(P["boom_right"]), 3), share_of_folded_wheel_outside_hull=sticks)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("--tonnes", type=float, default=17); a.add_argument("--wing", choices=("long", "short", "ap019"), default="long"); a.add_argument("--open", type=float, default=0); a.add_argument("--checks-only", action="store_true"); a.add_argument("--version", choices=("kerosene", "fuel_cell", "hydrogen_turbine"), default="kerosene"); a.add_argument("--shared", action="store_true", help="kerosene aircraft with the wing and wheels placed for all versions"); a = a.parse_args()
    old = a.wing == "ap019" or a.tonnes != 17; s = chosen(round(a.tonnes * 1000)) if old else current(a.wing, a.version, a.shared); tag = f"{a.tonnes:g}t" + ("" if old else "_" + a.wing) + ("" if a.version == "kerosene" else "_" + a.version) + ("_shared" if a.shared and a.version == "kerosene" else ""); r = report(s)
    if old and (a.version != "kerosene" or a.shared): raise SystemExit("Hydrogen versions exist only for the 17-tonne aircraft with the long or short wing.")
    if a.version != "kerosene": r.update(version=a.version, pod=dict(tank_x=[round(s.pod.x0, 2), round(s.pod.x1, 2)], pod_x=[round(s.pod.nose, 2), round(s.pod.tail, 2)], outside_diameter_m=round(2 * s.pod.R, 2), middle_z=round(s.pod.z, 2), hydrogen_kg=s.pod.h2, tank_system_kg=s.pod.kg))
    print(json.dumps(r, indent=1))
    if not a.checks_only:
        from build123d import Compound, export_step
        P = build(s, a.open); bad = [n for n, p in P.items() if not p.is_valid or p.volume <= 0]; print(len(P), "parts, invalid:", bad)
        r["hull_volume_m3"], r["hull_volume_by_strips_m3"], r["measured_on_the_3d_model_m"] = measure(s, P); print(json.dumps({k: r[k] for k in ("hull_volume_m3", "hull_volume_by_strips_m3", "measured_on_the_3d_model_m")}, indent=1))
        out = ROOT / "output/large"; out.mkdir(parents=True, exist_ok=True)
        for n, p in P.items(): p.label = n
        f = out / f"large_{tag}.step"; export_step(Compound(children=list(P.values())), str(f)); print(f, round(f.stat().st_size / 1e6, 1), "MB"); (out / f"large_{tag}.json").write_text(json.dumps(r, indent=1) + "\n")
