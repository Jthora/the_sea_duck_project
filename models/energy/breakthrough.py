"""What several breakthroughs arriving together would do. A comparison of ideas, not a forecast.

Run:  python3 models/energy/breakthrough.py     prints tables and writes breakthrough_results.csv

Level flight at 115 knots, 3,000 m, takeoff mass fixed at the 8,618 kg limit, 1,000 kg cargo + 200 kg crew.
Whatever mass is left after empty weight, load and panels carries battery or fuel. Fuel aircraft keep the weight study's
reserves: 45 minutes holding, 100 nm to an alternate, 10% extra distance and a 10-knot headwind. Battery aircraft keep only
30 minutes, in still air, so the battery rows are kinder. Fuel aircraft also spend
1% of takeoff mass on taxi and climb. The battery rows leave climb out.
Rows marked "assumed" are what-if values we chose. They are not predictions and nobody has promised them.
"""
import csv, json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
I = {k: d["value"] for k, d in json.loads((HERE / "inputs.json").read_text()).items() if isinstance(d, dict)}
G, V, RHO, LOAD_KG = 9.81, 115 * 1852 / 3600, 0.909, 1200
MASS, RESERVE_H, JET_KWH_KG = I["mass_kg"], 0.5, 12.0
FUEL_RESERVE_H, FUEL_TRIP = 0.75 + 100 / 115, (105 / 115) / 1.10   # reserves as above; headwind and 10% extra
SUN_FLIGHT, FLIGHT_FACTOR = 700, 0.80            # W/m2 all-day average with cloud; range.py middle values
SUN_DAY, ROUND_TRIP, USABLE = 5.71, 0.90, 0.80   # kWh/m2 a day (Galapagos year); battery losses; usable share

# Engine efficiency is at cruise power. Today's 0.423 kg/kWh is AP-001's 0.353 corrected, with its own formula, to two engines at 250 kW.
# empty kg, drag area m2, span m, pack Wh/kg, engine efficiency, panel efficiency, panel area m2, panel kg/m2
KEYS = ("empty", "drag", "span", "pack", "engine", "cell", "area", "skin")
CASES = {
    "Today": (I["empty_mass_kg"], I["drag_area_m2"], I["span_m"], 176, 1 / (0.423 * JET_KWH_KG),
              I["panel_efficiency"], I["usable_panel_area_m2"], I["panel_mass_kg_m2"]),
    "Good 2032 (assumed)": (6240, 1.78, 22.9, 350, .25, .25, 53.7, 0.8),
    "Breakthroughs (assumed)": (5200, 1.5, 22.9, 500, .40, .35, 80, 0.3),
    "Radical (assumed)": (4500, 1.2, 28.0, 800, .50, .45, 100, 0.1),
}
GROUPS = {"Lighter, slicker airframe": ("empty", "drag", "span"), "Battery": ("pack",),
          "Engine": ("engine",), "Solar": ("cell", "area", "skin")}


def shaft_kw(c, mass):
    q = .5 * RHO * V * V
    d = q * c["drag"] + (mass * G) ** 2 / (q * math.pi * c["span"] ** 2 * I["span_efficiency"])
    return d * V / I["propeller_efficiency"] / 1000


def study(c):
    kmh, eta = V * 3.6, I["electric_drive_efficiency"]
    room = MASS - c["empty"] - LOAD_KG
    skin = c["area"] * c["skin"]
    full = shaft_kw(c, MASS)
    elec = full / eta                                                  # electric aircraft: mass constant
    sun_kw = c["area"] * c["cell"] * SUN_FLIGHT * FLIGHT_FACTOR / 1000
    battery = max(0, room - skin)
    electric = max(0, battery * c["pack"] / 1000 * USABLE - RESERVE_H * elec)
    def fuel_km(fuel, sun):                                            # 1 kg steps, lighter as fuel burns
        burn_r = FUEL_RESERVE_H * full / (c["engine"] * JET_KWH_KG)
        km, m, left = 0, MASS, fuel - burn_r - 0.01 * MASS
        while left >= 1:
            p = shaft_kw(c, m) - sun * eta
            km += c["engine"] * JET_KWH_KG / p * kmh; m -= 1; left -= 1
        return km * FUEL_TRIP
    parked = c["area"] * c["cell"] * SUN_DAY * I["parked_system_factor"]
    return dict(shaft_kw=full, lift_to_drag=MASS * G * V / 1000 / (full * I["propeller_efficiency"]), room_kg=room,
                electric_km=electric / (elec - sun_kw) * kmh, turbine_km=fuel_km(max(0, room), 0),
                sun_kw=sun_kw, sun_share_pct=100 * sun_kw / elec, parked_kwh=parked,
                parked_km=parked * ROUND_TRIP / elec * kmh, store_kg=parked / (c["pack"] * USABLE) * 1000,
                turbine_solar_change_km=fuel_km(max(0, room - skin), sun_kw) - fuel_km(max(0, room), 0))


def check_against_weight_study():
    """Same speed, wing and propeller values as AP-001, 6,240 kg empty. It gives 470 kg at 600 nm and 1,290 kg at 200 nm."""
    global V, FUEL_TRIP, FUEL_RESERVE_H
    keep = V, FUEL_TRIP, FUEL_RESERVE_H, I["span_efficiency"], I["propeller_efficiency"]
    V, FUEL_TRIP, FUEL_RESERVE_H = 130 * 1852 / 3600, (120 / 130) / 1.10, 0.75 + 100 / 120
    I["span_efficiency"], I["propeller_efficiency"] = .75, .82
    nm = study({**dict(zip(KEYS, CASES["Today"])), "empty": 6240})["turbine_km"] / 1.852
    V, FUEL_TRIP, FUEL_RESERVE_H, I["span_efficiency"], I["propeller_efficiency"] = keep
    print(f"Check: 1,000 kg goes {nm:.0f} nm at 6,240 kg empty; a straight line through AP-001's two points gives 341 nm\n")


def main():
    check_against_weight_study()
    cases = {n: dict(zip(KEYS, v)) for n, v in CASES.items()}
    cases["Check: weight study's lighter aircraft, today's technology"] = {**cases["Today"], "empty": 6240}
    base, brk = cases["Good 2032 (assumed)"], cases["Breakthroughs (assumed)"]
    for g, ks in GROUPS.items():
        cases["Good 2032, but breakthrough: " + g] = {**base, **{k: brk[k] for k in ks}}
    for g, ks in GROUPS.items():
        cases["Breakthroughs, but not: " + g] = {**brk, **{k: base[k] for k in ks}}
    ceil = {**cases["Radical (assumed)"], "cell": .687}
    cases["Radical, sunlight's theoretical limit 68.7%"] = ceil
    rows = [dict(case=n, **c, **study(c)) for n, c in cases.items()]
    cols = ("shaft_kw", "lift_to_drag", "room_kg", "electric_km", "turbine_km", "sun_kw", "sun_share_pct", "parked_kwh", "parked_km", "store_kg", "turbine_solar_change_km")
    print(f"{'':58}" + "".join(f"{k[:11]:>12}" for k in cols))
    for r in rows:
        print(f"{r['case']:58}" + "".join(f"{r[k]:12.1f}" for k in cols))
    with open(HERE / "breakthrough_results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader()
        w.writerows({k: round(x, 3) if isinstance(x, float) else x for k, x in r.items()} for r in rows)


if __name__ == "__main__":
    main()
