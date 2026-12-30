"""AP-012: six places to carry liquid hydrogen on the slim Sea Duck. Can the tanks also keep it upright and afloat?

    source tools/setup/activate.sh
    python analysis/AP-012_hydrogen-flotation/compare.py            40 s, writes results/compare.json
    python analysis/AP-012_hydrogen-flotation/sweep.py              40 s, sponsons of other sizes, with no hydrogen

Load case: Concept D of the propulsion think tank, 210 kg of liquid hydrogen for the trip and kerosene for the reserve.
Hull, weights and balance come from AP-010 and AP-011. "est" marks our own estimate. Screening only: not for building or flying.
"""
import json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; AN = HERE.parent; sys.path[:0] = [str(HERE), str(AN / "AP-011_slim-aircraft"), str(AN / "AP-010_light-airframe")]
import numpy as np
import heel as H, members as M, balance as B11
K = M.K; M.switch(); M.WHEEL_LIMIT = 34.5
P = M.params("PROVEN", nose_cut_m=1.10); SPAN = K.set_shape(P); WEIGHTS = M.weights(P, SPAN); HULL_WET = K.hull_size(SPAN)[0]
TAKEOFF, EMPTY, CREW, CARGO, ZF = 8618, 6200, 200, 1000, P["wing_height_factor"]
SKIN = WEIGHTS["body"] / HULL_WET                                    # kg/m2 of our own hull, frames included
SIDE_SKIN = 6.                                                       # kg/m2, est: dry sides and top. All at the hull's rate would be about 45% heavier
FLOATS = WEIGHTS["floats"]; Y_FLOAT = K.C.FLOAT_Y * SPAN

# ---- hydrogen system, Concept D, today's parts (docs/research/propulsion-think-tank/7-aircraft-concepts.md)
H2, VESSELS, FITTINGS, SHELL = 210, 598, 210, 90                     # kg: fuel; five vessels with crash allowance; fittings; part of the fittings that is pod shell and mounts (est)
DUAL, RHO_LH2, FILL, WALL = 70, 70.8, .90, .08                       # kg for two-fuel engines; kg/m3; est; m of insulation and outer shell (est)
BALL = math.pi / 6 * ((H2 / 5 / RHO_LH2 / FILL * 6 / math.pi) ** (1 / 3) + 2 * WALL) ** 3       # outside volume of one 42 kg tank, m3
POD_DRAG = .23                                                       # m2, same source

# ---- sponsons: stub floats on the hull sides with one tank ahead of the main wheel and one behind it
SP = dict(x0=5.0, x1=11.6, wide=1.25, high=1.30, dead_rise_deg=10, nose=1.2, tail=2.6, tanks=((5.90, 8.05), (9.05, 10.60)), tank_dia=1.0)
def tank_volume(L, d): r = d / 2; return math.pi * r * r * (L - d) + 4 / 3 * math.pi * r ** 3      # round-ended cylinder


def sponson(zb, s=SP):
    def outer(x, z):
        t = min(1, math.sqrt(max(0, 1 - ((s["x0"] + s["nose"] - x) / s["nose"]) ** 2)) if x < s["x0"] + s["nose"] else max(.05, min(1, (s["x1"] - x) / s["tail"])) ** .7); h = z - zb
        w = s["wide"] * t; top = s["high"]; r = .35
        if h < 0 or h > top: return 0
        w = min(w, h / math.tan(math.radians(s["dead_rise_deg"])))
        return 1.05 + (w if h < top - r else w - r * (1 - math.sqrt(max(0, 1 - ((h - top + r) / r) ** 2))))
    return outer


def wetted(zb, s=SP):
    f, xs = sponson(zb), np.linspace(s["x0"], s["x1"], 60); zs = np.linspace(zb, zb + s["high"], 60); a = 0
    for x in xs:
        y = np.array([max(1.05, f(x, z)) for z in zs]); on = y > 1.051
        if on.any(): a += (np.hypot(np.diff(y), np.diff(zs))[on[1:]].sum() + y.max() - 1.05) * (xs[1] - xs[0])      # sides, plus the flat top
    return a


