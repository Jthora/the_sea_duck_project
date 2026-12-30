"""AP-010: one whole aircraft per technology case, from the six airframe members' weights and drag.

    source tools/setup/activate.sh
    python analysis/AP-010_light-airframe/integrate.py            everything, about 2 minutes, writes results/
    python analysis/AP-010_light-airframe/integrate.py --quick    no random draws, 25 s
    python analysis/AP-010_light-airframe/integrate.py --test     checks on real aircraft only, 2 s

Screening only. A PASS means a sum came out right. Nothing here is approved for building or flying.
"""
import csv, json, math, random, statistics as stt, sys
sys.dont_write_bytecode = True
import numpy as np
import members as M
K = M.K; HERE = M.HERE; CFG = M.CFG; CASES = ("PROVEN", "IMPROVED", "RADICAL"); RANGES = (50, 100, 200, 300, 400, 600); MIS = K.A1["mission"]; GOALS = {"a": (500, 200), "b": (1000, 300), "c": (1000, 600)}
LINES = []
def say(t=""): print(t); LINES.append(t)
def flush(name): (HERE / "results" / name).write_text("\n".join(LINES) + "\n"); LINES.clear()


# ------------------------------------------------------------------ cargo, burned forwards from takeoff, for many aircraft at once
def cargo(W, empty, f, b, nm, kw=783, people=200, e=None, eta=None, burn=1., kt=130, wind=None, reserves=(.75, 100, .10), climb=None):
    e, eta, wind, climb = (MIS[k] if v is None else v for v, k in ((e, "span_efficiency"), (eta, "prop_efficiency"), (wind, "headwind_kt"), (climb, "climb_taxi_share")))
    v = kt * .5144; qd = .5 * MIS["air_density"] * v * v; i = MIS["idle_share"]; full = MIS["full_power_kw"]; sl = MIS["sfc_at_400kw"] * 400 / (i * full + (1 - i) * 400) * burn; w = np.asarray(W, float) * (1 - climb); hrs = lambda n: n / (kt - wind)
    for h in (hrs(nm * (1 + reserves[2])), hrs(reserves[1]), reserves[0]):
        for _ in range(30): d = qd * f + (w * 9.81) ** 2 / (qd * math.pi * b * b * e); w = w - 2 * sl * (i * full * kw / 783 + (1 - i) * d * v / eta / 2000) * h / 30
    return w - empty - people


def build(case, **over):
    """Slide the wing, booms and tail along the hull until both sets of part positions leave the most margin, then return everything."""
    best = None
    for cut in np.arange(.5, 1.45, .05):
        p = M.params(case, nose_cut_m=round(float(cut), 2), **over); b = K.set_shape(p); g = M.weights(p, b) if best is None else best[3]; e = sum(g.values()) * (1 + p["growth"]); m = 99
        for which in ("layout", "AP-001"):
            o, lim, _, _ = M.balance(p, g, e, 700, 50, which); v = [c["pct"] for c in o.values()]; m = min(m, min(v) - 12, lim - max(v))
        if best is None or m > best[0]: best = (m, p, b, g)
        else: best = (*best[:3], g)
    _, p, _, g = best; b = K.set_shape(p); g, F, L = M.weights(p, b, detail=True); return p, b, g, F, L, sum(g.values()) * (1 + p["growth"]), M.drag_area(p, b)


def spare(t): return f"{t['least_spare']:.0f}%" if "least_spare" in t else "unknown, no tank data"


