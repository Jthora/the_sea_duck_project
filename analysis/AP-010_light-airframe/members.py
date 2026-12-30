"""Weights and drag of one shape in one technology case, taken from the six members' own code.

Imported by integrate.py. Reads AP-006, AP-007, AP-008 and data/airframe, and changes none of them.
Structure is weighed twice: F = AP-001 formulas on the new shape times member 4's material multipliers;
L = member 3's sizing from loads with member 3's materials. The two are never multiplied together.
"""
import contextlib, copy, io, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; AN = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT / "data/airframe"), str(AN / "AP-008_structure-weight"), str(AN / "AP-007_drag"), str(AN / "AP-006_hull-shape")]
import closure as K, ours as S8, fixes as F7, drag as D7, hull as H6, make_table as M4
from equipment_diet import floor_bay
CFG = json.load(open(HERE / "inputs/cases.json")); EQ = {k: v[0] for k, v in CFG["equipment_kg"].items() if k != "about"}
STRUCT = ("wing", "booms", "tail", "body"); RAW_F = K.FACTORS
HULL6 = json.load(open(ROOT / CFG["shape"]["hull_from"]))
SKIN_CENTRE = HULL6["hull_skin_centre_m"]; _, NEED6, W6, _ = H6.saved("stern_deck")
HIP, HOLD, HINGE, TAIL_END, FLOOR = float(W6["hip"]), tuple(map(float, W6["hold"])), float(W6["hinge"]), float(W6["tail"]), float(W6["floor"])


def params(case=None, **over):
    """AP-005 parameter set for the new aircraft. case None = new shape, today's metal, no fixes."""
    p = K.load(); p.update({k: v for k, v in CFG["shape"].items() if k != "hull_from"})
    p.update({k: HULL6[k] for k in ("hull_stations_m", "hull_step_m", "nose_cut_m", "wing_height_factor", "sill_lip_m", "side_door_height_m", "standing_room_m", "load", "load_centre_m", "stern", "rear_opening")})
    c = CFG["cases"].get(case); p["case"] = case
    if c: p["clmax_takeoff"] = c["clmax_takeoff"]; p["cl5"] = 1.26 + (.15 if c["clmax_takeoff"] > 2 else 0)      # est: stronger flaps also lift more while on the water
    p.update(over); p["name"] = f"New aircraft, {case or 'metal, no fixes'}"; return p


def engine_kg(kw):
    """Dry weight by power, member 6's line through four PT6A sizes (AP-009 configs.py)."""
    import numpy as np
    x, y = (462, 783, 954, 1268), (149, 221, 233.5, 259.3); return y[0] * (kw / x[0]) ** .75 if kw < x[0] else y[3] * kw / x[3] if kw > x[3] else float(np.interp(kw, x, y))


# ------------------------------------------------------------------ structure, two ways
def by_formula(p, b):
    """AP-005's own groups function on this shape, hooks off."""
    keep = dict(K.HOOK); K.HOOK.clear()
    try: return K.groups({**p, "extra_batteries": p["extra_batteries"]}, b)
    finally: K.HOOK.update(keep)


def by_loads(p, b, case, mats=None):
    """Member 3's ours.design on this shape. Hull stations, wing and tail come from the closure's shape."""
    C, ST = K.C, K.ST; wet, w, d = K.hull_size(b); c = CFG["cases"].get(case) or dict(structure_materials={}, clmax_landing=2.2, clmax_takeoff=1.9, gust_relief=0.)
    S8.SH["now"] = dict(span=b, S=p["wing_area_m2"], root=C.ROOT * b, tip=C.TIP * b, boom_y=C.BOOM_Y * b, wing_x=C.WING_X * b, tail_x=ST.TAIL_X * b, SH=ST.SH, SV=ST.SV, braced=p["braced"],
                        hull_rows=[[v * b for v in r] for r in C.FORE + C.AFT], x_step=C.STEP_X * b, hull_wet=wet, hull_w=w, hull_d=d, drag=0, wing_z=C.WING_Z * b, float_y=C.FLOAT_Y * b, groups={})
    S8.KG = p["takeoff_kg"]; kw = K.ENGINES[p["engine"]][2]
    r = S8.design("now", mats=dict(mats if mats is not None else c["structure_materials"]), clmax_landing=c["clmax_landing"], clmax_takeoff=c["clmax_takeoff"], gust_relief=c["gust_relief"], stringer=.10, frame=.4,
                  engine_scale=(kw / 783) ** .8, fuel=425 * p["takeoff_kg"] / 8618)
    S8.KG = 8618; return {"wing": r["kg"]["wing"], "booms": r["kg"]["booms"], "tail": r["kg"]["tail"], "body": r["kg"]["hull"]}, r