# ---- blocks
G0 = K.Float(SPAN, nx=56, nz=40); FG = dict(x=G0.x, z=G0.z, dx=G0.dx, dz=G0.dz)
half = lambda x, z: float(G0.h[min(int(x / G0.dx), len(G0.x) - 1), min(int(z / G0.dz), len(G0.z) - 1)])
WALLS = K.inside(P)[1]["watertight_bulkheads_x_m"]; ED = [0] + WALLS + [K.C.AFT[-1][0] * SPAN]
def body(sponson_z=None, floats=True, pod=False, wing=False):
    B = H.Blocks()
    for i, (a, c) in enumerate(zip(ED, ED[1:])):
        low = a >= WALLS[1] - 1e-6 and c <= M.HINGE + .01                # spaces under the hold floor are separate from the hold
        H.slab(B, f"hull {i + 1}", FG, a, c, lambda x, z: 0, half, 0, M.FLOOR if low else 9)
        if low: H.slab(B, "hull hold", FG, a, c, lambda x, z: 0, half, M.FLOOR, 9)
    if sponson_z is not None:
        fine = dict(x=np.arange(SP["x0"] + .075, SP["x1"], .15), z=np.arange(sponson_z + .025, sponson_z + SP["high"], .05), dx=.15, dz=.05); f = sponson(sponson_z)
        cuts = [SP["x0"], 7.0, 8.05, 9.05, 10.0, SP["x1"]]; inner = lambda x, z: max(half(x, z), 0) if f(x, z) > 1.05 else 9
        for sd, n in ((1, "R"), (-1, "L")):
            for j, (a, c) in enumerate(zip(cuts, cuts[1:])): H.slab(B, f"sponson {n}{j + 1}", fine, a, c, inner, f, 0, 9, ny=6, sides=(sd,))
    if floats:                                                           # wing-tip float of the concept: 1.10 m3 at its own height
        t = np.linspace(-1, 1, 9); X, Y, Z = np.meshgrid(t * .9, t * .9, t * .9, indexing="ij"); on = X ** 2 + Y ** 2 + Z ** 2 < 1; vol = 1.103
        for sd, n in ((1, "R"), (-1, "L")): B.add(f"float {n}", np.c_[7.95 + 1.9 * X[on], sd * (Y_FLOAT + .40 * Y[on]), 1.33 * ZF + .41 * Z[on]], np.full(on.sum(), vol / on.sum()))
    if pod:
        for y in (-.6, .6):
            for x in np.linspace(5.6, 9.4, 12): B.add("pod", [(x, y, 4.35 * ZF)], [5 * BALL / 24])
    if wing:                                                             # dry bays inside the wing; section area .68 x thickness x chord (est), 15% thick
        for y in np.linspace(1.3, 12.3, 23):
            c = 2.784 - (2.784 - 1.824) * y / 12.5
            for q in range(5):
                for sd in (1, -1): B.add(f"wing {'R' if sd > 0 else 'L'}", [(K.C.WING_X * SPAN + (q / 5 - .15) * c, sd * y, K.C.WING_Z * SPAN)], [.68 * .15 * c * c * .5 / 5])
    return B.done()


# ---- weights and balance
BASE = [r for r in B11.run(1.10, 34.5, .20) if r["cargo_kg"] == 1000]; EMP = {r["positions"]: r for r in BASE if r["loading"] == "empty"}
FUEL_X, FUEL_Z, CREW_X = K.C.WING_X * SPAN + .306, 3.3 * ZF, M.HIP + .25
LOAD_X = next((r["kg"] * r["x"] - 6200 * EMP["layout"]["x"] - 200 * CREW_X - (r["kg"] - 7400) * FUEL_X) / 1000 for r in BASE if r["positions"] == "layout" and r["loading"].startswith("cargo in place"))
def cg(items): m = sum(i[0] for i in items); return m, [sum(i[0] * i[j] for i in items) / m for j in (1, 2, 3)]
def pct(x): return 100 * (x - K.ST.LE) / K.ST.MAC


