"""AP-018: one generator for the whole Sea Duck family, 8.6 to 20 tonnes.

    source tools/setup/activate.sh
    python analysis/AP-018_aircraft-generator/generate.py            189 designs in about a minute; writes results/family.json
    python analysis/AP-018_aircraft-generator/generate.py --check    compares the 8.6 t case with AP-010 and AP-011

Give it a runway weight, a water weight, a hull width, a wing and an engine. It draws the hull by scaling AP-006's hull stations, weighs it with
AP-001's formulas, adds up the drag with AP-007's parts, then flies the benchmark trip in order and checks climb, control, water takeoff and flooding.
Screening only: passing a check here is NOT compliance with any regulation. "est" marks our own estimate.
"""
import itertools, json, math, multiprocessing, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(HERE.parent / "AP-010_light-airframe"))
import members as M
from weights_v2 import predict
K, T = M.K, M.K.T; MI = K.A1["mission"]; G = 9.80665; CREW, REF = 200, 8618; AIR, FULL = MI["air_density"], MI["full_power_kw"]
SLIM_W = 2 * max(r[4] for r in M.HULL6["hull_stations_m"]); STATIONS = M.HULL6["hull_stations_m"]
MISSIONS = {"strict": dict(extra=.10, alt=100, hold=.75, out=10, home=10), "expected": dict(extra=.05, alt=50, hold=.75, out=0, home=8), "adverse": dict(extra=.10, alt=100, hold=.75, out=10, home=17)}      # winds in knots against us
HOT = dict(rho=1.225 * 288.15 / 303.15, power=.95)               # 30 C at sea level; 5% power lost is est


def shape(d):
    """Put the hull, wing, booms and tail into the shared modules. Everything except wing and hull width grows with the cube root of water weight."""
    lam = (d["water_kg"] / REF) ** (1 / 3); wide = d["width_m"] / SLIM_W; K.B0 = 22.9 * lam; b = d["span_m"]
    p = M.params("PROVEN"); p.update(nose_cut_m=1.10 * lam, takeoff_kg=d["run_kg"], wing_area_m2=d["area_m2"], span_m=b, engine="now", propeller_m=d["prop_m"], wing_shift_m=.4 * lam, hull_step_m=M.HULL6["hull_step_m"] * lam,
             hull_stations_m=[[r[0] * lam, r[1] * lam, r[2] * wide, r[3] * lam, r[4] * wide, r[5] * lam, r[6] * lam] for r in STATIONS], planing_beam_m=max(2.5 * lam, d["width_m"]), climb_propeller_quality=d["prop_q"], propeller_quality=d["prop_q"] - .04)
    K.ENGINES["now"] = (d["engine_kg"], d["cont_kw"], d["kw"]); mac = d["area_m2"] / b
    for _ in range(3):                                            # tail sized to keep the slim design's tail volumes
        K.set_shape(p); ST = K.ST; vh, vv = ST.SH * ST.LH / (d["area_m2"] * mac), ST.SV * ST.LV / (d["area_m2"] * b); p["tail_factor"] *= max(VOL[0] / vh, VOL[1] / vv) if VOL else 1
    return p, b, lam


VOL = None
def volumes():
    global VOL
    p = M.params("PROVEN", nose_cut_m=1.10); b = K.set_shape(p); VOL = (K.ST.SH * K.ST.LH / (61 * 61 / b), K.ST.SV * K.ST.LV / (61 * b))


