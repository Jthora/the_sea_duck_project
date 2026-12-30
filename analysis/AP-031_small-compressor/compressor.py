"""AP-031: how good can a compressor of our size be, and what is that worth in cargo?

    source tools/setup/activate.sh
    python analysis/AP-031_small-compressor/compressor.py      under a minute; writes results/compressor.json and results/size.png

Size trend: 26 measured compressors read from figure 2-6 of NASA CR-198503. Engine, aircraft and trip: AP-027. "est" marks our own estimate.
"""
import json, math, multiprocessing, pathlib, random, sys, time
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path[:0] = [str(ROOT / "analysis/AP-027_heat-saving-turboprop"), str(ROOT / "validation/V-21_small-compressor")]
import recup as Q
import meanline as M
LB = .45359
# exit corrected flow in lb/s, small-stage (polytropic) efficiency in %. Read from the figure to about 3% in flow and 0.2 points
AXIAL = [(1.39, 87.2), (1.83, 83.8), (2.53, 84.7), (3.9, 89.7), (3.9, 89.5), (4.47, 88.2), (5.25, 88.55), (6.97, 85.7), (7.05, 88.2), (7.05, 87.2), (8.35, 90.1), (9.8, 89.6), (10.1, 87.2), (11.7, 89.8), (15.4, 90.75), (15.4, 89.3), (18, 88.2), (41.5, 90.6), (48.6, 88.0)]
WHEEL = [(.24, 82.0), (.356, 80.9), (.382, 82.8), (.72, 85.9), (.78, 86.8), (1.0, 85.07), (1.8, 84.95)]
PW = (70 * math.exp(.2857 * math.log(18) / .915 / 2) / 18 * LB, .915)            # Pratt & Whitney 18:1 rig, 70 lb/s at the inlet, DOE/OR/05035-T2, 1981
HECC = (3.0 * LB, .855); HECC_ENGINE = (.75 * LB, .833, .874)                     # NASA/CR-2014-218114/REV1: measured, and its authors' estimate at engine size
REF = .48                                                                       # kg/s, exit corrected flow of a 17:1 engine of our size


def fit(P):
    """loss = k x flow^-n, least squares on logarithms."""
    x = [math.log(w * LB) for w, _ in P]; y = [math.log(1 - e / 100) for _, e in P]; a, b = sum(x) / len(x), sum(y) / len(y); n = sum((p - a) * (q - b) for p, q in zip(x, y)) / sum((p - a) ** 2 for p in x); return -n, math.exp(b - n * a)
def spread(P): random.seed(1); s = sorted(fit([random.choice(P) for _ in P])[0] for _ in range(4000)); return s[200], s[3800]


def scaled(g, s, same_gap):
    h = {k: (v * s if k in ("r1t", "r1h", "r2", "b2", "t2", "Lz", "r3", "b3", "r4", "r5", "r5v") or (k in ("gap", "gap_in") and not same_gap) else v) for k, v in g.items()}; h.update(rpm=g["rpm"] / s, m=g["m"] * s * s); return 1 - M.stage(h)["poly"]


def rough(ra_um, d=.008, w=300., t=720., p=17e5):
    """Wall friction against a smooth wall at the exit of a 17:1 compressor (Haaland). Sand-grain size = 6 x Ra, the usual rule for blades (est)."""
    re = p / 287 / t * w * d / M.mu(t); f = lambda k: (-1.8 * math.log10((k / 3.7) ** 1.11 + 6.9 / re)) ** -2; return f(6e-6 * ra_um / d) / f(0)


def routes():
    """Points of efficiency for the whole 17:1 compressor. Its last wheel is taken as 3.5:1, 44% of the work, behind axial stages (est)."""
    share = math.log(3.5) / math.log(17); wheel = 17. * math.sqrt(REF / 1.45); blade = 11.9 * math.sqrt(1.42 / 1.15)      # exit heights, mm, scaled from NASA CC3 and from the two-stage compressor of CR-198503
    cut = .125; w = [100 * cut / wheel * share * k for k in (.24, .50)]; a = 100 * cut / blade * .63 * (1 - share) * 1.6      # gap 0.25 to 0.125 mm (est). Slopes: V-21 stage and impeller; axial 1.6, DiOrio 2012. 0.63: mean stage against last (est)
    fr = lambda new: [100 * f * (rough(new) / rough(.8) - 1) for f in (.055, .077)]                                    # wall friction, share of the work in V-21
    return dict(last_wheel_exit_height_mm=round(wheel, 1), last_axial_blade_mm=round(blade, 1), halve_the_gap_points=[round(x + a, 2) for x in w], of_which_last_wheel=[round(x, 2) for x in w], polish_ra_08_to_02_points_last_stages=[round(-x, 2) for x in fr(.2)], polish_whole_compressor_half_of_that=[round(-x / 2, 2) for x in fr(.2)], as_printed_ra_10_points_last_stages=[round(-x, 2) for x in fr(10)], demonstrator_above_trend_points=round(100 * (PW[1] - (1 - fit(AXIAL + WHEEL)[1] * PW[0] ** -fit(AXIAL + WHEEL)[0])), 1))


