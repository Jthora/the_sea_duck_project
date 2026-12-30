"""Part-by-part empty weight of small twins, predicted before the published breakdown is looked for.   python3 predict.py [--freeze]

Wing and tail are sized from loads with AP-008 (unchanged). AP-008 has no land-plane body, wheels or systems, so those groups use the
formulas of AP-001 version 2 (unchanged). Plain Python. Shape and engine inputs only; total empty weights were filtered out when reading.
est = our estimate.
"""
import json, pathlib, sys, time
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "analysis/AP-008_structure-weight"), str(ROOT / "analysis/AP-001_empty-weight")]
import sizing as Z, validate as V, weights_v1 as W1, weights_v2 as W2
T = {
 # Wikipedia: weight, span, area, length, fuel, power, propeller, cruise, seats. est: everything else
 "Tecnam P2006T": dict(mtow_kg=1230, span_m=11.4, wing_area_m2=14.8, taper=.6, thickness=.15, braced=False, cruise_kt_eas=135, max_kt=155, body_length_m=8.0, body_width_m=1.22, body_depth_m=1.35, cabin_psi=0,
    fuel_capacity_kg=144, engine_dry_kg=64, engine_kw=73.5, blades=2, prop_m=1.78, nacelle_m=.6, crew=1, seats=3, cabin_length_m=2.6, hull=False, freight_body=False, gear_in_nacelle=False, y_engine=1.7, VD=172, y_side=.6),
 "BN-2A Islander": dict(mtow_kg=2994, span_m=14.94, wing_area_m2=30.2, taper=1.0, thickness=.12, braced=False, cruise_kt_eas=140, max_kt=148, body_length_m=10.0, body_width_m=1.21, body_depth_m=1.46, cabin_psi=0,
    fuel_capacity_kg=448, engine_dry_kg=180, engine_kw=194, blades=2, prop_m=1.98, nacelle_m=.8, crew=1, seats=9, cabin_length_m=4.6, hull=False, freight_body=False, gear_in_nacelle=False, y_engine=1.8, VD=183, y_side=.6),
 "Cessna 404": dict(mtow_kg=3810, span_m=14.23, wing_area_m2=22.48, taper=.65, thickness=.15, braced=False, cruise_kt_eas=200, max_kt=232, body_length_m=11.0, body_width_m=1.5, body_depth_m=1.5, cabin_psi=0,
    fuel_capacity_kg=927, engine_dry_kg=290, engine_kw=280, blades=3, prop_m=2.29, nacelle_m=.9, crew=2, seats=8, cabin_length_m=5.0, hull=False, freight_body=False, gear_in_nacelle=True, y_engine=2.3, VD=238, y_side=.75),
}


def one(a):
    m = Z.MAT["metal 1941"]; kg, S, b = a["mtow_kg"], a["wing_area_m2"], a["span_m"]; f, _ = W1.calibrate(); g = W2.predict(a, f)
    old = {k: g[k] for k in ("wing", "tail")}; n = max(Z.manoeuvre_n(kg), Z.gust_n(kg, S, b, a["cruise_kt_eas"], Z.slope(b, S)))
    w = dict(kg=kg, span=b, S=S, taper=a["taper"], tc=a["thickness"], y_side=a["y_side"], rib=.4, fuel_kg=.8 * a["fuel_capacity_kg"], fuel_y=[a["y_engine"] + .3, .45 * b],
             points=[(a["y_engine"], 1.6 * a["engine_dry_kg"])], cases=[dict(lift_n=n, inertia_n=n, VD=a["cruise_kt_eas"], cm=.05), dict(lift_n=1, inertia_n=1, VD=a["VD"], cm=.05), dict(lift_n=.67, inertia_n=3.0)])
    g["wing"] = Z.wing(w, m)["kg"]; tail = 0
    for area, ar, q in ((a.get("htail_area_m2", .24 * S), 4.0, 50), (a.get("vtail_area_m2", .16 * S), 1.5, 40)):        # tail loads, lb/sq ft: est, scaled down from the faster Metro II
        tail += V.surface((area * ar)**.5, area, q * 47.88 * area, m)["kg"]
    g["tail"] = tail; return {k: round(v, 1) for k, v in g.items()}, {k: round(v, 1) for k, v in old.items()}, round(n, 2)


if __name__ == "__main__":
    P = {}
    for n, a in T.items():
        g, old, lim = one(a); P[n] = dict(groups_kg=g, total_kg=round(sum(g.values()), 1), wing_and_tail_by_AP001_formula_kg=old, limit_load_factor=lim, takeoff_kg=a["mtow_kg"]); print(n, json.dumps(P[n]))
    f = HERE / "prediction.json"
    if "--freeze" in sys.argv and not f.exists():
        f.write_text(json.dumps(dict(saved=time.strftime("%Y-%m-%d %H:%M:%S %Z"), pass_mark="sum of the groups that can be compared within 4% of takeoff weight, and no single group off by more than 4% of takeoff weight",
            honesty="The writer is an AI. Cessna 404 group weights appear in a well-known textbook, so it may have met them in training; treat that row as not blind. The other two were not knowingly seen.", aircraft=P), indent=1) + "\n"); print("frozen")
