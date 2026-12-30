"""V-16: compare the sealed prediction with the published answers.

    source tools/setup/activate.sh
    python validation/V-16_cn-235/score.py       under a minute; writes results.json

"sealed" rows read prediction.json. "stated" rows run the sealed code, unchanged, at the weight, height and temperature that the source gives.
"""
import copy, hashlib, json, math
import predict as P
E, KT = P.E, P.KT; H = P.HERE; S = json.load(open(H / "prediction.json")); PUB = json.load(open(H / "inputs/published.json")); rows = []
for line in (H / "seal.txt").read_text().splitlines()[1:]:
    h, f = line.split(); assert hashlib.sha256((H / f).read_bytes()).hexdigest() == h, f"{f} changed after sealing"


def add(kind, name, pred, pub, unit, ok, how, rule=""): rows.append(dict(kind=kind, rule=rule, name=name, predicted=round(float(pred), 2), published=round(float(pub), 2), error=round(float(pred - pub), 2), error_pct=round(100 * (float(pred) / pub - 1), 1), unit=unit, how=how, passed=bool(ok))); r = rows[-1]; print(f"{kind:9}{rule:7}{name:52}{r['predicted']:9} {r['published']:9} {unit:7}{r['error_pct']:+7.1f}%  {'pass' if ok else 'MISS'}  {how}")
def pct(kind, name, pred, pub, unit, how): add(kind, name, pred, pub, unit, abs(pred / pub - 1) <= .10, how)
def line(x, a, b): return a[1] + (x - a[0]) * (b[1] - a[1]) / (b[0] - a[0])
def rng(n, kg, key="table, 6100 m, best speed", res="45 min", lab="use"):
    t = {int(k.split(" kg")[0]): v[0] for k, v in S["aircraft"][n][lab]["range"][key].items() if k.endswith(f"kg, {res}")}; k = sorted(t)
    if kg in t: return t[kg]
    lo = max([x for x in k if x < kg][-1:] or [k[0]]); hi = ([x for x in k if x > kg] or [None])[0]; a, b = (lo, hi) if hi else k[-2:]; return line(kg, (a, t[a]), (b, t[b]))      # past the last load: straight on


# ---------- range, straight from the sealed file
for kg, nm in PUB["airbus"]["range_nm"].items():
    pct("range", f"CN-235-300, 16.5 t, {kg} kg", rng("CN-235-300", int(kg)), nm, "nm", "sealed; source silent on height and reserve"); print(" " * 16, "other reading, no reserve:", round(rng("CN-235-300", int(kg), res="none")), " at 7,620 m:", round(rng("CN-235-300", int(kg), "table, 7620 m, best speed", "none")), " low drag:", round(rng("CN-235-300", int(kg), res="none", lab="low")))
for kg, nm in PUB["saab"]["range_nm_long_range"].items(): pct("range", f"Saab 340B, {kg} kg", rng("Saab 340B", int(kg)), nm, "nm", "sealed; reserve not stated"); print(" " * 16, "with 100 nm more reserve:", round(rng("Saab 340B", int(kg), res="45 min and 100 nm")))
pct("range", "Dash 8-300, 5000 kg", rng("Dash 8-300", 5000), 924, "nm", "sealed; 'standard reserves'"); print(" " * 16, "with 100 nm more reserve:", rng("Dash 8-300", 5000, res="45 min and 100 nm"))

# ---------- range and fuel at the stated weights
N = PUB["nwcg"]; a = copy.deepcopy(P.AC["CN-235-300"]); a.update(mtow_kg=N["mtow_kg"], empty_kg=N["empty_with_pilots_kg"], fuel_kg=9e3); f = S["drag_m2"]["CN-235-300"]["use"]; F = S["drag_m2"]["CN-235-300"]
def at(load, h, prop="table", fa=f, kt=None, res="45 min"):
    b = {**a, "empty_kg": a["empty_kg"] + load, "max_payload_kg": 0}; return P.reach(b, fa, prop, h, 0., kt)[f"0 kg, {res}"]
T = N["range_nm_from_5000ft_airport"]; W = N["payload_kg"]
for ft, h in ((20000, 6096), (12000, 3658)):
    for n in ("20 jumpers", "full load"): pct("range", f"CN-235-300, 15.8 t, {W[n]} kg, {ft} ft, long range", at(W[n], h)[0], T[f"long range {ft} ft"][n][0], "nm", "stated weights; reserve not stated"); print(" " * 16, "no reserve:", at(W[n], h, res="none")[0], " true propeller:", at(W[n], h, "true")[0], " low drag:", at(W[n], h, "table", F["low"])[0])