N = .16                                                                         # size power used below; fit(under 6 lb/s) gives it. main() also tries 0.11 and 0.20
def point(parts, pr, eff, at, t, air):
    """AP-027's engine point with the measured size power in place of its 0.2."""
    q = Q.PARTS[parts]; t3 = at["t0"] * at.get("ram", 1.) ** .286 * pr ** (.286 / q["comp"]); small = air * math.sqrt(t3 / 288.15) / pr; comp = 1 - (1 - q["comp"]) * (q["exit"] / small) ** q.get("n", N); at = {**at}
    r = Q.engine(pr, q[t], comp, q["ggt"], q["pt"], eff=eff, cool=q["cool"], **at); r.update(comp=comp, exit_kg_s=small); return r


def job(a): Q.C.start(); return a[0], Q.fly("kerosene", a[1], 0, 0, **a[2])


if __name__ == "__main__":
    t0 = time.time(); Q.C.start(); small = [p for p in AXIAL + WHEEL if p[0] < 6]; out = {}
    out["size_power"] = {n: dict(power=round(-fit(P)[0], 3), range_90=[round(-v, 3) for v in spread(P)[::-1]], points=len(P), typical_at_our_size=round(1 - fit(P)[1] * REF ** -fit(P)[0], 3)) for n, P in (("all sizes", AXIAL + WHEEL), ("under 6 lb/s", small), ("axial", AXIAL), ("centrifugal", WHEEL))}
    out["size_power_of_our_method"] = {n: {("same gap in mm" if s else "gap shrinks too"): round(math.log(scaled(g, .5, s) / scaled(g, 1., s)) / math.log(.25), 3) for s in (0, 1)} for n, g in (("CC3", M.CC3), ("TM X-3552", M.X3552))}
    out["friction_against_smooth"] = {f"Ra {r} micrometres": round(rough(r), 2) for r in (.2, .4, .8, 3, 10)}
    out["routes"] = routes(); n, k = fit(small); typical = 1 - k * REF ** -n; best = 1 - (1 - .868) * (.78 * LB / REF) ** n; pw = 1 - (1 - PW[1]) * (PW[0] / REF) ** n; goal = 1 - (1 - .894) * (.28 / REF) ** n
    LEVEL = dict(typical=typical, best_measured=best, large_demonstrator_scaled=pw, nasa_1986_goal=goal); out["levels_at_0.48_kg_s"] = {a: round(b, 3) for a, b in LEVEL.items()}
    out["levels_with_other_powers"] = {p: dict(best_measured=round(1 - .132 * (.78 * LB / REF) ** p, 3), large_demonstrator_scaled=round(1 - .085 * (PW[0] / REF) ** p, 3)) for p in (.11, .20)}
    # two starting points that both burn the CT7-9C's published fuel. A: AP-027, all the loss in the compressor. B: a typical compressor, and turbines that waste more
    old = Q.point; T = Q.PARTS["today"]; Q.point = point; sea = lambda q: point(q, 17, 0, Q.SEA, "takeoff", 5.3)["sfc"]; target = sea("today"); lo, hi = .9, 1.
    for _ in range(40):
        m = (lo + hi) / 2; Q.PARTS["B typical"] = {**T, "comp": typical, "ggt": T["ggt"] * m, "pt": T["pt"] * m}; lo, hi = (m, hi) if sea("B typical") > target else (lo, m)
    out["start_B_turbine_efficiencies"] = [round(T["ggt"] * m, 3), round(T["pt"] * m, 3)]; Q.PARTS["A today"] = dict(T)
    for a, b in LEVEL.items(): Q.PARTS["A " + a] = {**T, "comp": b}; Q.PARTS["B " + a] = {**Q.PARTS["B typical"], "comp": b}
    base = {s: Q.design(s + (" today" if s == "A" else " typical"), 0, [34])["sfc_cruise"] for s in "AB"}; D, J = {}, [("today", 1., {}), ("today, planning weight", 1., dict(weight="planning"))]
    def see(key, q, prs):
        d = Q.design(q, 0, prs); c = point(q, d["pr"], 0, Q.CRUISE, "cruise", d["air_kg_s"]); D[key] = dict(pr=d["pr"], comp=round(c["comp"], 3), exit_kg_s=round(c["exit_kg_s"], 2), air_kg_s=round(d["air_kg_s"], 2), fuel_saved_pct=round(100 * (1 - d["sfc_cruise"] / base[key[0]]), 1)); J.append((key, d["sfc_cruise"] / base[key[0]], {}))
    for s in "AB":
        for q in LEVEL:
            for pr in (8, 12, 17, 25): see(f"{s} {q} at {pr}:1", f"{s} {q}", [2 * pr])
        see(f"{s} nasa_1986_goal, best ratio", f"{s} nasa_1986_goal", range(24, 61))
        Q.PARTS[s + " one point"] = {**Q.PARTS[s + (" today" if s == "A" else " typical")]}; Q.PARTS[s + " one point"]["comp"] += .01; see(f"{s} one point better at 17:1", s + " one point", [34])
    for s in "AB": J.append((f"{s} best_measured at 17:1, planning", 1 - D[f"{s} best_measured at 17:1"]["fuel_saved_pct"] / 100, dict(weight="planning")))
    with multiprocessing.Pool(3) as pool: R = dict(pool.imap(job, J))
    c = {a: r["expected"]["cargo_kg"] for a, r in R.items()}; now = c["today"]
    for a in D: D[a].update(cargo_kg=c[a], gain_kg=c[a] - now)
    out.update(today_cargo_kg=now, designs=D, planning={a: c[a] for a in c if "planning" in a}); json.dump(dict(status="estimate, not approved for any use", **out), open(HERE / "results/compressor.json", "w"), indent=1)
    print(json.dumps({a: b for a, b in out.items() if a != "designs"}, indent=1)); [print(f"{a:44s}", b) for a, b in D.items()]
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    INK, GREY, BLUE, ORANGE = "#191919", "#666666", "#257de0", "#f47230"; plt.rcParams.update({"font.family": "sans-serif", "font.size": 11, "text.color": INK}); f, a = plt.subplots(figsize=(8.6, 5.2), dpi=150)
    x = [.09 * (30 / .09) ** (i / 80) for i in range(81)]; a.axvspan(.27, .83, color="#f1f1f1", lw=0); a.text(.473, 93.2, "our engine's\nsize range", ha="center", va="top", fontsize=9.5, color=GREY); xs = [v for v in x if v < 2.8]; a.plot(xs, [100 * (1 - k * v ** -n) for v in xs], color=GREY, lw=1.6, ls=(0, (4, 3)))
    a.text(.1, 83.6, "Trend below\n2.7 kg/s", fontsize=9.5, color=GREY, va="bottom"); a.plot([w * LB for w, _ in AXIAL], [e for _, e in AXIAL], "o", color=BLUE, ms=7, mec="white", label="Axial compressors"); a.plot([w * LB for w, _ in WHEEL], [e for _, e in WHEEL], "D", color=BLUE, ms=7, mec="white", label="Centrifugal compressors", alpha=.6)
    a.plot(HECC[0], 85.5, "D", color=INK, ms=8, mec="white", label="NASA's newest wheel, reported 2014"); a.plot(PW[0], 91.5, "*", color=INK, ms=14, mec="white", label="18:1 demonstrator, reported 1981")
    a.annotate("", (REF, 100 * pw), (PW[0] * .93, 91.45), arrowprops=dict(arrowstyle="->", color=INK, lw=1.1, connectionstyle="arc3,rad=.12")); a.text(1.12, 91.0, "scaled to our size", fontsize=9.5, color=INK, ha="center", rotation=15)
    a.plot(REF, 82.5, "s", color=ORANGE, ms=9, mec="white", label="Our model's CT7-9C (AP-027)"); a.plot(.28, 89.4, "^", color=ORANGE, ms=10, mec="white", label="NASA's 1986 goal"); a.set_xscale("log"); a.set(xlim=(.09, 30), ylim=(80, 93.5), xlabel="Airflow at the compressor exit, corrected to sea-level air, kg/s", ylabel="Small-stage efficiency, %"); a.set_xticks([.1, .3, 1, 3, 10, 30], ["0.1", "0.3", "1", "3", "10", "30"]); a.minorticks_off()
    a.grid(color="#ececec", lw=.8, axis="y"); a.set_axisbelow(True); a.tick_params(colors=GREY, length=0); a.xaxis.label.set_color(GREY); a.yaxis.label.set_color(GREY); [a.spines[s].set_visible(False) for s in ("top", "right", "left")]; a.spines["bottom"].set_color("#cccccc"); a.legend(frameon=False, loc="lower right", fontsize=9.5)
    f.suptitle("Small compressors waste more. NASA's goal beats all others of its size", x=.02, ha="left", fontsize=13, weight="bold"); f.tight_layout(); f.savefig(HERE / "results/size.png"); print("seconds", round(time.time() - t0))
