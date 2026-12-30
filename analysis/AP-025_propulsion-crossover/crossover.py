"""AP-025: which power system, with which technology, carries cargo from Ecuador to the Galapagos and back?

    source tools/setup/activate.sh
    python analysis/AP-025_propulsion-crossover/crossover.py --check     seconds: kerosene must repeat AP-022's latest.py
    python analysis/AP-025_propulsion-crossover/crossover.py             writes results/crossover.json
    python analysis/AP-025_propulsion-crossover/crossover.py --thresholds   writes results/thresholds.json: how good each technology must be
    python analysis/AP-025_propulsion-crossover/crossover.py --size      writes results/sizes.json, 10.5 to 20 tonnes

The airframe, weather, climb rules and trip are AP-022's. Only the power system changes. Every technology value is in technology.json
with its kind of evidence. Change a value there and run again. "est" marks our own estimate.
"""
import json, math, multiprocessing, pathlib, sys, time
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-022_generator-2"))
import generate2 as A, latest as L
TR, X, E = A.TR, A.X, A.E; KT, NM, G = TR.KT, TR.NM, TR.G
KEROSENE, HYDROGEN = 43.2, 120.0                                    # MJ/kg, lower heating values
TECH = json.load(open(HERE / "technology.json")); SETS = {k: {n: v["value"] for n, v in s.items()} for k, s in TECH["sets"].items()}
NAMES = dict(kerosene="Kerosene turboprop", h2_turbine="Hydrogen burned in turboprops", h2_reserve="Hydrogen turboprops, kerosene reserve", fc_separate="Fuel cells, one full set per propeller",
             fc_shared="Fuel cells shared by both propellers", fc_battery="Shared fuel cells and a takeoff battery", fc_cold="Shared fuel cells, superconducting motors")
FC = [n for n in NAMES if n.startswith("fc")]
WATER_KW = (1.25 / 1.497) ** 1.5 * 2 * 1394 / 14400                 # shaft kW per kg on water. AP-022: 49.7% spare thrust with 2 x 1,394 kW, 25% wanted; est: thrust grows with power to the 2/3


class Hydrogen(E.Engine):
    """The same turboprop on hydrogen: the same heat per hour, so fewer kilograms."""
    def fuel(s, kw, p, th): return super().fuel(kw, p, th) * s.better * KEROSENE / HYDROGEN


class FuelCell:
    """One propeller's half. kw = motor shaft power. total = net electric kW of all fuel cells."""
    def __init__(s, name, kw, total, shared, t): s.name, s.kw, s.cont, s.cont_c, s.flat, s.kg, s.total, s.shared, s.t = name, kw, kw, 60, 60, 0, total, shared, t; s.shaft = t["chain"] * (1 - t["cooling"])
    def side(s, p): return s.total / 2 * s.shaft * (1 - .25 * (1 - p))      # est: a quarter of the power is lost per unit of pressure drop, for the air compressor
    def most(s, p, th, setting=1.): return min(s.kw, s.side(p)) if setting >= .95 or setting == E.CRUISE else setting * s.side(p)
    def takeoff(s, c): return min(s.kw, s.total * s.shaft * (1 if s.shared else .5) + s.boost)
    boost = 0.
    def fuel(s, kw, p, th):
        el = kw / s.shaft; load = min(1, el / (s.total / 2)); return el / (s.t["fc_eff_full"] + .10 * (1 - load) - (.02 if p < .8 else 0)) / 33.33      # est: +10 points towards low load, -2 at height


