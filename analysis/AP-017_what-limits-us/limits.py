"""AP-017: which rules and choices stop the benchmark trip, and what does each one cost?

    source tools/setup/activate.sh
    python analysis/AP-017_what-limits-us/limits.py          writes results/limits.json

The trip: 650 nautical miles out with cargo, unload, 650 back without refuelling. "Load" is cargo plus 200 kg of people.
Trip rules: STRICT is what AP-016 used. SENSIBLE uses the average wind measured over San Cristobal. EASY copies the outside Albatross estimate.
Screening only: not for flight planning.
"""
import json, math, multiprocessing, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-016_galapagos-benchmark"))
import mission as X
MI, NOW, CREW, M = X.MI, X.NOW, X.CREW, X.M; AIR, FULL = MI["air_density"], MI["full_power_kw"]
# extra fuel share, backup airfield nm, waiting hours, wind out, wind home (knots, + is against us)
STRICT = dict(extra=.10, alt=100, hold=.75, out=10, home=10); SENSIBLE = dict(extra=.05, alt=50, hold=.75, out=0, home=8); EASY = dict(extra=0., alt=0, hold=.75, out=0, home=0)
RULES = {"strict": STRICT, "sensible": SENSIBLE, "easy": EASY}


def load(a, r, nm=650):
    """Best load in kg over cruise speeds. a['air'] is the air density in cruise; engine power falls in step with it (estimate)."""
    a = dict(a); MI["air_density"] = a.pop("air", AIR); MI["full_power_kw"] = FULL * MI["air_density"] / AIR; k = 1 - MI["climb_taxi_share"] - (.003 if MI["air_density"] < AIR else 0); leg = nm * (1 + r["extra"]); out = (-1e9, 0, 0)
    engines = 1 if a["rest"] else 2; most = engines * MI["full_power_kw"] * a["kw"] / 783
    for kt in range(95, 176, 5):
        v = kt * .5144; q = .5 * MI["air_density"] * v * v
        if a["top"] * 9.81 / (q * a["area"]) > 1.05: continue
        kw = (q * a["drag"] + (a["top"] * 9.81) ** 2 / (q * math.pi * a["span"] ** 2 * a["e"])) * v / (MI["prop_efficiency"] * a["eta"]) / 1000
        if kw > .95 * most: continue                                                            # the engines cannot hold this speed when full
        end = X.burn(a, a["empty"] + CREW, [(None, r["hold"])] + ([(r["alt"], 0)] if r["alt"] else []) + [(leg, 0)], kt, r["home"]) / k
        c = X.A.solve(lambda c: X.burn(a, end + c, [(leg, 0)], kt, r["out"]) / k < a["top"], -6000, 9000)
        if c > out[0]: out = (c, kt, a["top"] - a["empty"] - CREW - c)
    MI.update(air_density=AIR, full_power_kw=FULL); return dict(load_kg=round(out[0] + CREW), cruise_kt=out[1], fuel_kg=round(out[2]))


def one_engine_kt(a, w):
    """Fastest level speed at 3,000 m on one engine at weight w. 108 knots reaches land within 180 minutes from the middle of 650 nm."""
    best = 0
    for kt in range(80, 180):
        v = kt * .5144; q = .5 * AIR * v * v; kw = (q * (a["drag"] * 1.12) + (w * 9.81) ** 2 / (q * math.pi * a["span"] ** 2 * a["e"])) * v / MI["prop_efficiency"] / 1000   # est: 12% more drag from the stopped propeller and rudder
        if kw <= FULL * a["kw"] / 783: best = kt
    return best


def engines(kw): return 2 * 1.05 * (M.engine_kg(kw) - M.engine_kg(783))


ALONE = [  # kind, limit, change to the aircraft, change to the trip rules
 ("our choice", "Two booms and a rear door, not one body with a side door", dict(empty=6200 - 460), {}),
 ("our choice", "Wheels as well as a hull", dict(empty=6200 - 400), {}),
 ("our choice", "Metal hull and today's materials, not 2032 materials", dict(empty=6200 - 370), {}),
 ("our choice", "Both engines on all the way, not one resting", dict(rest=1, eta=.95), {}),
 ("our choice", "Older engine design, not one that burns 10% less", dict(sfc=.9, empty=6280), {}),
 ("our choice", "Cruise at 3,000 m, not 6,000 m with crew oxygen", dict(air=.660, empty=6215), {}),
 ("our choice", "Engines sized for a hot day with one stopped: 783 kW, not 630 kW", dict(kw=630, empty=6200 + engines(630)), {}),
 ("our choice", "Today's skin, not a smoother one", dict(drag=2.45, empty=6225), {}),
 ("our choice", "25 m wing, not 29 m", dict(span=29., empty=6349), {}),
 ("our caution", "10% extra fuel, not 5%", {}, dict(extra=.05)),
 ("our caution", "Backup airfield 100 nm away, not 50", {}, dict(alt=50)),
 ("our caution", "10-knot headwind both ways, not the measured average", {}, dict(out=0, home=8)),
 ("our caution", "5% added for weight growth", dict(empty=6200 - 295), {}),
 ("our caution", "15% added to drag", dict(drag=2.6 / 1.15), {}),
 ("unknown", "Empty weight at the light end of our range", dict(empty=5550), {}),
 ("unknown", "Empty weight at the heavy end of our range", dict(empty=6850), {})]


