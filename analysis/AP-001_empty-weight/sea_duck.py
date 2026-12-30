"""AP-001: predicts our aircraft's empty weight, balance and payload.  python3 sea_duck.py [--write]"""
import json, math, random, sys
from weights_v1 import HERE, calibrate
from weights_v2 import predict, score
from extra_check import out as EXTRA

D = json.load(open(HERE / "inputs/sea_duck.json")); A = D["aircraft"]; W = A["mtow_kg"]
MAC, LE, POS, L, M = D["wing"]["mac_m"], D["wing"]["lemac_m"], D["positions_m"], D["loads"], D["mission"]
pct = lambda x: 100 * (x - LE) / MAC
LIM = D["proposed_limits_percent_mac"]["values"]
f, scatter = calibrate()
g = predict(A, f)
g["salt_protection_paint_sealant"] = D["extra_kg"]["salt_protection_paint_sealant"][0]
added = sum(g.values())

# How far off is the method? Misses on the three test aircraft (the two Seastars counted as one) lean light;
# misses on seven more (extra_check.py) lean heavy. They disagree in sign, so no correction is applied and
# the spread of all ten sets the range.
s = list(score(predict).values()); test = [s[0], s[1], (s[2] + s[3]) / 2]; miss = test + list(EXTRA.values())
mean = sum(miss) / 10; sd = math.sqrt(sum((m - mean)**2 for m in miss) / 9 * 1.1) / 100 * W
growth = D["growth"]["value"]
empty = added * (1 + growth)
random.seed(1); runs = sorted((added + random.gauss(0, sd)) * (1 + random.triangular(D["growth"]["low"], D["growth"]["high"], growth)) for _ in range(40000))
KEY = {"body": ("body", "hull"), "gear": ("gear", "amphibian_gear"), "booms": ("boom",), "cargo_body": ("body", "cargo_body")}
group_sd = math.sqrt(sum(v * v * sum(scatter[k]**2 for k in KEY.get(n, (n,))) for n, v in g.items() if n in scatter or n in KEY))
q = lambda p: runs[int(p * len(runs))]


def fuel(nm, payload, w0=None, kt=130, drag=M["drag_area_m2"], reserves=True, span=A["span_m"]):
    """Fuel in kg for a trip, burned step by step backwards from the landing weight."""
    v = kt * .5144; qd = .5 * M["air_density"] * v * v
    b = M["sfc_at_400kw"] * 400 / (M["idle_share"] * M["full_power_kw"] + (1 - M["idle_share"]) * 400)
    def rate(w):
        d = qd * drag + (w * 9.81)**2 / (qd * math.pi * span**2 * M["span_efficiency"])
        kw = d * v / M["prop_efficiency"] / 1000 / 2
        return 2 * b * (M["idle_share"] * M["full_power_kw"] + (1 - M["idle_share"]) * kw)
    w = w0; hours = lambda n: n / (kt - M["headwind_kt"])
    for h in ([M["hold_hours"], hours(M["alternate_nm"])] if reserves else []) + [hours(nm * (1 + (M["contingency"] if reserves else 0)))]:
        for _ in range(40): w += rate(w) * h / 40
    return w / (1 - M["climb_taxi_share"]) - w0


def payload(nm, e, **k):
    """Cargo that brings takeoff weight exactly to the limit; negative means the trip fails even empty."""
    lo, hi = -3000., 3000.
    for _ in range(50):
        m = (lo + hi) / 2; z = e + L["crew_kg"] + m
        lo, hi = (m, hi) if z + fuel(nm, m, z, **k) < W else (lo, m)
    return lo


def cg(*items):
    m = sum(i[0] for i in items); return m, pct(sum(a * b for a, b in items) / m)


scale = empty / added
xe = sum(v * POS[n][0] for n, v in g.items()) / added
E, C = (empty, xe), (L["crew_kg"], L["crew_x"])
half = L["load_length_m"] / 2; fwd, aft = L["hold_front_x"] + half, L["hold_back_x"] - half
P = L["cargo_kg"]; F = min(A["fuel_capacity_kg"], W - empty - L["crew_kg"] - P); low = L["low_fuel_kg"]; FX = L["fuel_x"]; full = min(A["fuel_capacity_kg"], W - empty - L["crew_kg"])
cases = {"empty": cg(E), "crew only": cg(E, C), "crew, full tanks, no cargo": cg(E, C, (full, FX)), "crew, low fuel, no cargo": cg(E, C, (low, FX)),
         "1,000 kg forward, fuel to weight limit": cg(E, C, (P, fwd), (F, FX)), "1,000 kg forward, low fuel": cg(E, C, (P, fwd), (low, FX)),
         "1,000 kg aft, fuel to weight limit": cg(E, C, (P, aft), (F, FX)), "1,000 kg aft, low fuel": cg(E, C, (P, aft), (low, FX))}
base_x = (empty * xe + C[0] * C[1] + low * FX) / (empty + C[0] + low)
zone = [((empty + C[0] + low + P) * (LE + p / 100 * MAC) - (empty + C[0] + low) * base_x) / P for p in LIM]
z = sum(v * POS[n][2] for n, v in g.items()) / added
I = [scale * sum(v * k for v, k in ((v, h(*POS[n])) for n, v in g.items())) for h in
     (lambda x, y, zz: y * y + (zz - z)**2, lambda x, y, zz: (x - xe)**2 + (zz - z)**2, lambda x, y, zz: (x - xe)**2 + y * y)]