def multiplier(case, group, shrink=None):
    c = CFG["cases"].get(case)
    if not c: return 1.0
    if group == "hull" and c["hull_multiplier"] is not None: return c["hull_multiplier"]
    return M4.group_multiplier(group, c["multiplier_case"], shrink)


def floor_kg(case, shrink=None):
    """Hold floor and stern deck from member 5's beam sum at this hull's widths, plus door, frame and the stern cover's hinges."""
    hold, deck = (HOLD[1] - HOLD[0]) * 1.88, (TAIL_END - HINGE) * 1.40                       # m2; clear widths from AP-006, deck est
    base = floor_bay(width=1.88)[0] * hold + floor_bay(width=1.60)[0] * deck; m = multiplier(case, "cargo floor, ramp, doors", shrink)
    return (base + EQ["door_frame_latches_tiedowns"] + EQ["lifting_cover_hinges"]) * m


def weights(p, b, mix=.5, shrink=None, detail=False):
    """Group weights, kg, before growth. mix = share of member 3's answer in the structure."""
    case = p["case"]; c = CFG["cases"].get(case) or {}; g = by_formula(p, b); L, _ = by_loads(p, b, case)
    F = {n: g[n] * multiplier(case, "hull" if n == "body" else n, shrink) for n in STRUCT}
    out = {n: (1 - mix) * F[n] + mix * L[n] for n in STRUCT}
    fixes = sum(r["kg"] for r in drag_build(p, b, case)[2])
    out.update(gear=g["gear"] - c.get("wheel_saving_kg", 0), engines=g["engines"], propellers=g["propellers"], propulsion_systems=g["propulsion_systems"], fuel_system=g["fuel_system"],
               nacelles=g["nacelles"] * multiplier(case, "nacelles", shrink), floats=g["floats"] * multiplier(case, "floats", shrink), controls=g["controls"], hydraulics=g["hydraulics"] - EQ["hydraulics_saving"],
               instruments=g["instruments"], avionics=g["avionics"], electrical=g["electrical"] - c.get("wiring_saving_kg", 0), furnishings=EQ["furnishings"], air_and_ice=EQ["air_and_ice"], mooring=EQ["mooring"],
               cargo_body=floor_kg(case, shrink), salt_protection_paint_sealant=EQ["salt_protection"], legs_kneeling_ramps=EQ["legs_kneeling_ramps"], drag_fixes=fixes, better_flaps=c.get("flap_extra_kg", 0))
    return (out, F, L) if detail else out


