"""AP-019: where does everything sit, and does the larger aircraft balance through the whole benchmark trip?

    source tools/setup/activate.sh
    python analysis/AP-019_large-aircraft/balance.py             15 s; writes results/balance.json
    python analysis/AP-019_large-aircraft/balance.py --search    tries wing and wheel positions, 1 min

Weights come from the generator. Positions come from the drawing (models/large/large.py). Two lists of positions are used, because
nobody has placed the equipment yet: "plan" puts it forward where there is room, "loose" leaves it further back.
"%" is the balance point along the wing's average chord, from its front edge. Screening only.
"""
import json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1] / "models/large"), str(HERE.parent / "AP-010_light-airframe")]
import numpy as np
import large as A
FRONT, CREW = 12, 200                                              # front limit as in AP-011, est


def skin_centre(s):
    """Middle of the hull skin: x and z."""
    a = xm = zm = 0; xs = np.linspace(.02, s.tail, 90)
    for x, y in zip(xs, xs[1:]):
        m = (x + y) / 2; k, *_, t = s.row(m); z = np.linspace(k + 1e-4, t - 1e-4, 60); h = np.array([s.half(m, v) for v in z]); d = 2 * np.hypot(np.diff(z), np.diff(h)); g = d.sum() * (y - x); a += g; xm += g * m; zm += float((d * (z[1:] + z[:-1]) / 2).sum()) * (y - x)
    return xm / a, zm / a


def foam_kg(s):
    """Foam in half of the three stern spaces, from the drawing."""
    w = A.walls(s); xs = np.linspace(w[A.FOAMED[0]], s.tail, 60); area = lambda x: 2 * float(np.trapezoid([s.half(x, z) for z in np.linspace(0, s.deck_z(x), 60)], dx=s.deck_z(x) / 59)); return A.FOAM_SHARE * A.FOAM_KG_M3 * float(np.trapezoid([area(x) for x in xs], xs))


def places(s, plan=True):
    """(x, z) of every weight group, m. All read from the drawing except where marked est."""
    mid = (s.h0 + s.door) / 2; bx, bz = skin_centre(s); c, N = s.root, s.nose["folded_x"]; tail = s.tx + .38 * s.L; f = s.floor
    P = dict(wing=(s.wx + .15 * s.mac, s.wz + .25), tail=(tail, s.ez + 1.0), engines=(s.px + .15 + s.engine["l"] / 2, s.ez), propellers=(s.px, s.ez), propulsion_systems=(s.px + .15 + .75 * s.engine["l"], s.ez), fuel_system=(s.wx + .1 * c, s.wz),
             controls=(s.wx + .16 * (s.tx - s.wx), s.wz - .3), instruments=(s.hip - .75, s.cf + .8), avionics=(s.hip + (.35 if plan else 1.2), s.cf + .4), electrical=(s.hip + (.9 if plan else 2.6), f + .5), hydraulics=(s.gx - 1.2, f - .3), furnishings=((65 * s.hip + 85 * mid) / 150 if plan else s.hip + 1.1, f + .6), air_and_ice=(s.hip + .8 if plan else s.wx - 1.4, f + 1.2),
             body=(bx, bz), cargo_body=((.42 * mid + .25 * (s.door + s.tail) / 2 + .33 * (s.door + .1)) if plan else s.door - .3, f), gear=(.82 * s.gx + .18 * N, .75), nacelles=(s.px + .5 * (s.wx + .8 * c - s.px), s.ez), floats=(s.wx + .2, s.float_z + 1.0), mooring=(.9, f + .2), booms=(s.wx + .502 * (s.tx - s.wx), s.ez + .1), salt_protection=(s.wx + .5, 2.2), legs_kneeling_ramps=(s.gx, 1.0),
             small_parts_left_out=((145 * s.gx + 45 * (s.door + s.tail) / 2 + 40 * s.tx * .7 + 38 * (s.tail + .4) + 32 * s.wx) / 300, 1.9))
    return P