def check(case, over=None):
    """AP-005's whole table for one case, with its fixed-layout rows replaced by AP-006's own fit list."""
    p, b, g, F, L, e, f = build(case, **(over or {})); rows, D, notes = K.evaluate(p, 0); K.set_shape(p); keep = []
    o, _, _, _ = M.balance(p, g, e, D["trip_fuel_with_reserves_kg"], 50, "layout"); wx = M.wheel_x(); trk = max(M.track_needed(c, wx) for c in o.values()); cgx = o["cargo in place, trip fuel"]["x"]
    need = {k: float(v) for k, v in M.NEED6.items() if "balance" not in k and "wheel ahead" not in k}; need["step 0.15 to 0.9 m behind the balance point"] = min(8.016 - cgx - .15, cgx + .9 - 8.016); need["wheel ahead of the rear door"] = M.HOLD[1] - wx - .38; bad = [k for k, v in need.items() if v < 0]
    row = lambda area, what, val, tar, ok, mar, tr: keep.append(dict(area=area, check=what, value=val, target=tar, result="PASS" if ok else "MISS" if ok is not None else "UNKNOWN", margin=mar, confidence=tr))
    for r in rows:
        c = r["check"]
        if c.startswith("People, load"): row("Layout", "People, load, wheels and doors fit (AP-006 list)", f"{len(need) - len(bad)} of {len(need)} checks", "all", not bad, "; ".join(bad) or f"tightest {min(need, key=need.get)} {min(need.values()):+.3f} m", "low: member 1's own list, not a 3D model")
        elif c.startswith("Built-in ramp"): row("Layout", "Loose 15 degree ramp, aircraft kneeling", "3.6 m (no ramp built in)", "4.0 m (est)", True, "standing it would be 6.2 m", "low: kneeling legs not drawn")
        elif c.startswith("Tallest load"): row("Layout", "Tallest load through the rear, three Euro pallets in a row", "1.30 m", "1.20 m", True, "+0.10", "low: cover structure not drawn")
        elif c.startswith("Spare degrees"): row("Layout", "Main wheels wide enough not to tip sideways", f"must stand {trk:.1f} m apart; hull is {D['hull']['width_m']:.1f} m wide", "63 deg guide", False, "no leg drawn that reaches it", "medium")
        elif c.startswith("Every loading"): keep.append({**r, "check": "Every loading inside the limits, " + ("this hull's own layout" if "layout" in c else "AP-001's part positions slid with the wing")})
        elif c.startswith("Structure of hull"): keep.append({**r, "margin": "member 3 sized main parts only; joints, fatigue and corrosion not run"})
        else: keep.append(r)
    t26 = K.takeoff({**p, "planing_beam_m": 2.62, "hull_drag_factor": 1.15 * 1.15}, f, b); D.update(track_m=trk, nose_cut_m=p["nose_cut_m"], wheel_x_m=wx, takeoff_member6_rule=dict(least_spare=t26.get("least_spare"), run_m=t26.get("run_m")))
    return p, b, g, F, L, e, f, keep, D