# ------------------------------------------------------------------ drag, member 2's part list for this shape
def part_list(p, b):
    """Same recipe as AP-007 shapes.py. One difference: this stern closes from the roof down, which Raymer's upsweep rule was not made for.
    We take the average of two readings of the rule: the slope of the body's centre line, and half the fall of the roof over the deck."""
    C, ST = K.C, K.ST; wet, w, d = K.hull_size(b); S, s0 = p["wing_area_m2"], 22.9; r3 = lambda v: round(v, 4)
    def area(r, n=400):
        k, cy, cz, sy, sz, t = r[1:]; a = 0
        for i in range(n):
            z = k + (i + .5) * (t - k) / n; y = cy * (z - k) / (cz - k) if z < cz else cy + (sy - cy) * (z - cz) / (sz - cz) if z < sz else sy * max(0, 1 - ((z - sz) / (t - sz)) ** 2) ** (1 / 2.6); a += 2 * y * (t - k) / n
        return a * b * b
    tube = lambda rows: sum(math.pi * (q[1] + v[1]) * s0 * math.hypot((v[0] - q[0]) * s0, (v[1] - q[1]) * s0) for q, v in zip(rows, rows[1:])); end, st = C.AFT[-1], C.AFT[0]; mid = lambda r: (r[1] + r[6]) / 2 * b
    aft = (end[0] - st[0]) * b; A = max(area(r) for r in C.FORE); up = lambda t: math.atan(max(t, 0)) ** 2.5
    if p.get("hull_stations_m"):
        u1 = abs(mid(end) - mid(st)) / aft; u2 = .5 * (st[6] - end[6]) * b / (TAIL_END - HINGE); rise = math.tan(((up(u1) + up(u2)) / 2) ** .4) * aft; spread = (3.83 * up(u1) * A, 3.83 * up(u2) * A)
    else: rise = mid(end) - mid(st); spread = None
    nac = [(.266, .0275), (.272, .0305), (.295, .0325), (.35, .0325), (.42, .0275), (.48, .0205)]; boom = [(.48, .0205), (.55, .0170), (.70, .0130), (.858, .0095), (.8695, .004)]; tc = ST.TAIL_C * b; kw = K.ENGINES[p["engine"]][1]
    a = dict(name=p["name"], condition=dict(kt=130, alt_m=3048, kg=p["takeoff_kg"]), span_m=b, wing_area_m2=S,
             surfaces=[dict(name="wing", exposed_m2=S - C.ROOT * b * w, chord_m=S / b, tc=.15, skin="flush", wash=.3), dict(name="tailplane", exposed_m2=ST.SH, chord_m=tc, tc=.11, q=1.05, skin="flush", wash=.5), dict(name="two fins", exposed_m2=ST.SV, chord_m=tc * 1.4, tc=.11, q=1.05, skin="flush", wash=.6)],
             bodies=[dict(name="hull", wet_m2=wet, length_m=end[0] * b, frontal_m2=A, skin="flush", hull=True, rise_m=rise, aft_m=aft, base_m2=area(end), windscreen_m2=1.1, windscreen_cd=.12),
                     dict(name="nacelles", n=2, wet_m2=tube(nac), length_m=.214 * s0, frontal_m2=math.pi * (.0325 * s0) ** 2, nacelle=True, q=1.3, skin="flush", wash=1), dict(name="booms", n=2, wet_m2=tube(boom), length_m=.39 * s0, frontal_m2=math.pi * (.0205 * s0) ** 2, nacelle=True, q=1.1, skin="flush", wash=1)],
             struts=[], joints=[dict(name="tail joints", n=12, chord_m=tc * 1.4, tc=.11)], bluff=[dict(name="stowed floats", n=2, frontal_m2=.25, cd=.08)], engines=dict(n=2, kw=kw, type="turboprop", prop_m=p["propeller_m"]))
    if p["braced"]: a["struts"].append(dict(name="wing struts", n=2, length_m=3.8, chord_m=.40, tc=.25, ends=2))
    return a, spread


def drag_build(p, b, case):
    """Bare sum as drawn, bare sum after the case's fixes, and one row per fix. Multiply by the scale (1.15) for the best estimate."""
    a, _ = part_list(p, b); raw = D7.drag(a)[1]; x = copy.deepcopy(a); last = raw; rows = []
    for dc in (CFG["cases"].get(case) or {}).get("drag_cases", []):
        for n, fn, kg, why in F7.CASES[dc]:
            if n in CFG["drag_fixes_left_out"]: continue
            fn(x); now = D7.drag(x)[1]; s = last - now; last = now
            if s > 1e-6: rows.append(dict(fix=n, case=dc, bare_m2=s, kg=kg, why=why))
    return raw, last, rows, x


WING_FAIR = .05                                 # m2, member 1's estimate for a wing sitting on the roof instead of buried in the hull
def drag_area(p, b, scale=1.15): return scale * drag_build(p, b, p["case"])[1] + WING_FAIR


