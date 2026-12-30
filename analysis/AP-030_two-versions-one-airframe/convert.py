"""AP-030: what must the kerosene aircraft carry from the start so that it can become a hydrogen one, and what does it cost in cargo?

    source tools/setup/activate.sh
    python analysis/AP-030_two-versions-one-airframe/convert.py       about 2 min; writes results/convert.json

Wing: AP-024's own load cases and sizing, with cases added in which nothing is carried in the wing. Cargo: AP-025's trip sums, as in AP-026.
Parts without a load sum are estimates, marked "est", each with a low and a high value.
"""
import importlib.util, json, math, pathlib, sys, time
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; UP = HERE.parent; sys.path[:0] = [str(UP / "AP-025_propulsion-crossover"), str(UP / "AP-024_long-wing"), str(UP.parent / "models/large")]
G = 9.80665; ROWS = json.load(open(UP / "AP-026_breakthrough-sea-duck/results/variants.json"))["variants"]; TANK = json.load(open(UP / "AP-026_breakthrough-sea-duck/results/variants.json"))["tank"]


def wing():
    """Extra wing weight when the fuel sits above the hull instead of inside the wing."""
    k = importlib.util.spec_from_file_location("ap24_loads", UP / "AP-024_long-wing/loads.py"); L = importlib.util.module_from_spec(k); k.loader.exec_module(L); s, a, info = L.setup("long"); W = 17000.; n = info["pull_up_g"]; b, S = s.b, s.q["wing_m2"]; g = lambda kg: max(L.gust(kg, S, b, L.VC, 56, 0), L.gust(kg, S, b, L.VC, 44, 4572))
    C = lambda name, lift, inertia=None, **x: dict(name=name, kg=x.pop("kg", W), fuel_kg=0, lift_n=lift, inertia_n=lift if inertia is None else inertia, VD=L.VC, cm=.05, **x); lands = [dict(c, fuel_kg=0) for c in a["cases"] if "Water landing, tanks empty" in c["name"] or "Tip float hits the water, tanks empty" in c["name"]]
    more = [C("Hydrogen: pull-up at 17,000 kg", n), C("Hydrogen: gust at 17,000 kg", 1 + g(W)), C("Hydrogen: push-over", -1.), C("Hydrogen: down gust", 1 - g(W))]; R = dict(pull_up_g=round(n, 2), gust_g=round(1 + g(W), 2))
    P = ROWS["F2"]["likely"]["parts_kg"]; heavier = 1.05 * (P["fuel_cells"] + P["motors_and_inverters"] + P["radiators"] + P["turboprops_removed"] + P["engine_systems_removed"]) / 2; R["F2_nacelle_heavier_each_kg"] = round(heavier)
    for mat in ("metal", "carbon 2026"):
        base = L.size(a, mat); shared = L.size({**a, "cases": a["cases"] + more}, mat); f2 = {**a, "points": [(a["points"][0][0], a["points"][0][1] + heavier), a["points"][1]], "cases": a["cases"] + more + lands}; own = L.size(f2, mat); y = base["ys"]; i = min(range(len(y)), key=lambda j: abs(y[j] - a["strut_y"])); top = lambda r: round(max(abs(c["M"][i]) for c in r["cases"]) / 1e3)
        R[mat] = dict(kerosene_only_kg=round(base["kg"]), both_kg=round(shared["kg"]), extra_kg=round(shared["kg"] - base["kg"]), both_with_F2_nacelle_weight_kg=round(own["kg"]), bending_at_strut_kNm=[top(base), top(shared)], pull_in_strut_kN=[round(base["strut_tension_kN"] / 1.5), round(shared["strut_tension_kN"] / 1.5)])
    return R


