"""AP-024: freeze both 17-tonne aircraft of the generator (AP-022, version 2), so that everybody draws and checks the same ones.

    source tools/setup/activate.sh
    python analysis/AP-024_long-wing/take_inputs.py        15 s; writes inputs/generator2.json

"long" is AP-022's choice: wing length against width (aspect ratio) of 12. "short" has 10.25, as drawn in AP-019. Both have two GE CT7-9C engines.
"""
import hashlib, json, pathlib, sys, time
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; GEN = HERE.parent / "AP-022_generator-2/generate2.py"; sys.path.insert(0, str(GEN.parent))
import generate2 as G2
X, TR = G2.X, G2.TR; NM = TR.NM


def reserves(P, m, kt, dry):
    """Weight on landing at home with untouched reserves, kg: the same sum as the end of Plane.trip."""
    w = dry * 1.05
    for _ in range(20): r = min(kt, 120); ff, _, v = P.level(w, r, 3000); w = dry + ff * (m["alt"] * NM / (v - m["home"] * TR.KT) / 3600 + m["hold"])
    return w


def one(aspect, run=17000, engine="CT7-9C"):
    G2.ready(); e = G2.named(engine); r = G2.one(run, e, aspect, True); d, f, empty, limit, c = TR.build(run, e, aspect=aspect, water=G2.WATER); p, b, lam = X.shape(d); C, ST = X.K.C, X.K.ST; t = r["trips"]["expected"]; P = G2.Plane(d, f, empty, e)
    trip = dict(cargo_kg=t["cargo_kg"], cruise_kt=t["speed_kt_eas"], start_kg=round(limit), arrive_kg=t["island_arrival_kg"], leave_island_kg=t["island_departure_kg"], fuel_kg=t["fuel_kg"], zero_fuel_kg=round(empty) + 200 + t["cargo_kg"])
    return dict(run_kg=run, climb_limited_kg=round(limit), water_kg=d["water_kg"], water_landing_kg=G2.WATER_LANDING * run, land_kg=d["land_kg"], aspect=aspect, length_scale=lam, hull_width_m=d["width_m"], span_m=b, wing_m2=d["area_m2"], root_m=C.ROOT * b, tip_m=C.TIP * b, wing_x_m=C.WING_X * b, wing_z_m=C.WING_Z * b, boom_y_m=C.BOOM_Y * b,
                engine_z_m=C.ENGINE_Z * b, prop_x_m=C.PROP_X * b, prop_m=d["prop_m"], engine=engine, kw=e.kw, continuous_kw=e.cont, engine_kg=e.kg, tail_x_m=ST.TAIL_X * b, tail_chord_m=ST.TAIL_C * b, tail_m2=ST.SH, fins_m2=ST.SV, fin_rows=[[v * b for v in q] for q in ST.FIN],
                float_y_m=C.FLOAT_Y * b, drag_m2=f, empty_kg=round(empty), kit_kg=d["kg"], home_kg=round(reserves(P, X.MISSIONS["expected"], t["speed_kt_eas"], empty + 200)), trip=trip, all_trips=r["trips"], strict_fuel_kg=r["trips"]["strict"]["fuel_kg"], groups_kg=r["groups_kg"], checks=r["checks"], fails=r["fails"])


if __name__ == "__main__":
    rows = dict(long=one(12), short=one(10.25)); out = dict(status="estimate, not approved for any use", taken=time.strftime("%Y-%m-%d %H:%M %Z"), source="analysis/AP-022_generator-2/generate2.py", sha256=hashlib.sha256(GEN.read_bytes()).hexdigest(), rows=rows)
    (HERE / "inputs/generator2.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    for n, r in rows.items(): print(n, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k not in ("fin_rows", "all_trips", "checks", "groups_kg")}, "\n   ", r["groups_kg"], {k: v["cargo_kg"] for k, v in r["all_trips"].items()})
