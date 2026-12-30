"""AP-024 part 3: how much metal does each wing need for its loads, with the strut, the engines and the booms in place?

    source tools/setup/activate.sh
    python analysis/AP-024_long-wing/loads.py        20 s; writes results/loads.json

Flight: pull-up of 14 CFR 25.337 and the gusts of 25.341. Water: AP-020's step and tip-float landings. Each with full and empty tanks.
Metal comes from AP-008's wing sizing (validated in AP-008: +10%, -43% and +6% on three real wings), with two changes: every case may have its own weight and fuel.
"""
import inspect, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; UP = HERE.parent; sys.path[:0] = [str(UP / "AP-008_structure-weight"), str(HERE.parents[1] / "models/large")]
import numpy as np
import sizing as Z, large as A
G, KT, FT = 9.80665, .514444, .3048; VC, VD, HOLD_MOST = 165., 230., 3000.      # knots, as in AP-003, AP-008 and AP-020; most cargo with nearly empty tanks, AP-019
WATER = json.load(open(UP / "AP-020_large-hull-water/results/loads.json"))["rows"][2]["loads"]      # AP-020 at 15,100 kg on water


def patched():
    """AP-008's wing(), where a case may set kg and fuel_kg. Also keeps each case's bending moments."""
    t = inspect.getsource(Z.wing)
    for a, b, n in (('cs["lift_n"] * W * G', 'cs["lift_n"] * cs.get("kg", W) * G', 1), ('a["fuel_kg"] / 2', 'cs.get("fuel_kg", a.get("fuel_kg", 0)) / 2', 1), ('if a.get("fuel_kg") and', 'if a.get("fuel_y") and', 1), ('            peak = max(', '            cs["M"], cs["R"], cs["V"] = Ms, R, Vs\n            peak = max(', 1)):
        assert t.count(a) == n, a; t = t.replace(a, b)
    n = dict(vars(Z)); exec(t, n); return n["wing"]


wing = patched()


def gust(kg, S, span, kt, uref, h, mzf=.871, mlw=.95, zmo=20000):
    """Largest extra g from the rule's one-minus-cosine gusts, 30 to 350 ft to the peak. The rigid aircraft may rise with the gust but not pitch. Lift builds up with R. T. Jones's curves."""
    T = 288.15 - .0065 * h; rho = 1.225 * (T / 288.15) ** 4.2559; v = kt * KT * math.sqrt(1.225 / rho); a = Z.slope(span, S); c = S / span; fg = .5 * (1 - zmo / 250000 + math.sqrt(mzf * math.tan(math.pi * mlw / 4))); best = 0
    for H in np.linspace(30, 350, 17) * FT:
        ude = uref * FT * fg * (H / (350 * FT)) ** (1 / 6) * math.sqrt(1.225 / rho); n = 500; dt = 3 * H / v / n; w = z = 0.; g1 = g2 = p1 = p2 = 0.; q = .5 * rho * v * S * a; last = lastw = 0.; acc = 0.
        for i in range(n):
            s = v * i * dt; ug = ude / 2 * (1 - math.cos(math.pi * s / H)) if s < 2 * H else 0.; ds = 2 * v * dt / c; du, dw = ug - last, w - lastw; last, lastw = ug, w
            g1 = g1 * math.exp(-.13 * ds) + .5 * du; g2 = g2 * math.exp(-ds) + .5 * du; p1 = p1 * math.exp(-.0455 * ds) + .165 * dw; p2 = p2 * math.exp(-.3 * ds) + .335 * dw
            acc = q * ((ug - g1 - g2) - (w - p1 - p2)) / kg; w += acc * dt; best = max(best, acc / G)
    return best