def mounts():
    """Forces in the four pod mounts in an emergency landing, 14 CFR 25.561(b)(3): 9 g forward, 6 down, 3 up, 3 sideways. Taken one at a time."""
    sp = json.load(open(HERE / "results/space.json")); out = {}
    for code in ("F2", "H1"):
        r = ROWS[code]["likely"]; m = r["hydrogen_kg"] + r["tank_kg"]; p = sp[code]["pod"]; z = p["middle_z"] - 4.17; xs = p["mounts_x"]; base = xs[1] - xs[0]; x = sum(p["tank_x"]) / 2; rear = (x - xs[0]) / base
        out[code] = dict(mass_kg=m, forward_kN=round(9 * m * G / 1e3), up_and_down_pair_from_forward_kN=round(9 * m * G * z / base / 1e3), down_on_front_and_rear_kN=[round(6 * m * G * (1 - rear) / 1e3), round(6 * m * G * rear / 1e3)], share_on_rear_mount=round(rear, 2))
    return out


def cargo(jobs):
    """AP-025's trip with some extra kilograms in the empty aircraft and extra drag."""
    import crossover as C
    C.start(); plain = C.aircraft; out = {}
    for name, (arch, tech, weight, over, kg, drag, where) in jobs.items():
        def more(*a, **k): P, lim, parts, f = plain(*a, **k); P.empty += kg; return P, lim, parts, f
        C.aircraft = more; o = dict(over)
        if drag: o["pod_drag"] = drag / (1431 / 210) ** (2 / 3)
        r = C.solve(arch, tech, weight=weight, days=("expected",), over=o, where=where); out[name] = r["trips"]["expected"]["cargo_kg"]; print(name, out[name], flush=True)
    C.aircraft = plain; return out


if __name__ == "__main__":
    t0 = time.time(); R = dict(status="estimate, not approved for any use", wing=wing(), mounts=mounts()); print(json.dumps(R["wing"], indent=1), json.dumps(R["mounts"], indent=1)); w = R["wing"]
    # name: (kg, low, high, why, already in AP-026's hydrogen versions?)
    items = {"Wing strong enough with nothing inside it": (w["carbon 2026"]["extra_kg"], 0, max(100, w["metal"]["extra_kg"]), "our load sum, 2026 carbon. High: AP-025's 100 kg, or the same sum in metal", True),
             "Four mounts and local strengthening of two hull frames and the front wing beam": (36, 20, 60, "est, for the mount forces below", False), "Wheels 0.10 m further apart and 0.29 m further back": (5, 0, 15, "est, longer swing arms", False),
             "Nacelle front that takes either an engine or a motor, with a closed opening for the radiator duct": (10, 5, 20, "est", False), "Sleeves for pipes, cables and a vent, and a gas-tight roof over the hold": (10, 5, 20, "est", False)}
    R["carry_from_the_start"] = {k: dict(kg=v[0], low=v[1], high=v[2], basis=v[3], already_counted_in_AP026_hydrogen=v[4]) for k, v in items.items()}; tot = [sum(v[i] for v in items.values()) for i in range(3)]; new = [sum(v[i] for v in items.values() if not v[4]) for i in range(3)]; R["total_kg"], R["total_new_for_hydrogen_kg"] = tot, new; print("carry", tot, "new for hydrogen", new)
    K = ("kerosene", "today"); F = ("fc_shared", "breakthrough"); H = ("h2_turbine", "breakthrough"); jobs = {}
    for wt in ("likely", "planning"):
        jobs.update({f"K1 {wt}": (*K, wt, {}, 0, 0, "runway"), f"K1 {wt} + mid": (*K, wt, {}, tot[0], 0, "runway"), f"K1 {wt} + high": (*K, wt, {}, tot[2], 0, "runway"), f"F2 {wt}": (*F, wt, TANK, 0, 0, "runway"), f"F2 {wt} + mid": (*F, wt, TANK, new[0], 0, "runway"), f"F2 {wt} + high": (*F, wt, TANK, new[2], 0, "runway")})
    fat = json.load(open(HERE / "results/balance.json"))["H1_options"]["fat tank, engines 1.2 m further ahead"]["pod_drag_m2"]; jobs.update({"H1 likely": (*H, "likely", TANK, 0, 0, "runway"), "H1 likely, fat tank and new parts": (*H, "likely", TANK, new[0], fat, "runway")})
    R["cargo_kg"] = cargo(jobs); R["seconds"] = round(time.time() - t0); (HERE / "results/convert.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); print("seconds", R["seconds"])