def weigh(p, b, lam, d):
    """Group weights in kg. Formula weights only: AP-008's load-based sums hold constants for an 8.6 t aircraft."""
    wet, w, h = K.hull_size(b); C, ST = K.C, K.ST; k23 = (d["run_kg"] / REF) ** (2 / 3); m = lambda g: 1 if d["material"] == "metal" else M.multiplier(d["material"], g)
    a = {**K.A1["aircraft"], "mtow_kg": d["run_kg"], "span_m": b, "wing_area_m2": d["area_m2"], "braced": True, "body_width_m": w, "body_depth_m": h, "body_wet_m2": wet, "body_length_m": C.AFT[-1][0] * b, "htail_area_m2": ST.SH, "vtail_area_m2": ST.SV,
         "fuel_capacity_kg": d["fuel_cap_kg"], "engine_dry_kg": d["engine_kg"], "engine_kw": d["kw"], "blades": 5, "prop_m": d["prop_m"], "retracting_floats": True, "boom_length_m": 9.83 * lam, "boom_diameter_m": .675 * lam, "cabin_length_m": 5.2 * lam}
    g = predict(a, K.FACTORS); hold, deck = (M.HOLD[1] - M.HOLD[0]) * lam * (w - .22), (M.TAIL_END - M.HINGE) * lam * (w - .68)
    g.update(body=g["body"] * m("hull"), wing=g["wing"] * m("wing"), tail=g["tail"] * m("tail"), booms=g["booms"] * m("booms"), nacelles=g["nacelles"] * m("nacelles"), floats=g["floats"] * m("floats"))
    bay = lambda x: M.floor_bay(width=max(1.2, x))[0]             # kg per m2
    g["cargo_body"] = (bay(w - .22) * hold + bay(w - .48) * deck + M.EQ["door_frame_latches_tiedowns"] * k23 + M.EQ["lifting_cover_hinges"] * k23) * m("cargo floor, ramp, doors")
    g.update(furnishings=M.EQ["furnishings"] * k23 ** .5, air_and_ice=M.EQ["air_and_ice"], mooring=M.EQ["mooring"] * k23, salt_protection=40 * lam ** 2, legs_kneeling_ramps=50 * k23, small_parts_left_out=300 * k23)       # last one: AP-011's list
    if d["part25"]:                                               # est, never checked: damage tolerance, birds, duplicate systems
        g["transport_rules_allowance"] = .04 * (g["wing"] + g["booms"] + g["body"]) + .15 * g["tail"] + 40 + .12 * (g["controls"] + g["electrical"] + g["hydraulics"])
    g["growth"] = .05 * sum(g.values()); return g


def drag(p, b, lam, d):
    """AP-007's part list, with nacelles and booms grown to this size, times the usual 1.15 for what such sums miss."""
    a, _ = M.part_list(p, b)
    for q in a["bodies"][1:]: q["wet_m2"] *= lam ** 2; q["length_m"] *= lam; q["frontal_m2"] *= lam ** 2
    for s in a["bluff"]: s["frontal_m2"] *= lam ** 2
    for s in a["struts"]: s["length_m"] *= lam
    x = __import__("copy").deepcopy(a)
    for n, fn, kg, why in M.F7.CASES["PROVEN"]:
        if n not in M.CFG["drag_fixes_left_out"]: fn(x)
    return 2.6 / 2.388 * (1.15 * M.D7.drag(x)[1] + M.WING_FAIR * lam ** 2) - d["skin_m2"]      # 2.6 / 2.388: the airframe group's allowance for missing parts


# ------------------------------------------------------------------ the trip, in the order it happens
def burn(d, f, w, legs, kt, wind, rho, full):
    v = kt * .5144; q = .5 * rho * v * v; i = MI["idle_share"]; slope = MI["sfc_at_400kw"] * 400 / (i * FULL + (1 - i) * 400) * d["sfc"]; dens = q * math.pi * d["span_m"] ** 2 * MI["span_efficiency"]
    for nm, h in legs:
        h = nm / (kt - wind) if nm else h
        for _ in range(12): w += slope * ((2 - d["rest"]) * i * full + (1 - i) * (q * f + (w * 9.81) ** 2 / dens) * v / (MI["prop_efficiency"] * (1 - .05 * d["rest"])) / 1000) * h / 12
    return w


