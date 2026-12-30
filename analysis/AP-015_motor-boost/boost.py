"""AP-015: how good must an electric motor be before it helps the first Sea Duck?

    source tools/setup/activate.sh
    python analysis/AP-015_motor-boost/boost.py          a few seconds, writes results/boost.json

A motor on each propeller adds power for takeoff and for climbing on one engine on a 30 C day. Either engine may fail, so each side needs a full-size
motor. One battery feeds whichever side still runs. The rival is simply buying PT6A-65B engines, which add 35 kg (AP-014). Same aircraft sums as AP-013.
"""
import json, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "AP-013_card-gains"), str(HERE.parent / "AP-010_light-airframe")]
import gains as A
HOT = .95 * 783                                     # kW from a PT6A-60A at 30 C (the 5% loss is our estimate, AP-013)
MINUTES, USABLE = 9, .8                             # est: 1 minute to lift off, 8 to climb 457 m (1,500 ft) at 2%; share of the pack used
MOTORS = {"certified today (ENGINeUS 100, 125 kW for 5 min, 51.6 kg)": 2.42, "maker's figure (magni650, 700 kW, 206 kg with cables and inverters)": 3.40, "a very good custom motor, everything included": 6.0, "a perfect motor weighing nothing": 1e9}
PACKS = {"today": (176, 1000), "hoped for in 2032": (300, 2500)}   # Wh/kg from our propulsion study; W/kg is est


def run(kw, motor, pack):
    wh, w = PACKS[pack]; kg_m = 2 * kw / MOTORS[motor]; kg_b = max(kw * 1000 * MINUTES / 60 / (wh * USABLE), kw * 1000 / w); wires = .15 * (kg_m + kg_b) if kw else 0      # est: mounts, cables, breakers, cooling
    o = {**A.BASE, "kg": kg_m + kg_b + wires, "power": HOT + kw, "hot": 1.0}; lim = A.hot_weight(o)
    return dict(boost_kw=kw, motors_kg=round(kg_m), battery_kg=round(kg_b), all_kg=round(o["kg"]), climb_hot_pct=round(A.air(o, A.TOP, True), 2), hot_limit_kg=round(lim), cargo_hot_kg=round(A.cargo(o, 300, lim)), cargo_normal_kg=round(A.cargo(o, 300)))


if __name__ == "__main__":
    R = dict(status="estimate, not approved for any use", rival=dict(name="PT6A-65B engines", cargo_hot_kg=1032, cargo_normal_kg=1032), now=run(0, "a perfect motor weighing nothing", "today"), best={})
    print("now", R["now"])
    for p in PACKS:
        for m in MOTORS: b = max((run(k, m, p) for k in range(0, 201, 5)), key=lambda r: r["cargo_hot_kg"]); R["best"][f"{m} / battery {p}"] = b; print(p, "|", m, b)
    (HERE / "results").mkdir(exist_ok=True); (HERE / "results/boost.json").write_text(json.dumps(R, indent=1) + "\n")
