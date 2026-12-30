"""AP-022: version 2 of the aircraft generator. Version 1 (AP-018) stays as it was, so that its checks can be repeated.

    source tools/setup/activate.sh
    python analysis/AP-022_generator-2/generate2.py             about a minute; writes results/family.json
    python analysis/AP-022_generator-2/generate2.py --check     a few seconds: does it still agree with AP-021 when the changes are switched off?

What changed, and which check asked for it:
  fuel and power   real engines and a climb and descent, from AP-021
  propeller        thrust that depends on speed, and cruise efficiency that depends on load, from V-13
  weight           ice protection, trapped fuel and oil (V-15), stronger hull frames (AP-020) and foam in the stern (AP-019)
  drag             engine housings grow with power (V-15)
  speed            no cruise below 1.4 times the stall speed (V-15)
  checks           all three weather conditions, not only the expected one (V-15, AP-020)
Not changed: the feathered-propeller drag in the climb. V-15 proposed a kinder figure, but fitted it after seeing the answers. It is shown as a what-if.
"""
import copy, csv, json, math, multiprocessing, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(HERE.parent / "AP-021_engine-and-altitude"))
import numpy as np
import trips as TR
X, E, G = TR.X, TR.E, TR.G; ON = dict(prop=True, weight=True, drag=True, slow=True); WHATIF = dict(climb=False, more_kg=0., more_drag=0.); RAW = dict(thrust=X.T.thrust_2, weigh=X.weigh, drag=X.drag, gradient=X.gradient)
WATER, WATER_LANDING, HEIGHT = 14300 / 17000, 15100 / 17000, 5400      # AP-020 case d with 0.3 t more, because the corrected aircraft leaves heavier; kept in proportion at other sizes. AP-021's height

# ---------------------------------------------------------------- propeller, V-13
V, Q = [5, 10, 20, 30, 40, 45, 50, 55, 60], [.56, .59, .66, .72, .78, .80, .81, .83, .84]      # 5 blades, 30 C, propeller growing with power
def thrust(v, shp, dia, k, rho, engines=2): return RAW["thrust"](v, shp, dia, float(np.interp(v, V, Q)) if ON["prop"] else k, rho, engines)
def table():
    r = [x for x in csv.DictReader(open(ROOT / "validation/V-13_propeller/cruise_efficiency.csv")) if x["diameter_m"] == "3.6"]
    return np.array([[[np.mean([float(x["efficiency"]) for x in r if (x["altitude_m"], x["speed_kt"], x["shaft_power_kW"]) == (h, s, k)]) for k in ("500", "750", "1000")] for s in ("130", "140", "150")] for h in ("3000", "6000")])
ETA3 = table()
def eta(h, kt, kw):
    """Cruise efficiency at a true speed in knots and kW for a 3.6 m propeller. Outside the table the edge value holds."""
    a = [[np.interp(kw, (500, 750, 1000), s) for s in m] for m in ETA3]; return float(np.interp(h, (3000, 6000), [np.interp(kt, (130, 140, 150), m) for m in a]))


# ---------------------------------------------------------------- weight and drag
def weigh(p, b, lam, d):
    g = RAW["weigh"](p, b, lam, d)
    if ON["weight"]:
        a = X.K.A1["aircraft"]; wet, w, h = X.K.hull_size(b); q = {**a, "mtow_kg": d["run_kg"], "span_m": b, "wing_area_m2": d["area_m2"], "body_width_m": w, "body_depth_m": h, "body_length_m": X.K.C.AFT[-1][0] * b}
        g["air_and_ice"] = max(g["air_and_ice"], X.predict(q, X.K.FACTORS)["air_and_ice"]); g["trapped_fuel_and_oil"] = .0027 * d["run_kg"] + 20      # est: 1% of tank capacity and 20 kg of oil
        g["stronger_hull_frames"] = 94 * d["run_kg"] / 17000      # AP-020: 90 kg per tonne of water takeoff limit above 13.6 t, then 39 kg per tonne up to landing at 15.1 t
        g["stern_foam"] = .008 * d["run_kg"]                 # AP-019: foam in half of the stern spaces, so that a flooded stern still floats
    if WHATIF["more_kg"]: g["what_if"] = WHATIF["more_kg"] * d["run_kg"]
    return g


def drag(p, b, lam, d):
    if not ON["drag"]: return RAW["drag"](p, b, lam, d) * (1 + WHATIF["more_drag"])
    F7 = X.M.F7; keep = F7.CASES["PROVEN"]; r = max(1, (d["kw"] / 783) ** .7)      # est: skin and front grow with power to the 0.7
    def cowl(a): n = F7.body(a, "nacelles"); n["frontal_m2"], n["wet_m2"] = .80 * r, 14.0 * r
    F7.CASES["PROVEN"] = [(n, cowl if fn is F7.cowl else fn, kg, why) for n, fn, kg, why in keep]
    try: return RAW["drag"](p, b, lam, d) * (1 + WHATIF["more_drag"])
    finally: F7.CASES["PROVEN"] = keep