def setup(name, vc=VC, vd=VD, gust_more=1.0, float_y=None):
    """Loads on one wing. Weights on the wing come from the generator, places from the drawing."""
    s = A.current(name); q = s.q; g = q["groups_kg"]; k = 1.05; side = s.half(s.wx, min(s.row(s.wx)[5] - .3, s.under)) ; grp = k * sum(g[n] for n in ("engines", "propellers", "propulsion_systems", "nacelles", "fuel_system", "booms", "tail")) / 2      # growth 5%, as the generator
    W, full, dry = 17000., q["strict_fuel_kg"], q["empty_kg"] + 200; zero = min(W, dry + HOLD_MOST); fl = s.tank(full); n = max(2.5, min(3.8, 2.1 + 24000 / (W / .45359237 + 10000))); light = dry + 300; b, S = s.b, q["wing_m2"]; gu = {}
    for w, kg in (("full", W), ("empty", zero), ("light", light)): gu[w] = gust_more * max(gust(kg, S, b, vc, 56, 0), gust(kg, S, b, vc, 44, 4572)); gu[w + " at dive speed"] = gust_more * gust(kg, S, b, vd, 28, 0)
    va = math.sqrt(2 * n * W * G / (1.225 * S * 1.5)); tail = .8 * .5 * 1.225 * va * va * q["tail_m2"]; arm = s.tx - s.wx; tq = [(s.by, tail / 2 * arm)]; wl, nw = q["water_landing_kg"], WATER["step_g"]; arrive = min(full, wl - dry - q["trip"]["cargo_kg"])
    C = lambda name, kg, fuel, lift, inertia=None, **x: dict(name=name, kg=kg, fuel_kg=fuel, lift_n=lift, inertia_n=lift if inertia is None else inertia, VD=vc, cm=.05, **x)
    cases = [C("Pull-up, tanks full", W, full, n), C("Pull-up, tanks empty", zero, 0, n), C("Push-over, tanks full", W, full, -1.), C("Gust, tanks full", W, full, 1 + gu["full"]), C("Gust, tanks empty, 3 t of cargo", zero, 0, 1 + gu["empty"]), C("Gust, tanks and hold empty", light, 0, 1 + gu["light"]), C("Down gust, tanks full", W, full, 1 - gu["full"]), C("Down gust, tanks and hold empty", light, 0, 1 - gu["light"]),
             {**C("Gust at dive speed, tanks empty", zero, 0, 1 + gu["empty at dive speed"]), "VD": vd}, C("Full elevator, tanks full", W, full, 1., torque=tq), C("Full elevator, tanks empty", zero, 0, 1., torque=tq),
             C("Water landing, fuel for the way home", wl, arrive, .667, nw + .667), C("Water landing, tanks empty", wl, 0, .667, nw + .667), C("Tip float hits the water, fuel aboard", wl, arrive, .667, 1., tip=(float_y or s.float_y, WATER["float_kN"] * 1e3)), C("Tip float hits the water, tanks empty", wl, 0, .667, 1., tip=(float_y or s.float_y, WATER["float_kN"] * 1e3))]
    a = dict(span=b, S=S, taper=s.tip / s.root, y_break=s.by, tc=.15, y_side=side, kg=W, points=[(s.by, grp), (float_y or s.float_y, k * g["floats"] / 2)], fuel_y=(s.width / 2 + .15, fl["out_to_y"]), strut_y=s.strut_y, strut_angle=math.atan((s.wz - .1 - s.floor - .08) / (s.strut_y - side)), cases=cases)
    return s, a, dict(pull_up_g=n, extra_g={k_: round(v, 2) for k_, v in gu.items()}, engine_and_boom_each_side_kg=round(grp), manoeuvre_speed_kt=round(va / KT), tail_load_kN=round(tail / 1e3, 1), side_of_hull_m=round(side, 2), strut_meets_wing_m=round(s.strut_y, 2), fuel_kg=round(full), fuel_reaches_m=round(fl["out_to_y"], 2), weight_with_empty_tanks_kg=round(zero))


def size(a, mat, more=1.0):
    a = {**a, "cases": [dict(c) for c in a["cases"]]}; r = wing(a, Z.MAT[mat]); p = {k: v[0] for k, v in r["parts"].items()}; r["box_kg"] = p["covers"] + p["spar webs"] + p["struts"]; r["cases"] = a["cases"]; return r


def stiffness(r, a, mat):
    """Bending and twisting stiffness of the sized box at each slice. One third of the cover is taken to be stringers, which do not resist twist."""
    m = Z.MAT[mat]; c = np.array(r["chord"]); w, h = .47 * c, .87 * a["tc"] * c; both = np.array(r["EI"]) / (m["E"] * w * h * h / 4); skin = both / 2 / 1.5; web = np.maximum(np.array(r["web"]), m["tmin"]["web"] * 1e-3); shear = m["E"] / 2.6 if mat == "metal" else .37 * m["E"]      # carbon laminate with half its layers at 45 degrees: est
    return np.array(r["ys"]), np.array(r["EI"]), 4 * (w * h) ** 2 * shear / (2 * w / skin + 2 * h / web)


