"""V-16: predict the CN-235, Saab 340B and Dash 8-300 with version 2 of our generator, before opening the published answers.

    source tools/setup/activate.sh
    python validation/V-16_cn-235/predict.py            under a minute; prints a summary
    python validation/V-16_cn-235/predict.py --write    also writes prediction.json (sealed; do not repeat)

Trips, fuel and climb use generate2.py's own functions. Only the aircraft, the height and the air temperature are ours.
Two choices are predicted side by side:
  climb rule   "now" is version 2 (stopped propeller .06 of its disc, 3% for rudder and lean); "kinder" is V-15's (.012 and 8%)
  propeller    "table" is version 2's efficiency table, made for 130 to 150 knots; "true" runs V-13's method at the real speed
"""
import importlib.util, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "analysis/AP-022_generator-2"))
import numpy as np
import generate2 as G2
def load(name, path): s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
E, TR, G, KT, NM = G2.E, G2.TR, G2.G, .51444, 1852.; D7 = load("drag7", ROOT / "analysis/AP-007_drag/drag.py"); M13 = load("method13", ROOT / "validation/V-13_propeller/method.py")
IN = json.load(open(HERE / "inputs/aircraft.json")); AC = IN["aircraft"]; ENG = {n: E.Engine(n, *a[:6], E.T700_SHARE if a[6] == "T700" else TR.PW) for n, a in IN["engines"].items()}
RULE = {"now": (.06, 1.03), "kinder": (.012, 1.08)}; HEIGHTS = (3000, 4575, 6100, 7620); BLADE = dict(af=100., cli=.5, tip=200., body=1.0)      # est, V-13's ordinary blade at its cruise tip speed


def eta_true(a, h, v, kw, dev=0.):
    p, th, rho = E.air(h, dev); s = math.sqrt(1.4 * 287.05 * th * 288.15); d = a["prop_m"]; n = BLADE["tip"] / math.pi / d; j = v / n / d
    c, _ = M13.ct(4, BLADE["af"], BLADE["cli"], j, kw * 1e3 / (rho * n ** 3 * d ** 5), v / s, BLADE["tip"] / s); return max(.3, j * c * M13.body(BLADE["body"], d, j) / (kw * 1e3 / (rho * n ** 3 * d ** 5)))


class Plane(G2.Plane):
    def __init__(s, a, f, prop="table", rule="now"):
        super().__init__(dict(span_m=a["span_m"], area_m2=a["area_m2"], prop_m=a["prop_m"], land_kg=a["mtow_kg"], run_kg=a["mtow_kg"], prop_q=.8), f, a["empty_kg"], ENG[a["engine"]]); s.a, s.prop, s.rule, s.memo = a, prop, rule, {}
    def drag(s, w, q, one=False): c, k = RULE[s.rule]; return q * (s.f + (c * math.pi * s.a["prop_m"] ** 2 / 4 if one else 0)) * (k if one else 1) + (w * G) ** 2 / (q * math.pi * s.span2 * TR.SPAN_E)
    def level(s, w, kt, h, one=False):
        if s.prop == "table": return super().level(w, kt, h, one)
        p, th, rho = E.air(h, E.TROPIC); q = .5 * 1.225 * (kt * KT) ** 2; v = kt * KT * math.sqrt(1.225 / rho); need = s.drag(w, q) * v / 2000; k = (h, kt)
        if k not in s.memo: g = np.arange(150, 1651, 150); s.memo[k] = (g, [eta_true(s.a, h, v, float(x), E.TROPIC) for x in g])
        e = .82
        for _ in range(4): e = float(np.interp(need / e, *s.memo[k]))
        return 2 * s.e.fuel(need / e, p, th), need / e, v


