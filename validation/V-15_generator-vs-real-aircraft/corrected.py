"""V-15, part 3: what each error does to the cargo of AP-018's PACKAGE aircraft. AP-018's files are not changed: the fixes live here.

    source tools/setup/activate.sh
    python validation/V-15_generator-vs-real-aircraft/corrected.py      under a minute; writes results/corrected.json
"""
import copy, json, math, sys
sys.dont_write_bytecode = True
import predict as P
import levers as L
X = P.X; G = X.G; MI = X.MI; RAW = dict(gradient=X.gradient, drag=X.drag, fly=X.fly, weigh=X.weigh, burn=X.burn)
ON = {}


def gradient(d, f, kg, cl, ratios, power, extra_cd, extra_m2, w):
    """climb fix: feathered propeller 0.012 of its disc instead of 0.06, 8% for rudder and lean instead of 3%. Fits four real twins with a propeller factor of 0.85."""
    if not ON.get("climb"): return RAW["gradient"](d, f, kg, cl, ratios, power, extra_cd, extra_m2, w)
    S, b, W = d["area_m2"], d["span_m"], kg * G; vs = math.sqrt(2 * W / (w["rho"] * S * cl)); disc = math.pi * d["prop_m"] ** 2 / 4; out = -99
    for r in ratios:
        v = r * vs; q = .5 * w["rho"] * v * v; th = X.T.thrust_2(v, power * w["power"] / .7457, d["prop_m"], d["prop_q"], w["rho"], 1)
        out = max(out, 100 * (th - q * (f + extra_cd * S + .012 * disc + extra_m2) * 1.08 - W * W / (q * math.pi * b * b * .75)) / W)
    return out


def drag(p, b, lam, d):
    """nacelle fix: the engine-cowl step in AP-007 sets 14.0 m2 of skin and 0.80 m2 of front, whatever the engine. Grow both with power^0.7 (est)."""
    if not ON.get("nacelle"): return RAW["drag"](p, b, lam, d)
    F7 = X.M.F7; keep = F7.CASES["PROVEN"]; r = max(1, (d["kw"] / 783) ** .7)
    def cowl(a): n = F7.body(a, "nacelles"); n["frontal_m2"], n["wet_m2"] = .80 * r, 14.0 * r
    def edge(a): h = F7.body(a, "hull"); h["base_m2"] *= .3; h["wet_m2"] += 6 * lam ** 2; h["length_m"] += .8 * lam
    F7.CASES["PROVEN"] = [(n, cowl if fn is F7.cowl else edge if fn is F7.edge else fn, kg, why) for n, fn, kg, why in keep]
    try: return RAW["drag"](p, b, lam, d)
    finally: F7.CASES["PROVEN"] = keep


def weigh(p, b, lam, d):
    g = RAW["weigh"](p, b, lam, d)
    if ON.get("ice"):                                             # AP-001's own formula for heating and ice protection, in place of the 86 kg "cockpit heat only, no ice approval"
        a = X.K.A1["aircraft"]; wet, w, h = X.K.hull_size(b); q = {**a, "mtow_kg": d["run_kg"], "span_m": b, "wing_area_m2": d["area_m2"], "body_width_m": w, "body_depth_m": h, "body_length_m": X.K.C.AFT[-1][0] * b}
        g["air_and_ice"] = max(86, X.predict(q, X.K.FACTORS)["air_and_ice"])
    if ON.get("trapped"): g["trapped_fuel_and_oil"] = .01 * .27 * d["run_kg"] + 20      # est: 1% of tank capacity, 20 kg of oil
    return g


def fly(d, f, empty, m, nm=650):
    """slow-flight fix: no cruise below 1.4 times the flaps-up stall speed at takeoff weight (lift coefficient 0.77)."""
    if ON.get("slow"): d = {**d, "area_m2": d["area_m2"] * .77 / 1.05}
    if ON.get("fuel"): d = {**d, "sfc": d["sfc"] * ON["fuel"]}
    if ON.get("water_landing"): d = {**d, "land_kg": d["water_kg"]}
    return RAW["fly"](d, f, empty, m, nm)


X.gradient, X.drag, X.weigh, X.fly = gradient, drag, weigh, fly
CLIMB = dict(climb=1); ALL = dict(climb=1, nacelle=1, ice=1, trapped=1, slow=1)
CASES = [("AP-018 as it is", {}, {}), ("Nacelles and stern edge grown to size", dict(nacelle=1), {}), ("Ice protection at 6,000 m", dict(ice=1), {}), ("Trapped fuel and oil", dict(trapped=1), {}), ("No cruise below 1.4 stall speeds", dict(slow=1), {}),
         ("Climb rule matched to four real twins", CLIMB, dict(prop_q=.85)), ("Fuel use 10% higher", dict(fuel=1.1), {}), ("Fuel use 10% lower", dict(fuel=.9), {}), ("Drag 15% higher", {}, dict(more_drag=.15)), ("Drag 10% lower", {}, dict(more_drag=-.10)), ("Cruise at 4,500 m, below the ice", {}, dict(air=.777)),
         ("Cargo must also land on the water", dict(water_landing=1), {}), ("Empty weight 5% of takeoff weight higher", {}, dict(more_kg=.05)), ("Empty weight 5% of takeoff weight lower", {}, dict(more_kg=-.05)), ("All fixes together", ALL, dict(prop_q=.85)),
         ("All fixes, low end", {**ALL, "fuel": 1.05}, dict(prop_q=.80, more_kg=.03, more_drag=.08)), ("All fixes, high end", {**ALL, "fuel": .95}, dict(prop_q=.85, more_kg=-.03, more_drag=-.08))]


