"""AP-013, second part: exchange rates, the best combination out of all of them, and jobs that need no better aircraft.

    python analysis/AP-013_card-gains/combine.py          about 30 s, writes results/combine.json
"""
import functools, itertools, json
import gains as A
B = A.BASE; new = lambda **k: {**B, **k}; R = dict(status="estimate, not approved for any use")

# 1. What one step of each kind is worth, in kg of extra cargo. A gadget must weigh less than this to help
R["worth_in_kg_of_cargo"] = {f"{nm} nm": {n: round(A.cargo(o, nm) - A.cargo(B, nm), 1) for n, o in {"100 kg less empty weight": new(kg=-100), "10% less fuel burned by the engines": new(sfc=.9), "0.1 m2 less drag area": new(drag=-.1), "1% better propeller": new(eta=1.01), "1 m more span, weight not counted": new(span=26)}.items()} for nm in (200, 300, 600, 1000)}

# 2. Every combination of the options that could go on the first or second aircraft
ENG = [None, "Sister engines (PT6A-65B)", "Bigger ordinary engines (PT6A-67D)", "GE Catalyst engines", "Water injection for takeoff"]
REST = ["Rest one engine, shaft joins both propellers", "Small turbine run by exhaust heat", "Better propeller blades", "Smoother skin, faired step, smooth flow on the wing", "Winglets", "Wing 4 m longer, tips give way in gusts", "Lighter structure", "Closer backup landing places", "One pilot, computer as backup"]
@functools.lru_cache(None)
def limit(power, size, drag, span, hot): return A.hot_weight(new(power=power, size=size, drag=drag, span=span, hot=hot))
def best(i, nm, hot, allowed):
    rows = []
    for e in ENG:
        for k in range(len(allowed) + 1):
            for s in itertools.combinations(allowed, k):
                names = ([e] if e else []) + list(s)
                if "Winglets" in s and "Wing 4 m longer, tips give way in gusts" in s: continue
                o = A.make(names, A.at(i)); rows.append((A.cargo(o, nm, limit(o["power"], o["size"], round(o["drag"], 3), o["span"], o["hot"]) - o["water"] if hot else A.TOP), names))
    rows.sort(key=lambda r: -r[0]); return [dict(cargo_kg=round(c), options=n) for c, n in rows[:3]]
no_struct = [n for n in REST if n not in ("Lighter structure", "One pilot, computer as backup")]
R["best_combinations"] = {f"{lab}, {nm} nm, {day}": best(i, nm, day == "30 C day", no_struct if lab.endswith("structure") else REST) for i, lab in ((0, "cautious"), (1, "likely"), (1, "likely without lighter structure")) for nm in (300, 600) for day in ("normal day", "30 C day") if not (lab.endswith("structure") and nm == 600 and day == "30 C day")}

# 3. Jobs the unchanged aircraft can do
def radius(o, c):
    """Fly out with the cargo, leave it, fly home empty with full reserves, and take on no fuel there."""
    def ok(n): w0 = A.fixed(o); back = A.fuel(o, n, w0); out = A.fuel(o, n, w0 + back + c, False); return w0 + c + back + out < A.TOP
    return A.solve(ok, 0, 2000) if ok(1) else 0
R["jobs"] = {"out and back with no fuel at the far end, nm each way": {f"{c} kg left there": round(radius(B, c)) for c in (300, 500, 1000)}, "water or other load for work within 50 nm of base, kg": round(A.cargo(B, 50)), "hot day, same, kg": round(A.cargo(B, 50, A.hot_weight(B)))}
hot = {pw: round(A.cargo(B, 300, A.hot_weight(new(power=pw / .95)))) for pw in (744, 760, 783, 800)}
R["hot_day_cargo_if_the_engine_still_gives_kw"] = hot
(A.HERE / "results/combine.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); print(json.dumps(R, indent=1))
