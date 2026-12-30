"""Where can the equipment lose weight, and which savings are real?   python3 -B equipment_diet.py

Reads equipment-diet.csv and, without changing them, the AP-001 weight formulas. Python 3.9, no extras, 2 s.
Prints: (1) savings by kind and case, (2) wheel weights from real aircraft, (3) the Twin Otter test,
(4) what our corrections do to ten real aircraft, (5) a cargo floor bay you can build and weigh."""
import csv, json, math, pathlib, statistics as st, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
AP1 = ROOT / "analysis/AP-001_empty-weight"; sys.path.insert(0, str(AP1))
from weights_v1 import calibrate
from weights_v2 import predict
import extra_check as X
LB, W, GROWTH = 0.45359237, 8618, 1.05
rows = list(csv.DictReader(open(HERE / "equipment-diet.csv")))
f, _ = calibrate()


def savings():
    print("1. SAVINGS FROM THE 7,220 kg CONCEPT, kg with 5% growth: middle (every row at its low end to every row at its high end)")
    order = ["PROVEN", "IMPROVED", "RADICAL"]
    span = lambda p: "{:6.0f}  ({:.0f} to {:.0f})".format(*(GROWTH * sum(float(r[k]) for r in p) for k in ("save_mid_kg", "save_low_kg", "save_high_kg")))
    for i, c in enumerate(order):
        use = [r for r in rows if r["case"] in order[:i + 1]]
        for kind in ("corrected", "removed", "moved"): print(f"   {c:9}{kind:18}" + span([r for r in use if r["kind"] == kind]))
        print(f"   {c:9}{'removed + moved':18}" + span([r for r in use if r["kind"] != "corrected"]))
    p = [r for r in rows if r["case"] == "PROVEN" and r["kind"] != "corrected"]
    print(f"   PROVEN removed + moved, keeping ramp, heated hold and ice approval: " + span([r for r in p if not r["feature_given_up"]]))
    print(f"   PROVEN removed + moved from the AP-005 best candidate, which has the smaller propellers: " + span([r for r in p if r["id"] != "E02"]))


FLOATS = [("Cessna 185, Wipline 3000", 3350, 483 - 282), ("Cessna 206, Wipline 3450", 3792, 532 - 329), ("Beaver, Wipline 6100", 5600, 885 - 467),
          ("Caravan, Wipline 8750", 8750, 1142 - 757), ("Twin Otter 300-G", 12500, 8573 - 7940)]     # lb: weight, amphibious less straight float


def line(p):
    x, y = [math.log(a) for a, _ in p], [math.log(b) for _, b in p]; mx, my = st.mean(x), st.mean(y)
    k = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx)**2 for a in x)
    return lambda w: math.exp(my + k * (math.log(w) - mx))


def wheels():
    p = [(a * LB, b * LB) for _, a, b in FLOATS]; miss = []
    print("\n2. RETRACTING WHEELS ON REAL AMPHIBIOUS FLOATS (amphibious less straight version)")
    for i, (n, *_ ) in enumerate(FLOATS):
        g = line(p[:i] + p[i + 1:])(p[i][0]); miss.append(g / p[i][1] - 1)
        print(f"   {n:26}{p[i][1]:5.0f} kg {p[i][1] / p[i][0]:6.1%} of weight; predicted from the other four {g:4.0f} kg ({miss[-1]:+.0%})")
    print(f"   at 8,618 kg: curve {line(p)(W):.0f} kg, average share {st.mean(b / a for a, b in p) * W:.0f} kg, Metro share {282.8 / 5670 * W:.0f} kg,"
          f"\n   PBY-5A share {890.4 / (32743 * LB) * W:.0f} to {890.4 / (29239 * LB) * W:.0f} kg, formula 639 kg. Chosen: 460 (380 to 580)")


# Written down 2026-12-29 17:22:45 CST, before opening the breakdown. SHA-256 of the file starts af83e2f2.
# Known beforehand: AP-001 says NASA's equipment total is about 200 kg under the formulas.
GUESS = {"fixed wheels": 281, "electrics": 141, "avionics, instruments": 120, "air, heat, anti-ice": 75, "furnishings, 19 seats": 270}
REAL = {"fixed wheels": 606, "electrics": 343.4, "avionics, instruments": 70.4 + 65, "air, heat, anti-ice": 243.3 + 190.2, "furnishings, 19 seats": 785.7}  # lb, NASA CR-152303 vol. 5


