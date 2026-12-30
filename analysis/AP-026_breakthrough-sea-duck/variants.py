"""AP-026: the same 17-tonne Sea Duck with kerosene and with hydrogen, compared on one table.

    source tools/setup/activate.sh
    python analysis/AP-026_breakthrough-sea-duck/tank.py         first: our tank design
    python analysis/AP-026_breakthrough-sea-duck/variants.py     about half a minute; writes results/variants.json and results/range.png

Hydrogen versions assume the "breakthrough" values of AP-025's technology.json, except the tank and pod, which come from our own design in tank.py.
"""
import json, math, multiprocessing, pathlib, sys, time
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-025_propulsion-crossover"))
import crossover as C
T = json.load(open(HERE / "results/tanks.json"))["designs"]; OURS = T["Pod above the wing, foam (our design), vessel as heavy as the checks suggest"]; POD = T["Pod above the wing, foam (our design)"]
TANK = dict(tank=OURS["share"], pod_drag=POD["drag_per_210kg_m2"])
VARIANTS = {"K1": ("Kerosene, today's engines", "kerosene", "today", {}), "K2": ("Kerosene, future turboprops", "kerosene", "breakthrough", {}),
            "H1": ("Hydrogen turboprops, our tank", "h2_turbine", "breakthrough", TANK), "F1": ("Fuel cells at 2032 targets, our tank", "fc_shared", "target_2032", TANK),
            "F2": ("Breakthrough fuel cells, our tank", "fc_shared", "breakthrough", TANK), "F3": ("F2 with superconducting motors", "fc_cold", "breakthrough", TANK)}
MILES = (300, 450, 650, 800, 1000); CO2 = 3.16      # kg of CO2 per kg of kerosene burned


def jobs():
    j = [(k, "row", (a, t, dict(weight=w, over=o))) for k, (n, a, t, o) in VARIANTS.items() for w in ("likely", "planning")]
    j += [(k, "water", (a, t, dict(weight="likely", where="water", days=("expected",), over=o))) for k, (n, a, t, o) in VARIANTS.items()]
    j += [(k, nm, (a, t, dict(weight="likely", days=("expected",), over=o, nm=nm))) for k, (n, a, t, o) in VARIANTS.items() for nm in MILES if nm != 650]
    low = {k: v for k, v in C.SETS["target_2032"].items()}      # which breakthroughs does the hydrogen Sea Duck really need?
    j += [("F2", f"without {k}", ("fc_shared", "breakthrough", dict(weight="likely", days=("expected",), over={**TANK, k: low[k]}))) for k in ("fc", "fc_eff_full", "fc_temp_c", "motor", "chain", "cooling", "radiator")]
    j += [("F2", "tank at the assumed 50%", ("fc_shared", "breakthrough", dict(weight="likely", days=("expected",), over={**TANK, "tank": .50}))), ("F2", "pod drag as in AP-012", ("fc_shared", "breakthrough", dict(weight="likely", days=("expected",), over={**TANK, "pod_drag": .23})))]
    j += [("H1", "tank at the assumed 50%", ("h2_turbine", "breakthrough", dict(weight="likely", days=("expected",), over={**TANK, "tank": .50}))), ("H1", "turboprop no better than today", ("h2_turbine", "breakthrough", dict(weight="likely", days=("expected",), over={**TANK, "turbine_fuel": 1.})))]
    return j


def run(j): k, what, a = j; return k, what, C.job(a)


def balance(r, t):
    """Estimated balance change from the kerosene aircraft, in % of the mean wing chord. + is towards the tail.
    Distances from the wing's quarter chord in m, all est: engine or motor 2.6 ahead, fuel cells and radiators 1.5 ahead, kerosene at the quarter chord, pod centre 1.6 behind."""
    p = r["parts_kg"]; mac = 103.03 / 35.16; x = dict(turboprops_removed=-2.6, motors_and_inverters=-2.6, fuel_cells=-1.5, radiators=-1.5, cables_and_switches=-.5, hydrogen_burners=-2.6)
    m = sum(v * x.get(n, 0) for n, v in p.items()); tank = t.get("tank_kg", 0); h2 = t.get("h2_kg", 0) * 1.04 if r["system"] != "kerosene" else 0; full, empty = 17000, 17000 - t.get("fuel_kg", 0)
    return [round(100 * (m + 1.6 * (tank + h2)) / full / mac, 1), round(100 * (m + 1.6 * (tank + .1 * h2)) / empty / mac, 1)]