# ------------------------------------------------------------------ random draws
def draws(case, p, b, n=3000, water=300, seed=10):
    U = CFG["uncertainty"]; r = random.Random(seed); W = p["takeoff_kg"]; tri = lambda k: r.triangular(*U[k]); md = U["material_delivery"][case]; s0 = stt.mean(M.M4.DELIVERED); q = {**p, "case": None}; base = M.by_formula(p, b)
    K.set_shape(p); Lm, _ = M.by_loads(p, b, None); c = CFG["cases"][case]; Lc, _ = M.by_loads(p, b, case); Lx, _ = M.by_loads(p, b, case, mats={}); raw, fin, rows, _ = M.drag_build(p, b, case)      # Lx: this case's flaps and gust control, in metal
    one = {k: M.multiplier(case, k, 1.0) for k in ("hull", "wing", "booms", "tail", "nacelles", "floats", "cargo floor, ramp, doors")}; mul = lambda k, s: 1 - (1 - one[k]) * s; g0 = M.weights(p, b); fl = M.floor_kg(None)
    fixed = sum(g0[k] for k in ("gear", "engines", "propellers", "propulsion_systems", "fuel_system", "controls", "instruments", "avionics", "electrical", "salt_protection_paint_sealant", "legs_kneeling_ramps", "drag_fixes", "better_flaps"))
    eq = [(base["furnishings"], M.EQ["furnishings"]), (base["air_and_ice"], M.EQ["air_and_ice"]), (base["hydraulics"], base["hydraulics"] - M.EQ["hydraulics_saving"]), (base["mooring"], M.EQ["mooring"])]; out = []
    for i in range(n):
        s, d, x, gr = r.triangular(*md), tri("equipment_delivery"), r.uniform(*U["structure_mix"]), tri("growth")
        F = sum(base[k] * mul("hull" if k == "body" else k, s) for k in M.STRUCT); L = sum(Lx[k] + (Lc[k] - Lx[k]) * s / s0 for k in M.STRUCT); add = (1 - x) * F + x * L + base["nacelles"] * mul("nacelles", s) + base["floats"] * mul("floats", s) + fl * mul("cargo floor, ramp, doors", s) + fixed + sum(a - (a - z) * d for a, z in eq)
        f = tri("drag_scale") * (raw - (raw - fin) * tri("drag_fix_delivery")) + M.WING_FAIR + tri("hull_shape_drag_m2"); z = r.gauss(0, 1)
        out.append((add, gr, z, f, tri("span_efficiency"), tri("propeller_efficiency_cruise"), tri("fuel_burn_scale"), tri("propeller_quality"), tri("climb_propeller_quality"), tri("clmax_scale"), tri("cl5") + p["cl5"] - 1.26, tri("friction_scaling"), tri("hull_drag_factor")))
    A = np.array(out); sd = U["method_error_share_of_takeoff_weight"]; kw = K.ENGINES[p["engine"]][1]; res = {}
    for tag, k in (("as tested, 8.5 points", sd), ("if a weight method good to 4 points existed", .04)):
        e = (A[:, 0] + k * W * A[:, 2]) * (1 + A[:, 1]); pay = {n_: cargo(W, e, A[:, 3], b, g_[1], kw, e=A[:, 4], eta=A[:, 5], burn=A[:, 6]) for n_, g_ in GOALS.items()}; res[tag] = dict(empty=[round(float(v)) for v in np.percentile(e, (10, 50, 90))], drag=[round(float(v), 2) for v in np.percentile(A[:, 3], (10, 50, 90))], chance={n_: float((pay[n_] >= GOALS[n_][0]).mean()) for n_ in GOALS},
                                                                                                                                                                                                                                                   cargo={n_: [round(float(v)) for v in np.percentile(pay[n_], (10, 50, 90))] for n_ in GOALS})
        if k == sd: P0 = pay
    # Water and climb, at the full weight and at the weight each job really needs. Same draws, fewer of them because each takes 20 ms.
    m = min(water, n); B = A[:m]; ee = (B[:, 0] + sd * W * B[:, 2]) * (1 + B[:, 1]); job = {"full weight": np.full(m, float(W))}
    for n_, g_ in GOALS.items():
        lo, hi = np.full(m, 3500.), np.full(m, float(W))
        for _ in range(16): mid = (lo + hi) / 2; ok = cargo(mid, ee, B[:, 3], b, g_[1], kw, e=B[:, 4], eta=B[:, 5], burn=B[:, 6]) >= g_[0]; lo, hi = np.where(ok, lo, mid), np.where(ok, mid, hi)
        job[n_] = hi
    res["water and climb"] = dict(draws=m)
    for tag, Ws in job.items():
        O = []
        for i, a in enumerate(B): q = {**p, "takeoff_kg": float(Ws[i]), "propeller_quality": a[7], "climb_propeller_quality": a[8], "clmax_takeoff": p["clmax_takeoff"] * a[9], "cl5": a[10], "friction_scaling": a[11], "hull_drag_factor": a[12]}; t = K.takeoff(q, a[3], b); O.append((K.climb_one_engine(q, a[3], b) >= 2, bool(t["lifts_off"]), bool(t["lifts_off"]) and t.get("least_spare", 0) >= 25))
        O = np.array(O); carries = np.ones(m, bool) if tag == "full weight" else P0[tag][:m] >= GOALS[tag][0]; res["water and climb"][tag] = dict(climb=float(O[:, 0].mean()), leaves_water=float(O[:, 1].mean()), spare_25=float(O[:, 2].mean()), all_with_cargo=float((O[:, 0] & O[:, 2] & carries).mean()), all_but_25pct_spare=float((O[:, 0] & O[:, 1] & carries).mean()))
    res["draws"] = n
    return res


# ------------------------------------------------------------------ the aircraft sized to the job: wing, engines, wheels and fuel shrink together
def sized(case, kg, nm, extra_kg=0., extra_m2=0.):
    """Smallest takeoff weight that does the job. Hull and hold keep their size (above 8,618 kg only the water-drag sum uses a wider bottom, because the tank data end there), wing loading is constant, power is the least that climbs at 2.0% on one engine and keeps 25% spare thrust on the water."""
    def at(W):
        lo, hi = 250., 1600.
        for _ in range(9):
            kw = (lo + hi) / 2; K.ENGINES["scaled"] = (M.engine_kg(kw), kw, kw); p = M.params(case, takeoff_kg=W, wing_area_m2=61 * W / 8618, span_m=25 * math.sqrt(W / 8618), engine="scaled", propeller_m=2.69 * math.sqrt(kw / 783), nose_cut_m=.95, planing_beam_m=2.5 * max(1, W / 8618) ** (1 / 3), cargo_kg=kg, range_nm=nm, fuel_capacity_kg=1700 * W / 8618)
            b = K.set_shape(p); f = M.drag_area(p, b) + extra_m2; t = K.takeoff(p, f, b); lo, hi = (lo, kw) if K.climb_one_engine(p, f, b) >= 2 and t["lifts_off"] and t.get("least_spare", 0) >= 25 else (kw, hi)
        K.ENGINES["scaled"] = (M.engine_kg(hi), hi, hi); p.update(propeller_m=2.69 * math.sqrt(hi / 783)); b = K.set_shape(p); f = M.drag_area(p, b) + extra_m2; e = sum(M.weights(p, b).values()) * 1.05 + extra_kg; return float(cargo(W, e, f, b, nm, hi)), e, f, p, hi, b
    lo, hi = 3500., 14000.
    for _ in range(11): m = (lo + hi) / 2; lo, hi = (lo, m) if at(m)[0] >= kg else (m, hi)
    c, e, f, p, kw, b = at(hi); return dict(takeoff_kg=hi, empty_kg=e, drag_m2=f, wing_m2=p["wing_area_m2"], span_m=b, kw_each=kw, fuel_kg=hi - e - 200 - kg, power_found=kw < 1590)


