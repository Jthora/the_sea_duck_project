"""AP-013: which technology cards would really change what the slim Sea Duck can do?

    source tools/setup/activate.sh
    python analysis/AP-013_card-gains/gains.py            under 1 minute, writes results/gains.json

Each option changes a few inputs of AP-010's own sums, with a cautious, a likely and a hopeful value. "est" marks our estimate.
SIGNIFICANT, fixed before the first run: at least 100 kg more cargo over 300 nm (normal or 30 C day), or 10% more range with 1,000 kg,
or a landing speed at least 10% lower. Everything is judged on the likely value. Screening only: not for building or flying.
"""
import json, math, pathlib, random, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-010_light-airframe"))
import members as M
K = M.K; M.switch(); P = M.params("PROVEN", nose_cut_m=1.10); SPAN = K.set_shape(P); MI = K.A1["mission"]
EMPTY, DRAG, CREW, TOP = 6200, 2.6, 200, 8618
BASE = dict(kg=0, drag=0, sfc=1, rest=0, e=.75, span=SPAN, eta=1, power=783, size=783, cl=1.9, cl_land=2.2, hull=1, water=0, crew=0, alt=100, wake=1, kg_per_kwh=None, hot=.95)      # hot: share of power left at 30 C. PT6A-60A is flat-rated to 25 C (EASA IM.E.078); 5% lost over the next 5 C is est

# option: (group, cards, {input: (cautious, likely, hopeful)}, why)
O = {
 "Bigger ordinary engines (PT6A-67D)": ("Engine", "no card", dict(kg=(70, 40, 25), power=(954,) * 3, size=(906,) * 3), "certified; 12.5 kg more each plus stronger mounts (est)"),
 "Sister engines (PT6A-65B)": ("Engine", "no card", dict(kg=(40, 20, 8), power=(875,) * 3, size=(875,) * 3, hot=(1,) * 3), "EASA IM.E.078: 225 kg against 221, 875 kW against 783, full power up to 43 C against 25"),
 "GE Catalyst engines": ("Engine", "ENG-026", dict(kg=(140, 80, 40), power=(970,) * 3, size=(906,) * 3, sfc=(.95, .90, .82)), "maker claims up to 18% less fuel; weight not found, so est"),
 "Rest one engine, shaft joins both propellers": ("Engine", "ENG-031, WLD-005", dict(kg=(180, 120, 100), rest=(.4, .65, 1)), "removes the fuel one turbine burns just to keep turning; shaft weight from the propulsion think tank"),
 "Exhaust heat fed back into the engine": ("Engine", "ENG-013, ENG-014", dict(kg=(330, 265, 220), sfc=(.90, .84, .78)), "study: 22% less fuel, engine 50 to 60% heavier"),
 "Small turbine run by exhaust heat": ("Engine", "ENG-015", dict(kg=(80, 40, 15), sfc=(.98, .95, .91)), "one study, ideal parts"),
 "Diesel engines, four RED A03": ("Engine", "ENG-035", dict(kg=(1450, 1250, 1100), power=(740,) * 3, size=(1,) * 3, kg_per_kwh=(.23, .215, .21), drag=(.35, .2, .1)), "363 kg each before radiators; two would be too weak"),
 "Water injection for takeoff": ("Engine", "ENG-010", dict(kg=(45, 30, 20), power=(822, 861, 900), water=(80, 60, 50)), "J33 jet gained 17% thrust; gain on a flat-rated turboprop is est"),
 "Better propeller blades": ("Propeller", "PRP-039, PRP-011", dict(kg=(15, 5, 0), eta=(1.01, 1.025, 1.05)), "2.0 to 3.3% calculated by NASA"),
 "Smoother skin, faired step, smooth flow on the wing": ("Drag", "AIR-010, AIR-020, AIR-021", dict(kg=(30, 25, 25), drag=(-.06, -.15, -.22)), "AP-007: 0.077 + 0.078 + 0.066 m2; salt and insects spoil part of it"),
 "Winglets": ("Drag", "AIR-011, AIR-014", dict(kg=(50, 40, 30), e=(.765, .78, .80)), "AP-007 used 0.79"),
 "Wing 4 m longer, tips give way in gusts": ("Drag", "AIR-015, AIR-012, AIR-017", dict(kg=(150, 100, 60), span=(29,) * 3), "plain longer wing +149 kg by AP-010's weights; gust relief takes some back (est)"),
 "Strong lift at low speed (spinning-cylinder or blown flaps)": ("Lift", "WLD-001, PRP-021, AIR-028", dict(kg=(280, 180, 120), cl=(2.2, 2.6, 3.0), cl_land=(2.7, 3.2, 3.8), drag=(.05, .02, 0)), "NASA flew lift coefficient 4.5 on a twin-boom YOV-10A"),
 "Trim blades under the hull": ("Water", "WAT-017", dict(kg=(30, 20, 15), hull=(.98, .93, .88)), "12 to 21% less drag on a boat"),
 "Water ski that takes the first hit": ("Water", "WAT-008", dict(kg=(150, 90, 30)), "50 to 80% lower peak loads in waves; no weight taken off the hull until proven"),
 "Lighter structure": ("Structure", "STR-007, STR-020, STR-005", dict(kg=(-100, -260, -370)), "AP-010 IMPROVED is 370 kg lighter; 70% delivered is likely"),
 "One pilot, computer as backup": ("Operations", "AVI-016, AVI-017", dict(kg=(60, 40, 25), crew=(-100,) * 3), "one person fewer"),
 "Closer backup landing places": ("Operations", "WAT-036, AVI-020, AVI-045", dict(alt=(80, 50, 30)), "wave buoys and reports show sheltered water nearby; needs the authority's agreement"),
 "Fly in a partner's wake": ("Operations", "AIR-032", dict(wake=(.97, .95, .90)), "only the second aircraft gains"),
}