for mode, ft, h in (("long range", 20000, 6096), ("max cruise", 20000, 6096), ("long range", 12000, 3658), ("max cruise", 12000, 3658)):
    t = T[f"{mode} {ft} ft"]; u, v = (N["long_range_20000ft_from_sea_level"],) * 2 if t["full load"][2] is None else (t, t); dkg = W["full load"] - W["20 jumpers"]; dh = u["20 jumpers"][2] - u["full load"][2]; kt = (u["20 jumpers"][0] - u["full load"][0]) / dh
    pred, kw = P.flow(a, f, "table", h, kt, 13900); pct("fuel/h", f"CN-235-300, {mode}, {ft} ft, {kt:.0f} kt", pred, dkg / dh, "kg/h", "stated; published value worked out from two loads"); print(" " * 16, f"{kw} kW each; true propeller:", P.flow(a, f, "true", h, kt, 13900), " low drag:", P.flow(a, F["low"], "table", h, kt, 13900), "both:", P.flow(a, F["low"], "true", h, kt, 13900))
def trip(n, nm, kg, kt, h):
    A = P.AC[n]; E.TROPIC = 0.; Q = P.Plane(A, S["drag_m2"][n]["use"]); eas = kt * math.sqrt(E.air(h, 0)[2] / 1.225); w, x, _ = Q.climb(kg * .997, h); _, x2, _ = Q.descend(w, eas, h); left = nm * 1852 - x - x2
    for _ in range(10): ff, _, v = Q.level(w, eas, h); w -= ff * left / 10 / v / 3600
    return kg - Q.descend(w, eas, h)[0]
for nm, kg, fuel, mins in PUB["saab"]["block_fuel"]: pct("fuel", f"Saab 340B, {nm} nm trip, maximum cruise", trip("Saab 340B", nm, kg, .96 * 283, 6100), fuel, "kg", "sealed speed and height"); print(" " * 16, "at 250 kt, which fits the block times better:", round(trip("Saab 340B", nm, kg, 250, 6100)), " at 7,620 m:", round(trip("Saab 340B", nm, kg, 250, 7620)))


# ---------- climb
real_air = E.air
def climb(fa, engines, share, h, dev, rule):
    E.air = lambda m, d: real_air(m + h, d)
    try: return P.climb(a, fa, engines, rule, dev, share * a["mtow_kg"])
    finally: E.air = real_air
for n, s, h, dev, pub in N["climb_ft_min"]:
    name = f"CN-235-300, {s * 15.8:.1f} t, {h} m, ISA+{dev}"
    if n == 2: pct("climb 2", name, climb(f, 2, s, h, dev, "now")[0], pub, "ft/min", "stated"); print(" " * 16, "low drag:", climb(F["low"], 2, s, h, dev, "now")[0])
    else:
        for rule in P.RULE:
            r, sl, kt = climb(f, 1, s, h, dev, rule); v = kt * KT; want = 100 * pub / 196.85 / v; add("climb 1", name + f" ({r:.0f} v {pub} ft/min)", sl, want, "%", abs(sl - want) <= .6, "stated", rule); print(" " * 16, "low drag:", climb(F["low"], 1, s, h, dev, rule)[:2])
for n, i in (("CN-235-100", 0), ("CN-235-300", 0)): print(" " * 16, n, "sealed one-engine rates", {k: v[0] for k, v in S["aircraft"][n]["use"]["one_engine"].items() if "cont" in k}, "two", S["aircraft"][n]["use"]["two_engines"]["ISA+0"][0])
for s, dev, ft in N["one_engine_ceiling_ft"]:
    for rule in P.RULE: c = P.ceiling(a, f, rule, s * a["mtow_kg"], dev, 100); m = ft * .3048; add("ceiling", f"CN-235-300, {s * 15.8:.1f} t, ISA+{dev}", c, m, "m", abs(c - m) <= 600, "stated", rule); print(" " * 16, "low drag:", P.ceiling(a, F["low"], rule, s * a["mtow_kg"], dev, 100))
print("nearest sealed ceiling, 95% of 16,500 kg:", {r: S["aircraft"]["CN-235-300"]["use"]["one_engine_ceiling_m"][f"{r}, 95% weight, ISA+0, 100 ft/min"] for r in P.RULE}, "published", round(11500 * .3048))
pct("climb 2", "Saab 340B, 13.2 t, sea level", S["aircraft"]["Saab 340B"]["use"]["two_engines"]["ISA+0"][0], PUB["saab"]["climb_ft_min_two_engines"], "ft/min", "sealed; the AI remembered this answer")
tot = {}
for k in ("range", "fuel/h", "fuel", "climb 2"): z = [r for r in rows if r["kind"] == k]; tot[k] = f"{sum(r['passed'] for r in z)} of {len(z)}, average {sum(r['error_pct'] for r in z) / len(z):+.1f}%"
for k in ("climb 1", "ceiling"):
    for rule in P.RULE: z = [r for r in rows if r["kind"] == k and r["rule"] == rule]; tot[f"{k}, {rule}"] = f"{sum(r['passed'] for r in z)} of {len(z)}, average {sum(r['error'] for r in z) / len(z):+.2f} {z[0]['unit']}, size {sum(abs(r['error']) for r in z) / len(z):.2f}"
print(json.dumps(tot, indent=1)); (H / "results.json").write_text(json.dumps(dict(status="estimate, not approved for any use", totals=tot, rows=rows), indent=1) + "\n")
