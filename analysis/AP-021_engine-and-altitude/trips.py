"""AP-021: the Galapagos round trip with real engines, real fuel at height, real tropical air, and the climb.

    source tools/setup/activate.sh
    python analysis/AP-021_engine-and-altitude/trips.py        about a minute, one process; writes results/trips.json

Airframe: AP-018's generator, PACKAGE kit and wing of candidates.py, with a certified engine instead of the invented one.
Every trip is stepped forward: taxi, climb, cruise, descend, unload, the same home, then reserves at 3,000 m. "est" marks our own estimate.
"""
import json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "AP-018_aircraft-generator")]
import generate as X, levers as LV, engine as E
G, KT, NM = 9.80665, .51444, 1852.; CREW, OXYGEN, ETA, SPAN_E = 200, 25, X.MI["prop_efficiency"], X.MI["span_efficiency"]
PW = .26                                                          # est: keep-turning share for PW100, between CT7 0.235 and PT6A 0.283
ENGINES = [E.Engine(*a) for a in (                                # take-off kW, C, continuous kW, C, dry kg, sfc, share. Sources: inputs/engines.csv
    ("PT6A-67F", 1268, 32, 1268, 32, 259.3), ("CT7-9C3", 1305, 38.5, 1305, 41, 366.0, .461, E.T700_SHARE), ("CT7-9C", 1394, 35, 1305, 41, 365.1, .461, E.T700_SHARE), ("PW118A", 1342, 42, 1342, 42, 392.8, .498, PW),
    ("PW119C", 1625, 36, 1380, 53, 411.4, .49, PW), ("PW120A", 1491, 28, 1342, 33, 423.2, .485, PW), ("PW121", 1603, 26, 1454, 28, 423.2, .485, PW), ("PW123AF", 1775, 35, 1603, 45, 450.0, .468, PW), ("PW127XT-M", 2051, 39, 1864, 48, 494.7, .459 * .97, PW),
    ("TPE331-14GR", 1230, 30, 1230, 30, 287, .51, .33))]          # TPE331: temperature limit and share are est
WINDS = X.MISSIONS                                                # same head winds at every height, so that only height changes
MEASURED = {3000: dict(expected=8, adverse=17), 4500: dict(expected=7, adverse=18), 5400: dict(expected=7, adverse=19), 6000: dict(expected=6, adverse=20)}      # home leg, winds.py; between levels est


class Plane:
    def __init__(s, d, f, empty, eng, rest=False): s.d, s.f, s.empty, s.e, s.rest, s.span2 = d, f, empty, eng, rest, d["span_m"] ** 2
    def drag(s, w, q, one=False): return (q * (s.f + (.06 * math.pi * s.d["prop_m"] ** 2 / 4 if one else 0)) * (1.03 if one else 1) + (w * G) ** 2 / (q * math.pi * s.span2 * SPAN_E))
    def level(s, w, kt, h, one=False):
        """Fuel per hour, kW per running engine and true speed, at an equivalent airspeed in knots."""
        p, th, rho = E.air(h, E.TROPIC); q = .5 * 1.225 * (kt * KT) ** 2; v = kt * KT * math.sqrt(1.225 / rho); kw = s.drag(w, q, one) * v / (ETA * (.95 if one else 1)) / 1000
        return ((s.e.fuel(kw, p, th), kw, v) if one else (2 * s.e.fuel(kw / 2, p, th), kw / 2, v))
    def climb(s, w, h, setting=.95):
        """Weight, metres flown and seconds, at 125 kt."""
        x = t = 0; q = .5 * 1.225 * (125 * KT) ** 2
        for i in range(6):
            p, th, rho = E.air((i + .5) * h / 6, E.TROPIC); v = 125 * KT * math.sqrt(1.225 / rho); kw = s.e.most(p, th, setting); up = (2 * kw * 1000 * .80 - s.drag(w, q) * v) / (w * G)      # est: propeller 80% in the climb
            if up < .5: return None
            dt = h / 6 / up; w -= 2 * s.e.fuel(kw, p, th) * dt / 3600; x += v * dt; t += dt
        return w, x, t
    def descend(s, w, kt, h):
        """A 3 degree path with whatever power is still needed."""
        p, th, rho = E.air(h / 2, E.TROPIC); q = .5 * 1.225 * (kt * KT) ** 2; v = kt * KT * math.sqrt(1.225 / rho); x = h / .0524; kw = max(0, (s.drag(w, q) - .0524 * w * G) * v / ETA / 1000); return w - 2 * s.e.fuel(kw / 2, p, th) * x / v / 3600, x, x / v
    def leg(s, w, nm, kt, h, wind):
        w *= .997; r = s.climb(w, h)                              # taxi and take-off 0.3% est
        if not r: return None
        w, x, t = r; _, x2, t2 = s.descend(w, kt, h); left = nm * NM + wind * KT * (t + t2) - x - x2; n = 8
        for _ in range(n):
            ff, kw, v = s.level(w, kt, h, s.rest); p, th, _ = E.air(h, E.TROPIC)
            if kw > .95 * s.e.most(p, th, 1. if s.rest else E.CRUISE): return None
            w -= ff * left / n / (v - wind * KT) / 3600
        return s.descend(w, kt, h)[0]
    def trip(s, m, h, limit, nm=650, home=None):
        """Most cargo out and back without refuelling."""
        best = dict(cargo_kg=-9999); legs = nm * (1 + m["extra"]); wind = m["home"] if home is None else home
        for kt in range(100, 176, 5):
            if limit * G / (.5 * 1.225 * (kt * KT) ** 2 * s.d["area_m2"]) > 1.05: continue
            lo, hi, ok = -6000., 9000., None; first = s.leg(limit, legs, kt, h, m["out"])
            if first is None: continue
            for _ in range(16):
                c = (lo + hi) / 2; back = s.leg(first - c, legs, kt, h, wind)
                if back is None: hi = c; continue
                r = min(kt, 120); ff, _, v = s.level(back, r, 3000); need = ff * (m["alt"] * NM / (v - wind * KT) / 3600 + m["hold"]); lo, hi = (c, hi) if back - need > s.empty + CREW else (lo, c)
            c = min(lo, 9000)
            if first > s.d["land_kg"]: continue
            if h <= 3048: c += OXYGEN                             # at or below 10,000 ft no oxygen is needed
            if c > best["cargo_kg"]: best = dict(cargo_kg=round(c), speed_kt_eas=kt, fuel_kg=round(limit - s.empty - CREW - c), island_arrival_kg=round(first), island_departure_kg=round(first - c))
        return best
    def ceiling(s, w):
        """Height in metres where one engine still climbs at 1.1%, the margin 14 CFR 25.123 subtracts for a twin."""
        for h in range(7500, -1, -100):
            p, th, rho = E.air(h, E.TROPIC); q = .5 * 1.225 * (115 * KT) ** 2; v = 115 * KT * math.sqrt(1.225 / rho)
            if (s.e.most(p, th) * 1000 * ETA * .95 - s.drag(w, q, True) * v) / (w * G * v) >= .011: return h
        return 0


