"""AP-023: the 17-tonne Sea Duck, weighed part by part.

    source tools/setup/activate.sh
    python analysis/AP-023_part-by-part-weight/weigh17.py               the drawn 32.5 m wing; a few seconds
    python analysis/AP-023_part-by-part-weight/weigh17.py --span 35.2   another wingspan
    add --cargo for the effect on cargo (about 20 s more). Writes results/span_<span>.json

method.py is the sealed method of V-17 and is not changed here. Everything below was written after V-17 was scored, so it is NOT blind.
"""
import argparse, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE.parent / "AP-020_large-hull-water"), str(HERE.parent / "AP-011_slim-aircraft")]
import method as M, legs as LEGS, loads as W20
Z, G = M.Z, M.G; KG, AREA = 17000., 17000 / 165; Q = json.load(open(ROOT / "analysis/AP-019_large-aircraft/inputs/generator.json")); Q = next(r for r in Q["rows"] if r["run_kg"] == 17000); L = Q["length_scale"]
LAND, LEAVE = 15100., 14300.                   # water limits, AP-020 case d and AP-022
sys.path.insert(0, str(HERE.parent / "AP-022_generator-2")); import generate2 as E
E.ready(); CT7 = E.named("CT7-9C"); OLD = {}      # AP-022's own groups at the same span, filled in by table()
KW = 1394.                                     # CT7-9C, one engine, AP-021's engine list


def wing(span, mat):
    """The braced wing: flight at 17 t, and water landing at 15.1 t with one float hit."""
    k = span / 22.9; h = W20.hull((13600 / 8618) ** (1 / 3)); n = Z.water_n(LAND, Z.stall_kt(LAND, AREA, 2.2), h["beta"]); f = W20.rule(LAND, h, LEAVE)["float_kN"] * 1e3; r = LAND / KG; by, fy = Q["boom_y_m"] * span / Q["span_m"], Q["float_y_m"] * span / Q["span_m"]
    cases = [dict(lift_n=2.61, inertia_n=2.61, VD=165, cm=.05), dict(lift_n=1, inertia_n=1, VD=230, cm=.05), dict(lift_n=-1, inertia_n=-1), dict(lift_n=.667 * r, inertia_n=n + .667), dict(lift_n=.667 * r, inertia_n=1, tip=(fy, f))]
    a = dict(span=span, S=AREA, taper=.6553, y_break=by, tc=.15, y_side=1.05, kg=KG, points=[(by, 1750), (fy, 95)], fuel_kg=W20.fuel_aboard(LAND), fuel_y=(4.5 * k, 7.5 * k), strut_y=5.5 * L, strut_angle=.45, cases=cases)      # est: 1,750 kg of engine, propeller, housing and half the tail and boom on each side
    return Z.wing(a, Z.MAT[mat])


def tail(mat):
    up, side = 31.8e3 / 16.6, 27.2e3 / 14.75; psf = lambda p: p / 47.88      # AP-003's loads over the smaller aircraft's areas: same pressure
    return M.tail([(2 * .245 * 22.9 * L, Q["tail_m2"], psf(up), 1)] + [(3.7, Q["fins_m2"] / 2, psf(side), 1)] * 2, mat)


def booms(mat):
    x0, x1 = Q["wing_x_m"] + 1.6 * L, Q["tail_x_m"]; r = lambda x: L * float(__import__("numpy").interp((x - x0) / (x1 - x0), (0, .2972, .703, 1), (.515, .389, .298, .23)))
    return 2 * Z.boom((x0, x1), r, 31.8e3 / 16.6 * Q["tail_m2"] / 2, 27.2e3 / 14.75 * Q["fins_m2"] / 2, 1.03 * L, Z.MAT[mat], stiffness=121e3 * L ** 2, tail_kg=300, inertia_n=4.9)["kg"]      # est: stiffness grows with scale squared


def wheels():
    """Everything the folding wheels need. PBY-5A wells and nose door: 168 kg at 13,263 kg, data/group-weights.csv."""
    LEGS.W, LEGS.TRACK_A, LEGS.WHEEL_SET = KG, 4.3, 2 * 48; a = LEGS.arms(); g = M.gear(KG, a["arm_m"], "arms", "high"); wells = 168 * (KG / 13263) ** (2 / 3); doors, frames = 2 * 14 * 1.5, 2 * 20 * (KG / 8618) ** (2 / 3)
    tube = 2 * a["side_kg"]["arms, shock absorber, upright"]; common = g["rolling"] + g["nose"] + g["folding"]
    return dict(arm_m=a["arm_m"], parts=dict(tyres_wheels_brakes=g["rolling"], main_arms=g["main_legs"], nose_leg=g["nose"], jacks_locks_lines=g["folding"], wells_and_nose_door=wells, main_doors=doors, stronger_frames=frames),
                low=common + tube + wells + doors + frames, likely=g["total"] + wells + doors + frames, high=3134 / 27352 * KG)      # high: what wheels added to the PBM-5A in V-14