def drag_from_speed(a):
    """Drag area that makes top level speed match at 95% weight, on a standard day, at the engine's cruise setting."""
    p, th, rho = E.air(a["top_m"], 0); kw = ENG[a["engine"]].most(p, th, E.CRUISE); v = a["top_kt"] * KT; q = .5 * rho * v * v; e = eta_true(a, a["top_m"], v, kw); W = .95 * a["mtow_kg"] * G
    return (2000 * kw * e / v - W * W / (q * math.pi * a["span_m"] ** 2 * TR.SPAN_E)) / q, kw, e


def drags():
    b = 1.15 * D7.drag(IN["cn235_shape"])[1]; out = {}      # 1.15: AP-018's usual allowance for what such sums miss
    for n, a in AC.items():
        s, kw, e = drag_from_speed(a); r = [b, s] if n.startswith("CN") else [.88 * s, 1.12 * s]; out[n] = dict(build_up=round(b, 2) if n.startswith("CN") else None, from_speed=round(s, 2), low=round(min(r), 2), use=round(sum(r) / 2, 2), high=round(max(r), 2), cruise_kw=round(kw), propeller=round(e, 3))      # est: 12% either way where only the speed gives it
    return out


def climb(a, f, engines, rule, dev=0., kg=None, power="cont"):
    """Best rate (ft/min) with wheels and flaps up at sea level, the slope there (%) and the speed (kt). generate2's gradient(), one line longer to allow two engines."""
    e = ENG[a["engine"]]; p, th, rho = E.air(0, dev); kw = e.most(p, th) if power == "cont" else e.takeoff(15 + dev); W = (kg or a["mtow_kg"]) * G; c, k = RULE[rule] if engines == 1 else (0, 1); disc = math.pi * a["prop_m"] ** 2 / 4; vs = math.sqrt(2 * W / (rho * a["area_m2"] * 1.5)); best = (-9e9, 0, 0)
    for i in range(60):
        v = (1.13 + .02 * i) * vs; q = .5 * rho * v * v; s = (G2.thrust(v, kw / .7457, a["prop_m"], .8, rho, engines) - q * (f + c * disc) * k - W * W / (q * math.pi * a["span_m"] ** 2 * .75)) / W; best = max(best, (s * v * 196.85, 100 * s, v / KT))
    return [round(float(x), 2) for x in best]


def ceiling(a, f, rule, kg, dev, margin):
    """Highest pressure height (m) where one engine still climbs at the margin: a share of speed, or ft/min if above 1."""
    E.TROPIC = dev; P = Plane(a, f, "table", rule)
    for h in range(9000, -1, -50):
        p, th, rho = E.air(h, dev)
        for kt in range(100, 171, 5):
            q = .5 * 1.225 * (kt * KT) ** 2; v = kt * KT * math.sqrt(1.225 / rho); up = (P.e.most(p, th) * 1000 * TR.ETA * .95 - P.drag(kg, q, True) * v) / (kg * G)
            if kg * G / (q * a["area_m2"]) < 1.5 / 1.18 ** 2 and up >= (margin * v if margin < 1 else margin / 196.85): return h
    return 0