# ------------------------------------------------------------------ from 7,220 kg to the new weight
def waterfall(final):
    G = 1.05; p0 = K.load(); p0["case"] = None; b0 = K.set_shape(p0); g0 = M.by_formula(p0, b0); L0, _ = M.by_loads(p0, b0, None); av = lambda F, L: sum((F[k] + L[k]) / 2 for k in ("wing", "booms", "tail")); body = lambda F, L: (F["body"] + L["body"]) / 2
    pm = M.params(None); pm["nose_cut_m"] = final["PROVEN"]["p"]["nose_cut_m"]; bm = K.set_shape(pm); gm = M.by_formula(pm, bm); Lm, _ = M.by_loads(pm, bm, None); start = sum(g0.values()) * G; rows = [("Start: concept, AP-001 formulas", "start", start)]
    add = lambda n, kind, kg: rows.append((n, kind, kg * G))
    add("Structure averaged with member 3's sums from loads", "corrected", av(g0, L0) + body(g0, L0) - sum(g0[k] for k in M.STRUCT)); add("Slim hull with a stern deck, same metal", "real", body(gm, Lm) - body(g0, L0)); add("Longer legs, kneeling, loose ramps", "real", 50)
    add("Struts, 25 m span, smaller tail", "real", av(gm, Lm) - av(g0, L0)); add("Smaller propellers, one more battery", "real", gm["propellers"] - g0["propellers"] + 23.5)
    add("Bare hold", "real", M.EQ["furnishings"] - g0["furnishings"]); add("No hold heating, no approval for ice", "real", M.EQ["air_and_ice"] - g0["air_and_ice"]); add("No central hydraulics", "real", -M.EQ["hydraulics_saving"])
    add("Built-in ramp replaced by a door, deck and stern cover", "moved", M.floor_kg(None) - g0["cargo_body"]); add("Anchor kit ashore", "moved", M.EQ["mooring"] - g0["mooring"]); prev = None
    for case in CASES:
        g = final[case]["g"]
        if case == "PROVEN": mat = sum(g[k] for k in M.STRUCT) - av(gm, Lm) - body(gm, Lm) + g["nacelles"] - gm["nacelles"] + g["floats"] - gm["floats"] + g["cargo_body"] - M.floor_kg(None); add("Carbon wing, booms, tail, cowls, floats and floor", "real", mat); add("Parts that lower drag", "real", g["drag_fixes"])
        else:
            q = final[prev]["g"]; ks = M.STRUCT + ("nacelles", "floats", "cargo_body"); add({"IMPROVED": "Better carbon, carbon hull above the water, stronger flaps", "RADICAL": "Thinnest carbon everywhere, gust control"}[case], "real", sum(g[k] - q[k] for k in ks) + g["better_flaps"] - q["better_flaps"]); add("More drag-lowering parts", "real", g["drag_fixes"] - q["drag_fixes"])
            if case == "IMPROVED": add("Lighter wheels and wiring", "real", g["gear"] - q["gear"] + g["electrical"] - q["electrical"])
        rows.append((case, "total", final[case]["e"])); prev = case
    return rows


