"""AP-001 empty-weight method, version 1. FROZEN: see results/frozen_v1.json.

Adds up an aircraft's empty weight group by group. Each group is a published formula times one
correction factor. The factors come only from the PBY-5A, Metro II and CV-600 (data/group-weights.csv).
Inputs are SI. The formulas were published for feet and pounds, so they are evaluated in those units.

Sources (PDF pages): FLOPS = NASA TM-2017-219627; GASP = NASA CR-152303 vol. 5; GLA = Glasgow 2012
seaplane thesis, appendix A; PBY = Consolidated ZW-28-052; STAT = NASA CR-152364.
[M] = form recalled from textbooks, not opened. The correction factor absorbs its constant.
"""
import csv, json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LB, FT = 0.45359237, 0.3048
CAL = {"pby": "PBY-5A (actual, 1941)", "metro": "Swearingen Metro II (actual)", "cv600": "Convair CV-600 (actual)"}


def load_factor(W):
    """Ultimate manoeuvre factor: 1.5 x the old 14 CFR 23.337 / 25.337 rule, 2.5 to 3.8 limit. W in lb."""
    return 1.5 * max(2.5, min(3.8, 2.1 + 24000 / (W + 10000)))


def base(a):
    """Uncorrected formula values in lb for one aircraft described in SI units."""
    W, B, S = a["mtow_kg"] / LB, a["span_m"] / FT, a["wing_area_m2"] / FT**2
    N, q = load_factor(W), a["cruise_kt_eas"] ** 2 / 295
    L, w, d = a["body_length_m"] / FT, a["body_width_m"] / FT, a["body_depth_m"] / FT
    D, plan = (w + d) / 2, L * w
    fuel, eng, hp = a["fuel_capacity_kg"] / LB, a["engine_dry_kg"] / LB, a["engine_kw"] / 0.7457
    Sh = a.get("htail_area_m2", 0.24 * a["wing_area_m2"]) / FT**2      # unknown tails: 24% and 16% of
    Sv = a.get("vtail_area_m2", 0.16 * a["wing_area_m2"]) / FT**2      # wing area [estimate]
    crew, pax, cabin = a["crew"], a["seats"], a["cabin_length_m"] / FT
    mach = a["max_kt"] / 661
    g = {}
    # GLA A.1.1; its print omits the -0.3 power on thickness [M]. Braced wing x 0.82 [M].
    g["wing"] = (.036 * S**.758 * max(fuel, 1)**.0035 * (B * B / S)**.6 * q**.006 * a["taper"]**.04
                 * (100 * a["thickness"])**-.3 * (N * W)**.49 * (.82 if a["braced"] else 1))
    # FLOPS eq. 48 and 52, fin aspect ratio 1.5 and thickness 12% assumed
    g["tail"] = (.016 * Sh**.873 * (N * W)**.414 * q**.122
                 + .073 * (N * W)**.376 * q**.122 * Sv**.873 * 1.5**.357 / 12**.49)
    # GASP V.1.73-74 (p. 47), factor 124; contents taken as 70% of takeoff weight [estimate]
    wet = math.pi * (L / D - 1.7) * D * D                                # FLOPS eq. 61
    k = (.7e-4 * W)**.7 * wet / 1000 * w * L**.5 * math.log10(1.25 * a["max_kt"]) * (a["cabin_psi"] + 1)**.2 * N**.3
    g["body"] = 124 * k**.508
    g["_body_wet"] = wet
    g["gear"] = W**.768                                                  # exponent of GLA A.1.8
    g["floats"] = W                                                      # share of weight, as GLA eq. 44
    g["engines"] = 2 * eng
    g["nacelles"] = 2 * eng                                              # GASP V.1.56 form
    g["propulsion_systems"] = 2 * eng
    g["propellers"] = 2 * 31.92 * a["blades"]**.391 * (a["prop_m"] / FT * hp / 1000)**.782   # [M]
    g["fuel_system"] = 1.07 * fuel**.58 * 2**.43                         # FLOPS eq. 94
    for n in ("controls", "instruments", "electrical", "avionics", "hydraulics"):
        g[n] = W**(2 / 3)                                                # simple size law [M]
    g["furnishings"] = 127 * crew + 44 * pax + 2.6 * cabin * (w + d)     # FLOPS eq. 110
    g["air_and_ice"] = ((3.2 * (plan * d)**.6 + 9 * pax**.83) * mach + B + 3.8 * 2 * a["nacelle_m"] / FT + 1.5 * w)  # 113, 115
    g["mooring"] = W
    return g