def h2_range(f, w0):
    """nm flown on 95% of the hydrogen, no reserves in it. 1 kg of hydrogen does the work of 2.79 kg of kerosene."""
    lo, hi = 0, 1500; have = .95 * H2 * 33.33 / 11.94
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if K.fuel(P, f, SPAN, m, w0, reserves=False) < have else (lo, m)
    return lo


F0 = 2.6                                                                 # m2, AP-010 best estimate
def build():
    """Each layout: weight added to the empty aircraft and where, drag added, and where the hydrogen sits."""
    zb = .45; wet = 2 * wetted(zb); bottom = 2 * SP["wide"] * (SP["x1"] - SP["x0"]) * .85; SPONSON = bottom * SKIN + (wet - bottom) * SIDE_SKIN; cyl = [tank_volume(L1 - L0, SP["tank_dia"]) for L0, L1 in SP["tanks"]]; shr = [c / sum(cyl) for c in cyl]; tx = sum(s * (a + b) / 2 for s, (a, b) in zip(shr, SP["tanks"])); ty, tz = 1.05 + .10 + SP["tank_dia"] / 2, zb + .22 + SP["tank_dia"] / 2
    inner = sum(tank_volume(b - a - 2 * WALL, SP["tank_dia"] - 2 * WALL) for a, b in SP["tanks"]); per_side = inner * FILL * RHO_LH2
    v, L = 82., SP["x1"] - SP["x0"]; Re = v * L / 1.9e-5; cf = .455 / math.log10(Re) ** 2.58; d = 2 * math.sqrt(SP["wide"] * SP["high"] / math.pi); fin = L / d; ff = 1 + 60 / fin ** 3 + fin / 400
    sp_drag = cf * ff * 1.3 * 1.5 * wet                                  # 1.3 for the joint with the hull, 1.5 for the hard edge and step (both est)
    pod_x = 7.6; fx, fz = 7.95, 1.6; mid = lambda y: 0
    f_vol = 2.5 * BALL + .6; f_drag = 2 * .12 * math.pi * (3 * f_vol / 4 / math.pi / 2.2) ** (2 / 3) + 2 * .06          # fixed floats, drag coefficient .12 on frontal area, plus struts (est)
    small = VESSELS * 2 ** (1 / 3)
    D = {
        "HF-01 above the wing": dict(add=[(VESSELS + FITTINGS, pod_x, 0, 4.35 * ZF)], h2=[(H2, pod_x, 0, 4.35 * ZF)], drag=POD_DRAG, floats=True, zb=None, note="five round tanks in a pod"),
        "HF-02 under the hold floor": dict(add=[(VESSELS + FITTINGS - SHELL + 65, 5.8, 0, .72)], h2=[(H2, 5.8, 0, .72)], drag=0, floats=True, zb=None, note="no pod shell; gas-tight liner, fans and longer vents +65 kg (est)"),
        "HF-03 in two sponsons": dict(add=[(VESSELS + FITTINGS - SHELL, tx, 0, tz), (SPONSON, 8.0, 0, zb + .6), (-FLOATS, fx, 0, fz), (-44, 8.5, 0, .8)], h2=[(H2, tx, 0, tz)], drag=sp_drag, floats=False, zb=zb, note="no tip floats, no pod; wheels in the sponsons save 44 kg (AP-011)"),
        "HF-04 in the wing floats": dict(add=[(VESSELS + FITTINGS - SHELL + 40, 7.95, 0, 1.4), (2 * 4.84 * f_vol ** (2 / 3) * 1.15 * 8 - FLOATS, fx, 0, 1.4), (60, 7.95, 0, 3.3)], h2=[(H2, 7.95, 0, 1.4)], drag=f_drag, floats=True, zb=None, note="fixed, larger floats; +40 kg of long cold pipes, +60 kg of stronger wing (est)"),
        "HF-05 many small tanks in the hull": dict(add=[(small + FITTINGS - SHELL + 100, 6.6, 0, 1.5), (54, 11.6, 0, .9)], h2=[(H2, 6.6, 0, 1.5)], drag=0, floats=True, zb=None, note="ten tanks of 21 kg; more shell per kg of fuel; liners +100 kg (est); 54 kg of foam under the rear deck"),
        "HF-06 three above, two below": dict(add=[(.6 * VESSELS + .75 * FITTINGS, pod_x, 0, 4.35 * ZF), (.4 * VESSELS + .55 * FITTINGS + 40, 5.8, 0, .72)], h2=[(.6 * H2, pod_x, 0, 4.35 * ZF), (.4 * H2, 5.8, 0, .72)], drag=POD_DRAG * .6 ** (2 / 3), floats=True, zb=None, note="two sets of fittings"),
        "Kerosene only": dict(add=[], h2=[], drag=0, floats=True, zb=None, note="the slim aircraft of AP-011")}
    return D, dict(sponson_each_m3=None, sponson_weight_both_kg=round(SPONSON), sponson_skin_kg_per_m2=round(SKIN, 1), sponson_wetted_both_m2=round(wet, 1), sponson_drag_m2=round(sp_drag, 3), hydrogen_per_side_kg=round(per_side), tank_middle=[round(q, 2) for q in (tx, ty, tz)], tank_outside_volume_per_side_m3=round(sum(cyl), 2), float_volume_needed_HF04_m3=round(f_vol, 2), tank_side_y=ty)