def reach(a, f, prop, h, dev=0., fixed_kt=None):
    """Still-air range (nm) for each payload and reserve, at the best speed or a fixed true speed, with fuel per hour in mid-cruise."""
    E.TROPIC = dev; P = Plane(a, f, prop); out = {}; rho = E.air(h, dev)[2]; speeds = range(120, 236, 5) if fixed_kt is None else [fixed_kt * math.sqrt(rho / 1.225)]
    for pay in range(0, int(a["max_payload_kg"]) + 1, 500):
        start = min(a["mtow_kg"], a["empty_kg"] + pay + a["fuel_kg"]); dry = a["empty_kg"] + pay
        for kt in speeds:
            if start * G / (.5 * 1.225 * (kt * KT) ** 2 * a["area_m2"]) > .77: continue
            r = P.climb(start * .997, h)
            if not r: continue
            w, x, _ = r; p, th, _ = E.air(h, dev); track = []; ok = True
            while w > dry:
                ff, kw, v = P.level(w, kt, h)
                if kw > 1.001 * P.e.most(p, th, E.CRUISE) and fixed_kt is None: ok = False; break
                end, xd, _ = P.descend(w, kt, h); track.append((end, x + xd, ff, v)); w -= 60; x += 60 / ff * 3600 * v
            if not ok or len(track) < 2: continue
            t = np.array(track)[::-1]; ff, _, v = P.level(dry * 1.03, 120, 3000)
            for name, hold, alt in (("none", 0, 0), ("45 min", .75, 0), ("45 min and 100 nm", .75, 100)):
                need = dry + ff * (hold + alt * NM / v / 3600)
                if need > t[-1, 0]: continue
                d = float(np.interp(need, t[:, 0], t[:, 1])) / NM; mid = .5 * (t[-1, 0] + need); k = f"{pay} kg, {name}"
                if k not in out or d > out[k][0]: out[k] = [round(d), round(float(np.interp(mid, t[:, 0], t[:, 3])) / KT), round(float(np.interp(mid, t[:, 0], t[:, 2])))]
    return out


def flow(a, f, prop, h, ktas, kg, dev=0.):
    E.TROPIC = dev; rho = E.air(h, dev)[2]; r = Plane(a, f, prop).level(kg, ktas * math.sqrt(rho / 1.225), h); return round(r[0]), round(r[1])


def main():
    D = drags(); out = dict(drag_m2=D, aircraft={})
    for n, a in AC.items():
        r = out["aircraft"][n] = {}; W = a["mtow_kg"]
        for lab in ("use", "low", "high"):
            f = D[n][lab]; t = r[lab] = dict(two_engines={f"ISA+{d}": climb(a, f, 2, "now", d) for d in (0, 10, 20)}, one_engine={}, one_engine_ceiling_m={}, range={})
            for rule in RULE:
                for power in ("cont", "takeoff"): t["one_engine"][f"{rule}, {power}"] = climb(a, f, 1, rule, 0., None, power)
                for share in (1, .97, .95, .90): t["one_engine_ceiling_m"].update({f"{rule}, {share:.0%} weight, ISA+{d}, {m}": ceiling(a, f, rule, share * W, d, v) for d in (0, 10) for m, v in (("net 1.1%", .011), ("100 ft/min", 100), ("50 ft/min", 50))})
            for prop in (("table", "true") if lab == "use" else ("table",)):
                for h in HEIGHTS: t["range"][f"{prop}, {h} m, best speed"] = reach(a, f, prop, h)
                t["range"][f"{prop}, 6100 m, top speed"] = reach(a, f, prop, 6100, 0., .96 * a["top_kt"])      # est: about 4% slower at this height than at 15,000 ft
            t["fuel_kg_h_and_kw"] = {f"{prop}, {h} m, {kt} kt true, {s:.0%} weight": flow(a, f, prop, h, kt, s * W) for prop in ("table", "true") for h in HEIGHTS for kt in (180, 200, 220, 240, a["top_kt"]) for s in (.95, .85)}
        u = r["use"]; print(n, {k: v and float(v) for k, v in D[n].items()}); print("   two engines", u["two_engines"]["ISA+0"], "one", u["one_engine"]); print("   ceilings", {k: v for k, v in u["one_engine_ceiling_m"].items() if "ISA+0" in k and ("95" in k or "100% w" in k)})
        for k in ("table, 6100 m, best speed", "true, 6100 m, best speed"): print("  ", k, {p: v for p, v in u["range"][k].items() if "45 min" in p and "and" not in p})
    if "--write" in sys.argv:
        t = HERE / "prediction.json"
        if t.exists(): sys.exit("prediction.json is sealed already")
        t.write_text(json.dumps(out, indent=1, default=float) + "\n"); print("written")


if __name__ == "__main__": main()
