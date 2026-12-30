"""Adds up the electrical loads and sizes the generators and batteries. First estimates only.

Run:  python3 models/systems/electrical_sizing.py      (plain Python, writes electrical_results.json)

Read electrical_loads.csv for every load, its share of each phase, and where the number came from.
"""
import csv, json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
PHASES = ("preflight start taxi_water takeoff_climb cruise_day cruise_night_ice approach_landing "
          "emergency_flight loading parked moored after_ditching").split()
FLYING = PHASES[2:7]                       # phases in which the generators carry the aircraft
BUS_V = 28.0                               # generator bus voltage
GROWTH = 1.25                              # room for forgotten loads. Our estimate; loads nearly always grow
MAX_LOAD = 0.80                            # rule of thumb in FAA AC 43.13-1B, paragraph 11-35
SIZES_A = (200, 250, 300, 325, 400)        # starter-generator sizes seen on sale or in service
USABLE = 0.75                              # CASA draft AC 21-38 v2, 4.5.8.7: 85% of rating x 90% charge, rounded
BATTERIES = {                              # nominal watt-hours, kilograms
    "lead": (42 * 24.0, 39.0),             # Concorde RG-380E/44: 24 V, 42 Ah, 86 lb (Boeing Distribution listing)
    "lithium": (44 * 26.4, 23.5),          # True Blue Power TB44 manual: 26.4 V, 44 Ah, 51.7 lb
}
FITTED = {"main A": "lithium", "main B": "lithium", "survival": "lithium"}   # our proposal
PUMP_M3_H = 1450 * 3.785 / 1000            # Rule Model 12 at 24 V and 1.0 m lift


def loads(path=HERE / "electrical_loads.csv"):
    rows = []
    for r in csv.DictReader(path.read_text().splitlines()):
        for k in r:
            if k.startswith("duty_") or k in ("qty", "watts_each", "peak_watts_each"): r[k] = float(r[k])
        rows.append(r)
    return rows


def average_w(rows, phase, keep=lambda r: True):
    """Average watts in a phase: number fitted x watts x share of the time it is on."""
    return sum(r["qty"] * r["watts_each"] * r["duty_" + phase] for r in rows if keep(r))


def after_shedding(level):
    """Loads kept at each level. 0: everything. 1: one generator lost. 2: batteries only."""
    drop = {0: ("START",), 1: ("START", "1"), 2: ("START", "1", "2")}[level]
    return lambda r: r["priority"] not in drop


def pick_generator(rows):
    """Smallest size that carries the worst phase alone, after shedding, inside the 80% rule."""
    worst = max(FLYING, key=lambda p: average_w(rows, p, after_shedding(1)))
    amps = average_w(rows, worst, after_shedding(1)) * GROWTH / BUS_V
    size = next((s for s in SIZES_A if s * MAX_LOAD >= amps), None)
    return worst, amps, size


def usable_wh(kind):
    return BATTERIES[kind][0] * USABLE


def minutes_on_battery(rows, names, shed_delay_min=0.0, growth=1.0):
    """Time to empty. Before shedding, the batteries carry the night-and-ice load without priority 1 items."""
    wh = sum(usable_wh(FITTED[n]) for n in names)
    before = average_w(rows, "cruise_night_ice", after_shedding(1)) * growth
    after = average_w(rows, "emergency_flight", after_shedding(2)) * growth
    left = wh - before * shed_delay_min / 60
    return shed_delay_min + 60 * left / after if left > 0 else 60 * wh / before


def hole_mm(flow_m3_h, depth_m=0.5, cd=0.6):
    """Round hole that lets in this much water at this depth."""
    return 1000 * math.sqrt(4 * flow_m3_h / 3600 / (cd * math.sqrt(2 * 9.81 * depth_m)) / math.pi)


def solve():
    L = loads(); R = {}
    R["phase_average_w"] = {p: round(average_w(L, p, after_shedding(0))) for p in PHASES}
    R["phase_after_one_generator_lost_w"] = {p: round(average_w(L, p, after_shedding(1))) for p in FLYING}
    worst, amps, size = pick_generator(L)
    R["generator"] = {"worst_phase": worst, "amps_needed_with_growth": round(amps), "smallest_size_a": size,
                      "load_share_one_running": round(amps / size, 2) if size else None,
                      "load_share_both_running": round(R["phase_average_w"][worst] * GROWTH / BUS_V / (2 * size), 2) if size else None}
    # 200 A meets the rule, but most of the ice protection load is a guess. The next size covers every load doubling.
    R["generator"]["proposed_size_a"] = 300
    gear = next(r for r in L if r["id"] == "AC01")["peak_watts_each"]
    R["generator"]["amps_if_every_load_doubles"] = round(2 * average_w(L, worst, after_shedding(1)) / BUS_V)
    R["generator"]["peak_amps_one_running_with_gear_pump"] = round((average_w(L, worst, after_shedding(1)) + gear) / BUS_V)
    ess = average_w(L, "emergency_flight", after_shedding(2))
    R["emergency"] = {"essential_average_w": round(ess), "wh_for_30_min": round(ess / 2), "wh_for_2_h": round(ess * 2),
                      "minutes": {"one main battery, shed at once": round(minutes_on_battery(L, ["main A"])),
                                  "one main battery, shed after 5 min": round(minutes_on_battery(L, ["main A"], 5)),
                                  "both main batteries, shed after 5 min": round(minutes_on_battery(L, ["main A", "main B"], 5)),
                                  "both main batteries, shed after 5 min, loads 25% higher": round(minutes_on_battery(L, ["main A", "main B"], 5, GROWTH))},
                      "gear_retraction_wh": round(2030 * 24 / 3600, 1)}
    no_pumps = lambda r: r["essential"] == "yes" and r["system"] != "Bilge"
    afloat = average_w(L, "after_ditching", no_pumps); pump = 96.0
    s = usable_wh(FITTED["survival"])
    R["after_ditching"] = {"radios_lights_sensors_w": round(afloat, 1), "hours_on_survival_battery": round(s / afloat, 1),
                           "hours_with_pumps": {str(n): round(s / (afloat + n * pump), 1) for n in (1, 2, 6)},
                           "one_pump_m3_per_h": round(PUMP_M3_H, 1),
                           "hole_one_pump_can_match_mm": round(hole_mm(PUMP_M3_H)), "hole_depth_m": 0.5}
    R["still_aircraft_wh_per_day"] = {p: round(24 * average_w(L, p)) for p in ("parked", "moored")}
    R["loading_average_w"] = round(average_w(L, "loading"))
    R["battery_mass_kg"] = round(sum(BATTERIES[k][1] for k in FITTED.values()), 1)
    R["same_layout_in_lead_acid_kg"] = 3 * BATTERIES["lead"][1]
    known = ("Measured", "Data sheet", "Catalogue")
    e = [(r["qty"] * r["watts_each"] * r["duty_emergency_flight"], r["evidence"]) for r in L if r["essential"] == "yes"]
    a = [(r["qty"] * r["watts_each"] * r["duty_cruise_night_ice"], r["evidence"]) for r in L]
    share = lambda x: round(100 * sum(w for w, k in x if k in known) / sum(w for w, _ in x))
    R["percent_of_watts_from_a_data_sheet_or_measurement"] = {"emergency": share(e), "night_ice_cruise": share(a)}
    return R


if __name__ == "__main__":
    r = solve(); (HERE / "electrical_results.json").write_text(json.dumps(r, indent=2) + "\n"); print(json.dumps(r, indent=2))