def summary(r):
    e = r["trips"]["expected"]; ker = r["system"] == "kerosene"; fuel = e["fuel_kg"]; h2 = e.get("h2_kg", 0) if not ker else 0
    s = dict(cargo_kg={n: r["trips"][n]["cargo_kg"] for n in r["trips"]}, takeoff_kg=e.get("takeoff_kg", r["climb_limited_kg"]), climb_limited_kg=r["climb_limited_kg"], island_departure_kg=e["island_departure_kg"], empty_without_tank_kg=r["empty_without_tank_kg"], drag_m2=r["drag_m2"], fuel_cell_kw=r["fc_kw"], parts_kg=r["parts_kg"])
    if ker: s.update(kerosene_kg=fuel, energy_gj=round(fuel * 43.2 / 1000, 1), co2_in_flight_kg=round(fuel * CO2))
    else:
        t = C.SETS[r["technology"]]; eff = (r.get("over") or {}).get("fc_eff_full", t["fc_eff_full"]) if r["system"].startswith("fc") else None
        s.update(hydrogen_kg=h2, kerosene_reserve_kg=fuel - h2 if r["system"] == "h2_reserve" else 0, tank_kg=e.get("tank_kg"), hydrogen_m3=round(h2 * 1.04 / 67 * 1.03, 1), energy_gj=round(h2 * 120 / 1000, 1), co2_in_flight_kg=0,
                 heat_at_full_power_kw=round(r["fc_kw"] * (1 / eff - 1) * .9) if eff else None)
    s["balance_change_pct_mac"] = balance(r, e) if e["cargo_kg"] > -9999 else None; return s


if __name__ == "__main__":
    t0 = time.time(); C.start(); out = {k: dict(name=n, system=a, technology=t, over=o) for k, (n, a, t, o) in VARIANTS.items()}
    with multiprocessing.Pool(3) as pool: res = list(pool.imap(run, jobs()))
    for k, what, r in res:
        v = out[k]
        if what == "row": v[r["weight"]] = summary(r)
        elif what == "water": v["water_on_island_kg"] = r["trips"]["expected"]["cargo_kg"]
        elif isinstance(what, int): v.setdefault("range_kg", {})[what] = r["trips"]["expected"]["cargo_kg"]
        else: v.setdefault("one_change", {})[what] = r["trips"]["expected"]["cargo_kg"]
    for v in out.values(): v.setdefault("range_kg", {})[650] = v["likely"]["cargo_kg"]["expected"]; v["range_kg"] = dict(sorted(v["range_kg"].items()))
    for k, v in out.items(): print(k, v["name"], "likely", v["likely"]["cargo_kg"], "planning", v["planning"]["cargo_kg"], "water", v["water_on_island_kg"], "range", v["range_kg"], "fuel", v["likely"].get("kerosene_kg") or v["likely"].get("hydrogen_kg"), "tank", v["likely"].get("tank_kg"), "leaves island", v["likely"]["island_departure_kg"], "balance", v["likely"]["balance_change_pct_mac"], v["likely"].get("heat_at_full_power_kw"), v.get("one_change", ""))
    (HERE / "results/variants.json").write_text(json.dumps(dict(status="estimate, not approved for any use", tank=TANK, variants=out), indent=1, default=str) + "\n")
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    INK, GREY = "#191919", "#666666"; plt.rcParams.update({"font.family": "sans-serif", "font.size": 11, "text.color": INK}); f, a = plt.subplots(figsize=(8.4, 5.2), dpi=150)
    for k, c in zip(("K1", "K2", "H1", "F2"), ("#257de0", "#f47230", "#00b894", "#f2a600")):
        x, y = zip(*[(n, max(kg, 0)) for n, kg in out[k]["range_kg"].items() if kg > -9999]); a.plot(x, y, color=c, lw=2, marker="o", ms=5); a.text(x[-1] + 15, y[-1], out[k]["name"], va="center", fontsize=9.5)
    a.hlines(1000, 280, 1000, color="#999999", lw=1, ls=(0, (4, 3))); a.text(305, 1050, "goal: 1,000 kg", color=GREY, fontsize=9); a.axvline(650, color="#cccccc", lw=1); a.text(655, 80, "Galápagos", color=GREY, fontsize=9)
    a.set(xlim=(280, 1360), ylim=(0, None), xticks=MILES, xlabel="Distance each way, nautical miles, out and back without refuelling", ylabel="Cargo, kg"); a.grid(color="#ececec", lw=.8); a.set_axisbelow(True); a.tick_params(colors=GREY, length=0)
    for s in ("top", "right", "left"): a.spines[s].set_visible(False)
    a.spines["bottom"].set_color("#cccccc"); a.xaxis.label.set_color(GREY); a.yaxis.label.set_color(GREY)
    f.suptitle("Kerosene and hydrogen versions of the 17-tonne Sea Duck", x=.02, ha="left", fontsize=14, weight="bold"); a.set_title("Expected day, most likely weight. Hydrogen versions assume breakthrough parts and our own tank design.", loc="left", x=-.07, fontsize=9.3, color=GREY)
    f.tight_layout(); f.savefig(HERE / "results/range.png"); print("seconds", round(time.time() - t0))
