"""AP-027: would a turboprop that recovers its exhaust heat carry more cargo to the Galapagos and back?

    source tools/setup/activate.sh
    python analysis/AP-027_heat-saving-turboprop/recup.py      about half a minute; writes results/recup.json and results/weight.png

Engine sums from validation/V-18, airframe and trip from AP-022 through AP-025. "est" marks our own estimate.
"""
import json, math, multiprocessing, pathlib, sys, time
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path[:0] = [str(ROOT / "analysis/AP-025_propulsion-crossover"), str(ROOT / "validation/V-18_heat-saving-turboprop")]
import crossover as C
from cycle import engine
A, TR, X, E = C.A, C.TR, C.X, C.E; CT7 = A.named("CT7-9C")
p, th, _ = E.air(A.HEIGHT, E.TROPIC); CRUISE = dict(t0=288.15 * th, ram=1.048, inlet=.995, bleed=.02)      # 5,400 m, warm tropical air, 85 m/s
SEA = dict(t0=288.15)
# "today": turbines as in NASA's reference engine; compressor quality set so that a 17:1 engine burns the CT7-9C's published 0.461 lb/hp-h at takeoff (CALIBRATE below)
# "better": NASA's year-2000 engine with uncooled ceramic turbines. exit: corrected airflow leaving the compressor, kg/s, at which comp holds
PARTS = {"today": dict(comp=.825, exit=.48, ggt=.862, pt=.885, cruise=1422, takeoff=1500, cool=(.0416, .0313, .0092, .0092)), "better": dict(comp=.894, exit=.28, ggt=.899, pt=.919, cruise=1644, takeoff=1722, cool=(.01, .01, 0, 0))}
T, B = PARTS["today"], PARTS["better"]
PARTS.update({"hotter, more cooling air": {**T, "cruise": B["cruise"], "takeoff": B["takeoff"], "cool": (.08, .06, .02, .02)}, "hotter, uncooled": {**T, "cruise": B["cruise"], "takeoff": B["takeoff"], "cool": B["cool"]},
              "better compressor": {**T, "comp": B["comp"], "exit": B["exit"]}, "better turbine shapes": {**T, "ggt": B["ggt"], "pt": B["pt"]}, "compressor and turbine shapes": {**T, "comp": B["comp"], "exit": B["exit"], "ggt": B["ggt"], "pt": B["pt"]}})      # cooling air for the hot cooled turbine: est
STEPS = [k for k in PARTS if k not in ("today", "better")]
def point(parts, pr, eff, at, t, air):
    """Losses grow as the last compressor blades shrink: loss x (reference exit flow / exit flow)^0.2 (est)."""
    q = PARTS[parts]; t3 = at["t0"] * at.get("ram", 1.) ** .286 * pr ** (.286 / q["comp"]); small = air * math.sqrt(t3 / 288.15) / pr; comp = 1 - (1 - q["comp"]) * (q["exit"] / small) ** .2
    cool = q["cool"] if not eff else (*q["cool"][:2], 0, 0)       # with an exchanger the low pressure ratio needs one turbine stage, as in NASA's study
    return engine(pr, q[t], comp, q["ggt"], q["pt"], eff=eff, air_loss=.02 if eff else 0, gas_loss=.05 if eff else 0, cool=cool, **at)
LOW = {.6: 13.3, .7: 18.5, .75: 22.5, .8: 28.}                       # kg of exchanger per kg/s of airflow, NASA CR-145112 (1976) figure 4-3
HIGH = {k: v * (281 / 3.76) / 28. for k, v in LOW.items()}           # the 1986 detailed design weighs 281 lb at 3.76 lb/s and 80%. Other values scaled, est


def design(parts, eff, prs=range(8, 41)):
    """Best pressure ratio in cruise (steps of 0.5), then airflow from takeoff power on a 35 C day. eff 0: no exchanger."""
    air = 5.; hot = dict(t0=308.15)
    for _ in range(4):
        pr = min((point(parts, x / 2, eff, CRUISE, "cruise", air)["sfc"], x / 2) for x in prs)[1]; air = CT7.kw / point(parts, pr * .97, eff, hot, "takeoff", air)["kw_per_kg_s"]
    c = point(parts, pr, eff, CRUISE, "cruise", air); return dict(pr=pr, sfc_cruise=c["sfc"], air_kg_s=air, exhaust_k=c["t5"], compressor_k=c["t3"], burner_in_k=c["t_in"])