def alone(j): return dict(kind=j[0], limit=j[1], load_kg=load({**NOW, **j[2]}, {**STRICT, **j[3]})["load_kg"])


def bigger(j):
    """AP-016's larger aircraft. Weights: 'cautious' adds 0.45 kg of aircraft per kg of takeoff weight, 'own' uses AP-010's sums. Kit: what else is lifted."""
    w, weights, kit = j; k = w / 8618; r = X.grow(w, weights == "cautious", False); kw = r["engine_kw"]; a = {**NOW, "empty": r["empty_kg"], "drag": r["drag_m2"], "span": r["span_m"], "area": 61 * k, "kw": kw, "top": w}
    if kit != "today": n = .82 * kw; a.update(kw=n, sfc=.9, drag=a["drag"] - .15 * k ** .5, empty=a["empty"] + 25 + 80 * k + 2.1 * (M.engine_kg(n) - M.engine_kg(kw)))      # new engines, 18% smaller, and a smoother skin
    if kit == "pushed": a.update(empty=a["empty"] - 370 * k, air=.660, )                                 # 2032 materials (saving grows with size, est) and 6,000 m
    return dict(takeoff_kg=w, weights=weights, kit=kit, empty_kg=round(a["empty"]), empty_share=round(a["empty"] / w, 3), span_m=a["span"], engine_kw=round(a["kw"]), drag_m2=round(a["drag"], 2), one_engine_kt=one_engine_kt(a, .85 * w), guayaquil_589_nm=load(a, SENSIBLE, 589), **{n: load(a, q) for n, q in RULES.items()})


def small(j):
    n, a = j; return dict(case=n, **{r: load(a, q) for r, q in RULES.items()})


if __name__ == "__main__":
    P = multiprocessing.Pool(3); R = dict(status="estimate, not approved for any use", one_engine_kt_today=one_engine_kt(NOW, .85 * 8618))
    R["albatross_empty_share"] = small(("8,618 kg with the Albatross's empty share, 61%", {**NOW, "empty": .61 * 8618}))
    R["today"] = small(("today", NOW)); z = R["today"]["strict"]["load_kg"]; print(R["today"])
    R["alone"] = P.map(alone, ALONE)
    for r in R["alone"]: r["gain_kg"] = r["load_kg"] - z; print(f"{r['kind']:12} {r['gain_kg']:6} {r['limit']}")
    keep = {**NOW, "empty": 6200 - 370 + 80 + 25 + 15 + engines(630), "drag": 2.45, "sfc": .9, "kw": 630, "air": .660}; bare = {**keep, "empty": keep["empty"] - 460 - 400}
    R["small"] = P.map(small, [("8,618 kg, keeps booms, rear door and wheels, everything else lifted", keep), ("8,618 kg, one engine rests at 3,000 m", {**keep, "kw": 783, "empty": keep["empty"] - engines(630), "air": AIR, "rest": 1, "eta": .95}), ("8,618 kg, one body, water only, everything lifted", bare)])
    for r in R["small"]: print(r)
    # Albatross: published weights. est: turboprops save 600 to 900 kg; 1,270 kW engines; drag 4.1 m2 scaled from ours, or 3.0 m2 with the Catalina's published 0.0309.
    alb = {**NOW, "top": 17010, "span": 29.46, "area": 96.15, "kw": 1270}
    R["albatross"] = P.map(small, [("600 kg lighter, 4.1 m2", {**alb, "empty": 9780, "drag": 4.09}), ("900 kg lighter, 3.0 m2", {**alb, "empty": 9480, "drag": 2.97}), ("check: AP-016 inputs", {**alb, "empty": 10380, "drag": 4.09, "kw": 1545})])
    for r in R["albatross"]: print("Albatross", r)
    print("AP-016 check, should be 737:", load({**alb, "empty": 10380, "drag": 4.09, "kw": 1545}, {**STRICT, "alt": 50}))
    R["bigger"] = P.map(bigger, [(w, c, t) for t in ("today", "better", "pushed") for c in ("cautious", "own") for w in (10500, 12000, 13500, 15000, 17000)], chunksize=1)
    for r in R["bigger"]: print({k: (v["load_kg"] if isinstance(v, dict) else v) for k, v in r.items()}, r["sensible"]["cruise_kt"], r["sensible"]["fuel_kg"])
    (HERE / "results/limits.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