def climbs(d, f, e, kg, land):
    """The four slopes of 14 CFR 25.121 at 30 C, in percent above each requirement."""
    R = lambda a, z: [a + (z - a) * i / 6 for i in range(7)]; hot = {**X.HOT, "power": 1.}; g = lambda *a: X.gradient(d, f, *a, hot); to, co = e.takeoff(30), min(e.cont, .97 * e.cont * (E.T(30) / E.T(e.cont_c)) ** E.L[2]); gear = .9 * (d["water_kg"] / X.REF) ** (2 / 3)
    return dict(wheels_down=g(kg, 1.9, [1.1], to, .015, gear), after_takeoff=g(kg, 1.9, R(1.13, 1.6), to, .015, 0) - 2.4, wheels_up=g(kg, 1.5, R(1.18, 1.7), co, 0, 0) - 1.2, go_around=g(land, 2.2 / 1.21, R(1.2, 1.4), to, .02, 0) - 2.1)


def build(run, e, oxygen=OXYGEN, **ch):
    if X.VOL is None: X.volumes(); X.K.HOOK.clear()
    k = LV.k23(run); c = dict(run_kg=run, prop_q=.80, aspect=10.25, wing_loading=165, skin_m2=.15 * k, water=.80, kg=25 * k + oxygen, kw=e.kw, engine_kg=e.kg); c.update(ch); c["cont"] = e.cont / e.kw
    d = X.design(**c); p, b, lam = X.shape(d); f = X.drag(p, b, lam, d); empty = sum(X.weigh(p, b, lam, d).values()) + d["kg"]; ok = lambda w: min(climbs(d, f, e, w, w * d["land"]).values()) >= 0; lo, hi = .5 * run, run
    if ok(run): lo = run
    else:
        for _ in range(12): w = (lo + hi) / 2; lo, hi = (w, hi) if ok(w) else (lo, w)
    return d, f, empty, lo, c