def fuel(o, nm, w0, reserves=True):
    """AP-010's fuel sum with more inputs free. Same answer when nothing is changed."""
    v = P["cruise_kt"] * .5144; q = .5 * MI["air_density"] * v * v; full = MI["full_power_kw"] * o["size"] / 783; i = MI["idle_share"]; slope = MI["sfc_at_400kw"] * 400 / (i * MI["full_power_kw"] + (1 - i) * 400) * o["sfc"]; w = w0
    hrs = lambda n: n / (P["cruise_kt"] - MI["headwind_kt"]); idle = 2 * i * full * (1 - o["rest"] / 2)
    for h, cruise in ([(MI["hold_hours"], 0), (hrs(o["alt"]), 0)] if reserves else []) + [(hrs(nm * (1 + (MI["contingency"] if reserves else 0))), 1)]:
        for _ in range(16):
            kw = (q * (DRAG + o["drag"]) + (w * 9.81) ** 2 / (q * math.pi * o["span"] ** 2 * o["e"])) * v / (MI["prop_efficiency"] * o["eta"]) / 1000
            w += (o["kg_per_kwh"] * kw if o["kg_per_kwh"] else slope * (idle + (1 - i) * kw)) * (o["wake"] if cruise else 1) * h / 16
    return w / (1 - MI["climb_taxi_share"]) - w0


def fixed(o): return EMPTY + o["kg"] + CREW + o["crew"]
def solve(f, lo, hi, n=22):
    for _ in range(n): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) else (lo, m)
    return lo
def cargo(o, nm, top=TOP): return solve(lambda c: fixed(o) + c + fuel(o, nm, fixed(o) + c) < top, -3000, 4500)
def trip(o, c): return 0 if fixed(o) + c + fuel(o, 0, fixed(o) + c) > TOP else solve(lambda n: fixed(o) + c + fuel(o, n, fixed(o) + c) < TOP, 0, 4000)


def air(o, kg, hot):
    """One-engine climb in percent. Hot = 30 C with the share of power in o["hot"]."""
    K.ENGINES["now"] = (0, o["size"], o["power"] * (o["hot"] if hot else 1)); keep = K.RHO0; K.RHO0 = keep * (288 / 303 if hot else 1); p = {**P, "engine": "now", "takeoff_kg": kg, "clmax_takeoff": min(o["cl"], 2.2)}      # high lift is not used for the climb
    try: return K.climb_one_engine(p, DRAG + o["drag"], o["span"])
    finally: K.RHO0 = keep
def hot_weight(o): return min(TOP, solve(lambda w: air(o, w, True) >= 2.0, 6500, 9500, 14))
def water(o):
    K.ENGINES["now"] = (0, o["size"], o["power"]); t = K.takeoff({**P, "engine": "now", "clmax_takeoff": o["cl"], "cl5": 1.26 + .5 * (o["cl"] - 1.9), "hull_drag_factor": P["hull_drag_factor"] * o["hull"]}, DRAG + o["drag"], o["span"]); return t["run_m"], t.get("least_spare")
def stall(o, kg=TOP): return math.sqrt(2 * kg * 9.81 / (1.225 * P["wing_area_m2"] * o["cl_land"])) / .5144


def make(names, pick):
    """Join options. Weights and drag add, efficiencies multiply, the rest take the best value. pick(name) gives 0 cautious, 1 likely, 2 hopeful, or a random draw."""
    o = dict(BASE)
    for n in names:
        for k, v in O[n][2].items():
            x = pick(n, k, v)
            if k in ("kg", "drag", "water", "crew"): o[k] += x
            elif k in ("sfc", "eta", "hull", "wake"): o[k] *= x
            elif k in ("hot", "cl", "cl_land", "power", "span", "e", "rest"): o[k] = max(o[k], x) if k != "power" else (x if o[k] == 783 else max(o[k], x))
            else: o[k] = x
    if "GE Catalyst engines" in names and o["rest"]: o["rest"] *= .75      # est: a modern engine wastes less when idling
    return o