def fly(kind, ratio, more_kg, more_m2, weight="likely", nm=650, days=("expected",)):
    """kind: kerosene or h2_turbine. ratio: fuel against the CT7. more_kg and more_m2: both engines together."""
    over = dict(turbine_fuel=ratio); h2 = 1300.
    if kind != "kerosene": T = json.load(open(ROOT / "analysis/AP-026_breakthrough-sea-duck/results/variants.json"))["tank"]; over.update(tank=float(T["tank"]), pod_drag=float(T["pod_drag"]))
    for _ in range(1 if kind == "kerosene" else 3):
        P, limit, parts, f = C.aircraft(kind, "today" if kind == "kerosene" else "breakthrough", weight=weight, h2=h2, over=over); P.f = f + more_m2; P.empty += more_kg; d = C.base(17000, CT7, weight)[0]; d = {**d, "land_kg": 17000 * d["land"]}; lo, hi = 8500., 17000.; ok = lambda w: min(TR.climbs(d, P.f, P.e, w, w * d["land"]).values()) >= 0
        if ok(hi): lo = hi
        for _ in range(11): w = (lo + hi) / 2; lo, hi = (w, hi) if ok(w) else (lo, w)
        r = P.trip(X.MISSIONS["expected"], A.HEIGHT, lo, nm=nm)
        if kind != "kerosene": h2 = r["h2_kg"]
    return {n: (r if n == "expected" else P.trip(X.MISSIONS[n], A.HEIGHT, lo, nm=nm)) for n in days}


def job(a): k, args, kw = a; C.start(); return k, fly(*args, **kw)