print("Group weights, kg (version 2, before allowances)")
for n, v in sorted(g.items(), key=lambda t: -t[1]): print(f"  {n:32}{v:7.0f}  {100 * v / W:4.1f}%  x {POS[n][0]:5.2f} m")
print(f"  {'added up':32}{added:7.0f}  {100 * added / W:4.1f}%\n  {'growth 5%':32}{empty - added:+7.0f}"
      f"\n  {'EMPTY, central':32}{empty:7.0f}  {100 * empty / W:4.1f}%\n  misses on ten aircraft: average {mean:+.1f}, spread {100 * sd / W:.1f} points; group scatter alone {100 * group_sd / W:.1f} points\n  80% range {q(.1):.0f} to {q(.9):.0f} kg ({100 * q(.1) / W:.0f} to {100 * q(.9) / W:.0f}%)")
print(f"\nBalance, percent of average chord (chord {MAC} m, leading edge {LE} m from nose)")
for n, (m, c) in cases.items(): print(f"  {n:42}{m:7.0f} kg {c:6.1f}%")
print(f"  cargo centre must sit between {zone[0]:.2f} and {zone[1]:.2f} m from the nose to stay within {LIM[0]}-{LIM[1]}% on low fuel")
print("\nPayload in kg at 8,618 kg, 130 kt, 10 kt headwind, full reserves")
EM = {"light, 10% chance lower": q(.1), "added up, no allowances": added, "central": empty, "heavy, 10% chance higher": q(.9)}
R = (100, 200, 300, 400, 600)
print(f"  {'':26}{'empty':>7}" + "".join(f"{r:>7} nm" for r in R)); pay = {}
for n, e in EM.items():
    pay[n] = [round(payload(r, e)) for r in R]; print(f"  {n:26}{e:7.0f}" + "".join(f"{p:>10}" for p in pay[n]))
need = 5800
for _ in range(20): need = W - L["crew_kg"] - P - fuel(600, P, need + L["crew_kg"] + P)
print(f"  Empty weight needed for 1,000 kg over 600 nm: {need:.0f} kg ({100 * need / W:.1f}%). Chance in this model: {sum(r < need for r in runs) / len(runs):.0%}")
tr = lambda e, p: max([0] + [r for r in range(0, 1500, 5) if payload(r, e) >= p])
print(f"  Farthest trip with 1,000 kg at central weight: {tr(empty, 1000)} nm; with 500 kg: {tr(empty, 500)} nm; with 300 kg: {tr(empty, 300)} nm")
print(f"  Same, drag area 1.8 / 2.4 m2, payload at 600 nm: {payload(600, empty, drag=1.8):.0f} / {payload(600, empty, drag=2.4):.0f} kg; at 115 kt {payload(600, empty, kt=115):.0f} kg")
print(f"  Trip fuel 600 nm {fuel(600, 0, 7500, reserves=False):.0f} kg; with reserves {fuel(600, 0, 7000):.0f} kg")

print("\nWhat would help (version 2, one change at a time; same 8,618 kg)")
CH = {"concept as drawn": {}, "narrower hull, 2.6 x 2.8 m": dict(body_width_m=2.6, body_depth_m=2.8, body_wet_m2=100), "braced wing": dict(braced=True),
      "smaller wing, 50 m2 at 20.7 m": dict(span_m=20.7, wing_area_m2=50), "four-blade propellers, 3.0 m": dict(blades=4, prop_m=3.0),
      "no freight floor or ramp": dict(freight_body=False), "fixed floats": dict(retracting_floats=False)}
CH["narrow hull + braced + small wing + 4 blades"] = {k: v for n in list(CH)[1:5] for k, v in CH[n].items()}
tot = lambda a: (sum(predict(a, f).values()) + 40) * (1 + growth)
var = {n: round(tot({**A, **c})) for n, c in CH.items()}
for n, e in var.items():
    b = CH[n].get("span_m", A["span_m"])
    print(f"  {n:46}{e:7.0f} kg {100 * e / W:5.1f}%  payload at 600 nm {payload(600, e, span=b):6.0f} kg, at 200 nm {payload(200, e, span=b):6.0f} kg")
def close(change, nm=600, cargo=1000):
    """Takeoff weight at which the same shape carries the cargo, engines scaled with weight."""
    for w in range(6000, 30000, 50):
        r = w / W; a = {**A, **change, "mtow_kg": w, "engine_kw": A["engine_kw"] * r, "engine_dry_kg": A["engine_dry_kg"] * r}
        z = tot(a) + L["crew_kg"] + cargo
        if z + fuel(nm, 0, z, span=a["span_m"]) <= w: return w
shut = {"concept as drawn": close({}), "all four changes": close(CH["narrow hull + braced + small wing + 4 blades"])}
print(f"  takeoff weight at which 1,000 kg over 600 nm works: {shut}")
if "--write" in sys.argv:
    json.dump({"unit": "kg, m, kg m2; x from nose, z above keel", "status": "estimate, not approved for any use", "groups": {n: {"kg": round(v, 1), "xyz": POS[n]} for n, v in g.items()},
               "added_up": round(added), "growth": round(empty - added), "empty_central": round(empty), "empty_p10": round(q(.1)), "empty_p90": round(q(.9)),
               "empty_x": round(xe, 3), "empty_z": round(z, 3), "empty_inertia_point_masses": dict(zip(("Ixx", "Iyy", "Izz"), (round(i) for i in I))),
               "proposed_limits_percent_mac": LIM, "mac": MAC, "lemac": LE, "balance": {n: {"kg": round(m), "percent_mac": round(c, 1), "x": round(LE + c / 100 * MAC, 3)} for n, (m, c) in cases.items()},
               "payload_kg": {"ranges_nm": R, **pay}, "empty_needed_for_1000kg_600nm": round(need), "variants_empty_kg": var, "takeoff_weight_that_closes": shut}, open(HERE / "results/sea_duck.json", "w"), indent=1)