def fly(d, f, empty, m, nm=650):
    """Most cargo delivered, with every weight along the way. Works backwards from an empty aircraft with its reserves."""
    rho = d["air"]; full = FULL * d["cont_kw"] / 783 * rho / AIR; leg = nm * (1 + m["extra"]); k = 1 - MI["climb_taxi_share"] - (.003 if rho < AIR else 0); best = None
    for kt in range(100, 176, 5):
        v = kt * .5144; q = .5 * rho * v * v; need = (q * f + (d["run_kg"] * 9.81) ** 2 / (q * math.pi * d["span_m"] ** 2 * MI["span_efficiency"])) * v / MI["prop_efficiency"] / 1000
        if d["run_kg"] * 9.81 / (q * d["area_m2"]) > 1.05 or need > (.95 if d["rest"] else 1.9) * full: continue
        end = burn(d, f, empty + CREW, [(None, m["hold"]), (m["alt"], 0)], kt, m["home"], rho, full); leave = burn(d, f, end, [(leg, 0)], kt, m["home"], rho, full) / k
        lo, hi = -9000., 15000.
        for _ in range(24):
            c = (lo + hi) / 2; arrive = leave + c; start = burn(d, f, arrive, [(leg, 0)], kt, m["out"], rho, full) / k
            lo, hi = (c, hi) if start < d["run_kg"] and arrive < d["land_kg"] else (lo, c)
        if best is None or lo > best["cargo_kg"]: best = dict(cargo_kg=round(lo), cruise_kt=kt, start_kg=round(start), arrive_kg=round(leave + lo), leave_island_kg=round(leave), fuel_kg=round(start - empty - CREW - lo), zero_fuel_kg=round(empty + CREW + lo))
    return best or dict(cargo_kg=-9999)


# ------------------------------------------------------------------ checks, each named after the rule that prompted it
def gradient(d, f, kg, cl, ratios, power, extra_cd, extra_m2, w):
    """Best climb slope in percent on one engine."""
    S, b, W = d["area_m2"], d["span_m"], kg * G; vs = math.sqrt(2 * W / (w["rho"] * S * cl)); out = -99; disc = math.pi * d["prop_m"] ** 2 / 4
    for r in ratios:
        v = r * vs; q = .5 * w["rho"] * v * v; th = T.thrust_2(v, power * w["power"] / .7457, d["prop_m"], d["prop_q"], w["rho"], 1)
        out = max(out, 100 * (th - q * (f + extra_cd * S + .06 * disc + extra_m2) * 1.03 - W * W / (q * math.pi * b * b * .75)) / W)       # est: feathered propeller, 3% for rudder and lean
    return out