if __name__ == "__main__":
    t0 = time.time(); C.start(); cal = point("today", 17, 0, SEA, "takeoff", 5.3); now_e = design("today", 0, [34]); base = now_e["sfc_cruise"]; plain = design("better", 0, range(20, 51))
    print("CT7-class engine: takeoff", round(cal["sfc"] * 1.644, 3), "lb/hp-h, published 0.461; cruise", round(base, 3), "kg/kWh, AP-021", round(CT7.fuel(793, p, th) / 793 / E.INSTALLED, 3), "before its 5% installation loss"); print("better parts, no exchanger:", {a: round(b, 3) for a, b in plain.items()}, "saves", round(1 - plain["sfc_cruise"] / base, 3))
    D = {(q, e): design(q, e) for q in ("today", "better") for e in (.6, .7, .75, .8)}
    for k, d in D.items(): d.update(saving=1 - d["sfc_cruise"] / base, low_kg=2 * LOW[k[1]] * d["air_kg_s"], high_kg=2 * HIGH[k[1]] * d["air_kg_s"]); print(k, {a: round(b, 3) for a, b in d.items()})
    ONE = {k: {e: design(k, e, range(20, 51) if not e else range(8, 41)) for e in (0, .7)} for k in STEPS}; fixed = design("better", 0, [34])
    DRAG = .06; jobs = [(f"{k}, {'with' if e else 'no'} exchanger", ("kerosene", d["sfc_cruise"] / base, LOW[.7] * 2 * d["air_kg_s"] if e else 0, DRAG if e else 0), {}) for k, v in ONE.items() for e, d in v.items()] + [("better parts at 17:1, no exchanger", ("kerosene", fixed["sfc_cruise"] / base, 0, 0), {}),("kerosene now", ("kerosene", 1., 0, 0), {}), ("kerosene now, planning", ("kerosene", 1., 0, 0), dict(weight="planning"))]      # DRAG: fatter engine housings, both, m2 (est; tried from 0 to 0.15)
    for (q, e), d in D.items():
        for w in ("low", "high"): jobs.append((f"{q} {e} {w}", ("kerosene", 1 - d["saving"], d[w + "_kg"], DRAG), {}))
    pick, new = D["today", .7], D["better", .75]
    for m in range(0, 1001, 200): jobs += [(f"line today {m}", ("kerosene", 1 - pick["saving"], m, DRAG), {}), (f"line better {m}", ("kerosene", 1 - new["saving"], m, DRAG), {})]
    mid = lambda d: (d["low_kg"] + d["high_kg"]) / 2
    for n, d in (("today", pick), ("better", new)): jobs += [(f"{n} days", ("kerosene", 1 - d["saving"], mid(d), DRAG), dict(days=("strict", "expected", "adverse"))), (f"{n} planning", ("kerosene", 1 - d["saving"], mid(d), DRAG), dict(weight="planning"))] + [(f"{n} {nm} nm", ("kerosene", 1 - d["saving"], mid(d), DRAG), dict(nm=nm)) for nm in (300, 1000)] + [(f"{n} drag {x}", ("kerosene", 1 - d["saving"], mid(d), x), {}) for x in (0, .15)]
    jobs += [(f"plain {nm} nm", ("kerosene", 1., 0, 0), dict(nm=nm)) for nm in (300, 1000)] + [("better parts without exchanger", ("kerosene", plain["sfc_cruise"] / base, 0, 0), {}), ("hydrogen, no exchanger", ("h2_turbine", 1., 0, 0), {}), ("hydrogen, today's parts", ("h2_turbine", 1 - pick["saving"], mid(pick), DRAG), {}), ("hydrogen, better parts", ("h2_turbine", 1 - new["saving"], mid(new), DRAG), {})]
    with multiprocessing.Pool(3) as pool: R = dict(pool.imap(job, jobs))
    c = {k: {n: x["cargo_kg"] for n, x in r.items()} for k, r in R.items()}; now = c["kerosene now"]["expected"]
    for k, v in c.items(): print(f"{k:34s} {v}  {v['expected'] - now:+d}")
    line = lambda n: [(m, c[f"line {n} {m}"]["expected"]) for m in range(0, 1001, 200)]
    plain_kg = {"today": now, "better": c["better parts without exchanger"]["expected"]}
    def even(n): L, w = line(n), plain_kg[n]; return next((a + (b - a) * (y - w) / (y - z) for (a, y), (b, z) in zip(L, L[1:]) if y >= w > z), None)
    be = {n: even(n) for n in ("today", "better")}; per = {n: be[n] and be[n] / 2 / d["air_kg_s"] for n, d in (("today", pick), ("better", new))}; print("break-even, kg for both engines:", be, "kg per kg/s:", per)
    json.dump(dict(status="estimate, not approved for any use", saving_without_exchanger=1 - plain["sfc_cruise"] / base, today_engine=now_e, better_without_exchanger=plain, designs={f"{q}, {e}": d for (q, e), d in D.items()}, cargo=c, fuel_kg={k: r["expected"]["fuel_kg"] for k, r in R.items()}, one_part_at_a_time={k: {("exchanger" if e else "plain"): dict(saving=1 - d["sfc_cruise"] / base, pr=d["pr"], exhaust_k=d["exhaust_k"]) for e, d in v.items()} for k, v in ONE.items()}, break_even_kg_both=be, break_even_kg_per_kg_s=per), open(HERE / "results/recup.json", "w"), indent=1)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    INK, GREY = "#191919", "#666666"; plt.rcParams.update({"font.family": "sans-serif", "font.size": 11, "text.color": INK}); f, a = plt.subplots(figsize=(8.4, 5), dpi=150)
    for n, col, d, lab in (("today", "#257de0", pick, "Today's engine parts, 70% heat recovery"), ("better", "#f47230", new, "Better engine parts, 75% heat recovery")):
        x, y = zip(*line(n)); a.plot(x, y, color=col, lw=2, label=lab); lo, hi = d["low_kg"], d["high_kg"]; g = lambda m: next(y0 + (y1 - y0) * (m - m0) / (m1 - m0) for (m0, y0), (m1, y1) in zip(line(n), line(n)[1:]) if m0 <= m <= m1); a.plot([lo, min(hi, 1000)], [g(lo), g(min(hi, 1000))], color=col, lw=9, alpha=.3, solid_capstyle="round"); a.plot([lo, min(hi, 1000)], [g(lo), g(min(hi, 1000))], "o", color=col, ms=7, mec="white", mew=1.5)
    for y, t in ((now, f"Today's engine, no exchanger: {now:,} kg"), (plain_kg["better"], f"Better parts, no exchanger: {plain_kg['better']:,} kg")): a.axhline(y, color="#999999", lw=1.2, ls=(0, (4, 3))); a.text(992, y + 22, t, color=GREY, fontsize=9.5, ha="right"); a.set(xlim=(0, 1000), xlabel="Added weight of both heat exchangers, kg", ylabel="Cargo, kg"); a.grid(color="#ececec", lw=.8); a.set_axisbelow(True); a.tick_params(colors=GREY, length=0)
    for s in ("top", "right", "left"): a.spines[s].set_visible(False)
    a.spines["bottom"].set_color("#cccccc"); a.xaxis.label.set_color(GREY); a.yaxis.label.set_color(GREY); a.set_ylim(1500, 3850); a.legend(frameon=False, loc="upper right", fontsize=9.5)
    f.suptitle("Better engine parts matter more than the heat exchanger", x=.02, ha="left", fontsize=14, weight="bold"); a.set_title("Ecuador to the Galápagos and back, expected day. Thick bands: weights in two NASA studies.", loc="left", x=-.07, fontsize=9.5, color=GREY); f.tight_layout(); f.savefig(HERE / "results/weight.png"); print("seconds", round(time.time() - t0))
