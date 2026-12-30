"""AP-016: mainland Ecuador to the Galapagos with cargo, drop it, and fly back.

    source tools/setup/activate.sh
    python analysis/AP-016_galapagos-benchmark/mission.py          about 20 s, writes results/mission.json

Two versions of the benchmark. MUST: fly 650 nautical miles with cargo and refuel on the islands before returning.
IDEAL: fly 650 nautical miles with cargo, unload, and fly 650 back on the fuel already aboard. Screening only: not for flight planning.
"""
import json, math, multiprocessing, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "AP-013_card-gains"), str(HERE.parent / "AP-010_light-airframe")]
import gains as A
M, K, MI = A.M, A.K, A.MI; CREW = 200; ROUTES = {"Salinas to San Cristobal": 524, "Guayaquil to San Cristobal": 589, "Benchmark": 650}


def burn(a, w, legs, kt, wind):
    """Add the fuel for a list of (nautical miles or None, hours) to the weight w, working backwards from the end. One engine rests in cruise if a['rest'] = 1."""
    v = kt * .5144; q = .5 * MI["air_density"] * v * v; full = MI["full_power_kw"] * a["kw"] / 783; i = MI["idle_share"]; slope = MI["sfc_at_400kw"] * 400 / (i * MI["full_power_kw"] + (1 - i) * 400) * a["sfc"]; idle = 2 * i * full * (1 - a["rest"] / 2)
    for nm, h in legs:
        h = nm / (kt - wind) if nm else h
        for _ in range(20): kw = (q * a["drag"] + (w * 9.81) ** 2 / (q * math.pi * a["span"] ** 2 * a["e"])) * v / (MI["prop_efficiency"] * a["eta"]) / 1000; w += slope * (idle + (1 - i) * kw) * h / 20
    return w


def start_weight(a, nm, cargo, both, kt, wind):
    """Takeoff weight for the trip. Reserves stay full: 10% on every leg, a backup airfield and 45 minutes."""
    leg = nm * (1 + MI["contingency"]); end = a["empty"] + CREW; k = 1 - MI["climb_taxi_share"]; reserve = [(None, MI["hold_hours"]), (a["alt"], 0)]
    if not both: return burn(a, end + cargo, reserve + [(leg, 0)], kt, wind) / k
    return burn(a, burn(a, end, reserve + [(leg, 0)], kt, wind) / k + cargo, [(leg, 0)], kt, wind) / k


def best(a, nm, both, wind=10):
    """Most cargo at the best cruise speed. A negative answer means the trip fails even when empty."""
    out = (-1e9, 0, 0)
    for kt in range(95, 151, 5):
        if a["top"] * 9.81 / (.5 * MI["air_density"] * (kt * .5144) ** 2 * a["area"]) > 1.05: continue            # est: stays well above the stall
        c = A.solve(lambda c: start_weight(a, nm, c, both, kt, wind) < a["top"], -6000, 9000)
        if c > out[0]: out = (c, kt, a["top"] - a["empty"] - CREW - c)
    return dict(cargo_kg=round(out[0]), cruise_kt=out[1], fuel_kg=round(out[2]))


NOW = dict(empty=6200, drag=2.6, span=25., area=61., e=MI["span_efficiency"], sfc=1., rest=0, eta=1., kw=783, alt=100, top=8618)
STEPS = [("Today's slim aircraft", {}), ("Closer backup airfield, 50 nm", dict(alt=50)), ("Smoother skin", dict(drag=2.45, empty=6225)), ("Wing 4 m longer", dict(span=29., empty=6374)), ("One engine rests in cruise", dict(rest=1, eta=.95)), ("GE Catalyst engines", dict(sfc=.90, empty=6454)), ("Lighter structure, likely", dict(empty=6194)), ("Everything at its hopeful value", dict(empty=5950, sfc=.82, drag=2.38, eta=.98, e=.80))]