def one(w, on, ch, kit="PACKAGE", wing=None):
    ON.clear(); ON.update(on); ch = dict(ch); md, mk = ch.pop("more_drag", 0), ch.pop("more_kg", 0); inner = X.drag
    if md: X.drag = lambda *a: inner(*a) * (1 + md)
    try:
        c = {"run_kg": w, "prop_q": .80, **(wing or L_WING), **KIT(w, kit), **ch}; c["kg"] = c.get("kg", 0) + mk * w; c["kw"] = L.climb_kw(c)
        if c["kw"] > 1300: c["engine_kg"] = .27 * c["kw"]
        return X.evaluate(c)
    finally: X.drag = inner
def KIT(w, name): import candidates as C; return C.kit(w, name)
L_WING = dict(aspect=10.25, wing_loading=165)


def hull_checks(r):
    """Volume below the hold floor and roll stiffness when flooded, which AP-018 does not judge."""
    K = X.K; d = X.design(**r["inputs"]); p, b, lam = X.shape(d); fl = K.Float(b, 60, 60); V = fl.at(99, 0, 0, [(-1, 99, X.M.FLOOR * lam, 99)])[0]; rest = fl.balance(d["water_kg"], K.C.WING_X * b + .02 * lam, 2.1 * lam); return dict(below_floor_spare_pct=round(100 * (V / d["water_kg"] * 1000 - 1)), level_m=round(rest["level"], 2), floor_m=round(X.M.FLOOR * lam, 2), roll_stiffness_m=round(rest["gm"], 2))


if __name__ == "__main__":
    X.volumes(); X.K.HOOK.clear(); out = {}
    for w in (15000, 17000):
        base = None
        for n, on, ch in CASES:
            r = one(w, on, ch); c = [r["trips"][k]["cargo_kg"] for k in X.MISSIONS]; base = base or c; out[f"{w} {n}"] = dict(cargo=c, change=[a - z for a, z in zip(c, base)], kw=r["kw"], empty_kg=r["empty_kg"], drag_m2=r["drag_m2"], leaves_island_kg=[r["trips"][k]["leave_island_kg"] for k in X.MISSIONS], arrive_kg=[r["trips"][k]["arrive_kg"] for k in X.MISSIONS], cruise_kt=[r["trips"][k]["cruise_kt"] for k in X.MISSIONS], fails=r["fails"])
            print(w, f"{n:44}", c, "change", out[f"{w} {n}"]["change"], r["kw"], "kW empty", r["empty_kg"], "drag", r["drag_m2"], "leaves", out[f"{w} {n}"]["leaves_island_kg"], "limit", r["water_kg"], "kt", out[f"{w} {n}"]["cruise_kt"])
        ON.clear(); print("floating", hull_checks(one(w, {}, {})))
    print("\nWide hull, 4.9 m, 17 t PACKAGE with all fixes; then with the hull weight, floor and drag growing much more gently")
    for w in (15000, 17000, 20000):
        r = one(w, ALL, dict(prop_q=.85, width_m=4.9)); s = one(w, ALL, dict(prop_q=.85)); c = [r["trips"][k]["cargo_kg"] for k in X.MISSIONS]; extra = r["empty_kg"] - s["empty_kg"]
        g1, g0 = r["groups_kg"], s["groups_kg"]; half = -(g1["body"] + g1["cargo_body"] - g0["body"] - g0["cargo_body"]) / 2 * 1.05
        r2 = one(w, ALL, dict(prop_q=.85, width_m=4.9, more_kg=half / w, more_drag=-(r["drag_m2"] - s["drag_m2"]) / 2 / r["drag_m2"])); c2 = [r2["trips"][k]["cargo_kg"] for k in X.MISSIONS]
        out[f"{w} wide hull"] = dict(cargo=c, kinder=c2, extra_empty_kg=extra, drag_m2=[s["drag_m2"], r["drag_m2"]]); print(w, c, "kinder", c2, "extra kg", extra, "body, floor", g0["body"], g0["cargo_body"], "->", g1["body"], g1["cargo_body"], "drag", s["drag_m2"], r["drag_m2"], r["hull_m"])
    print("\nAlbatross with turboprops at 13,882 kg")
    for tag, on in (("AP-018 rules", {}), ("with fixes", ALL)):
        ON.clear(); ON.update(on)
        for air, sfc in ((X.AIR, 1.), (.66, .9)):
            for empty in (9079, 9379):
                for f in (2.5, 2.97, 4.09):
                    d = X.design(run_kg=13882, wing_loading=13882 / 96.15, aspect=29.46 ** 2 / 96.15, kw=1268, prop_q=.80 if not on else .85, land=1., air=air, sfc=sfc); c = [X.fly(d, f, empty + (15 + 80 if air < .9 else 0), m)["cargo_kg"] for m in X.MISSIONS.values()]; out[f"Albatross {tag} air {air} empty {empty} drag {f}"] = c; print(f"{tag:14} air {air} fuel x{sfc} empty {empty} drag {f}", c)
    (P.HERE / "results/corrected.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