# ------------------------------------------------------------------ checks on real aircraft
def test():
    say("1. STRUCTURE: average of the two methods on the three aircraft with published groups. Neither is blind: F was fitted to them, L was frozen before its details were opened")
    from weights_v1 import calibrate, predict, actuals, HERE as A1H, LB
    fac, _ = calibrate(); inp = json.load(open(A1H / "inputs/calibration.json"))["aircraft"]; act = actuals(); L = {"pby": dict(wing=(2041, 1859), tail=(241, 234), hull=(1349, 1205)), "metro": dict(wing=(350, 620), tail=(93, 169)), "cv600": dict(wing=(1947, 1845), tail=(323, 498))}; ms = []
    for a, parts in L.items():
        g = predict(inp[a], fac)
        for n, (pr, ac) in parts.items(): F = g["body" if n == "hull" else n] / (act[a][n] * LB) - 1; l = pr / ac - 1; ms.append(((F + l) / 2, F, l)); say(f"   {a:7}{n:6} formulas {F:+5.0%}   loads {l:+5.0%}   average {(F + l) / 2:+5.0%}")
    r = lambda i: math.sqrt(sum(m[i] ** 2 for m in ms) / len(ms)); say(f"   typical miss: formulas {r(1):.0%}, loads {r(2):.0%}, average {r(0):.0%}. Mean of the averages {sum(m[0] for m in ms) / len(ms):+.0%} (minus = we predict too light)")
    say("\n2. CARGO SUM: this script against AP-005's own, new aircraft"); M.switch(); p = M.params("PROVEN"); b = K.set_shape(p); f = M.drag_area(p, b); say("   " + ", ".join(f"{nm} nm {float(cargo(8618, 6000, f, b, nm)):.0f} / {K.most_cargo(p, f, b, 6000, nm):.0f} kg" for nm in (200, 300, 600)))
    z = json.load(open(HERE / "inputs/skycourier.json")); say(f"\n3. WHOLE CARGO SUM ON A REAL AIRCRAFT WITH OUR EXACT TAKEOFF WEIGHT: {z['name']}")
    for kt in z["try_kt"]:
        lo, hi = 0., 2500.
        for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if float(cargo(8618, z["empty_kg"], z["drag_m2"], z["span_m"], m, z["kw"], people=z["people_kg"], kt=kt, wind=0, reserves=(.75, 0, 0))) > z["payload_kg"] else (lo, m)
        say(f"   {z['payload_kg']:,} kg at {kt} kt, 45 minutes in reserve: predicted {lo:.0f} nm" + (f", published {z['published_nm']} nm ({100 * (lo / z['published_nm'] - 1):+.0f}%)" if z.get("published_nm") and kt == z["published_kt"] else ""))