def loads(s, plan=True):
    """Every step of the trip in order, then the loadings around it."""
    q, t = s.q, s.q["trip"]; g = dict(q["groups_kg"]); P = places(s, plan); known = {k: v for k, v in g.items() if k in P}; W = sum(known.values()); xe, ze = (sum(v * P[k][i] for k, v in known.items()) / W for i in (0, 1)); E = (q["empty_kg"], xe, ze)      # growth, transport-rule parts and kit follow the average
    foam = foam_kg(s); E = (E[0] + foam, (E[0] * xe + foam * (s.bay_x[1] + s.tail) / 2.06) / (E[0] + foam), ze)          # stern foam, paid for with cargo. Its middle sits a little ahead of halfway
    crew = (CREW, s.hip + .05, s.cf + .7); mid = (s.h0 + s.door) / 2
    def fuel(m): k = s.tank(max(m, 1)); return (m, k["x"], k["z"])
    def cg(*it): m = sum(i[0] for i in it); x, z = (sum(i[0] * i[j] for i in it) / m for j in (1, 2)); return dict(kg=m, x=x, z=z, pct=100 * (x - s.le) / s.mac)
    start, cargo = t["fuel_kg"], t["cargo_kg"] - foam; arrive = t["arrive_kg"] - q["empty_kg"] - CREW - t["cargo_kg"]; leave = t["leave_island_kg"] - q["empty_kg"] - CREW; home = q["home_kg"] - q["empty_kg"] - CREW
    s.trip_cargo = cargo; aim = s.le + .27 * s.mac; b = cg(E, crew, fuel(arrive)); load = lambda m, x: (m, x, s.floor + .65); half = 1.3                                        # the load is put where it holds the balance at 27%
    pos = lambda m: float(np.clip(((b["kg"] + m) * aim - b["kg"] * b["x"]) / m, s.h0 + .6 + half, s.door - .1 - half)); x1 = pos(cargo); most = min(3000, s.kg - E[0] - CREW - 900); x3 = pos(most); s.load_x = x1
    trip = {"1 runway takeoff": cg(E, crew, fuel(start), load(cargo, x1)), "2 arrival at the islands": cg(E, crew, fuel(arrive), load(cargo, x1)), "3 cargo out": cg(E, crew, fuel(leave)), "4 takeoff from water": cg(E, crew, fuel(leave)), "5 landing home, reserves left": cg(E, crew, fuel(home))}
    more = {"empty, nobody aboard": cg(E), "crew, almost no fuel": cg(E, crew, fuel(200)), "crew, full tanks for this trip": cg(E, crew, fuel(start)), f"{most:.0f} kg of cargo, short trip": cg(E, crew, fuel(900), load(most, x3)), "trip cargo 1 m further forward": cg(E, crew, fuel(arrive), load(cargo, x1 - 1)), "trip cargo against the rear door": cg(E, crew, fuel(arrive), load(cargo, s.door - .1 - half))}
    on_deck = {f"{m} kg on the rear edge": cg(E, crew, fuel(arrive), (m, s.tail - .6, s.edge + .6), *([load(cargo - m, x1)] if cargo > m else [])) for m in (500, 1000)}
    return dict(empty=E, trip=trip, more=more, on_deck=on_deck, cargo_x=x1, positions=P)


def tail_tip_pct(s, z): return 100 * (s.gx - (z - s.ground) * math.tan(math.radians(15)) - s.le) / s.mac          # balance point 15 degrees ahead of the wheels
def tip_over(s, c): return math.degrees(math.atan((c["z"] - s.ground) / ((c["x"] - s.nose["x"]) * math.sin(math.atan(s.track / 2 / (s.gx - s.nose["x"]))))))