def between(metro, cv): return metro * (cv / metro) ** (math.log(KG / 5670) / math.log(20956 / 5670))      # published weights of two turboprops, read at 17 t


def table(span):
    OLD.update(E.one(17000, CT7, span ** 2 / AREA, True))
    x = OLD["empty_kg"] - sum(OLD["groups_kg"].values()); OLD["groups_kg"]["oxygen_and_smooth_skin"] = x      # AP-021 adds these outside its group list
    c, m = "carbon 2026", "metal"; hull, _ = W20.hull_kg(LAND, W20.hull((13600 / 8618) ** (1 / 3)), LEAVE); k = (KG / 8618) ** (2 / 3); fixed = k * (35 + 47 + 35 + 30 + 26 + 30)       # AP-008's list without wells: glass, windows, side door, fairing, extra keels, paint
    wl = wheels(); wc, wm, bc, bm, tc, tm = wing(span, c)["kg"], wing(span, m)["kg"], booms(c), booms(m), tail(c), tail(m); half = lambda x, y: (x + y) / 2; r = {}
    def row(n, old, lo, mid, hi, why): r[n] = dict(ap022=sum(OLD["groups_kg"][x] for x in old), low=lo, likely=mid, high=hi, why=why)
    row("Wing with struts", ["wing"], wc, half(wc, wm), 1.30 * wm, "loads; half the carbon saving counted; high allows for the F-28 miss")
    row("Hull shell", ["body", "stronger_hull_frames"], hull["kg"] / 1.12 + fixed, hull["kg"] + fixed, 1.25 * hull["kg"] + fixed, "AP-020's water loads; low removes the PBY-5A miss")
    row("Cargo floor, rear deck, cover, inner door", ["cargo_body"], OLD["groups_kg"]["cargo_body"], 15.4 * 18 + 8.5 * 18 + 10.8 * 14 + 35, 24 * 25 + 10.8 * 25 + 35, "est: areas from AP-019; low is AP-022's figure")
    row("Tail", ["tail"], tc, half(tc, tm), 1.15 * tm, "loads x 1.65"); row("Booms", ["booms"], bc, half(bc, bm), 1.15 * bm, "loads and stiffness; never tested")
    row("Folding wheels, all of it", ["gear", "legs_kneeling_ramps"], wl["low"], wl["likely"], wl["high"], "low: tubes from loads; likely: PBY-5A arms; high: PBM-5A")
    row("Wing-tip floats", ["floats"], 141, 186, 248, "PBY-5A floats and bracing at 1.1 m3 each, without and with folding; high is AP-022")
    row("Engine housings and mounts", ["nacelles"], .085 * 2 * KW, .12 * 2 * KW, .146 * 2 * KW, "kg per kW of PBY-5A without its oil tank, Metro II, CV-600")
    row("Engines", ["engines"], 730, 730, 730, "data sheet, AP-021"); row("Propellers", ["propellers"], .098 * 2 * KW, 625.9 / 4512 * 2 * KW, OLD["groups_kg"]["propellers"], "kg per kW: Metro II, CV-600; high is AP-022")
    row("Propulsion systems", ["propulsion_systems"], .083 * 2 * KW, .10 * 2 * KW, .135 * 2 * KW, "kg per kW: Metro II, CV-600, PBY-5A"); f = lambda n, old, a, b, lo=.8, hi=1.25: row(n, old, lo * between(a, b), between(a, b), hi * between(a, b), "Metro II and CV-600, read at 17 t")
    f("Fuel system", ["fuel_system"], 26.7, 110.0); f("Flight controls", ["controls"], 64.8, 270.3); f("Instruments", ["instruments"], 19.1, 78.2); f("Hydraulics", ["hydraulics"], 45.4, 156.4); f("Electrical", ["electrical"], 217.7, 586.1); f("Avionics", ["avionics"], 110.2, 262.0, .5)
    row("Ice protection, bare cabin", ["air_and_ice"], 150, 238, between(133.3, 480.5), "AP-022; high is a heated, pressurized airliner"); row("Seats and trim, bare", ["furnishings"], 150, 188, 300, "AP-022's design choice")
    row("Anchor and salt protection", ["mooring", "salt_protection"], 73, 100, 146, "PBY-5A anchor gear 55 kg; AP-022"); row("Trapped fuel and oil", ["trapped_fuel_and_oil"], 50, 66, 90, "AP-022"); row("Stern foam", ["stern_foam"], 30, 136, 182, "AP-019; low is gas bags")
    row("Crew oxygen, smoother skin", ["oxygen_and_smooth_skin"], .8 * x, x, 1.25 * x, "AP-021")
    row("Transport rules, damage, birds", ["transport_rules_allowance"], 0, .5 * 375, 375, "est: half, because the CV-600 was already an airliner"); row("Small parts left out", ["small_parts_left_out"], 0, 0, 0, "wells, frames and cover are now counted above")
    s = lambda q: sum(v[q] for v in r.values()); row("Growth", ["growth"], 0, 0, .05 * s("high"), "our own later changes; high only")
    return r, wl, dict(wing_carbon=wc, wing_metal=wm, booms_carbon=bc, booms_metal=bm, tail_carbon=tc, tail_metal=tm)