def under_floor(dia=1.0):
    """How much hydrogen fits below the hold floor, with one round-ended tank between each pair of watertight walls. The floor and the V bottom leave a circle of about 1.0 m."""
    kg = lambda L: max(0, tank_volume(L - 2 * WALL, dia - 2 * WALL)) * FILL * RHO_LH2 if L > dia else 0; W = WALLS; b = [c - a - .10 for a, c in zip(W[1:], W[2:]) if c < 8.1]
    return dict(kg_one_tank_per_space=round(sum(kg(q) for q in b)), kg_if_one_long_tank_replaces_the_walls=round(kg(8.02 - 3.62 - .10)))


def vacuum_lost(inner_m3=H2 / 5 / RHO_LH2 / FILL):
    """Boil-off of one 42 kg tank when air gets into its vacuum jacket, scaled by surface from a 1.5 m3 test tank (Goff, Wray and Coldrick 2026): 0.019 kg/s measured, 0.068 kg/s by the cryogenic standard."""
    k = (inner_m3 / 1.5) ** (2 / 3); return {n: dict(kg_per_s=round(q * k, 3), minutes_to_empty=round(42 / (q * k) / 60)) for n, q in (("as measured", .019), ("by the standard", .068))}


def loadings(d):
    """(name, kg, [x, y, z]) for the cases that matter on the water, worst of the two position lists for each."""
    kero = "h2" in d and bool(d["h2"]); out = {}; extra = sum(a[0] for a in d["add"]) + (DUAL if kero else 0)
    for which, e in EMP.items():
        E = [(EMPTY, e["x"], 0, e["z"])] + d["add"] + ([(DUAL, 7.0, 0, 3.4)] if kero else []); room = TAKEOFF - EMPTY - extra - CREW - (H2 if kero else 0); f = F0 + d["drag"]
        res = K.fuel(P, f, SPAN, 0, TAKEOFF - 400) if kero else None; cargo = min(CARGO, room - res) if kero else CARGO; fuel = res if kero else TAKEOFF - EMPTY - CREW - CARGO
        W, Q, C = (CREW, CREW_X, 0, 2.0), (fuel, FUEL_X, 0, FUEL_Z), (max(cargo, 1), LOAD_X, 0, M.FLOOR + .6)
        full = [*E, W, Q, C, *d["h2"]]; out[which] = {"full": cg(full), "hydrogen used": cg([*E, W, Q, C]), "empty": cg(E), "empty, tanks full": cg([*E, *d["h2"]])}
    r = dict(extra_empty_kg=round(extra), cargo_limit_kg=round(room - res) if kero else None, reserve_kerosene_kg=round(res) if kero else None, hydrogen_range_nm=round(h2_range(f, TAKEOFF)) if kero else None)
    if not kero: r["range_with_1000_kg_nm"] = round(K.longest_trip({**P, "takeoff_kg": TAKEOFF}, F0, SPAN, EMPTY, CARGO))
    else: r["kerosene_aircraft_same_cargo_nm"] = round(K.longest_trip({**P, "takeoff_kg": TAKEOFF}, F0, SPAN, EMPTY, max(0, room - res)))
    return out, r