def checks(p, b, lam, d, f, trip):
    rng = lambda a, z: [a + (z - a) * i / 6 for i in range(7)]; ST = K.ST; gear = .9 * lam ** 2; n = {}      # gear drag est
    n["25.121a wheels down, %"] = (gradient(d, f, d["run_kg"], 1.9, [1.1], d["kw"], .015, gear, HOT), 0)
    n["25.121b after takeoff, %"] = (gradient(d, f, d["run_kg"], 1.9, rng(1.13, 1.6), d["kw"], .015, 0, HOT), 2.4)
    n["25.121c wheels and flaps up, %"] = (gradient(d, f, d["run_kg"], 1.5, rng(1.18, 1.7), d["cont_kw"], 0, 0, HOT), 1.2)
    n["25.121d go-around on approach, %"] = (gradient(d, f, d["land_kg"], 2.2 / 1.21, rng(1.2, 1.4), d["kw"], .02, 0, HOT), 2.1)
    n["25.1001 go-around soon after takeoff, %"] = (gradient(d, f, d["run_kg"] * .985, 2.2 / 1.21, rng(1.2, 1.4), d["kw"], .02, 0, HOT), 2.1)      # est: 15 minutes of fuel is 1.5% of the weight. A miss means a fuel dump system
    v = 1.13 * math.sqrt(2 * d["run_kg"] * G / (1.225 * d["area_m2"] * 1.9)); th = T.thrust_2(v, d["kw"] / .7457, d["prop_m"], d["prop_q"], 1.225, 1)
    n["25.149 rudder strength, ratio"] = (.5 * 1.225 * v * v * ST.SV * .9 * ST.LV / (th * 1.1 * K.C.BOOM_Y * b), 1)      # est: fin and rudder lift coefficient 0.9; 10% for the stopped propeller's drag
    keep = K.RHO0; K.RHO0 = HOT["rho"]; K.ENGINES["now"] = (d["engine_kg"], d["cont_kw"], d["kw"] * HOT["power"])
    try: t = K.takeoff({**p, "takeoff_kg": d["water_kg"]}, f, b)
    finally: K.RHO0 = keep
    n["water takeoff, hot day, spare thrust %"] = (float(t.get("least_spare", -99)) if t["lifts_off"] else -99, 25)
    fl = K.Float(b, 60, 60); xg = K.C.WING_X * b + .02 * lam; zg = 2.1 * lam; cells = [(x0 * lam, x1 * lam, 0, (M.FLOOR * lam if M.HOLD[0] - .3 < (x0 + x1) / 2 < M.HINGE else 99)) for x0, x1 in zip(BULK, BULK[1:])]; hold = (M.HOLD[0] * lam, M.HINGE * lam, M.FLOOR * lam, 99)
    pairs = list(zip(cells, cells[1:])) + [(hold, c) for c in cells if c[3] < 99] + [(hold, c) for c in cells if c[3] == 99 and (abs(c[1] - hold[0]) < .4 * lam or abs(c[0] - hold[1]) < .4 * lam)]; q = [fl.balance(d["water_kg"], xg, zg, pr) for pr in pairs]
    n["25.755 floats with any two spaces flooded, share of pairs"] = (sum(x is not None for x in q) / len(q), 1)
    n["25.755 worst lean nose or tail, deg"] = (-max([abs(x["deg"]) for x in q if x] or [99]), -99)                      # reported, not judged: the rule asks for stability, not an angle
    V = fl.at(99, 0, 0)[0]; n["spare buoyancy, %"] = (100 * (V / d["water_kg"] * 1000 - 1), 80)      # whole outer hull; doors and wheel wells taken as sealed
    n["25.925 propeller to hull, m"] = (K.C.BOOM_Y * b - d["prop_m"] / 2 - d["width_m"] / 2, .15)
    rest = fl.balance(d["water_kg"], xg, zg); n["25.925 propeller above still water, m"] = ((K.C.ENGINE_Z * b - d["prop_m"] / 2 - rest["level"] - (K.C.PROP_X * b - xg) * rest["tan"]) if rest else -9, .457)
    room = .30 * .54 * d["area_m2"] ** 2 / b * .15 * 800 * 2                                                            # est: 60% of the usual wing tank formula, 15% thick wing
    n["fuel fits in the wing, kg"] = (room - trip.get("fuel_kg", 0), 0); n["lands within limit"] = (d["land_kg"] - trip.get("arrive_kg", 1e9), -1); n["leaves island water within limit, kg"] = (d["water_kg"] - trip.get("leave_island_kg", 1e9), 0)
    return n, t


BULK = [0, .93, 3.62, 5.43, 7.24, 8.02, 10.01, 11.42, 13.345]     # solid walls of the slim hull, m from the nose, from models/layout


def design(**ch):
    """Fill in what was not given."""
    d = dict(run_kg=15000, water=.92, land=.95, wing_loading=150., aspect=9., width=1., kw_per_kg=.0846, prop_q=.74, sfc=1., skin_m2=0., material="PROVEN", part25=True, air=AIR, engine_kg=None, cont=1., kg=0., rest=0); d.update(ch); r = d["run_kg"]
    d["water_kg"], d["land_kg"] = r * d["water"], r * d["land"]; d["area_m2"] = r / d["wing_loading"]; d["span_m"] = math.sqrt(d["aspect"] * d["area_m2"]); lam = (d["water_kg"] / REF) ** (1 / 3)
    d["width_m"] = d.get("width_m") or SLIM_W * lam * d["width"]; d["kw"] = d.get("kw") or d["kw_per_kg"] * r; d["cont_kw"] = d["kw"] * d["cont"]; d["engine_kg"] = d["engine_kg"] or M.engine_kg(d["kw"]); d["prop_m"] = d.get("prop_m") or 2.69 * math.sqrt(d["kw"] / 783); d["fuel_cap_kg"] = d.get("fuel_cap_kg") or .27 * r
    return d