def judge(s):
    out = dict(positions={}); every = []
    for plan in (True, False):
        r = loads(s, plan); rows = {}
        for part in ("trip", "more", "on_deck"):
            for n, c in r[part].items():
                nose = (s.gx - c["x"]) / (s.gx - s.nose["x"]); rows[n] = dict(kg=round(c["kg"]), x=round(c["x"], 3), z=round(c["z"], 2), pct=round(c["pct"], 1), tips_on_tail_behind_pct=round(100 * (s.gx - s.le) / s.mac, 1), guide_pct=round(tail_tip_pct(s, c["z"]), 1), nose_wheel_share=round(nose, 3), sideways_tip_deg=round(tip_over(s, c), 1), step_behind_balance_m=round(s.step - c["x"], 2), main_tyre_kg=round(c["kg"] * (1 - nose) / 4), nose_tyre_kg=round(c["kg"] * nose))
                if part != "on_deck": every.append(dict(rows[n], name=n, part=part))
        out["positions"]["plan" if plan else "loose"] = dict(empty_x=round(r["empty"][1], 3), empty_z=round(r["empty"][2], 2), cargo_middle_x=round(r["cargo_x"], 2), rows=rows)
        if plan: out["group_places_m"] = {k: [round(float(v[0]), 2), round(float(v[1]), 2)] for k, v in r["positions"].items()}
    trip = [e for e in every if e["part"] == "trip"]; f = lambda k, L, fn: fn(e[k] for e in L)
    out["range_trip_pct"] = [f("pct", trip, min), f("pct", trip, max)]; out["range_all_pct"] = [f("pct", every, min), f("pct", every, max)]; out["guide_pct"] = f("guide_pct", every, min); out["margin_to_guide_pct"] = round(min(e["guide_pct"] - e["pct"] for e in every), 1); out["sideways_tip_deg"] = f("sideways_tip_deg", every, max); out["nose_wheel_share"] = [f("nose_wheel_share", every, min), f("nose_wheel_share", every, max)]
    out["step_behind_balance_m"] = [f("step_behind_balance_m", every, min), f("step_behind_balance_m", every, max)]; out["most_on_one_main_tyre_kg"] = f("main_tyre_kg", every, max); out["most_on_nose_tyre_kg"] = f("nose_tyre_kg", every, max)
    return out


def stable(s):
    """Neutral point and front limit from AP-003's AVL run on this wing, tail and hull. None if AVL is not installed."""
    import closure as K, shutil
    if not shutil.which("avl"): return None
    q = s.q; p = K.load(); b = s.b; L = s.L; p.update(span_m=b, wing_area_m2=q["wing_m2"], takeoff_kg=s.kg, propeller_m=s.pd, hull_stations_m=s.st.tolist(), hull_step_m=s.step, engine="now", braced=True, cruise_kt=q["trip"]["cruise_kt"], climb_propeller_quality=.8, clmax_takeoff=1.9, wing_angle_extra_deg=4); K.ENGINES["now"] = (q["engine_kg"], q["kw"], q["kw"]); K.B0 = 22.9 * L; K.set_shape(p); C, ST = K.C, K.ST
    C.WING_X, C.PROP_X, C.WING_Z, C.ENGINE_Z, C.BOOM_Y, C.ROOT, C.TIP = s.wx / b, s.px / b, s.wz / b, s.ez / b, s.by / b, s.root / b, s.tip / b; K.importlib.reload(ST)
    ST.TAIL_X, ST.TAIL_C, ST.FIN = s.tx / b, s.tc / b, [tuple(v / b for v in r) for r in s.fins]; ST.SH, ST.LH = q["tail_m2"], s.tx - s.wx; ST.SV, ST.LV = q["fins_m2"], s.tx + .3 - s.wx
    orig = ST.avl_text; ST.avl_text = lambda *a, **k: orig(*a, **k).replace(f"{.245 * b:.4f}", f"{s.th:.4f}")      # AP-003 types the tailplane's half span as a share of the wing span
    r = K.stability(p, b); return dict(neutral_pct=round(float(r["neutral_pct"]), 1), rear_limit_pct=round(float(r["neutral_pct"]) - 10 - 5.6, 1), front_limit_pct=round(float(r["front_pct"]), 1), yaw_stiffness=round(float(r["yaw"]), 3), rudder_needed_one_engine_deg=round(float(r["rudder_deg"]), 1))      # 5.6: the blind test V-11 found the neutral point that much too far back


if __name__ == "__main__":
    if "--search" in sys.argv:
        for fwd in (-.2, 0, .2, .4):
            for wp in (30, 34, 38, 42):
                s = A.chosen(17000, wing_forward=fwd, wheel_pct=wp); j = judge(s); print(fwd, wp, "trip", j["range_trip_pct"], "all", j["range_all_pct"], "margin", j["margin_to_guide_pct"], "nose", j["nose_wheel_share"], "side", j["sideways_tip_deg"], "step", j["step_behind_balance_m"], "bay", [round(v, 2) for v in s.bay_x], "door", round(s.door, 2))
        sys.exit()
    s = A.chosen(17000); out = judge(s); out["stability"] = stable(s); print(json.dumps(out, indent=1, default=float))
    (HERE / "results/balance.json").write_text(json.dumps(dict(status="estimate, not approved for any use", **out), indent=1, default=float) + "\n")