def wind(kg, c, knots=25): return .5 * 1.225 * (knots * .5144) ** 2 * (38 * 1.0 * 1.9 + 61 * .25 * 3.0) / (kg * H.G)     # arm in m: 38 m2 of side seen by the wind with its middle 1.9 m above the hull's grip on the water, plus uneven wing lift (est)


ANG = np.arange(-31, 32, 2.)                                          # never exactly 0, where every upright shape has no arm
def lean(B, share, kg, c, arm=0.):
    q = H.curve(B, H.keep(B, share), kg, c, ANG); q = [(a, g - arm) for a, g in q]; r = H.rest(q); return None if r is None else round(r, 1)


if __name__ == "__main__":
    D, facts = build(); facts.update(hydrogen_that_fits_under_the_floor=under_floor(), one_tank_loses_its_vacuum=vacuum_lost()); R = dict(status="estimate, not approved for any use", facts=facts, layouts={})
    hull = body(None, False); chk = H.settle(hull, hull.V, 8618, [7.45, 0, 2.3], 0); ref = K.Float(SPAN).balance(8618, 7.45, 2.3); g2 = H.settle(hull, hull.V, 8618, [7.45, 0, 2.3], 2)
    R["check against AP-010's floating code"] = dict(tail_down_deg=[round(chk[1], 2), round(ref["deg"], 2)], level_m=[round(chk[2], 3), round(ref["level"], 3)], roll_stiffness_m=[round(g2[0] / math.sin(math.radians(2)), 2), round(float(ref["gm"]), 2)], hull_volume_m3=[round(hull.V.sum(), 1), 56.4])
    if "--check" in sys.argv: print(json.dumps(R, indent=1, default=float)); sys.exit()
    for n, d in D.items():
        L, r = loadings(d); r["drag_added_m2"] = round(d["drag"], 3); r["note"] = d["note"]; r["balance_pct"] = [round(min(pct(c[1][0]) for w in L.values() for c in w.values()), 1), round(max(pct(c[1][0]) for w in L.values() for c in w.values()), 1)]; r["balance_height_m"] = {k: round(max(w[k][1][2] for w in L.values()), 2) for k in ("full", "empty")}
        B = body(d["zb"], d["floats"]); A = [L["AP-001"][k] for k in ("full", "hydrogen used", "empty")]; r["roll_stiffness_m"] = {}; r["lean_in_25_kt_side_wind_deg"] = {}
        for k, (kg, c) in zip(("full", "hydrogen used", "empty"), A):
            g = H.settle(B, B.V, kg, c, 2.); r["roll_stiffness_m"][k] = round(g[0] / math.sin(math.radians(2)), 2); r["lean_in_25_kt_side_wind_deg"][k] = lean(B, {}, kg, c, wind(kg, c))
        kg, c = A[0]; r["righting_kNm_at_lean"] = {f"{a:g}": round(H.settle(B, B.V, kg, c, a)[0] * kg * H.G / 1000, 1) for a in (2, 4, 6, 8, 10, 15, 20)}; r["edge_above_water_loaded_m"] = round(M.FLOOR + .20 - (lambda q: q[2] + (M.TAIL_END - c[0]) * math.tan(math.radians(q[1])))(H.settle(B, B.V, kg, c, 0)), 2)
        if d["zb"] is not None or "HF-04" in n:                             # one side's hydrogen gone, everything else in place
            y = facts["tank_side_y"] if d["zb"] is not None else Y_FLOAT; kg2, c2 = kg - H2 / 2, [c[0], -H2 / 2 * y / (kg - H2 / 2), c[2]]; r["one_side_empty_lean_deg"] = lean(B, {}, kg2, c2)
        R["layouts"][n] = r; print(n, json.dumps(r), flush=True)
    # ---- damage
    S = {}; z3 = D["HF-03 in two sponsons"]["zb"]; L3 = loadings(D["HF-03 in two sponsons"])[0]["AP-001"]; kg, c = L3["full"]; B3 = body(z3, False); B3w = body(z3, False, wing=True); side = B3.volume("sponson R"); R["facts"]["sponson_each_m3"] = round(side, 2); dry = facts["tank_outside_volume_per_side_m3"] / side
    k0 = D["Kerosene only"]; Lk = loadings(k0)[0]["AP-001"]["full"]; Bk, Bkw = body(None, True), body(None, True, wing=True)
    S["sponsons, one middle cell flooded"] = lean(B3, {"sponson R2": 0}, kg, c); S["sponsons, one side fully flooded, tanks hold"] = lean(B3, {"sponson R": dry}, kg, c); S["sponsons, one side fully lost, tanks fail"] = lean(B3, {"sponson R": 0}, kg, c)
    for a in range(1, 5): S[f"sponsons, cells {a} and {a + 1} on one side lost, tanks fail"] = lean(B3, {f"sponson R{a}": 0, f"sponson R{a + 1}": 0}, kg, c)
    S["sponsons, one side fully lost, tanks fail, wing bays dry"] = lean(B3w, {"sponson R": 0}, kg, c); S["sponsons, one side half filled with foam, tanks fail"] = lean(B3, {"sponson R": .5}, kg, c)
    for lab, bb in (("", Bk), (", wing bays dry", Bkw)): S["tip floats, right one lost, every resting lean" + lab] = [round(q, 1) for q in H.rests(H.curve(bb, H.keep(bb, {"float R": 0}), *Lk, ANG))]
    R["one_side_damaged_rest_lean_deg"] = S; print(json.dumps(S), flush=True)
    names = [f"hull {i + 1}" for i in range(len(ED) - 1)]; pairs = list(zip(names, names[1:])) + [("hull hold", q) for q in names[1:]]; T = {}
    for lab, B, (kg, c), sh in (("tip floats, kerosene", Bk, Lk, {}), ("sponsons, tanks counted", B3, (kg, c), {}), ("sponsons, tanks also failed on both sides and foam only", B3, (kg, c), {"sponson": .5})):
        q = {}
        for a, b in pairs: s = H.settle(B, H.keep(B, {**sh, a: 0, b: 0}), kg, c, 0); t = H.settle(B, H.keep(B, {**sh, a: 0, b: 0}), kg, c, 3); q[f"{a} + {b}"] = None if s is None else (round(s[1], 1), bool(t and t[0] > 0))
        ok = {k: v for k, v in q.items() if v}; w = max(ok, key=lambda k: abs(ok[k][0])) if ok else None; T[lab] = dict(pairs=len(q), float_=len(ok), also_upright=sum(v[1] for v in ok.values()), worst=w, worst_tail_down_deg=ok[w][0] if w else None); print(lab, T[lab], flush=True)
    R["two_hull_spaces_flooded"] = T
    (HERE / "results/compare.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
