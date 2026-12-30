"""V-14: further checks made AFTER the score, so NOT blind.   python3 more_checks.py   (writes more_checks.json)

1. Other twin-engine amphibians near our weight, including a modern turboprop.  2. Twin-boom freighters with rear doors.
3. Part weights of two old flying boats.  4. What wheels cost on the same aircraft (PBM-5 against PBM-5A).
Shapes marked est are rough. They were set once and not adjusted afterwards.
"""
import json
from inputs import AIRCRAFT, COMMON, FT, LB
from predict import F, HERE, groups
from weights_v2 import predict
B = dict(COMMON, wheels=True, engines=2, braced=False)
def ac(**k): return {**B, **k, "cruise_kt_eas": .85 * k["max_kt"]}

HULLS = {   # published empty weight, kg; aircraft
 "Grumman UF-1 Albatross, short wing": (19820 * LB, ac(mtow_kg=33000 * LB, span_m=24.38, wing_area_m2=77.4, taper=.5, thickness=.16, max_kt=205, body_length_m=18.5, body_width_m=2.41, body_depth_m=2.7, fuel_capacity_kg=1088 * 6 * LB, engine_dry_kg=666, engine_kw=1063, blades=3, prop_m=3.35, crew=4, seats=10, cabin_length_m=8, retracting_floats=False)),
 "Grumman UF-2 Albatross, long wing": (23025 * LB, ac(mtow_kg=37500 * LB, span_m=29.46, wing_area_m2=96.15, taper=.5, thickness=.16, max_kt=205, body_length_m=19.15, body_width_m=2.41, body_depth_m=2.7, fuel_capacity_kg=1088 * 6 * LB, engine_dry_kg=666, engine_kw=1063, blades=3, prop_m=3.35, crew=4, seats=10, cabin_length_m=8, retracting_floats=False)),
 "Canadair CL-215, weighed 1972": (12763.6 - 298 * LB, ac(mtow_kg=19731, span_m=28.6, wing_area_m2=100.33, taper=1, thickness=.17, max_kt=165, body_length_m=19.82, body_width_m=2.5, body_depth_m=2.9, nacelle_m=1.0, fuel_capacity_kg=4255, engine_dry_kg=1084, engine_kw=1566, blades=3, prop_m=4.34, crew=2, seats=0, cabin_length_m=9.4, retracting_floats=False)),
 "Canadair CL-415, turboprop": (30000 * LB, ac(mtow_kg=19890, span_m=28.6, wing_area_m2=100.33, taper=1, thickness=.17, max_kt=194, body_length_m=19.82, body_width_m=2.5, body_depth_m=2.9, nacelle_m=1.0, fuel_capacity_kg=4650, engine_dry_kg=450, engine_kw=1775, blades=4, prop_m=3.97, crew=2, seats=0, cabin_length_m=9.4, retracting_floats=False)),
}
L = dict(hull=False, freight_body=True, gear_in_nacelle=True, seats=0)
BOOMS = {   # landplanes with pods, booms and rear doors
 "Fairchild R4Q-2 (C-119)": (40118 * LB, ac(mtow_kg=77000 * LB, span_m=109.3 * FT, wing_area_m2=1447.2 * FT**2, taper=.5, thickness=.15, max_kt=218, body_length_m=19.0, body_width_m=3.05, body_depth_m=3.8, htail_area_m2=27, vtail_area_m2=16, fuel_capacity_kg=2590 * 6 * LB, engine_dry_kg=1350, engine_kw=2500, blades=4, prop_m=4.6, crew=5, cabin_length_m=11.3, boom_length_m=12.5, boom_diameter_m=1.13) | L),
 "Fairchild C-82A": (14742, ac(mtow_kg=24494, span_m=32.45, wing_area_m2=130.06, taper=.5, thickness=.15, max_kt=215, body_length_m=17.5, body_width_m=3.05, body_depth_m=3.8, htail_area_m2=27, vtail_area_m2=16, fuel_capacity_kg=2600 * 6 * LB, engine_dry_kg=1045, engine_kw=1566, blades=3, prop_m=4.62, crew=3, cabin_length_m=11.3, boom_length_m=11.0, boom_diameter_m=1.1) | L),
 "Nord Noratlas N.2501": (13075, ac(mtow_kg=20603, span_m=32.5, wing_area_m2=101.2, taper=.5, thickness=.16, max_kt=237, body_length_m=14.0, body_width_m=3.0, body_depth_m=3.0, fuel_capacity_kg=5090 * .72, engine_dry_kg=880, engine_kw=1558, blades=4, prop_m=4.3, crew=5, cabin_length_m=9.9, boom_length_m=11.0, boom_diameter_m=.95) | L),
}
PARTS = {   # kg by part: wing, tail, hull with everything on it, power plant; aircraft
 "Dornier Wal, 1920s": (dict(wing=.23 * 3300, tail=.06 * 3300, hull=.365 * 3300, power=.37 * 3300), ac(mtow_kg=5700, span_m=22, wing_area_m2=96, taper=1, thickness=.12, braced=True, max_kt=100, body_length_m=17.25, body_width_m=2.2, body_depth_m=1.9, fuel_capacity_kg=700, engine_dry_kg=408, engine_kw=265, blades=2, prop_m=3.4, crew=3, seats=0, cabin_length_m=5, retracting_floats=False) | dict(wheels=False)),
 "Sikorsky S-38, 1928": (dict(wing=604.2, tail=76.7, hull=1048.3, power=841.9), ac(mtow_kg=9200 * LB, span_m=21.84, wing_area_m2=66.89, taper=1, thickness=.12, braced=True, max_kt=108, body_length_m=9.0, body_width_m=1.7, body_depth_m=1.6, fuel_capacity_kg=900, engine_dry_kg=300, engine_kw=306, blades=2, prop_m=2.9, crew=2, seats=8, cabin_length_m=3.5, retracting_floats=False)),
}
if __name__ == "__main__":
    R = {"hulls": {}, "booms": {}, "parts": {}}
    for key, table, fn in (("hulls", HULLS, groups), ("booms", BOOMS, lambda a: predict(a, F))):
        print(key)
        for n, (e, a) in table.items():
            g = fn(a); p = sum(g.values()); m = 100 * (p - e) / a["mtow_kg"]; R[key][n] = dict(predicted_kg=round(p), published_kg=round(e), miss_points=round(m, 1), booms_kg=round(g.get("booms", 0)), rear_door_and_floor_kg=round(g.get("cargo_body", 0))); print(f"  {n:38}{p:8.0f}{e:8.0f}{m:+7.1f} points   booms {g.get('booms', 0):.0f}, floor and rear door {g.get('cargo_body', 0):.0f}")
    print("parts, predicted / published kg")
    for n, (t, a) in PARTS.items():
        g = groups(a); q = dict(wing=g["wing"], tail=g["tail"], hull=g["body"] + g.get("gear", 0) + g["floats"], power=sum(g[k] for k in ("engines", "propellers", "nacelles", "propulsion_systems", "fuel_system"))); R["parts"][n] = {k: [round(q[k]), round(t[k])] for k in t}; print(f"  {n:22}" + ", ".join(f"{k} {q[k]:.0f}/{t[k]:.0f} ({q[k] / t[k] - 1:+.0%})" for k in t))
    a = AIRCRAFT["Martin PBM-5A Mariner"]; g = groups(a); w = (39749 - 32840) * LB; dry = sum(g.values()) - g["gear"]; R["wheels"] = dict(real_difference_kg=round(w), our_gear_kg=round(g["gear"]), pbm5_without_wheels_miss_points=round(100 * (dry - 32840 * LB) / a["mtow_kg"], 1))
    print(f"wheels: PBM-5A is {w:.0f} kg heavier than the PBM-5 ({w / a['mtow_kg']:.1%} of gross); our formula gives {g['gear']:.0f} kg. PBM-5 without wheels: predicted {dry:.0f}, published {32840 * LB:.0f}, miss {R['wheels']['pbm5_without_wheels_miss_points']:+.1f} points")
    (HERE / "more_checks.json").write_text(json.dumps(R, indent=1) + "\n")
