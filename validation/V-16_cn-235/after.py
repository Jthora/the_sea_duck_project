"""V-16, after the scores were known: where do the errors come from, and what would they do to our 17-tonne aircraft?

    source tools/setup/activate.sh
    python validation/V-16_cn-235/after.py       about a minute; writes after.json

Nothing here changes a score. It works backwards from published fuel, so it is not a blind test.
"""
import json, math
import score as S                 # runs the scoring first
P, E, G2, KT = S.P, S.E, S.P.G2, S.KT; out = {}
a = S.a; e = P.ENG["CT7-9C3"]; W = 13900 * P.G; print("\n--- after the scores")


def implied(kgh, h, kt, k=1.):
    """Drag area that burns the published fuel, if the engine needs k times our fuel for the same power."""
    p, th, rho = E.air(h, 0); lo, hi = 50., 2500.
    for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if k * e.fuel(m, p, th) < kgh / 2 else (lo, m)
    v = kt * KT; q = .5 * rho * v * v; n = P.eta_true(a, h, v, lo); return (2000 * lo * n / v - W * W / (q * math.pi * a["span_m"] ** 2 * P.TR.SPAN_E)) / q, lo, n
pts = [(r["published"], 6096 if "20000" in r["name"] else 3658, float(r["name"].split(", ")[-1].split()[0]), r["name"]) for r in S.rows if r["kind"] == "fuel/h"]
for k in (1., .95, .9): z = [implied(f, h, kt, k) for f, h, kt, _ in pts]; out[f"drag area that fits, fuel x{k}"] = [round(x[0], 2) for x in z]; print(k, [(n, f"{x[0]:.2f} m2 {x[1]:.0f} kW eta {x[2]:.2f}") for x, (_, _, _, n) in zip(z, pts)])
p, th, _ = E.air(4572, 0); print("power at 15,000 ft: ours at cruise setting", round(P.ENG["CT7-9C"].most(p, th, E.CRUISE)), "kW; CT7-9D published 1,411 equivalent hp, about", round(1411 * .96 * .7457), "kW")
d10 = P.drags.__globals__["IN"]["cn235_shape"]; t = P.D7.drag(d10); print("build-up without the 1.15:", round(t[1], 2), " without propeller wash:", round(t[2], 2)); print({k: round(v, 2) for k, v in sorted(t[0].items(), key=lambda x: -x[1])[:9]})
x = {**P.AC["CN-235-300"]}; v = x["top_kt"] * KT; p, th, rho = E.air(4575, 0); q = .5 * rho * v * v; w = .95 * x["mtow_kg"] * P.G; n = P.eta_true(x, 4575, v, 1010); out["drag area from top speed with 1,010 kW"] = z = round(float((2 * 1010e3 * n / v - w * w / (q * math.pi * x["span_m"] ** 2 * P.TR.SPAN_E)) / q), 2); print("drag area from top speed if the engine gives 1,010 kW there:", z)
keep = P.ENG["CT7-9C3"].cont; P.ENG["CT7-9C3"].cont = 1394      # as if the published one-engine climb used emergency power
for rule in P.RULE: print("one-engine climb with 1,394 kW, drag 1.6", rule, [round(S.climb(1.6, 1, s, h, dev, rule)[0]) for n, s, h, dev, _ in S.N["climb_ft_min"] if n == 1])
P.ENG["CT7-9C3"].cont = keep
for fa in (1.6, 1.9):
    for rule in P.RULE: print("one-engine climb at drag", fa, rule, [round(S.climb(fa, 1, s, h, dev, rule)[0]) for n, s, h, dev, _ in S.N["climb_ft_min"] if n == 1], "published", [x[4] for x in S.N["climb_ft_min"] if x[0] == 1], "ceilings", [P.ceiling(a, fa, rule, s * a["mtow_kg"], dev, 100) for s, dev, _ in S.N["one_engine_ceiling_ft"]])

big = {**a, "prop_m": 3.6}; print("3.6 m propeller (est) instead of 3.35, sealed drag, one-engine climb and ceilings:", {r: ([round(P.climb(big, S.f, 1, r, 0, s * a["mtow_kg"])[0]) for s in (1, .9)], [P.ceiling(big, S.f, r, s * a["mtow_kg"], dev, 100) for s, dev, _ in S.N["one_engine_ceiling_ft"]]) for r in P.RULE})

# ---------- our 17 t aircraft
E.TROPIC = 14.5; G2.ready(); base = dict(G2.WHATIF); eng = G2.named("CT7-9C")
def ours(name, fuel=1., **w):
    G2.WHATIF.update(base); G2.WHATIF.update(w); keep = eng.a, eng.b; eng.a, eng.b = eng.a * fuel, eng.b * fuel
    try: r = G2.one(17000, eng, 12)
    finally: eng.a, eng.b = keep; G2.WHATIF.update(base)
    c = G2.cargo(r["trips"]); out[name] = dict(strict=c[0], expected=c[1], bad_day=c[2], cruise_kt_eas=r["trips"]["expected"]["speed_kt_eas"], climb_limited_kg=r["climb_limited_kg"], drag_m2=r["drag_m2"]); print(f"{name:44} expected/strict/bad {c[1]}/{c[0]}/{c[2]}  limit {r['climb_limited_kg']} kg, cruise {r['trips']['expected']['speed_kt_eas']} kt equivalent")
ours("as designed"); ours("kinder climb rule", climb=True)
for k in (.95, .90, .85): ours(f"fuel x{k}", k)
for k in (-.10, -.15, -.20): ours(f"drag {k:+.0%}", more_drag=k)
ours("fuel x0.9 and kinder climb", .9, climb=True); ours("drag -10% and fuel x0.95", .95, more_drag=-.10)
keep = E.CRUISE; E.CRUISE = keep * 1010 / 1153; ours("cruise power at height 12% lower"); E.CRUISE = keep
KTS, KWS = list(range(130, 231, 10)), (400, 600, 800, 1000, 1250); M5 = P.M13; tab = {}      # V-13's own propeller (5 and 6 blades, 3.6 m), carried past 150 knots
for h in (3000, 6000):
    pr, th, rho = E.air(h, 0); s = math.sqrt(1.4 * 287.05 * th * 288.15); n = 200 / math.pi / 3.6
    def one(b, kt, kw): j = kt * KT / n / 3.6; cp = kw * 1e3 / (rho * n ** 3 * 3.6 ** 5); return j * M5.ct(b, 100, .5, j, cp, kt * KT / s, 200 / s)[0] * M5.body(1., 3.6, j) / cp
    tab[h] = [[sum(one(b, kt, kw) for b in (5, 6)) / 2 for kw in KWS] for kt in KTS]
import numpy as np
def longer(h, kt, kw): return float(np.interp(h, (3000, 6000), [np.interp(kt, KTS, [np.interp(kw, KWS, r) for r in tab[g]]) for g in (3000, 6000)]))
print("propeller efficiency at 5,400 m, 700 kW:", {kt: (round(G2.eta(5400, kt, 700), 3), round(longer(5400, kt, 700), 3)) for kt in (150, 170, 190)}); old = G2.eta; G2.eta = longer; ours("propeller table carried past 150 knots"); ours("the same, and kinder climb", climb=True); ours("the same, and drag -10%", more_drag=-.10); G2.eta = old
(S.H / "after.json").write_text(json.dumps(dict(status="worked out after the answers were known; not a blind test", **out), indent=1) + "\n")