# ------------------------------------------------------------------ balance on AP-006's own cockpit, hold and doors
WHEEL_LIMIT = 27                                # % chord. The main wheels are placed so that the aircraft tips on its tail only behind this
def wheel_x(z=2.6): return K.ST.LE + WHEEL_LIMIT / 100 * K.ST.MAC + (z + K.L.GROUND) * math.tan(math.radians(15))
def places(p, which):
    """x and z of every group, m. 'layout' = this hull's own cockpit, hold, deck and wheels. 'AP-001' = AP-001's table slid with the wing, front parts kept at AP-001's distance from the pilots."""
    A = {n: list(v) for n, v in K.A1["positions_m"].items() if n != "about"}; b = p["span_m"]; qc, tx = K.C.WING_X * b, K.ST.TAIL_X * b; d = qc - 8.244; zf = p["wing_height_factor"]; f = HIP - 2.65
    for n in ("wing", "engines", "propellers", "propulsion_systems", "fuel_system", "nacelles", "floats", "hydraulics", "controls", "salt_protection_paint_sealant"): A[n][0] += d
    A["tail"][0] = tx + .38; A["booms"][0] = qc + .502 * (tx - qc)
    for n in ("wing", "engines", "propellers", "propulsion_systems", "fuel_system", "nacelles", "booms", "tail"): A[n][2] *= zf
    for n in ("instruments", "avionics", "mooring"): A[n][0] = max(.6, A[n][0] + f - .3)
    wx = wheel_x(); mid = sum(HOLD) / 2; A["body"][0] = SKIN_CENTRE; A["gear"][0] = .82 * wx + .18 * (HIP - .9); A["legs_kneeling_ramps"] = [wx, 1, .8]; A["drag_fixes"] = [qc + 1.5, 0, 2.5]; A["better_flaps"] = [qc + 1.2, 3, 3.3]
    if which == "layout":
        A["furnishings"][0] = (65 * HIP + 85 * mid) / 150; A["electrical"][0] = HIP + 1.2; A["air_and_ice"][0] = HIP + .8
        fl, dk = floor_bay(width=1.88)[0] * 9.07, floor_bay(width=1.6)[0] * 5.87; A["cargo_body"][0] = (fl * mid + dk * (HINGE + TAIL_END) / 2 + 138 * HINGE + 35 * (HINGE + .5)) / (fl + dk + 173)
    else: A["furnishings"][0] = HIP + 1.1; A["electrical"][0] = HIP + 2.6; A["air_and_ice"][0] = qc - 1.4; A["cargo_body"][0] = qc + 1.96; A["gear"][0] = qc + .06
    return A


def balance(p, g, empty, trip_fuel, rear_stable, which):
    pos = places(p, which); tot = sum(g.values()); xe, ze = (sum(v * pos[n][i] for n, v in g.items()) / tot for i in (0, 2)); zf = p["wing_height_factor"]; ST = K.ST
    E, W, F = (empty, xe, ze), (p["people_kg"], HIP + .25, 2.0), lambda m: (m, K.C.WING_X * p["span_m"] + .306, 3.3 * zf); X = p["cargo_kg"]; load = lambda x: (X, x, FLOOR + .6)
    full = max(0, min(p["fuel_capacity_kg"], p["takeoff_kg"] - empty - p["people_kg"])); trip = max(0, min(full, trip_fuel)); low = K.A1["loads"]["low_fuel_kg"] * p["takeoff_kg"] / 8618
    def cg(*it): m = sum(i[0] for i in it); x, z = (sum(i[0] * i[j] for i in it) / m for j in (1, 2)); return dict(kg=m, x=x, z=z, pct=100 * (x - ST.LE) / ST.MAC)
    limit = lambda z: min(rear_stable, 100 * (wheel_x() - (z + K.L.GROUND) * math.tan(math.radians(15)) - ST.LE) / ST.MAC); b0 = cg(E, W, F(low))
    zone = lambda pc: ((b0["kg"] + X) * (ST.LE + pc / 100 * ST.MAC) - b0["kg"] * b0["x"]) / X; half = K.L.PALLET[0] / 2
    back = min(max(zone((12 + limit(2.6)) / 2) + .5, HOLD[0] + half + 1.1), HOLD[1] - .1 - half)
    out = {"empty": cg(E), "crew only": cg(E, W), "crew, full tanks": cg(E, W, F(full)), "cargo in place, trip fuel": cg(E, W, F(trip), load(back)), "cargo in place, low fuel": cg(E, W, F(low), load(back)), "cargo 1 m further forward, low fuel": cg(E, W, F(low), load(back - 1))}
    return out, limit(max(c["z"] for c in out.values())), zone, back


def track_needed(cg, wheel, nose=None, guide=63.):
    """Distance between the main wheels that keeps the 63 degree sideways tip-over guide."""
    nose = nose or HIP - .9; h = cg["z"] + K.L.GROUND; l = wheel - nose; s = h / math.tan(math.radians(guide)) / (cg["x"] - nose); return 2 * l * s / math.sqrt(1 - s * s) if s < 1 else float("nan")


def switch(on=True):
    K.HOOK.clear()
    if on: K.HOOK.update(groups=weights, drag=drag_area, balance=balance, positions=lambda p, I, which: places(p, which))