def total(r):
    """Sum of the likely column, and a range that treats the groups' misses as mostly unrelated: root of squares, plus 5% growth.
    Shared miss: 5% lighter, or 10% heavier, which is the average of the three structure totals in V-17 (est)."""
    n = {q: sum(v[q] for v in r.values()) for q in ("ap022", "low", "likely", "high")}; grow = r["Growth"]["high"]; rest = [v for k, v in r.items() if k != "Growth"]; dn, up = .05 * n["likely"], .10 * n["likely"]
    dn = math.sqrt(sum((v["likely"] - v["low"]) ** 2 for v in rest) + dn ** 2); up = math.sqrt(sum((v["high"] - v["likely"]) ** 2 for v in rest) + up ** 2); return n, n["likely"] - dn, n["likely"] + up + grow


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--span", type=float, default=32.5); ap.add_argument("--cargo", action="store_true"); o = ap.parse_args(); r, wl, mat = table(o.span); n, lo, hi = total(r)
    print(f"{'kg, span ' + str(o.span) + ' m':44}{'AP-022':>8}{'low':>8}{'likely':>8}{'high':>8}"); [print(f"{k:44}{v['ap022']:8.0f}{v['low']:8.0f}{v['likely']:8.0f}{v['high']:8.0f}") for k, v in r.items()]
    print(f"{'Every group at once':44}{n['ap022']:8.0f}{n['low']:8.0f}{n['likely']:8.0f}{n['high']:8.0f}\nlikely range {lo:.0f} to {hi:.0f}"); print("wheels", {k: round(v) for k, v in wl["parts"].items()}, "arm", round(wl["arm_m"], 2)); print({k: round(v) for k, v in mat.items()})
    out = dict(status="estimate, not approved for any use", span_m=o.span, groups=r, column_sums=n, likely_kg=n["likely"], range_kg=[lo, hi], wheels=wl, materials=mat)
    if o.cargo:
        e, aspect = CT7, o.span ** 2 / AREA; out["cargo"] = {}
        base = E.one(17000, e, aspect); print("AP-022 at this span: empty", base["empty_kg"], "cargo strict, expected, bad", E.cargo(base["trips"])); out["cargo"]["AP-022"] = dict(empty_kg=base["empty_kg"], cargo=E.cargo(base["trips"]), span_m=base["span_m"])
        for name, kg in (("range low", lo), ("likely", n["likely"]), ("range high", hi), ("likely, wheels as heavy as the PBM-5A's", n["likely"] + wl["high"] - wl["likely"]), ("likely, no carbon", n["likely"] + (mat["wing_metal"] - mat["wing_carbon"] + mat["booms_metal"] - mat["booms_carbon"] + mat["tail_metal"] - mat["tail_carbon"]) / 2)):
            E.WHATIF["more_kg"] = (kg - base["empty_kg"]) / 17000; x = E.one(17000, e, aspect); E.WHATIF["more_kg"] = 0.; out["cargo"][name] = dict(empty_kg=x["empty_kg"], cargo=E.cargo(x["trips"])); print(name, x["empty_kg"], E.cargo(x["trips"]))
    (HERE / "results").mkdir(exist_ok=True); (HERE / f"results/span_{o.span:g}.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