def gradient(d, f, kg, cl, ratios, power, extra_cd, extra_m2, w):
    if not WHATIF["climb"]: return RAW["gradient"](d, f, kg, cl, ratios, power, extra_cd, extra_m2, w)
    S, b, W = d["area_m2"], d["span_m"], kg * G; vs = math.sqrt(2 * W / (w["rho"] * S * cl)); disc = math.pi * d["prop_m"] ** 2 / 4; out = -99
    for r in ratios:
        v = r * vs; q = .5 * w["rho"] * v * v; th = thrust(v, power * w["power"] / .7457, d["prop_m"], d["prop_q"], w["rho"], 1); out = max(out, 100 * (th - q * (f + extra_cd * S + .012 * disc + extra_m2) * 1.08 - W * W / (q * math.pi * b * b * .75)) / W)
    return out


X.T.thrust_2, X.weigh, X.drag, X.gradient = thrust, weigh, drag, gradient


class Plane(TR.Plane):
    def __init__(s, d, f, empty, eng, rest=False): super().__init__({**d, "area_m2": d["area_m2"] * (.77 / 1.05 if ON["slow"] else 1)}, f, empty, eng, rest)      # area is only used for the slowest allowed speed
    def level(s, w, kt, h, one=False):
        if not ON["prop"]: return super().level(w, kt, h, one)
        p, th, rho = E.air(h, E.TROPIC); q = .5 * 1.225 * (kt * TR.KT) ** 2; v = kt * TR.KT * math.sqrt(1.225 / rho); need = s.drag(w, q, one) * v / 1000; n = 1 if one else 2; e = .8
        for _ in range(4): e = eta(h, v / TR.KT, need / n / e * (3.6 / s.d["prop_m"]) ** 2) * (.95 if one else 1)
        kw = need / n / e; return n * s.e.fuel(kw, p, th), kw, v


def fly(P, limit): return {n: P.trip(m, HEIGHT, limit) for n, m in X.MISSIONS.items()}
def cargo(t): return [t[n]["cargo_kg"] for n in ("strict", "expected", "adverse")]


def one(run, e, aspect, full=False, **ch):
    d, f, empty, limit, c = TR.build(run, e, aspect=aspect, **{"water": WATER, **ch}); P = Plane(d, f, empty, e); t = fly(P, limit)
    r = dict(engine=e.name, built_for_kg=run, wing_aspect=aspect, span_m=round(d["span_m"], 1), climb_limited_kg=round(limit), empty_kg=round(empty), drag_m2=round(f, 2), prop_m=round(d["prop_m"], 2), water_limit_kg=round(d["water_kg"]), water_landing_limit_kg=round(WATER_LANDING * run), trips=t)
    if full:
        ok = [x for x in t.values() if x["cargo_kg"] > -9999]; worst = {k: max(x[k] for x in ok) for k in ("fuel_kg", "island_arrival_kg", "island_departure_kg")}; p, b, lam = X.shape(d); keep = dict(X.HOT); X.HOT["power"] = e.takeoff(30) / e.kw
        try: n, tk = X.checks(p, b, lam, {**d, "run_kg": limit}, f, dict(fuel_kg=worst["fuel_kg"], arrive_kg=worst["island_arrival_kg"], leave_island_kg=worst["island_departure_kg"]))
        finally: X.HOT.update(keep)
        n = {k: v for k, v in n.items() if not k.startswith(("25.755", "spare buoyancy"))}      # version 1 counted the rear cover as sealed; AP-019 has the real flooding check
        n["lands on island water with cargo, kg to spare"] = (WATER_LANDING * run - worst["island_arrival_kg"], 0); r["checks"] = {k: [round(float(v), 2), z, bool(v >= z)] for k, (v, z) in n.items()}; r["fails"] = [k for k, v in r["checks"].items() if not v[2]]; r["groups_kg"] = {k: round(v) for k, v in X.weigh(p, b, lam, d).items()}
        r["one_engine_ceiling_m"] = {"full": P.ceiling(limit), "85% weight": P.ceiling(.85 * limit)}; r["length_m"] = round(max(x + q for z, x, q in X.K.ST.FIN) * b, 1); r["hull_m"] = [round(X.K.C.AFT[-1][0] * b, 1), round(d["width_m"], 2), round(X.K.hull_size(b)[2], 2)]
    return r


def ready():
    if X.VOL is None: X.volumes(); X.K.HOOK.clear()