def twin_otter():
    print("\n3. TWIN OTTER: our parts method against NASA's published groups (kg)")
    a = json.load(open(AP1 / "inputs/blind.json"))["aircraft"]["Twin Otter, wheels"]; g = predict(a, f)
    form = dict(zip(REAL, (g["gear"], g["electrical"], g["avionics"] + g["instruments"], g["air_and_ice"], g["furnishings"])))
    for n in REAL: r = REAL[n] * LB; print(f"   {n:24} ours {GUESS[n]:4d} ({GUESS[n] / r - 1:+.0%})  AP-001 {form[n]:4.0f} ({form[n] / r - 1:+.0%})  real {r:4.0f}")
    r = sum(REAL.values()) * LB; print(f"   {'sum':24} ours {sum(GUESS.values()):4d} ({sum(GUESS.values()) / r - 1:+.0%})  AP-001 {sum(form.values()):4.0f} ({sum(form.values()) / r - 1:+.0%})  real {r:4.0f}")
    t = sum(g.values()); print(f"   With NASA's real groups put in, the AP-001 total goes from {100 * (t - 3363) / 5670:+.1f} to {100 * (t - sum(form.values()) + r - 3363) / 5670:+.1f} points: the rest was hiding a shortfall")


def swap():
    """Apply our corrected-estimate rows to ten real aircraft. A true correction should shrink the misses."""
    print("\n4. DO THE CORRECTIONS IMPROVE THE METHOD? miss in points of takeoff weight, before and after")
    P = json.load(open(AP1 / "inputs/blind.json"))["aircraft"]; pub = json.load(open(AP1 / "inputs/published.json"))
    air = {n: (P[n], next(iter(v.values()))) for n, v in pub.items()}
    for r in csv.DictReader(open(ROOT / "data/comparable-aircraft.csv")):
        k = (r["aircraft"], r["variant"])
        if k in X.EST:
            a = dict(zip(X.K, X.EST[k])); a.update(mtow_kg=float(r["mtow_land_kg"]), span_m=float(r["span_m"]), wing_area_m2=float(r["wing_area_m2"]), body_length_m=float(r["length_m"]),
                     engine_kw=float(r["power_per_engine_kw"]), cruise_kt_eas=.85 * a["max_kt"], cabin_psi=0, nacelle_m=1., retracting_floats=False, gear_in_nacelle=False)
            air[k[0]] = (a, float(r["empty_weight_kg"]))
    b4, af = [], []
    for n, (a, e) in air.items():
        g = predict(a, f); t = sum(g.values())
        d = g["electrical"] * 85 / 291 + (g["avionics"] + g["instruments"]) * 81 / 181 + (g["gear"] * 180 / 639 if a["hull"] else 0)
        b4.append(100 * (t - e) / a["mtow_kg"]); af.append(100 * (t - d - e) / a["mtow_kg"]); print(f"   {n:30}{b4[-1]:+6.1f} {af[-1]:+6.1f}")
    for t, v in (("before", b4), ("after", af)): print(f"   {t:8} average {st.mean(v):+.1f}, spread {st.stdev(v):.1f}, typical size {math.sqrt(st.mean(x * x for x in v)):.1f}")


def floor_bay(width=2.2, pitch=.5, depth=.12, load_kg=1000, factor=5.7, stress=400e6, E=71e9, rho=2800):
    """Aluminium I-beams across the hold under one pallet 1.2 m wide, carried by two beams. Supported at the sides only."""
    P = load_kg * 9.81 * factor / 2; M = P / 2 * (width / 2 - .3)
    flange = M / (depth * .96) / stress; area = 2 * flange + .0012 * depth
    beam = area * width * rho * 1.25                                      # 25% for ends and fasteners [estimate]
    I = 2 * flange * (depth * .48)**2 + .0012 * depth**3 / 12
    w, L, b = load_kg * 9.81 / 2 / 1.2, width, 1.2; n = 2000; h = L / n   # sag at mid-span, unit-load method
    m = lambda x: w * b / 2 * x - (w * (x - (L - b) / 2)**2 / 2 if x > (L - b) / 2 else 0)
    sag = 2 * sum(m((i + .5) * h) * (i + .5) * h / 2 * h for i in range(n // 2)) / (E * I)
    kg_m2 = beam / (pitch * width) + 5.0 + 1.0                            # honeycomb panel 5, edge parts 1 kg/m2 [estimates]
    hand = load_kg * 9.81 / 2 * (8 * L**3 - 4 * L * b * b + b**3) / (384 * E * I)   # handbook formula, second way
    return kg_m2, sag, hand, beam


def bay():
    k, s, h, b = floor_bay()
    print(f"\n5. FLOOR BAY, 1.0 by 2.2 m, one 1,000 kg pallet, breaking factor 5.7\n   beam {b:.1f} kg each, floor {k:.1f} kg/m2, bay {k * 2.2:.0f} kg; sag under a still 1,000 kg: {1000 * s:.1f} mm (handbook formula {1000 * h:.1f} mm)")
    fl = k * 11.4; print(f"   floor 11.4 m2 {fl:.0f} + tie-downs 15 + watertight door 56 + door frame 45 + latches, seal, lift 22 = {fl + 138:.0f} kg against 363 (all but the floor are estimates)")


if __name__ == "__main__":
    savings(); wheels(); twin_otter(); swap(); bay()
