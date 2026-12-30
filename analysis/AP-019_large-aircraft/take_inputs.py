"""AP-019: take the sizes and weights we need from the generator (AP-018) once, and keep them.

    source tools/setup/activate.sh
    python analysis/AP-019_large-aircraft/take_inputs.py        10 s; writes inputs/generator.json

The generator is still changing. This frozen copy says exactly which aircraft was drawn. Run it again to draw a newer one.
"""
import json, pathlib, sys, time
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-018_aircraft-generator"))
import candidates as CA
X = CA.X


def one(kg, width=1.0):
    X.VOL or X.volumes(); X.K.HOOK.clear(); c = {"run_kg": kg, "prop_q": .80, **CA.WING, **CA.kit(kg, "PACKAGE"), "width": width}; c["kw"] = CA.L.climb_kw(c)
    if c["kw"] > 1300: c["engine_kg"] = .27 * c["kw"]
    r = X.evaluate(c); d = X.design(**c); p, b, lam = X.shape(d); C, ST = X.K.C, X.K.ST; t = r["trips"]["expected"]; m = X.MISSIONS["expected"]
    end = X.burn(d, r["drag_m2"], r["empty_kg"] + X.CREW, [(None, m["hold"]), (m["alt"], 0)], t["cruise_kt"], m["home"], d["air"], X.FULL * d["cont_kw"] / 783 * d["air"] / X.AIR)
    return dict(run_kg=kg, water_kg=d["water_kg"], land_kg=d["land_kg"], length_scale=lam, hull_width_m=d["width_m"], span_m=b, wing_m2=d["area_m2"], root_m=C.ROOT * b, tip_m=C.TIP * b, wing_x_m=C.WING_X * b, wing_z_m=C.WING_Z * b, boom_y_m=C.BOOM_Y * b,
                engine_z_m=C.ENGINE_Z * b, prop_x_m=C.PROP_X * b, prop_m=d["prop_m"], kw=d["kw"], engine_kg=d["engine_kg"], tail_x_m=ST.TAIL_X * b, tail_chord_m=ST.TAIL_C * b, tail_m2=ST.SH, fins_m2=ST.SV, fin_rows=[[v * b for v in q] for q in ST.FIN],
                float_y_m=C.FLOAT_Y * b, empty_kg=r["empty_kg"], kit_kg=d["kg"], home_kg=round(end), trip={k: v for k, v in t.items()}, strict_fuel_kg=r["trips"]["strict"]["fuel_kg"], groups_kg=r["groups_kg"], generator_worst_lean_deg=r["checks"]["25.755 worst lean nose or tail, deg"][0], fails=r["fails"])


if __name__ == "__main__":
    rows = [one(w) for w in (12000, 15000, 17000, 20000)]; wide = [one(17000, f) for f in (1.05, 1.10)]
    out = dict(status="estimate, not approved for any use", taken=time.strftime("%Y-%m-%d %H:%M %Z"), source="analysis/AP-018_aircraft-generator, PACKAGE candidates", rows=rows, wider_hull_17t=wide)
    (HERE / "inputs/generator.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    for r in rows + wide: print(r["run_kg"], round(r["hull_width_m"], 2), "empty", r["empty_kg"], "cargo", r["trip"]["cargo_kg"], "home", r["home_kg"], r["generator_worst_lean_deg"], r["fails"])