class Plane(A.Plane):
    """AP-022's aircraft with a tank whose weight follows the hydrogen loaded."""
    tank_ratio = 0.; reserve = 1.; spare = 0.                       # tank kg per kg of H2; reserve = kerosene kg per kg of H2, 0 tank; spare = H2 never used
    def trip(s, m, h, limit, nm=650, home=None, refuel=False, water=0, water_land=0):
        best = dict(cargo_kg=-9999); legs = nm * (1 + m["extra"]); wind = m["home"]; mixed = s.reserve != 1
        for kt in range(110, 176, 5):
            if limit * G / (.5 * 1.225 * (kt * KT) ** 2 * s.d["area_m2"]) > 1.05: continue
            top = limit; first = s.leg(top, legs, kt, h, m["out"])
            if first is None: continue
            cap = min(s.d["land_kg"], water_land or 1e9)
            for _ in range(2):                                      # hydrogen is light, so little burns off: take off lighter to land within the limit
                if first and first > cap: top -= first - cap + 1; first = s.leg(top, legs, kt, h, m["out"])
            if first is None or first > cap: continue
            def rest(back): r = min(kt, 120); ff, _, v = s.level(back, r, 3000); return ff * (m["alt"] * NM / (v - wind * KT) / 3600 + m["hold"])
            if refuel:                                              # the island can fill the tank: carry one leg and the reserve
                burn = top - first; need = rest(first) * s.reserve; h2 = burn * (1 + s.spare) + (0 if mixed else need); c = first - need - burn * s.spare - h2 * s.tank_ratio - s.empty - TR.CREW; ok = (c, first - c + burn, h2, need)
            else:
                lo, hi, ok = -9000., 9000., None
                for _ in range(15):
                    c = (lo + hi) / 2; back = s.leg(first - c, legs, kt, h, wind)
                    if back is None: lo = c; continue        # too heavy to climb or cruise home: unload more
                    need = rest(back) * s.reserve; burn = (top - first) + (first - c - back); h2 = burn * (1 + s.spare) + (0 if mixed else need)
                    if back - need - burn * s.spare > s.empty + TR.CREW + h2 * s.tank_ratio: lo, ok = c, (c, first - c, h2, need)
                    else: hi = c
                if ok is None: continue
            if water and ok[1] > water: continue
            if ok[0] > best["cargo_kg"]: best = dict(cargo_kg=round(ok[0]), speed_kt_eas=kt, fuel_kg=round(ok[2] + (ok[3] if mixed else 0)), reserve_kg=round(ok[3]), h2_kg=round(ok[2]), tank_kg=round(ok[2] * s.tank_ratio), takeoff_kg=round(top), island_arrival_kg=round(first), island_departure_kg=round(ok[1]))
        return best


BASE = {}
def base(run, eng, weight, aspect=12):
    """Aircraft without its power system: [design, drag area, empty kg, kW]."""
    k = (run, eng.name, weight)
    if k not in BASE:
        A.ready(); A.WHATIF["more_kg"] = 0.; k23 = TR.LV.k23(run); ch = {**L.EXTRA, "kg": 25 * k23 + TR.OXYGEN + 31, "skin_m2": .15 * k23 - .014, "aspect": aspect}
        if weight == "likely": A.WHATIF["more_kg"] = SHIFT
        d, f, empty, limit, _ = TR.build(run, eng, **ch); p, b, lam = X.shape(d); g = X.weigh(p, b, lam, d); A.WHATIF["more_kg"] = 0.; BASE[k] = d, f, empty, limit, g
    return BASE[k]
SHIFT = -.0634                                                      # AP-023's most likely weight as a share of 17,000 kg; set exactly in start()


def start():
    global SHIFT; A.ready(); SHIFT = 0.; e = base(17000, A.named("CT7-9C"), "planning")[2]; SHIFT = (L.W["likely_kg"] + 31 - e) / 17000


def aircraft(arch, t, run=17000, eng=None, weight="planning", h2=None, over=None):
    """The aircraft with one power system, for a given guess of hydrogen in kg. Returns plane, limit, parts."""
    t = {**SETS[t], **(over or {})}; eng = eng or A.named("CT7-9C"); d, f, empty, limit, g = base(run, eng, weight); parts = {}
    if arch == "kerosene": e = E.Engine("k", eng.kw, eng.flat, eng.cont, eng.cont_c, eng.kg); e.__dict__.update(eng.__dict__); e.a, e.b = eng.a * t["turbine_fuel"], eng.b * t["turbine_fuel"]; P = Plane(d, f, empty, e); P.reserve = 1.0000001; return P, limit, parts, f
    f += t["pod_drag"] * (h2 / 210) ** (2 / 3)                      # AP-012: 0.23 m2 for a pod with 210 kg above the wing
    k = run / 17000; parts["wing_without_fuel_relief"] = 100 * k   # est: kerosene in the wing eases its bending; hydrogen above the body does not
    if arch.startswith("h2"):
        e = Hydrogen("h", eng.kw, eng.flat, eng.cont, eng.cont_c, eng.kg); e.__dict__.update(eng.__dict__); e.better = t["turbine_fuel"]; parts["hydrogen_burners"] = .05 * 2 * eng.kg; parts["hydrogen_pumps_pipes"] = 80 * k      # est
        if arch == "h2_turbine": parts["kerosene_system_removed"] = -g["fuel_system"]
    else:
        kw = eng.takeoff(30); one = kw / t["chain"] / (1 - t["cooling"]); water = WATER_KW * d["water_kg"] / t["chain"] / (1 - t["cooling"])
        total = 2 * one if arch == "fc_separate" else max(one, water * t.get("fc_size", 1)); e = FuelCell(arch, kw, total, arch != "fc_separate", t)
        motor, chain_gain = (t["cold_motor"], .03) if arch == "fc_cold" else (t["motor"], 0); e.shaft *= 1 + chain_gain
        heat = total * (1 / t["fc_eff_full"] - 1) * .9                       # kW; est: 10% leaves with the exhaust
        parts.update(turboprops_removed=-2 * eng.kg * 1.0, engine_systems_removed=-.5 * g["propulsion_systems"], kerosene_system_removed=-g["fuel_system"], fuel_cells=total / t["fc"], motors_and_inverters=2 * kw / motor, cables_and_switches=.05 * total, radiators=t["radiator"] * heat / (t["fc_temp_c"] - 30), hydrogen_pipes=60 * k)
        if arch == "fc_battery": gap = max(0, water - total); parts["battery"] = max(gap / t["battery_kw_kg"], gap * 90 / 3600 / (t["battery_wh_kg"] / 1000) / .8)      # 90 s on the water, 20% kept
    d = {**d, "land": t.get("land", d["land"])}; d["land_kg"] = run * d["land"]; P = Plane(d, f, empty + sum(parts.values()), e); P.tank_ratio = (1 - t["tank"]) / t["tank"]; P.spare = .04      # est: 4% boils off, or stays as gas
    if arch == "h2_reserve": P.reserve = HYDROGEN / KEROSENE
    lo, hi = .5 * run, run; ok = lambda w: min(TR.climbs(d, f, e, w, w * d["land"]).values()) >= 0
    if ok(run): lo = run
    else:
        for _ in range(11): w = (lo + hi) / 2; lo, hi = (w, hi) if ok(w) else (lo, w)
    return P, lo, parts, f


