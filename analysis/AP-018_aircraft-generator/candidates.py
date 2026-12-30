"""AP-018: named candidates with a wing inside the range of real flying boats, and engines at a real engine's weight.

    source tools/setup/activate.sh
    python analysis/AP-018_aircraft-generator/candidates.py       under a minute; writes results/candidates.json

PLAIN = today's materials and engines, 3,000 m. PACKAGE = engine burning 10% less, smoother skin, 6,000 m with oxygen, and a water weight limit at 80% of the runway limit. FUTURE = PACKAGE with 2032 materials.
Wing: aspect ratio 10.25 (today's slim design; Catalina 7.7, Albatross 9.0), 165 kg/m2 (Albatross 177). Engines above 1,300 kW use 0.27 kg per kW (est: larger turboprops are heavier per kW than the PT6A line).
"""
import json, multiprocessing, sys
sys.dont_write_bytecode = True
import levers as L
X = L.X; WING = dict(aspect=10.25, wing_loading=165)
def kit(w, name):
    k = L.k23(w); return {"PLAIN": {}, "PACKAGE": dict(sfc=.9, skin_m2=.15 * k, kg=105 * k + 15, air=.660, water=.80), "FUTURE": dict(sfc=.9, skin_m2=.15 * k, kg=105 * k + 15, air=.660, water=.80, material="IMPROVED")}[name]
def one(job):
    w, name, extra = job; X.VOL or X.volumes(); X.K.HOOK.clear(); c = {"run_kg": w, "prop_q": .80, **WING, **kit(w, name), **extra}; c["kw"] = L.climb_kw(c)
    if c["kw"] > 1300: c["engine_kg"] = .27 * c["kw"]
    r = X.evaluate(c); d = X.design(**c); r["guayaquil_san_cristobal_expected"] = X.fly(d, r["drag_m2"], r["empty_kg"], X.MISSIONS["expected"], 589); return dict(kit=name, change=extra, **r)
if __name__ == "__main__":
    jobs = [(w, k, {}) for w in (8618, 12000, 15000, 17000, 20000) for k in ("PLAIN", "PACKAGE", "FUTURE")] + [(w, "PACKAGE", e) for w in (15000, 17000) for e in (dict(prop_q=.74), dict(water=.92), dict(width=1.25), dict(air=X.AIR), dict(aspect=8.55), dict(aspect=13.5, wing_loading=180))]
    with multiprocessing.Pool(3) as p: rows = p.map(one, jobs, chunksize=1)
    (X.HERE / "results/candidates.json").write_text(json.dumps(dict(status="estimate, not approved for any use", rows=rows), indent=1, default=float) + "\n")
    for r in rows: t = r["trips"]["expected"]; print(r["kit"], r["change"], X.show(r), "| Guayaquil", r["guayaquil_san_cristobal_expected"]["cargo_kg"], "| start", t["start_kg"], "arrive", t["arrive_kg"], "leave", t["leave_island_kg"], "water limit", r["water_kg"], "fuel", t["fuel_kg"], "kt", t["cruise_kt"], "len", r["length_m"])
    print(json.dumps(next(r for r in rows if r["run_kg"] == 17000 and r["kit"] == "PACKAGE")["checks"], indent=None))
