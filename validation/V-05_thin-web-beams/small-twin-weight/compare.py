"""Compares the frozen small-twin predictions with published part weights. Then runs the same unchanged method on three more twins whose
weights had already been seen, using the shapes printed beside those weights.   python3 compare.py"""
import csv, json
from predict import HERE, one
from predict_2 import C
LB, IN = .45359237, .0254; act = {}
for r in csv.DictReader(open(HERE / "measured.csv")): act.setdefault(r["aircraft"], {})[r["group"]] = float(r["actual_lb"]) * LB
P = {n: (v["groups_kg"], v["takeoff_kg"], v["wing_and_tail_by_AP001_formula_kg"]) for n, v in json.load(open(HERE / "prediction_2.json"))["aircraft"].items()}
sh = lambda W, b, S, Sh, Sv, taper, tc, **k: dict(C, mtow_kg=W * LB, span_m=b * IN, wing_area_m2=S * IN**2, htail_area_m2=Sh * IN**2, vtail_area_m2=Sv * IN**2, taper=taper, thickness=tc, **k)
MORE = {
 "Cessna 414A, shape from the table": sh(6850, 529, 32400, 8740, 5940, .59, .18, cruise_kt_eas=200, max_kt=235, body_length_m=10.2, fuel_capacity_kg=580, engine_dry_kg=205, engine_kw=231, crew=1, seats=7, y_engine=2.2, VD=237),
 "Cessna 441": sh(9850, 588, 36395, 8927, 6271, .61, .18, cruise_kt_eas=230, max_kt=295, body_length_m=11.0, fuel_capacity_kg=1440, engine_dry_kg=175, engine_kw=474, crew=2, seats=8, y_engine=2.4, VD=270) | dict(cabin_psi=6.3, cabin_length_m=5.0),
 "Cessna T303": sh(5150, 468, 27240, 6730, 3890, .67, .14, cruise_kt_eas=180, max_kt=216, body_length_m=8.5, fuel_capacity_kg=420, engine_dry_kg=165, engine_kw=186, crew=1, seats=5, y_engine=1.8, VD=210) | dict(cabin_psi=0, cabin_length_m=3.4, body_width_m=1.3, body_depth_m=1.35),
 "DHC-6 Twin Otter": sh(12500, 780, 60480, 14400, 6910, 1., .16, cruise_kt_eas=155, max_kt=182, body_length_m=15.09, fuel_capacity_kg=1144, engine_dry_kg=149, engine_kw=462, crew=2, seats=19, y_engine=2.8, VD=202) | dict(braced=True, cabin_psi=0, cabin_length_m=5.6, body_width_m=1.75, body_depth_m=1.9),
}
for n, a in MORE.items(): g, old, _ = one(a); P[n] = (g, a["mtow_kg"], old)
print(f"{'aircraft':36}{'group':7}{'predicted':>10}{'actual':>8}{'miss':>7}{'of takeoff weight':>19}"); out = {}
for n, (g, W, old) in P.items():
    A = act.get(n.split(",")[0])
    if not A: print(f"{n:36}no published part weights found"); continue
    e = {k: g[k] - v for k, v in A.items()}
    for k, v in A.items(): print(f"{n:36}{k:7}{g[k]:10.0f}{v:8.0f}{100*e[k]/v:+6.0f}%{100*e[k]/W:+18.1f}%")
    t = sum(e.values()); out[n] = {"miss_kg": {k: round(v, 1) for k, v in e.items()}, "sum_percent_of_takeoff_weight": round(100 * t / W, 2)}; print(f"{'':36}{'sum':7}{sum(g[k] for k in A):10.0f}{sum(A.values()):8.0f}{100*t/sum(A.values()):+6.0f}%{100*t/W:+18.1f}%   (wing by AP-001 formula: {100*(old['wing']/A['wing']-1):+.0f}%)")
(HERE / "result.json").write_text(json.dumps(out, indent=1) + "\n")
