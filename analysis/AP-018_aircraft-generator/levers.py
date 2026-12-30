"""AP-018: what each improvement is worth on its own, with the engine resized every time so that the aircraft still climbs on one engine.

    source tools/setup/activate.sh
    python analysis/AP-018_aircraft-generator/levers.py       about a minute; writes results/levers.json

For each weight and each change it tries nine wings, finds the smallest engine that meets the climb slopes of 14 CFR 25.121 on a 30 C day, and keeps the
wing that delivers most cargo. The winner then goes through every check. The propeller factor is 0.80 unless stated: the project's NASA-method estimate is 0.75 to 0.85.
"""
import json, math, multiprocessing, sys
sys.dont_write_bytecode = True
import generate as X
SHOW = .168                                                       # hull width over span in the drawings, docs/research/sea-duck-dimensions.md
k23 = lambda w: (w / 8618) ** (2 / 3)
LEVERS = {  # name: function of weight giving the changed inputs
 "Today": lambda w: {}, "Propeller factor 0.74, not 0.80": lambda w: dict(prop_q=.74), "Propeller factor 0.85": lambda w: dict(prop_q=.85),
 "Engine burns 10% less, 40 kg heavier each": lambda w: dict(sfc=.9, kg=80 * k23(w)), "2032 materials": lambda w: dict(material="IMPROVED"), "Smoother skin": lambda w: dict(skin_m2=.15 * k23(w), kg=25 * k23(w)),
 "Cruise at 6,000 m with oxygen": lambda w: dict(air=.660, kg=15), "One engine rests in cruise": lambda w: dict(rest=1), "Water limit 80% of runway limit": lambda w: dict(water=.80), "One body, side door (looks unlike a Sea Duck)": lambda w: dict(kg=-460 * k23(w)),
 "No allowance for transport rules": lambda w: dict(part25=False), "Hull as wide as the show's": lambda w: dict(show=1), "Hull 25% wider": lambda w: dict(width=1.25)}
TOGETHER = [("Better engine", ["Engine burns 10% less, 40 kg heavier each"]), ("+ smoother skin", ["Smoother skin"]), ("+ 6,000 m", ["Cruise at 6,000 m with oxygen"]), ("+ lighter water limit", ["Water limit 80% of runway limit"]), ("+ 2032 materials", ["2032 materials"]), ("+ one engine rests, back at 3,000 m", ["One engine rests in cruise"])]


def climb_kw(ch):
    """Smallest engine that meets the four slopes. The aircraft is redrawn twice, because engine size changes the drag and weight only a little."""
    kw = .09 * ch["run_kg"]
    for _ in range(2):
        d = X.design(**{**ch, "kw": kw}); p, b, lam = X.shape(d); f = X.drag(p, b, lam, d); g0 = .9 * lam ** 2; R = lambda a, z: [a + (z - a) * i / 6 for i in range(7)]; lo, hi = .04 * ch["run_kg"], .2 * ch["run_kg"]
        for _ in range(16):
            kw = (lo + hi) / 2; e = {**d, "kw": kw, "cont_kw": kw, "prop_m": 2.69 * math.sqrt(kw / 783)}; G = lambda *a: X.gradient(e, f, *a, X.HOT)
            ok = G(d["run_kg"], 1.9, R(1.13, 1.6), kw, .015, 0) >= 2.4 and G(d["run_kg"], 1.9, [1.1], kw, .015, g0) >= 0 and G(d["run_kg"], 1.5, R(1.18, 1.7), kw, 0, 0) >= 1.2 and G(d["land_kg"], 2.2 / 1.21, R(1.2, 1.4), kw, .02, 0) >= 2.1; lo, hi = (lo, kw) if ok else (kw, hi)
    return hi * 1.002


def best(job):
    name, w, ch = job; ch = {"run_kg": w, "prop_q": .80, **ch}; show = ch.pop("show", 0); top = None
    if X.VOL is None: X.volumes(); X.K.HOOK.clear()
    for a in (10.25, 12, 13.5):
        for l in (150, 165, 180):
            c = {**ch, "aspect": a, "wing_loading": l}
            if show: c["width_m"] = SHOW * math.sqrt(a * w / l)
            c["kw"] = climb_kw(c); r = X.evaluate(c, full=False)
            if top is None or r["trips"]["expected"]["cargo_kg"] > top["trips"]["expected"]["cargo_kg"]: top = r
    return dict(name=name, **X.evaluate(top["inputs"]))


def rival(kg, empty, drag, kw):
    """The Albatross through the same trips and the same climb slopes. Weights published; turboprop saving and drag are estimates, as in AP-017."""
    d = X.design(run_kg=kg, wing_loading=kg / 96.15, aspect=29.46 ** 2 / 96.15, kw=kw, prop_q=.80, land=1.); return dict(takeoff_kg=kg, empty_kg=empty, drag_m2=drag, kw=kw, climb_after_takeoff_pct=round(X.gradient(d, drag, kg, 1.9, [1.13 + .08 * i for i in range(7)], kw, .015, 0, X.HOT), 2), trips={n: X.fly(d, drag, empty, m) for n, m in X.MISSIONS.items()})


if __name__ == "__main__":
    jobs = [(n, w, fn(w)) for w in (15000, 17000) for n, fn in LEVERS.items()] + [("Today", w, {}) for w in (8618, 10500, 12000, 13500, 20000)]
    for w in (12000, 15000, 17000, 20000):
        c = {}
        for n, add in TOGETHER:
            for q in add: z = LEVERS[q](w); c = {**c, **z, "kg": c.get("kg", 0) + z.get("kg", 0)}
            if "rests" in n: c.pop("air")
            jobs.append((n, w, dict(c)))
    with multiprocessing.Pool(3) as pool: rows = pool.map(best, jobs, chunksize=1)
    R = dict(status="estimate, not approved for any use", rows=rows, albatross=[rival(*a) for a in ((17010, 9480, 2.97, 1268), (17010, 9780, 4.09, 1268), (13882, 9079, 2.97, 1268), (13882, 9379, 4.09, 1268))])
    (X.HERE / "results/levers.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); base = {r["run_kg"]: r["trips"]["expected"]["cargo_kg"] for r in rows if r["name"] == "Today"}
    for r in rows: print(f"{r['name'][:48]:48} {r['trips']['expected']['cargo_kg'] - base[r['run_kg']]:+6d}", X.show(r).replace(" | fails []", ""), "AR", r["inputs"]["aspect"], "W/S", r["inputs"]["wing_loading"])
    for a in R["albatross"]: print("Albatross", a["takeoff_kg"], a["empty_kg"], a["drag_m2"], "climb", a["climb_after_takeoff_pct"], {k: v["cargo_kg"] for k, v in a["trips"].items()})