def actuals():
    """Calibration weights in lb from the project's table, with each group's parts combined."""
    t = {k: {} for k in CAL}
    for r in csv.DictReader(open(ROOT / "data/group-weights.csv")):
        for k, n in CAL.items():
            if r["aircraft"] == n:
                t[k][r["group"]] = float(r["weight_kg"]) / LB
    p, m, c = t["pby"], t["metro"], t["cv600"]
    return {
        "pby": {"wing": p["wing"], "tail": p["tail"], "hull": p["hull"] - 301.9,   # armour removed
                "gear": p["landing gear (wheels)"], "floats": p["tip floats and retraction"],
                "nacelles": p["nacelles / engine section"], "propellers": p["propellers"], "controls": p["surface controls"],
                "instruments": p["instruments"], "electrical": p["electrical"], "furnishings": p["furnishings"],
                "mooring": p["anchor, towing and hoist gear"], "TOTAL": p["TOTAL empty"]},
        **{k: {"wing": x["wing"], "tail": x.get("tail", 0) + x.get("horizontal tail", 0) + x.get("vertical tail", 0),
               "body": x["body"], "gear": x["landing gear"], "nacelles": x["nacelles"], "engines": x["engines"],
               "propellers": x["propellers"], "propulsion_systems": x["propulsion systems"], "fuel_system": x["fuel system"],
               "controls": x["surface controls"], "instruments": x["instruments"], "electrical": x["electrical"],
               "avionics": x["avionics"], "hydraulics": x.get("hydraulic", 0) + x.get("hydraulic and pneumatic", 0),
               "furnishings": x["furnishings"], "air_and_ice": x["air conditioning and anti-ice"], "TOTAL": x["TOTAL empty"]}
           for k, x in (("metro", m), ("cv600", c))}}


THREE, TWO = ("pby", "metro", "cv600"), ("metro", "cv600")
USE = {"wing": THREE, "tail": THREE, "body": TWO, "gear": TWO, "nacelles": TWO, "propellers": THREE, "propulsion_systems": TWO,
       "fuel_system": TWO, "controls": THREE, "instruments": THREE, "electrical": THREE, "avionics": TWO, "hydraulics": TWO,
       "furnishings": THREE, "air_and_ice": TWO, "floats": ("pby",), "mooring": ("pby",)}


def calibrate():
    """One factor per group: the geometric mean of actual / formula. Also returns the scatter."""
    inp = json.load(open(HERE / "inputs/calibration.json"))["aircraft"]
    act, B = actuals(), {k: base(inp[k]) for k in CAL}
    f, s = {"engines": 1.0}, {"engines": 0.03}
    for g, use in USE.items():
        r = [math.log(act[k][g] / B[k][g]) for k in use]
        m = sum(r) / len(r)
        f[g] = math.exp(m)
        s[g] = max(.10, math.sqrt(sum((x - m)**2 for x in r) / (len(r) - 1))) if len(r) > 1 else .20
    f["hull"] = act["pby"]["hull"] / (f["body"] * B["pby"]["body"])        # hull / landplane body of the same size
    f["amphibian_gear"] = act["pby"]["gear"] / (f["gear"] * B["pby"]["gear"])
    f["boom_lb_ft2"] = math.sqrt(math.prod(act[k]["body"] / B[k]["_body_wet"] for k in TWO))
    s.update(hull=.20, amphibian_gear=.15, boom=.25, cargo_body=.30)
    return f, s


def predict(a, f):
    """Group weights in kg."""
    b, g = base(a), {}
    for n in ("wing", "tail", "engines", "propellers", "propulsion_systems", "fuel_system", "controls", "instruments",
              "electrical", "avionics", "hydraulics", "furnishings", "air_and_ice"):
        g[n] = f[n] * b[n]
    body = f["body"] * b["body"]
    g["body"] = body * (f["hull"] if a["hull"] else 1)
    if a["freight_body"]:
        g["cargo_body"] = .38 * body                                      # FLOPS eq. 56: floor and end opening
    g["gear"] = f["gear"] * b["gear"] * (f["amphibian_gear"] if a["hull"] else 1)
    # GASP p. 30 default 0.338 x engine weight; the calibration value applies when wheels fold into the nacelle
    g["nacelles"] = (f["nacelles"] if a["gear_in_nacelle"] else .338) * b["nacelles"]
    if a["hull"]:
        g["floats"] = (f["floats"] if a["retracting_floats"] else .012) * b["floats"]   # 0.012: GLA eq. 44
        g["mooring"] = f["mooring"] * b["mooring"]
    if a.get("boom_length_m"):
        g["booms"] = 2 * math.pi * a["boom_diameter_m"] * a["boom_length_m"] / FT**2 * f["boom_lb_ft2"]
    return {k: v * LB for k, v in g.items()}


if __name__ == "__main__":
    f, s = calibrate(); inp = json.load(open(HERE / "inputs/calibration.json"))["aircraft"]; act = actuals()
    for g in f:
        print(f"{g:20}{f[g]:7.3f}  scatter {s.get(g, 0):.0%}")
    for k in CAL:
        p = {g: v / LB for g, v in predict(inp[k], f).items()}
        print(f"\n{k}: groups in lb, predicted / actual")
        both = [g for g in p if g in act[k] or (g == 'body' and 'hull' in act[k])]
        P = sum(p[g] for g in both); A = sum(act[k].get(g, act[k].get('hull')) for g in both)
        print("  " + ", ".join(f"{g} {p[g]:.0f}/{act[k].get(g, act[k].get('hull')):.0f}" for g in both))
        print(f"  comparable groups {P:.0f} / {A:.0f} = {100 * (P - A) / (inp[k]['mtow_kg'] / LB):+.1f} points of takeoff weight")