def main():
    rows = []; heights = (3000, 4500, 5400, 6000); show = lambda t: "/".join(str(t[m]["cargo_kg"]) for m in WINDS)
    for run, aspect in ((15000, 10.25), (17000, 10.25), (15000, 12), (17000, 12)):
        for e in ENGINES:
            d, f, empty, limit, c = build(run, e, aspect=aspect); geo = X.evaluate(c); P = Plane(d, f, empty, e); r = dict(engine=e.name, built_for_kg=run, wing_aspect=aspect, span_m=round(d["span_m"], 1), climb_limited_kg=round(limit), empty_kg=round(empty), drag_m2=round(f, 2), prop_m=round(d["prop_m"], 2), trips={h: {n: P.trip(m, h, limit) for n, m in WINDS.items()} for h in heights if h in (3000, 5400, 6000) or e.name in ("PT6A-67F", "CT7-9C", "PW123AF")},
                     one_engine_ceiling_m={"full": P.ceiling(limit), "85% weight": P.ceiling(.85 * limit)}, climb_margin_pct={k: round(v, 2) for k, v in climbs(d, f, e, limit, limit * d["land"]).items()}, water_limit_kg=round(d["water_kg"]), other_checks_missed=[k for k in geo["fails"] if not k.startswith("25.1") and "leaves island" not in k])
            rows.append(r); print(run, aspect, e.name, "limit", round(limit), "empty", round(empty), {h: show(t) for h, t in r["trips"].items()}, "ceiling", r["one_engine_ceiling_m"], r["other_checks_missed"], flush=True)
    extra = {}
    for run in (15000, 17000):
        for e in (ENGINES[0], ENGINES[2], ENGINES[7]):
            d, f, empty, limit, c = build(run, e); P, Q = Plane(d, f, empty, e), Plane(d, f, empty, e, True); k = f"{e.name} {run}"
            extra[k] = dict(rest_one={h: {n: Q.trip(m, h, limit) for n, m in WINDS.items()} for h in (1500, 3000, 4500)}, measured_wind={h: {n: P.trip(WINDS[n], h, limit, home=w)["cargo_kg"] for n, w in MEASURED[h].items()} for h in (3000, 5400, 6000)}); print(k, "rest", {h: show(t) for h, t in extra[k]["rest_one"].items()}, "measured wind", extra[k]["measured_wind"], flush=True)
    sizes = {}
    for e, w, ch in [(ENGINES[2], w, {}) for w in (14000, 14500, 15500, 16000)] + [(ENGINES[6], 18000, {}), (ENGINES[7], 18500, {}), (ENGINES[7], 20000, {}), (ENGINES[0], 14000, {}), (ENGINES[0], 13000, {})]:
        d, f, empty, limit, c = build(w, e, **ch); t = {n: Plane(d, f, empty, e).trip(m, 5400, limit)["cargo_kg"] for n, m in WINDS.items()}; sizes[f"{e.name}, built for {w} kg, wing aspect {d['aspect']}"] = dict(limit_kg=round(limit), empty_kg=round(empty), cargo_kg_5400m=t); print(e.name, w, ch, round(limit), round(empty), t)
    sens = {}
    for name, a in (("CT7-9C", ("low", 1394, 35, 1305, 41, 365.1, .461, .21)), ("CT7-9C", ("high", 1394, 35, 1305, 41, 365.1, .461, .283)), ("PW123AF", ("low", 1775, 35, 1603, 45, 450., .468, .235)), ("PW123AF", ("high", 1775, 35, 1603, 45, 450., .468, .283))):
        d, f, empty, limit, c = build(17000, E.Engine(*a)); sens[f"{name} idle share {a[0]} 17 t"] = {h: Plane(d, f, empty, E.Engine(*a)).trip(WINDS["expected"], h, limit)["cargo_kg"] for h in (3000, 5400)}
    for k in (1., 1.1):
        e = E.Engine("CT7-9C", 1394, 35, 1305, 41, 365.1, .461, E.T700_SHARE, k); d, f, empty, limit, c = build(17000, e, aspect=12); sens[f"CT7-9C, 17 t, aspect 12, installation penalty {k - 1:.0%}"] = {h: Plane(d, f, empty, e).trip(WINDS["expected"], h, limit)["cargo_kg"] for h in (3000, 5400)}
    # The same airframe with AP-018's own fuel formula and standard air, to compare this trip sum with AP-018's
    class Old(E.Engine):
        def fuel(s, kw, p, th): r = 1.225 * p / th; return .9 * X.MI["sfc_at_400kw"] * 400 / (.24 * 626 + .76 * 400) * (.24 * 626 * 1387 / 783 * r / .905 + .76 * kw)
    keep, E.TROPIC = E.TROPIC, 0.; o = Old("AP-018 invented", 1387, 45, 1387, 45, 374.5); d, f, empty, limit, c = build(15000, o, kg=120 * LV.k23(15000) + 0); sens["check: AP-018 fuel, standard air"] = {h: Plane(d, f, empty, o).trip(WINDS["expected"], h, 15000)["cargo_kg"] for h in (3000, 6000)}
    e = ENGINES[2]; d, f, empty, limit, c = build(15000, e); sens["CT7-9C 15 t, standard air"] = {h: Plane(d, f, empty, e).trip(WINDS["expected"], h, limit)["cargo_kg"] for h in (3000, 5400, 6000)}
    # Dash 8-100, 390 nm in still air, 15,355 kg at take-off: 285 US gallons published, about 863 kg. Its drag is not published, so try a range
    for cd in (.026, .029, .032):
        P = Plane(dict(span_m=25.91, prop_m=3.96), cd * 54.35, 0, ENGINES[5]); sens[f"Dash 8-100 fuel in kg at drag coefficient {cd}"] = {h: min(round(15355 - w) for w in (P.leg(15355., 390, kt, h, 0) for kt in range(120, 176, 5)) if w) for h in (6000, 7000)}
    E.TROPIC = keep; print(json.dumps(sens, indent=1)); (HERE / "results/trips.json").write_text(json.dumps(dict(status="estimate, not approved for any use", rows=rows, extra=extra, sizes=sizes, sensitivity=sens), indent=1, default=float) + "\n")


if __name__ == "__main__": main()