def score(r): return sum(cargo(r["trips"]))
def pick(run):
    ready(); rows = [one(run, e, a) for a in (10.25, 12) for e in TR.ENGINES if .06 < e.kw / run < .16]; rows.sort(key=score, reverse=True); return rows
def named(n): return next(e for e in TR.ENGINES if e.name == n)


def albatross():
    """The rival with the same engine, propeller, height, smoother skin and trip sum. Weights published; engine change and drag are estimates, as in AP-017 and V-15."""
    out = []; e = named("CT7-9C")
    for empty, f in ((9079, 2.5), (9079, 2.97), (9379, 2.97), (9379, 4.09)):
        d = X.design(run_kg=13882, wing_loading=13882 / 96.15, aspect=29.46 ** 2 / 96.15, kw=e.kw, engine_kg=e.kg, land=1., cont=e.cont / e.kw); kg = empty + round(2.4 * (e.kg - 259.3)) + 25; lo, hi = 7000., 13882.; ok = lambda w: min(TR.climbs(d, f, e, w, w).values()) >= 0
        if ok(hi): lo = hi
        else:
            for _ in range(12): w = (lo + hi) / 2; lo, hi = (w, hi) if ok(w) else (lo, w)
        out.append(dict(empty_kg=kg, drag_m2=f, climb_limited_kg=round(lo), trips=fly(Plane(d, f, kg, e), lo)))
    return out


WHAT = [("As designed", {}, {}), ("Empty weight at V-14's light end, -9.5% of takeoff weight", dict(more_kg=-.095), {}), ("Empty weight at V-14's most likely, -2.3%", dict(more_kg=-.023), {}), ("Empty weight at V-14's heavy end, +6.8%", dict(more_kg=.068), {}), ("Drag 15% higher", dict(more_drag=.15), {}), ("Drag 10% lower", dict(more_drag=-.10), {}),
        ("Climb rule as V-15 proposed", dict(climb=True), {}), ("Better materials, 2032", {}, dict(material="IMPROVED")), ("Hull 25% wider", {}, dict(width=1.25))]
def what(job):
    run, eng, a, (name, w, ch) = job; ready(); keep = dict(WHATIF); WHATIF.update(w)
    try: r = one(run, named(eng), a, **ch)
    finally: WHATIF.update(keep)
    return dict(run_kg=run, name=name, cargo=cargo(r["trips"]), limit_kg=r["climb_limited_kg"], empty_kg=r["empty_kg"])


if __name__ == "__main__":
    if "--check" in sys.argv:
        ready(); ON.update({k: False for k in ON}); r = one(15000, named("CT7-9C"), 10.25, water=.80); print("changes off:", cargo(r["trips"]), "AP-021 has [854, 1286, 752]"); assert all(abs(a - b) <= 2 for a, b in zip(cargo(r["trips"]), (854, 1286, 752)))
        for k in ON: ON[k] = True; print("+", k, cargo(one(15000, named("CT7-9C"), 10.25, water=.80)["trips"]))
        print("+ water limits", cargo(one(15000, named("CT7-9C"), 10.25)["trips"])); sys.exit()
    with multiprocessing.Pool(3) as pool:
        fam = {w: rows for w, rows in zip((12000, 14000, 15000, 16000, 17000, 18000, 20000), pool.map(pick, (12000, 14000, 15000, 16000, 17000, 18000, 20000), chunksize=1))}
        ready(); best = [one(w, named(r[0]["engine"]), r[0]["wing_aspect"], True) for w, r in fam.items()]
        for r in best: print(r["built_for_kg"], r["engine"], "aspect", r["wing_aspect"], "span", r["span_m"], "limit", r["climb_limited_kg"], "empty", r["empty_kg"], "drag", r["drag_m2"], "strict/expected/adverse", cargo(r["trips"]), "FAILS", r["fails"])
        for w in (15000, 17000): print(w, [(r["engine"], r["wing_aspect"], r["climb_limited_kg"], cargo(r["trips"])) for r in fam[w][:5]])
        lead = {r["built_for_kg"]: r for r in best}; wi = pool.map(what, [(w, lead[w]["engine"], lead[w]["wing_aspect"], x) for w in (15000, 17000) for x in WHAT], chunksize=1)
    for r in wi: print(r)
    al = albatross(); [print("Albatross", a["empty_kg"], a["drag_m2"], a["climb_limited_kg"], cargo(a["trips"])) for a in al]
    (HERE / "results/family.json").write_text(json.dumps(dict(status="estimate, not approved for any use", best=best, all_engines={w: [dict(engine=r["engine"], aspect=r["wing_aspect"], limit_kg=r["climb_limited_kg"], cargo=cargo(r["trips"])) for r in rows] for w, rows in fam.items()}, what_if=wi, albatross=al), indent=1, default=float) + "\n")