SIZES = dict(fc_shared=(1, 1.1, 1.2, 1.3), fc_cold=(1, 1.1, 1.2, 1.3), fc_battery=(.7, .8, .9, .95))      # total fuel cell power / power needed on water


def solve(arch, t, run=17000, eng=None, weight="planning", days=("strict", "expected", "adverse"), where="runway", refuel=False, over=None, nm=650):
    """where: 'runway' or 'water' on the island. The pod's size follows the hydrogen, so repeat until it settles."""
    if arch in SIZES and not (over or {}).get("fc_size"): return max((solve(arch, t, run, eng, weight, days, where, refuel, {**(over or {}), "fc_size": x}, nm) for x in SIZES[arch]), key=lambda r: r["trips"]["expected"]["cargo_kg"])      # try several fuel cell sizes, keep the best
    h2 = (1300 if arch.startswith("h2") else 950) * run / 17000 * (.55 if refuel else 1); out = {}
    for _ in range(1 if arch == "kerosene" else 3):
        P, limit, parts, f = aircraft(arch, t, run, eng, weight, h2, over); lim = dict(water=P.d["water_kg"], water_land=A.WATER_LANDING * run) if where == "water" else {}
        r = P.trip(X.MISSIONS["expected"], A.HEIGHT, limit, nm=nm, refuel=refuel, **lim)
        if r["cargo_kg"] <= -9999: break
        if abs(r["h2_kg"] - h2) < 15: break
        h2 = r["h2_kg"]
    for n in days: out[n] = r if n == "expected" else P.trip(X.MISSIONS[n], A.HEIGHT, limit, nm=nm, refuel=refuel, **lim)
    return dict(system=arch, technology=t, over=over, nm=nm, fc_kw=round(getattr(P.e, "total", 0)), run_kg=run, weight=weight, where=where, refuel=refuel, climb_limited_kg=round(limit), empty_without_tank_kg=round(P.empty), drag_m2=round(f, 2), parts_kg={k: round(v) for k, v in parts.items()}, trips=out)


def job(a): start(); return solve(*a[:2], **a[2])
def threshold(a):
    """Smallest complete-tank share that carries `goal` kg on an expected day. None: not even at 90%."""
    arch, t, goal, over, kw = a; start(); f = lambda x: solve(arch, t, days=("expected",), over={**over, "tank": x}, **kw)["trips"]["expected"]["cargo_kg"]; lo, hi = .12, .90
    if f(hi) < goal: return dict(system=arch, technology=t, goal_kg=goal, over=over, tank_needed=None, **kw)
    for _ in range(6): m = (lo + hi) / 2; lo, hi = (lo, m) if f(m) >= goal else (m, hi)
    return dict(system=arch, technology=t, goal_kg=goal, over=over, tank_needed=round(hi, 2), **kw)


def gain(a):
    """Cargo when one value moves alone. a = system, start set, value name, value from another set or a number."""
    arch, t, k, v = a; start(); v = SETS[v][k] if isinstance(v, str) else v; f = lambda o: solve(arch, t, weight="likely", days=("expected",), over=o)["trips"]["expected"]["cargo_kg"]; b = f({}); return dict(system=arch, start=t, value=k, moved_to=v, cargo_kg=f({k: v}), change_kg=f({k: v}) - b)