def grow(w, cautious, better):
    """The same hull and layout made to take off heavier, with wing area and engine power in step (a made-up engine of the right size).
    Two weights: AP-010's own sums, and a cautious rule where each extra kilogram of takeoff weight needs 0.45 kg of aircraft, close to old large flying boats."""
    k = w / 8618; kw = 783 * k; K.ENGINES["made to size"] = (M.engine_kg(kw), kw, kw)
    p = M.params("PROVEN", nose_cut_m=1.10); b0 = K.set_shape(p); base = 1.05 * sum(M.weights(p, b0).values()); d0 = M.drag_area(p, b0)
    p = M.params("PROVEN", nose_cut_m=1.10, takeoff_kg=w, wing_area_m2=61 * k, span_m=math.sqrt(10.25 * 61 * k), engine="made to size"); b = K.set_shape(p); e = 6200 + 1.05 * sum(M.weights(p, b).values()) - base
    if cautious: e = 6200 + .45 * (w - 8618)
    a = {**NOW, "empty": e, "drag": 2.6 + M.drag_area(p, b) - d0, "span": b, "area": 61 * k, "kw": kw, "alt": 50, "top": w}
    if better: a.update(empty=e + 25 + 80 * k, drag=a["drag"] - .15 * k ** .5, sfc=.90)                  # smoother skin and an engine that burns 10% less, as AP-013's likely values
    return dict(takeoff_kg=w, span_m=round(b, 1), engine_kw=round(kw), empty_kg=round(a["empty"]), empty_share=round(a["empty"] / w, 3), drag_m2=round(a["drag"], 2), one_way=best(a, 650, False), there_and_back=best(a, 650, True), there_and_back_524=best(a, 524, True))


# Real aircraft, from data/comparable-aircraft.csv. Drag area and engine size are scaled from ours, so these only show what a real empty weight allows.
REAL = {"Grumman HU-16B Albatross": (10380, 17010, 29.46, 96.15), "Consolidated PBY-5A Catalina": (9485, 16066, 31.7, 130.06), "Canadair CL-415": (13608, 19890, 28.6, 100.33)}

if __name__ == "__main__":
    R = dict(status="estimate, not approved for any use", now={}, steps=[], grow=[], real_weights={})
    for n, nm in ROUTES.items(): R["now"][n] = dict(nm=nm, one_way=best(NOW, nm, False), there_and_back=best(NOW, nm, True), one_way_no_wind=best(NOW, nm, False, 0), there_and_back_no_wind=best(NOW, nm, True, 0)); print(n, R["now"][n])
    a = dict(NOW)
    for n, c in STEPS: a.update(c); R["steps"].append(dict(step=n, empty_kg=a["empty"], one_way=best(a, 650, False), there_and_back=best(a, 650, True), there_and_back_524=best(a, 524, True))); print(R["steps"][-1])
    for goal in (500, 1000): e = A.solve(lambda e: best({**NOW, "empty": e, "alt": 50}, 650, True)["cargo_kg"] > goal, 1000, 6200, 14); R[f"empty_weight_for_{goal}_kg_there_and_back"] = round(e); print(goal, "kg there and back at 8,618 kg needs an empty weight of", round(e))
    with multiprocessing.Pool(3) as pool:
        for cautious in (False, True):
            for better in (False, True):
                rows = pool.starmap(grow, [(w, cautious, better) for w in range(8618, 18600, 900)]); name = ("cautious" if cautious else "our own") + " weights, " + ("better engine and skin" if better else "today's engine and skin"); need = {}
                for trip in ("there_and_back", "there_and_back_524"):
                    for goal in (0, 500, 1000):
                        c = [x[trip]["cargo_kg"] for x in rows]; W = [x["takeoff_kg"] for x in rows]; k = next((i for i in range(1, len(c)) if c[i] >= goal), None); need[f"{trip}, {goal} kg"] = round(W[k - 1] + (goal - c[k - 1]) / (c[k] - c[k - 1]) * (W[k] - W[k - 1])) if k else None
                R["grow"].append(dict(case=name, takeoff_weight_needed_kg=need, rows=rows)); print(name, need); print("    ", rows[3]); print("    ", rows[6])
    for n, (e, w, b, s) in REAL.items(): k = w / 8618; x = {**NOW, "empty": e, "top": w, "span": b, "area": s, "drag": 2.6 * k ** (2 / 3) + (s - 61 * k ** (2 / 3)) * .009, "kw": 783 * k, "alt": 50}; R["real_weights"][n] = dict(drag_m2=round(x["drag"], 2), one_way=best(x, 650, False), there_and_back=best(x, 650, True)); print(n, R["real_weights"][n])
    (HERE / "results/mission.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