def evaluate(ch, full=True):
    if VOL is None: volumes(); K.HOOK.clear()
    d = design(**ch); p, b, lam = shape(d); g = weigh(p, b, lam, d); empty = sum(g.values()) + d["kg"]; f = drag(p, b, lam, d); out = {n: fly(d, f, empty, m) for n, m in MISSIONS.items()}
    r = dict(inputs=ch, run_kg=d["run_kg"], water_kg=round(d["water_kg"]), land_kg=round(d["land_kg"]), span_m=round(b, 1), area_m2=round(d["area_m2"], 1), length_m=round((max(x + c for z, x, c in K.ST.FIN)) * b, 1), hull_m=[round(K.C.AFT[-1][0] * b, 1), round(d["width_m"], 2), round(K.hull_size(b)[2], 2)], kw=round(d["kw"]), prop_m=round(d["prop_m"], 2),
             empty_kg=round(empty), empty_share=round(empty / d["run_kg"], 3), drag_m2=round(f, 2), trips=out)
    if full:
        n, t = checks(p, b, lam, d, f, out["expected"]); r["checks"] = {k: [round(float(v), 2), lim, bool(v >= lim)] for k, (v, lim) in n.items()}; r["fails"] = [k for k, v in r["checks"].items() if not v[2]]; r["groups_kg"] = {k: round(v) for k, v in g.items()}
    return r


def show(r): return f"{r['run_kg'] / 1000:5.1f} t span {r['span_m']} hull {r['hull_m']} {r['kw']} kW empty {r['empty_kg']} ({r['empty_share']:.0%}) drag {r['drag_m2']} | cargo strict/expected/adverse {r['trips']['strict']['cargo_kg']}/{r['trips']['expected']['cargo_kg']}/{r['trips']['adverse']['cargo_kg']} | fails {r.get('fails')}"


if __name__ == "__main__":
    if "--check" in sys.argv:
        r = evaluate(dict(run_kg=8618, water=1., land=1., wing_loading=8618 / 61, aspect=625 / 61, kw=783, engine_kg=221, prop_m=2.69, fuel_cap_kg=1700, part25=False, width=1.)); print(show(r)); print(json.dumps(r["checks"], indent=0)); print(r["groups_kg"], r["length_m"]); print("should be near: 6200 kg empty, 2.6 m2, 18.6 m long")
        sys.exit()

    GRID = [dict(run_kg=w, aspect=a, wing_loading=l, kw_per_kg=k, water=wa, prop_q=q) for w, a, l, k, wa, q in itertools.product((8618, 10500, 12000, 13500, 15000, 17000, 20000), (8.55, 10.25, 12.), (150, 165, 180), (.085, .10, .115), (.80,), (.80,))]
    with multiprocessing.Pool(3) as pool: rows = pool.map(evaluate, GRID, chunksize=20)
    (HERE / "results/family.json").write_text(json.dumps(dict(status="estimate, not approved for any use", rows=rows), default=float) + "\n"); print(len(rows), "designs")
    for q, w in itertools.product((.80,), sorted({r["run_kg"] for r in rows})):
        z = sorted((r for r in rows if r["run_kg"] == w and r["inputs"]["prop_q"] == q), key=lambda r: -r["trips"]["expected"]["cargo_kg"]); ok = [r for r in z if not r["fails"]]; print(f"\npropeller {q}  best ignoring checks:", show(z[0]))
        print("   best passing all:", show(ok[0]) + " " + str(ok[0]["inputs"]) if ok else "none; fewest fails: " + show(min(z, key=lambda r: (len(r["fails"]), -r["trips"]["expected"]["cargo_kg"]))))