at = lambda i: (lambda n, k, v: v[i])


def full(o):
    hw = hot_weight(o); run, spare = water(o); return dict(cargo_300_nm_kg=round(cargo(o, 300)), cargo_300_nm_hot_day_kg=round(cargo(o, 300, hw - o["water"])), cargo_600_nm_kg=round(cargo(o, 600)), range_1000_kg_nm=round(trip(o, 1000)), range_500_kg_nm=round(trip(o, 500)),
            fuel_300_nm_500_kg=round(fuel(o, 300, fixed(o) + 500, False)), climb_hot_pct=round(air(o, TOP, True), 1), hot_day_takeoff_limit_kg=round(hw), water_run_m=round(run) if run else None, least_spare_thrust_pct=round(float(spare)), landing_stall_kt=round(stall(o), 1), landing_energy_vs_now=round((stall(o) / stall(BASE)) ** 2, 2))


PACKS = {
 "A. Order today": ["Sister engines (PT6A-65B)", "Smoother skin, faired step, smooth flow on the wing", "Closer backup landing places"],
 "B. After ground and model tests": ["GE Catalyst engines", "Rest one engine, shaft joins both propellers", "Smoother skin, faired step, smooth flow on the wing", "Better propeller blades", "Closer backup landing places", "Lighter structure"],
 "C. B, plus rough-water landing": ["GE Catalyst engines", "Rest one engine, shaft joins both propellers", "Smoother skin, faired step, smooth flow on the wing", "Better propeller blades", "Closer backup landing places", "Lighter structure", "Strong lift at low speed (spinning-cylinder or blown flaps)", "Water ski that takes the first hit"],
 "D. B, plus long wing": ["GE Catalyst engines", "Rest one engine, shaft joins both propellers", "Smoother skin, faired step, smooth flow on the wing", "Better propeller blades", "Closer backup landing places", "Lighter structure", "Wing 4 m longer, tips give way in gusts"],
}

if __name__ == "__main__":
    a, b = fuel(BASE, 300, 7400), K.fuel(P, DRAG, SPAN, 300, 7400); base = full(BASE); print("check: our fuel sum", round(a, 1), "AP-010's", round(b, 1)); print("NOW", json.dumps(base)); R = dict(status="estimate, not approved for any use", check_fuel_kg=[a, b], now=base, options={}, packs={})
    for n, (g, cards, ch, why) in O.items():
        q = {w: full(make([n], at(i))) for i, w in enumerate(("cautious", "likely", "hopeful"))}; l = q["likely"]; c = q["cautious"]; hit = lambda z: [t for t, ok in (("cargo", z["cargo_300_nm_kg"] - base["cargo_300_nm_kg"] >= 100), ("hot-day cargo", z["cargo_300_nm_hot_day_kg"] - base["cargo_300_nm_hot_day_kg"] >= 100), ("range", z["range_1000_kg_nm"] >= 1.1 * base["range_1000_kg_nm"]), ("slow landing", z["landing_stall_kt"] <= .9 * base["landing_stall_kt"])) if ok]
        R["options"][n] = dict(group=g, cards=cards, why=why, inputs=ch, significant=hit(l), significant_even_if_cautious=hit(c), **q); d = lambda k: f"{c[k] - base[k]:+d}/{l[k] - base[k]:+d}/{q['hopeful'][k] - base[k]:+d}"
        print(f"{n[:52]:52} | 300nm {d('cargo_300_nm_kg'):>15} | hot {d('cargo_300_nm_hot_day_kg'):>15} | range {d('range_1000_kg_nm'):>14} | 600nm {l['cargo_600_nm_kg'] - base['cargo_600_nm_kg']:+5d} | climb {l['climb_hot_pct']} run {l['water_run_m']} spare {l['least_spare_thrust_pct']} stall {l['landing_stall_kt']} | {hit(l)} {hit(c)}")
    rnd = random.Random(1)
    for n, names in PACKS.items():
        l = full(make(names, at(1))); c = full(make(names, at(0))); S = []
        for _ in range(150):
            e = rnd.gauss(0, 330); o = make(names, lambda n, k, v: rnd.triangular(min(v), max(v), v[1]) if min(v) < max(v) else v[0]); o["kg"] += e; S.append((cargo(o, 300), trip(o, 1000)))      # 330 kg: AP-010's spread of empty weight, about 6,850 at the 97% end
        s = lambda j: [round(sorted(x[j] for x in S)[int(len(S) * z)]) for z in (.1, .5, .9)]; R["packs"][n] = dict(options=names, likely=l, cautious=c, cargo_300_nm_10_50_90=s(0), range_1000_kg_10_50_90=s(1)); print(n, json.dumps(l), "\n   cautious", c["cargo_300_nm_kg"], c["range_1000_kg_nm"], "| 10-50-90 cargo", s(0), "range", s(1))
    (HERE / "results/gains.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