def show(r): c = [r["trips"][n]["cargo_kg"] for n in r["trips"]]; x = r["trips"]["expected"]; print(f'{r["technology"]:12s} {r["system"]:12s} {r["weight"]:9s}{r["where"]:7s}{"refuel " if r["refuel"] else ""} {r["run_kg"]} cargo {c} fuel {x.get("fuel_kg")} tank {x.get("tank_kg")} leaves island {x.get("island_departure_kg")} limit {r["climb_limited_kg"]} fc_kw {r["fc_kw"]} drag {r["drag_m2"]}', flush=True)


if __name__ == "__main__":
    t0 = time.time(); start()
    if "--check" in sys.argv:
        old = {r["name"]: r["cargo"] for r in json.load(open(HERE.parent / "AP-022_generator-2/results/latest.json"))["rows"]}
        for w, n in (("planning", "Planning weight, from AP-022"), ("likely", "Most likely, AP-023")): r = solve("kerosene", "today", weight=w); c = [r["trips"][k]["cargo_kg"] for k in ("strict", "expected", "adverse")]; print(w, c, "AP-022 has", old[n]); assert all(abs(a - b) < 4 for a, b in zip(c, old[n]))
        P, limit, _, _ = aircraft("kerosene", "today"); print("cruise shaft kW, both propellers:", [round(2 * P.level(limit * .97, kt, A.HEIGHT)[1]) for kt in (120, 130, 140, 150)]); r = solve("fc_shared", "target_2032"); print(r["parts_kg"]); show(r); sys.exit()
    with multiprocessing.Pool(3) as pool:
        if "--thresholds" in sys.argv:
            rows = []; ker = {(t, w): solve("kerosene", t, weight=w, days=("expected",))["trips"]["expected"]["cargo_kg"] for t in SETS for w in ("planning", "likely")}
            jobs = [(a, "target_2032", g, o, dict(weight=w)) for w in ("planning", "likely") for g in (1000, ker["target_2032", w]) for a, o in [("h2_turbine", {}), ("h2_reserve", {})] + [("fc_shared", dict(fc=x)) for x in (.75, 1., 1.5, 2., 2.5, 3., 4.)]]
            jobs += [("fc_shared", "target_2032", g, dict(fc=x), dict(weight="likely", where="water")) for g in (1000,) for x in (1., 1.5, 2., 3.)]
            for r in pool.imap(threshold, jobs): rows.append(r); print(r, flush=True)
            keys = ("fc", "fc_eff_full", "tank", "motor", "chain", "cooling", "fc_temp_c", "radiator"); moves = [("fc_shared", "target_2032", k, v) for k in keys for v in ("today", "breakthrough")] + [("fc_shared", "target_2032", k, v) for k, v in (("pod_drag", .115), ("pod_drag", .345), ("radiator", 12))] + [("h2_turbine", "target_2032", k, v) for k, v in (("tank", "today"), ("tank", "breakthrough"), ("turbine_fuel", "breakthrough"), ("pod_drag", .115))]
            g = list(pool.imap(gain, moves)); [print(x) for x in g]; (HERE / "results/thresholds.json").write_text(json.dumps(dict(status="estimate, not approved for any use", kerosene_kg={f"{t} {w}": c for (t, w), c in ker.items()}, tank_needed=rows, one_at_a_time=g), indent=1) + "\n"); print("seconds", round(time.time() - t0)); sys.exit()
        if "--size" in sys.argv:
            pick = {10500: "PT6A-67F", 12000: "CT7-9C3", 14000: "CT7-9C3", 15000: "CT7-9C", 16000: "CT7-9C", 17000: "CT7-9C", 18000: "PW119C", 20000: "PW123AF"}
            jobs = [(a, t, dict(run=w, eng=A.named(e), weight=q, days=("expected",))) for w, e in pick.items() for q in ("planning", "likely") for a, t in (("kerosene", "today"), ("kerosene", "target_2032"), ("kerosene", "breakthrough"), ("h2_turbine", "target_2032"), ("fc_shared", "target_2032"), ("h2_turbine", "breakthrough"), ("fc_shared", "breakthrough"), ("fc_cold", "breakthrough"))]
            out = []; [(show(r), out.append(r)) for r in pool.imap(job, jobs)]; (HERE / "results/sizes.json").write_text(json.dumps(dict(status="estimate, not approved for any use", engines=pick, rows=out), indent=1) + "\n")
        else:
            jobs = [(a, t, dict(weight=w)) for t in SETS for a in NAMES for w in ("planning", "likely")] + [(a, t, dict(weight="likely", days=("expected",), **q)) for t in ("target_2032", "breakthrough") for a in ("kerosene", "h2_turbine", "h2_reserve", "fc_shared") for q in (dict(where="water"), dict(refuel=True))]
            out = []; [(show(r), out.append(r)) for r in pool.imap(job, jobs)]; (HERE / "results/crossover.json").write_text(json.dumps(dict(status="estimate, not approved for any use", order=["strict", "expected", "adverse"], rows=out), indent=1) + "\n")
    print("seconds", round(time.time() - t0))