def main():
    out = dict(status="estimate, not approved for any use", speeds_kt=dict(cruise_limit=VC, dive=VD), wings={}, trials={})
    # The changed function must repeat AP-008's own when no case sets its own weight or fuel
    _, a, _ = setup("long"); plain = {**a, "fuel_kg": 4000., "cases": [{k: v for k, v in c.items() if k not in ("kg", "fuel_kg")} for c in a["cases"]]}; x, y = Z.wing(json.loads(json.dumps(plain)), Z.MAT["metal"])["kg"], wing(json.loads(json.dumps(plain)), Z.MAT["metal"])["kg"]; out["repeats_AP_008_kg"] = [round(x, 2), round(y, 2)]; assert abs(x - y) < .01
    for name in ("long", "short"):
        s, a, info = setup(name); R = out["wings"][name] = dict(loads=info)
        for mat in ("metal", "carbon 2026"):
            r = size(a, mat); y = np.array(r["ys"]); i = int(np.argmin(abs(y - a["strut_y"]))); j = int(np.argmin(abs(y - s.by)))
            R[mat] = dict(wing_kg=round(r["kg"]), box_and_strut_kg=round(r["box_kg"]), parts_kg={k: round(v[0]) for k, v in r["parts"].items()}, strut_tension_kN=round(r["strut_tension_kN"] / 1.5), strut_push_kN=round(r["strut_push_kN"] / 1.5), cover_mm=dict(at_hull=round(1e3 * r["t_up"][0], 2), at_strut=round(1e3 * r["t_up"][i], 2), half_way_out=round(1e3 * float(np.interp(.7 * s.b / 2, y, r["t_up"])), 2)),
                          bending_kNm={c["name"]: dict(at_hull=round(c["M"][0] / 1e3), at_booms=round(c["M"][j] / 1e3), at_strut=round(c["M"][i] / 1e3), strut_kN=round(c["R"] / math.sin(a["strut_angle"]) / 1e3)) for c in r["cases"]}, sized_by_minimum_share=round(sum(v[1] for v in r["parts"].values()) / r["kg"], 2))
    D = lambda k, m: out["wings"]["long"][m][k] - out["wings"]["short"][m][k]
    gen = {n: A.current(n).q["groups_kg"] for n in ("long", "short")}; out["difference_kg"] = {m: dict(whole_wing=D("wing_kg", m), box_and_strut=D("box_and_strut_kg", m)) for m in ("metal", "carbon 2026")}; out["generator_wing_kg"] = {n: gen[n]["wing"] for n in gen}; out["difference_kg"]["generator_carbon"] = gen["long"]["wing"] - gen["short"]["wing"]
    sys.path.insert(0, str(UP / "AP-010_light-airframe")); import members as M; mul = M.multiplier("PROVEN", "wing"); out["generator_carbon_share_of_metal"] = round(mul, 3); out["difference_kg"]["generator_as_metal"] = round((gen["long"]["wing"] - gen["short"]["wing"]) / mul)
    for label, kw in (("gust 20% stronger, for a wing that flexes", dict(gust_more=1.2)), ("slower limits, 140 and 175 kt", dict(vc=140., vd=175.)), ("tip floats kept 12.67 m out", dict(float_y=12.67)), ("no strut", "no"), ("strut meets the wing at 8 m", 8.)):
        t = {}
        for name in ("long", "short"):
            s, a, _ = setup(name, **(kw if isinstance(kw, dict) else {}))
            if kw == "no": a = {k: v for k, v in a.items() if not k.startswith("strut")}
            if kw == 8.: a.update(strut_y=8., strut_angle=math.atan(math.tan(a["strut_angle"]) * (a["strut_y"] - a["y_side"]) / (8. - a["y_side"])))
            t[name] = {m: round(wing({**a, "cases": [dict(c) for c in a["cases"]]}, Z.MAT[m])["kg"]) for m in ("metal", "carbon 2026")}
        out["trials"][label] = {**t, "difference": {m: t["long"][m] - t["short"][m] for m in t["long"]}}
    (HERE / "results/loads.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    for n, R in out["wings"].items():
        print(n, R["loads"])
        for m in ("metal", "carbon 2026"): print("  ", m, {k: v for k, v in R[m].items() if k != "bending_kNm"})
        for c, v in R["metal"]["bending_kNm"].items(): print("     ", c, v)
    print({k: out[k] for k in ("repeats_AP_008_kg", "difference_kg", "generator_wing_kg", "generator_carbon_share_of_metal")}); [print(k, v) for k, v in out["trials"].items()]


if __name__ == "__main__": main()