# ------------------------------------------------------------------ everything
def main():
    quick = "--quick" in sys.argv; test(); flush("real_aircraft.txt")
    if "--test" in sys.argv: return
    J = dict(status="estimate, not approved for any use"); final = {}; M.switch()
    for case in CASES:
        p, b, g, F, L, e, f, rows, D = check(case); final[case] = dict(p=p, b=b, g=g, F=F, L=L, e=e, f=f, rows=rows, D=D); K.show(rows, D, []); n = lambda r: sum(x["result"] == r for x in rows)
        say(f"{case}: empty {e:,.0f} kg ({100 * e / 8618:.1f}%), drag area {f:.2f} m2. {n('PASS')} pass, {n('MISS')} miss, {n('UNKNOWN')} not run"); [say(f"  {r['result']:8}{r['check']:66}{r['value']:48}target {r['target']}; margin {r['margin'] or '-'}") for r in rows]; say()
    flush("checks.txt")
    say("EMPTY WEIGHT BY GROUP, KG"); names = list(final["PROVEN"]["g"]); p0 = K.load(); p0["case"] = None; b0 = K.set_shape(p0); g0 = M.by_formula(p0, b0); say(f"  {'':34}{'concept':>9}" + "".join(f"{c:>10}" for c in CASES))
    for k in names: say(f"  {k:34}{g0.get(k, 0):9.0f}" + "".join(f"{final[c]['g'][k]:10.0f}" for c in CASES))
    say(f"  {'growth 5%':34}{.05 * sum(g0.values()):9.0f}" + "".join(f"{.05 * sum(final[c]['g'].values()):10.0f}" for c in CASES)); say(f"  {'EMPTY':34}{1.05 * sum(g0.values()):9.0f}" + "".join(f"{final[c]['e']:10.0f}" for c in CASES))
    cor = 1.05 * sum(v[0] for k, v in CFG["corrections_not_spent_kg"].items() if k != "about"); say(f"  if member 5's corrections were also true (-{cor:.0f}){'':22}" + "".join(f"{final[c]['e'] - cor:10.0f}" for c in CASES))
    say("\nSTRUCTURE, TWO WAYS, KG: formulas x member 4's multipliers / member 3's sums from loads / used")
    for c in CASES: say(f"  {c:10}" + "; ".join(f"{k} {final[c]['F'][k]:.0f} / {final[c]['L'][k]:.0f} / {final[c]['g'][k]:.0f}" for k in M.STRUCT) + f"; four groups {sum(final[c]['F'].values()):.0f} / {sum(final[c]['L'].values()):.0f}")
    for c in CASES: z = {m: 1.05 * (sum(final[c]["g"].values()) - sum(final[c]["g"][k] for k in M.STRUCT) + sum(final[c][m].values())) for m in ("F", "L")}; final[c]["two"] = z; say(f"  {c:10} whole aircraft with formulas only {z['F']:.0f} kg, with loads only {z['L']:.0f} kg")
    say("\nDRAG AREA, M2"); p = final["PROVEN"]["p"]; b = K.set_shape(p); a, spread = M.part_list(p, b); P, raw, _ = M.D7.drag(a); say("  bare sum of the new shape, no fixes: " + ", ".join(f"{k} {v:.3f}" for k, v in sorted(P.items(), key=lambda t: -t[1]))); hull = sum(P[k] for k in ("hull", "hull step", "hull chines", "upswept stern", "blunt rear end"))
    say(f"  hull alone: member 2's method {hull:.2f} m2 bare, member 1's NACA fit {M.H6.drag(M.H6.measure([[v * b for v in r] for r in K.C.FORE + K.C.AFT])):.2f}. The stern term may lie between {spread[0]:.2f} and {spread[1]:.2f}; {P['upswept stern']:.2f} used")
    ap5 = json.load(open(M.ROOT / CFG["shape"]["hull_from"]))["drag_area_m2"]; p1 = dict(p); K.HOOK.clear(); p1["drag_area_m2"] = ap5; f5 = K.drag_area(p1, b); M.switch(); say(f"  whole aircraft, no fixes: member 2 {raw:.2f} bare, {1.15 * raw + M.WING_FAIR:.2f} as used, {1.26 * raw + M.WING_FAIR:.2f} scaled by its full miss; member 1 on AP-005's rates {f5:.2f}; member 6's narrow twin boom 2.11, or 2.53 with its 20% shortfall")
    for c in CASES: K.set_shape(final[c]["p"]); rw, fn, rs, _ = M.drag_build(final[c]["p"], b, c); say(f"  {c:10}{final[c]['f']:.2f} m2 used ({fn + M.WING_FAIR:.2f} to {1.26 * fn + M.WING_FAIR:.2f}); fixes save {1.15 * (rw - fn):.2f} m2 for {sum(r['kg'] for r in rs):.0f} kg: " + ", ".join(f"{r['fix']} {1.15 * r['bare_m2']:.3f}" for r in rs if r["case"] == c))
    say("\nCARGO IN KG BY DISTANCE, 8,618 KG, 130 KT, 10 KT HEADWIND, FULL RESERVES (10% extra distance, 100 nm to an alternate, 45 minutes)"); say(f"  {'':32}{'empty':>7}" + "".join(f"{r:>7} nm" for r in RANGES) + f"{'farthest with 500 / 1,000 kg':>32}"); K.set_shape(p0)
    pay = lambda e, f, b: [round(float(cargo(8618, e, f, b, r))) for r in RANGES]; far = lambda e, f, b, kg: max([0] + [r for r in range(0, 2500, 5) if float(cargo(8618, e, f, b, r)) >= kg]); table = []
    for n, e, f, b_ in [("concept, AP-005's 2.10 m2", 1.05 * sum(g0.values()), 2.1, 22.9), ("concept, member 2's 3.23 m2", 1.05 * sum(g0.values()), 3.23, 22.9)] + [(c, final[c]["e"], final[c]["f"], final[c]["b"]) for c in CASES] + [(c + ", formulas only", final[c]["two"]["F"], final[c]["f"], final[c]["b"]) for c in CASES] + [(c + ", loads only", final[c]["two"]["L"], final[c]["f"], final[c]["b"]) for c in CASES] + [("PROVEN with corrections", final["PROVEN"]["e"] - cor, final["PROVEN"]["f"], 25.), ("PROVEN 500 kg heavier", final["PROVEN"]["e"] + 500, final["PROVEN"]["f"], 25.)]:
        v = pay(e, f, b_); table.append(dict(aircraft=n, empty_kg=round(e), drag_m2=round(f, 2), **{f"{r}nm": x for r, x in zip(RANGES, v)}, farthest_500kg_nm=far(e, f, b_, 500), farthest_1000kg_nm=far(e, f, b_, 1000))); say(f"  {n:32}{e:7.0f}" + "".join(f"{x:10,}" for x in v) + f"{table[-1]['farthest_500kg_nm']:20} / {table[-1]['farthest_1000kg_nm']} nm")
    with open(HERE / "results/payload_range.csv", "w", newline="") as h: w = csv.DictWriter(h, table[0], lineterminator="\n"); w.writeheader(); w.writerows(table)
    say("\nTAKEOFF FROM WATER, CLIMB")
    for c in CASES: K.set_shape(final[c]["p"]); t = K.takeoff(final[c]["p"], final[c]["f"], final[c]["b"]); t6 = final[c]["D"]["takeoff_member6_rule"]; say(f"  {c:10} run {t['run_m']:.0f} m in {t['time_s']:.0f} s, least spare thrust {t['least_spare']:.0f}% near {t['least_at_kt']:.0f} kt (member 6's narrow-hull rule: {t6['least_spare']:.0f}%, {t6['run_m'] or float('nan'):.0f} m); one-engine climb {K.climb_one_engine(final[c]['p'], final[c]['f'], final[c]['b']):.1f}%, at member 2's full drag miss {K.climb_one_engine(final[c]['p'], (final[c]['f'] - .05) / 1.15 * 1.26 + .05, final[c]['b']):.1f}%")
    wf = waterfall(final); say("\nFROM 7,220 KG TO THE NEW WEIGHT, KG, growth included"); run = 0
    for n, k, v in wf: run = v if k in ("start", "total") else run + v; say(f"  {n:64}{k:>10}{v:+8.0f}{'' if k in ('start', 'total') else f'{run:9.0f}'}")
    with open(HERE / "results/waterfall.csv", "w", newline="") as h: w = csv.writer(h, lineterminator="\n"); w.writerow(("step", "kind", "kg")); w.writerows((n, k, round(v)) for n, k, v in wf)
    for c in CASES:
        i = [n for n, *_ in wf].index(c); say(f"  up to {c}: " + ", ".join(f"{k} {sum(v for _, q, v in wf[:i] if q == k):+.0f} kg" for k in ("real", "moved", "corrected")))
    say(f"  not spent: member 5's corrections to wheels, propellers, electrics and avionics, {-cor:+.0f} kg"); J["waterfall"] = wf
    say("\nSIZED DOWN (OR UP) TO THE JOB: hull and hold unchanged; wing, engines, wheels and fuel follow the weight"); say(f"  {'':10}{'mission':>22}{'takeoff':>9}{'empty':>8}{'fuel':>7}{'drag m2':>9}{'wing m2':>9}{'span m':>8}{'kW each':>9}"); J["sized"] = {}
    for c in CASES:
        for n, (kg, nm) in GOALS.items(): z = sized(c, kg, nm); J["sized"][f"{c} {n}"] = {k: round(v, 2) for k, v in z.items()}; say(f"  {c:10}{f'{kg:,} kg, {nm} nm':>22}{z['takeoff_kg']:9,.0f}{z['empty_kg']:8,.0f}{z['fuel_kg']:7.0f}{z['drag_m2']:9.2f}{z['wing_m2']:9.1f}{z['span_m']:8.1f}{z['kw_each']:9.0f}{'' if z['power_found'] else '  no engine size passes: do not use this row'}")
    say("\nCHOICES TESTED ON PROVEN: change in empty weight, drag, cargo at 200 / 600 nm, one-engine climb"); q0 = final["PROVEN"]; cut = q0["p"]["nose_cut_m"]
    def one(n, extra=(0, 0), **o):
        p = M.params("PROVEN", **{"nose_cut_m": cut, **o}); b = K.set_shape(p); f = M.drag_area(p, b) + extra[1]; g, F, L = M.weights(p, b, detail=True); rest = sum(g.values()) - sum(g[k] for k in M.STRUCT); e = 1.05 * sum(g.values()) + extra[0]; c = K.climb_one_engine(p, f, b)
        say(f"  {n:58}{e - q0['e']:+6.0f} kg (formulas {1.05 * (rest + sum(F.values())) + extra[0] - q0['two']['F']:+.0f}, loads {1.05 * (rest + sum(L.values())) + extra[0] - q0['two']['L']:+.0f}){f - q0['f']:+6.2f} m2 {float(cargo(8618, e, f, b, 200)) - float(cargo(8618, q0['e'], q0['f'], 25., 200)):+6.0f} / {float(cargo(8618, e, f, b, 600)) - float(cargo(8618, q0['e'], q0['f'], 25., 600)):+6.0f} kg, climb {c:.1f}%, spare thrust {spare(K.takeoff(p, f, b))}")
    one("as built", ); one("no wing struts", braced=False); one("span 22.9 m, struts", span_m=22.9); one("span 22.9 m, no struts", span_m=22.9, braced=False); one("wing 50 m2 (landing speed rises)", wing_area_m2=50.); one("propellers 3.0 m", propeller_m=3.0)
    one("rival: single body, side door (member 6's difference)", (-397, -.39)); one("rival: single body, rear ramp (member 6)", (-276, -.19)); one("twin boom, side door (member 6)", (-120, -.20)); one("one boom instead of two (member 3)", (-75, -.09)); one("keep the 2.24 m military pallet (member 1)", (315, .44)); one("keep heated hold and ice approval (member 5)", (131, 0)); one("keep a built-in ramp (member 5)", (110, 0)); one("water only, wheels left ashore (member 5)", (-420, 0))
    say("\nPREDICTED MEASUREMENT: a 1/10 scale hull floated in still fresh water, weighted to scale, kept from rolling by light side outriggers. Ranges: balance point 0.11 m (4% of chord) out at full size"); p = q0["p"]; b = K.set_shape(p); o, _, _, back = M.balance(p, q0["g"], q0["e"], q0["D"]["trip_fuel_with_reserves_kg"], 50, "layout"); Fl = K.Float(b)
    for n in ("crew only", "cargo in place, trip fuel"):
        c = o[n]; v = []
        for dx in (-.11, 0, .11):
            t = Fl.balance(c["kg"], c["x"] + dx, c["z"]); edge = M.FLOOR + .10 - (t["level"] + (M.TAIL_END - c["x"] - dx) * t["tan"]); v.append((t["deg"], edge, t["level"], t["gm"]))
        say(f"  {n}: {c['kg']:.0f} kg full size = {c['kg'] / 1000:.2f} kg model, balanced {c['x'] / 10:.3f} m from the nose. Rests {v[1][0]:.1f} deg tail-down ({v[0][0]:.1f} to {v[2][0]:.1f}); deck edge {v[1][1] * 100:.0f} mm above the water ({v[2][1] * 100:.0f} to {v[0][1] * 100:.0f}); roll stiffness {v[1][3]:+.2f} m, so without side support it {'stays upright' if v[1][3] > 0 else 'rolls over'}")
        J["float " + n] = v
    if not quick:
        say("\nCHANCES FROM RANDOM DRAWS. They assume each case's technology exists; they do not include the chance that it never does"); J["chance"] = {}
        for c in CASES:
            K.set_shape(final[c]["p"]); r = draws(c, final[c]["p"], final[c]["b"]); J["chance"][c] = r; t = [k for k in r if k.startswith(("as", "if"))]
            for k in t: say(f"  {c:10}{k:46} empty {r[k]['empty'][1]:,} ({r[k]['empty'][0]:,} to {r[k]['empty'][2]:,}) kg, drag {r[k]['drag'][1]} ({r[k]['drag'][0]} to {r[k]['drag'][2]}) m2; chance of " + ", ".join(f"{GOALS[n][0]:,} kg over {GOALS[n][1]} nm {r[k]['chance'][n]:.0%}" for n in GOALS))
            w = r["water and climb"]; v = w["full weight"]; say(f"  {'':10}{'first ' + str(w['draws']) + ' draws, at 8,618 kg':46} climbs at 2% {v['climb']:.0%}, leaves the water {v['leaves_water']:.0%}, keeps 25% spare thrust {v['spare_25']:.0%}")
            say(f"  {'':10}{'same draws, at the weight each job needs':46} cargo, climb and 25% spare thrust together " + ", ".join(f"({n}) {w[n]['all_with_cargo']:.0%}" for n in GOALS) + "; if leaving the water at all is enough " + ", ".join(f"({n}) {w[n]['all_but_25pct_spare']:.0%}" for n in GOALS))
        say(f"  {J['chance']['PROVEN']['draws']:,} draws per case; seed fixed")
    flush("aircraft.txt")
    for c in CASES: z = final[c]; J[c] = dict(params={k: v for k, v in z["p"].items() if k not in ("sources", "about", "hull_stations_m")}, empty_kg=round(z["e"]), drag_m2=round(z["f"], 3), groups_kg={k: round(float(v), 1) for k, v in z["g"].items()}, formulas_kg={k: round(float(v), 1) for k, v in z["F"].items()}, loads_kg={k: round(float(v), 1) for k, v in z["L"].items()}, checks=z["rows"], details=z["D"])
    (HERE / "results/aircraft.json").write_text(json.dumps(J, indent=1, default=float) + "\n")


if __name__ == "__main__": main()
