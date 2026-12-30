"""Second set, same unchanged method. Written after no free breakdown was found for the first set and before NASA CR-178163 table 4b was read:
its digits had been masked, and only the aircraft names in table 5 were seen.   python3 predict_2.py [--freeze]
Wikipedia: weight, span, area, length, fuel, engine type, speeds, wing section (425, 340). est: the rest, including tail areas by the 24% and 16% rule.
"""
import json, pathlib, sys, time
from predict import HERE, one
LB, C = .45359237, dict(braced=False, taper=.65, thickness=.14, cabin_psi=5.0, blades=3, prop_m=1.94, nacelle_m=.9, hull=False, freight_body=False, gear_in_nacelle=False, y_side=.7, body_width_m=1.4, body_depth_m=1.45, cabin_length_m=4.3)
T = {
 "Cessna 414A": dict(C, mtow_kg=6750 * LB, span_m=13.45, wing_area_m2=20.98, cruise_kt_eas=200, max_kt=235, body_length_m=10.2, fuel_capacity_kg=580, engine_dry_kg=205, engine_kw=231, crew=1, seats=7, y_engine=2.2, VD=237),
 "Cessna 425": dict(C, mtow_kg=8200 * LB, span_m=13.45, wing_area_m2=20.90, cruise_kt_eas=230, max_kt=264, body_length_m=10.2, fuel_capacity_kg=1110, engine_dry_kg=150, engine_kw=336, crew=2, seats=6, y_engine=2.2, VD=270, prop_m=2.36, gear_in_nacelle=False),
 "Cessna 340": dict(C, mtow_kg=5990 * LB, span_m=11.61, wing_area_m2=17.1, cruise_kt_eas=200, max_kt=244, body_length_m=9.6, fuel_capacity_kg=552, engine_dry_kg=205, engine_kw=231, crew=1, seats=5, y_engine=1.9, VD=237, cabin_length_m=3.9),
}
if __name__ == "__main__":
    P = {}
    for n, a in T.items():
        g, old, lim = one(a); P[n] = dict(groups_kg=g, wing_and_tail_by_AP001_formula_kg=old, limit_load_factor=lim, takeoff_kg=round(a["mtow_kg"], 1)); print(n, json.dumps(P[n]))
    f = HERE / "prediction_2.json"
    if "--freeze" in sys.argv and not f.exists():
        f.write_text(json.dumps(dict(saved=time.strftime("%Y-%m-%d %H:%M:%S %Z"), pass_mark="wing + tail + body within 4% of takeoff weight in total, and no single group off by more than 4%",
            honesty="An AI wrote this. Group weights of the 414A appear in a well-known textbook that it may have met in training. Wing (544 lb) and wheel (268 lb) weights of the 340 were seen by accident in a NASA report before this run, so those two are NOT blind. The method was already frozen.", aircraft=P), indent=1) + "\n"); print("frozen")
