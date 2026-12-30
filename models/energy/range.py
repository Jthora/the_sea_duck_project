"""What solar cells on the upper surfaces add to range. Estimates for comparing ideas, not flight planning.

Run:  python3 models/energy/range.py            prints a summary and writes range_results.csv beside this file
      python3 models/energy/range.py --load 1288 --empty 7220 --out other.csv    try another electrical load (W) or empty weight (kg)

Shared numbers come from inputs.json. EXTRA holds numbers that file does not have; if a name in EXTRA is
later added to inputs.json, the shared value wins. Each entry is (low, middle, high) and "low" always means
least favourable to solar, so a heavy panel and a draggy aircraft are both "low".
Method: level flight, drag = q x drag area + lift^2 / (q x pi x span^2 x span efficiency), weight held constant.
"""
import argparse, csv, json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
G, KT, SEA = 9.81, 1852 / 3600, 1.225
CASES = ("low", "middle", "high")
SPEEDS = (90, 115, 130, 160)
FLIGHTS = (50, 200, 400)
SMALLER_IS_BETTER = {"drag_area_m2", "panel_mass_kg_m2"}

R5, R1, R2 = ("docs/research/future-energy/" + n for n in ("5-solar-surfaces.md", "1-hydrogen.md", "2-batteries-and-electric.md"))
EXTRA = {  # name: ((low, middle, high), source)
    "flight_sun_w_m2": ((450, 700, 950), "estimate: tropical all-day average with cloud; clear most of the day; noon above cloud"),
    "flight_system_factor": ((.75, .80, .85), "estimate: heat, wiring, controller, dirt, curvature"),
    "parked_sun_kwh_m2_day": ((4.17, 5.71, 6.42), R5 + ": St. Louis year, Galapagos year, St. Louis June"),
    "parked_system_factor": ((.60, .70, .75), R5),
    "panel_drag_share": ((.03, .01, 0), R5 + ": added drag if the whole wing is covered, estimate"),
    "battery_wh_kg": ((143, 176, 260), R2 + ": flown packs, and a likely 2032 pack"),
    "battery_usable_share": ((.75, .80, .90), "estimate"),
    "battery_round_trip": ((.85, .90, .93), "estimate"),
    "separate_battery_kwh": ((10, 10, 10), "docs/research/next-think-tanks.md: proposed emergency battery"),
    "payload_kg": ((1200, 1200, 1200), "docs/decisions.md: 1,000 kg cargo, plus 200 kg crew"),
    "fuel_cell_efficiency": ((.50, .45, .37), R1 + ": a poorer cell makes each saved kWh worth more hydrogen"),
    "tank_fraction": ((.35, .25, .16), R1 + ": hydrogen / full tank; a better tank makes panel weight more costly"),
    "fuel_kg_per_kwh": ((.353, .353, .353), "tools/sizing/sea_duck_sizing.py, 0.58 lb/hp/hr"),
    "generator_efficiency": ((.85, .80, .70), "estimate, " + R5),
    "hydrogen_usd_kg": ((5.61, 8.07, 15), R1 + ": UK 2035 assumption for gas and liquid; high is a remote-base estimate"),
    "jet_fuel_usd_kg": ((1.25, 1.25, 3), R1 + ": UK 2035 assumption; high is a remote-base estimate"),
    "electricity_usd_kwh": ((.10, .20, .40), "estimate"),
    "panel_usd_w": ((10, 10, 10), R5 + ": retail price seen only in a search excerpt"),
    "daylight_share": ((.7, .85, 1), "estimate: share of flying hours in daylight"),
    "max_lift_clean": ((1.3, 1.4, 1.5), "estimate for a 15% thick cambered wing"),
    "max_lift_flap": ((1.8, 1.9, 2.0), "estimate, takeoff flap"),
    "flap_drag_m2": ((.6, .6, .6), "estimate, 0.010 x wing area"),
}
CRUISE_ALT_M, LOW_ALT_M, TRIP_KM, MIN_MARGIN = 3000, 300, 555.6, 1.2   # 1.2 x stall just covers a 45 degree turn (1.19)


def density(h):
    return SEA * (1 - 2.25577e-5 * h) ** 4.2559


def load(case, **override):
    raw = json.loads((HERE / "inputs.json").read_text()); v = {}
    for n, d in raw.items():
        if not isinstance(d, dict): continue
        key = {"low": "high", "high": "low"}.get(case, case) if n in SMALLER_IS_BETTER else case
        v[n] = d.get(key, d["value"]) if case != "middle" else d["value"]
    for n, (t, _) in EXTRA.items():
        v.setdefault(n, t[CASES.index(case)])
    v.update(override); return v


def stall_kt(v, mass, rho, cl):
    return math.sqrt(2 * mass * G / (rho * v["wing_area_m2"] * cl)) / KT


def drag(v, mass, kt, rho, extra_area=0.0):
    q = .5 * rho * (kt * KT) ** 2
    return q * (v["drag_area_m2"] + extra_area), (mass * G) ** 2 / (q * math.pi * v["span_m"] ** 2 * v["span_efficiency"])


def condition(v, kt):
    """First flyable way to hold this speed: high and clean, low and clean, then low with flap."""
    for h, cl, area, name in ((CRUISE_ALT_M, "max_lift_clean", 0, "3,000 m, clean"), (LOW_ALT_M, "max_lift_clean", 0, "300 m, clean"),
                              (LOW_ALT_M, "max_lift_flap", v["flap_drag_m2"], "300 m, takeoff flap")):
        m = kt / stall_kt(v, v["mass_kg"], density(h), v[cl])
        if m >= MIN_MARGIN: return density(h), area, name, m
    return None


def bus_kw(v, mass, kt, rho, area):
    return sum(drag(v, mass, kt, rho, area)) * kt * KT / v["propeller_efficiency"] / v["electric_drive_efficiency"] / 1000


def solar_kw(v):
    return v["usable_panel_area_m2"] * v["flight_sun_w_m2"] * v["panel_efficiency"] * v["flight_system_factor"] / 1000


def day_kwh(v):
    return v["usable_panel_area_m2"] * v["parked_sun_kwh_m2_day"] * v["panel_efficiency"] * v["parked_system_factor"]


def one(v, kind, kt):
    """Range and yearly results for one kind of aircraft at one speed. Powers in kW, energy in kWh."""
    c = condition(v, kt)
    if not c: return None
    rho, flap, name, margin = c
    M, kmh, elec, sun = v["mass_kg"], kt * 1.852, v["cruise_electrical_load_w"] / 1000, solar_kw(v)
    panel = v["usable_panel_area_m2"] * v["panel_mass_kg_m2"]
    battery = v["separate_battery_kwh"] * 1000 / v["battery_wh_kg"] if kind == "hydrogen+battery" else 0
    added = panel + battery
    panel_area = v["panel_drag_share"] * v["drag_area_m2"] * v["usable_panel_area_m2"] / v["wing_area_m2"]
    gen = 1.0
    if kind == "turboprop":                       # work in shaft power; electricity costs shaft power / generator efficiency
        to = v["electric_drive_efficiency"]; gen = 1 / v["generator_efficiency"]
        per_kg = 1 / v["fuel_kg_per_kwh"]; store_per_kg = per_kg
    else:
        to = 1.0; per_kg = 33.3 * v["fuel_cell_efficiency"]; store_per_kg = per_kg * v["tank_fraction"]
    if kind == "battery": store_per_kg = v["battery_wh_kg"] * v["battery_usable_share"] / 1000
    need = lambda m, a=0.0: bus_kw(v, m, kt, rho, flap + a) * to
    base = need(M) + elec * gen
    main = (M - v["empty_mass_kg"] - v["payload_kg"]) * store_per_kg if kind == "battery" else TRIP_KM / kmh * base
    base_km = main / base * kmh; hours = base_km / kmh
    spare = max(0, v["separate_battery_kwh"] * v["battery_usable_share"] - v["essential_load_w"] / 1000) if battery else 0   # keep one hour of essential load
    def relief(h, light=1.0):
        s = sun * light
        if kind in ("battery", "hydrogen"): return s                       # everything feeds one shared supply
        return min(elec, s + (spare / h if battery else 0)) * gen        # only the electrical system is fed
    def reach(m, store):
        km = base_km
        for _ in range(30): km = max(1.0, store / (need(m, panel_area) + elec * gen - relief(km / kmh)) * kmh)
        return km
    cargo = reach(M, main) - base_km
    light = main / (need(M - added) + elec * gen) * kmh                    # same aircraft without the solar kit, so lighter
    heavier = reach(M, main) - light
    swap = reach(M, main - added * store_per_kg) - base_km
    e_day = max(0, day_kwh(v) - .5) * v["battery_round_trip"]              # 0.5 kWh/day kept for a moored aircraft
    room = {"battery": main, "hydrogen+battery": spare}.get(kind, 0)
    km_kwh = base / kmh / gen if kind != "turboprop" else base / kmh
    r = {"condition": name, "stall_margin": margin, "lift_to_drag": M * G / sum(drag(v, M, kt, rho, flap)), "drive_kw": need(M), "solar_kw": sun, "solar_share_pct": 100 * sun * gen / base,
         "added_kg": added, "range_without_km": base_km, "extra_km_if_cargo_gives_way": cargo, "extra_km_if_simply_heavier": heavier,
         "extra_km_if_energy_store_gives_way": swap, "km_per_day_parked": min(e_day, room) / km_kwh, "km_per_week_parked": min(7 * e_day, room) / km_kwh}
    # Yearly: same trips either way, one aircraft lighter without the kit. Parked sun is used only as far as it can be stored.
    unit, price = {"battery": (1, v["electricity_usd_kwh"]), "turboprop": (1 / per_kg, v["jet_fuel_usd_kg"])}.get(kind, (1 / per_kg, v["hydrogen_usd_kg"]))
    r["one_flight_solar_saves"] = relief(hours) * hours * unit
    r["one_flight_kit_costs"] = (need(M, panel_area) - need(M - added)) * hours * unit
    d = v["daylight_share"]
    for n in FLIGHTS:
        parked = min(e_day * 365 / n, room) if kind == "battery" else 0        # the separate battery's stored sun is already in relief()
        saved = n * (need(M - added) * hours - (need(M, panel_area) - relief(hours, d)) * hours + parked)
        r[f"saved_per_year_{n}_flights"] = saved * unit; r[f"usd_per_year_{n}_flights"] = saved * unit * price
    r["panel_cost_usd"] = v["usable_panel_area_m2"] * v["panel_efficiency"] * 1000 * v["panel_usd_w"]
    return r


def carry_w_per_kg(v, kt):
    """Electrical power to hold one more kilogram up at constant speed. Only the lift part of drag grows with weight."""
    rho, flap, *_ = condition(v, kt)
    return 2 * drag(v, v["mass_kg"], kt, rho, flap)[1] / v["mass_kg"] * kt * KT / v["propeller_efficiency"] / v["electric_drive_efficiency"]


def panel_w_m2(v, eff=None):
    return v["flight_sun_w_m2"] * (eff or v["panel_efficiency"]) * v["flight_system_factor"]


def break_even_kg_m2(v, kt, eff, flush=False):
    if flush: return panel_w_m2(v, eff) / carry_w_per_kg(v, kt)
    rho, flap, *_ = condition(v, kt)
    rub = drag(v, v["mass_kg"], kt, rho, flap)[0] * v["panel_drag_share"] / v["wing_area_m2"] * kt * KT / v["propeller_efficiency"] / v["electric_drive_efficiency"]
    return (panel_w_m2(v, eff) - rub) / carry_w_per_kg(v, kt)


def solar_aircraft(v, mass, span, wing, cd0, cover, eff, battery_kg, sun, e=.85, kt=None):
    """Any aircraft at its slowest sensible economical speed (1.25 x stall or least drag, whichever is faster)."""
    rho = density(1500); W = mass * G; ar = span ** 2 / wing
    if kt is None:
        slow = 1.25 * stall_kt({"wing_area_m2": wing}, mass, rho, v["max_lift_clean"]) * KT
        V = max(slow, math.sqrt(2 * W / (rho * wing * math.sqrt(math.pi * ar * e * cd0))))
    else: V = kt * KT
    q = .5 * rho * V * V; D = q * wing * cd0 + W * W / (q * math.pi * span ** 2 * e)
    kw = D * V / v["propeller_efficiency"] / v["electric_drive_efficiency"] / 1000
    s = wing * cover * eff * v["flight_system_factor"] * sun / 1000
    pack = battery_kg * v["battery_wh_kg"] * v["battery_usable_share"] / 1000; kmh = V * 3.6; DAY = 9   # hours of useful sun
    left = max(0, kw - s); hrs = pack / left if left else 99
    solar_day = DAY + pack / kw if hrs >= DAY else hrs
    parked = wing * cover * eff * v["parked_system_factor"] * v["parked_sun_kwh_m2_day"] * v["battery_round_trip"] / kw * kmh
    return {"kt": V / KT, "loading_kg_m2": mass / wing, "lift_to_drag": W / D, "needs_kw": kw, "sun_kw": s, "share_pct": 100 * s / kw,
            "km_battery_only": pack / kw * kmh, "km_one_sunny_day": solar_day * kmh, "km_per_day_parked": parked}


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--load", type=float, help="cruise electrical load, W, for every case")
    a.add_argument("--empty", type=float, help="empty mass, kg, for every case")
    a.add_argument("--out", default=str(HERE / "range_results.csv")); o = a.parse_args()
    over = {k: x for k, x in (("cruise_electrical_load_w", o.load), ("empty_mass_kg", o.empty)) if x}
    rows = []; add = lambda sec, item, kt, case, q, val, unit, note="": rows.append((sec, item, kt, case, q, round(val, 3) if isinstance(val, float) else val, unit, note))
    V = {c: load(c, **over) for c in CASES}; m = V["middle"]
    three = lambda f, d=1: " / ".join(f"{f(V[c]):,.{d}f}" for c in CASES)
    units = lambda q: "%" if q.endswith("pct") else "km" if "km" in q else "kW" if q.endswith("kw") else "kg" if q.endswith("kg") else "USD" if "usd" in q else "-"

    print("STALL at full weight, knots true airspeed (low / middle / high)")
    for n, h, cl in (("3,000 m clean", CRUISE_ALT_M, "max_lift_clean"), ("300 m clean", LOW_ALT_M, "max_lift_clean"), ("300 m takeoff flap", LOW_ALT_M, "max_lift_flap")):
        f = lambda v: stall_kt(v, v["mass_kg"], density(h), v[cl]); print(f"  {n:20}{three(f)}")
        for c in CASES: add("stall", n, "", c, "stall_speed", f(V[c]), "kt")
    print("\nPANELS (low / middle / high)")
    for n, f, u in (("power in flight", solar_kw, "kW"), ("one parked day", day_kwh, "kWh"), ("panel weight", lambda v: v["usable_panel_area_m2"] * v["panel_mass_kg_m2"], "kg")):
        print(f"  {n:20}{three(f)} {u}"); [add("panels", n, "", c, n, f(V[c]), u) for c in CASES]

    for kind in ("battery", "hydrogen", "hydrogen+battery", "turboprop"):
        print(f"\n{kind.upper()}   low / middle / high")
        print(f"{'kt':>4} {'flown as':20}{'L/D':>5}{'drive kW':>9} {'range km':>9}  {'gain, cargo gives way':24}{'gain, simply heavier':24}{'gain, store gives way':26}{'km per day':19}km per week")
        for kt in SPEEDS:
            R = {c: one(V[c], kind, kt) for c in CASES}
            for c, r in R.items():
                for q, val in (r or {"condition": "NOT FLYABLE"}).items():
                    u = {"battery": "kWh", "turboprop": "kg fuel"}.get(kind, "kg hydrogen") if q.startswith(("saved", "one_flight")) else units(q)
                    add("range", kind, kt, c, q, val, u)
            r = R["middle"]; t = lambda q: " / ".join(f"{R[c][q]:+.1f}" if R[c] else "n/a" for c in CASES)
            if r: print(f"{kt:4} {r['condition']:20}{r['lift_to_drag']:5.1f}{r['drive_kw']:9.0f} {r['range_without_km']:9.0f}  {t('extra_km_if_cargo_gives_way'):24}{t('extra_km_if_simply_heavier'):24}{t('extra_km_if_energy_store_gives_way'):26}{t('km_per_day_parked'):19}{t('km_per_week_parked')}")
        R = {c: one(V[c], kind, 115) for c in CASES}
        print("     One flight at 115 kt: solar and its battery save " + " / ".join(f"{R[c]['one_flight_solar_saves']:.2f}" for c in CASES) + ", carrying them costs " + " / ".join(f"{R[c]['one_flight_kit_costs']:.2f}" for c in CASES) + (" kWh" if kind == "battery" else " kg"))
        for n in FLIGHTS:
            print(f"     {n} flights a year at 115 kt, saved: " + " / ".join(f"{R[c][f'saved_per_year_{n}_flights']:+,.0f}" for c in CASES) + (" kWh" if kind == "battery" else " kg") + ", USD " + " / ".join(f"{R[c][f'usd_per_year_{n}_flights']:+,.0f}" for c in CASES))
    print("     Panel price, USD: " + three(lambda v: v["usable_panel_area_m2"] * v["panel_efficiency"] * 1000 * v["panel_usd_w"], 0))

    print("\nBREAK-EVEN IN FLIGHT: heaviest installed panel that pays for its own weight and drag, kg/m2 (middle sunlight)")
    effs = (.10, .17, .22, .25, .30, .35); print(f"{'kt':>4} {'W per kg':>9}" + "".join(f"{e:8.0%}" for e in effs) + "   efficiency needed at 3.0 and 1.0 kg/m2")
    for kt in SPEEDS:
        b = [break_even_kg_m2(m, kt, e) for e in effs]; slope = (b[1] - b[0]) / .07
        need = [effs[0] + (x - b[0]) / slope for x in (3, 1)]
        print(f"{kt:4} {carry_w_per_kg(m, kt):9.0f}" + "".join(f"{x:8.2f}" for x in b) + f"   {need[0]:.0%} and {need[1]:.0%}")
        add("break_even", "carrying cost", kt, "middle", "power_per_kg", carry_w_per_kg(m, kt), "W/kg")
        for e, x in zip(effs, b): add("break_even", f"efficiency {e:.0%}", kt, "middle", "heaviest_panel", x, "kg/m2")
        for x, n in zip((3, 1), need): add("break_even", f"panel {x} kg/m2", kt, "middle", "efficiency_needed", n * 100, "%")
        flush = break_even_kg_m2(m, kt, .17, True); print(f"      perfectly flush panels, no added drag, 17%: {flush:.2f} kg/m2; efficiency needed at 3.0 kg/m2: {.17 * 3 / flush:.0%}")
        add("break_even", "17% efficiency, no added drag", kt, "middle", "heaviest_panel", flush, "kg/m2"); add("break_even", "panel 3 kg/m2, no added drag", kt, "middle", "efficiency_needed", 51 / flush, "%")
    print("  Better panels on the middle aircraft at 115 kt, simply heavier, no added drag:")
    for e, w in ((.17, 1.5), (.25, 1.0), (.30, .6)):
        better = load("middle", **over, panel_efficiency=e, panel_mass_kg_m2=w, panel_drag_share=0)
        g = {k: one(better, k, 115)["extra_km_if_simply_heavier"] for k in ("battery", "hydrogen", "hydrogen+battery", "turboprop")}
        print(f"    {e:.0%} at {w} kg/m2: " + ", ".join(f"{k} {x:+.1f} km" for k, x in g.items()))
        for k, x in g.items(): add("break_even", f"{k}, {e:.0%} at {w} kg/m2, no added drag", 115, "middle", "extra_km_if_simply_heavier", x, "km")
    # Replacing battery instead of adding weight: hours of sun before a panel returns what the same weight of battery holds
    hrs = lambda v: v["panel_mass_kg_m2"] * v["battery_wh_kg"] * v["battery_usable_share"] / panel_w_m2(v)
    print(f"  Hours in sun before a panel beats the same weight of battery: {three(hrs)}")
    for c in CASES: add("break_even", "against battery", "", c, "hours_in_sun", hrs(V[c]), "h")

    print("\nPHYSICS LIMIT: power needed per m2 of wing, against sunlight")
    for kt in SPEEDS:
        rho, flap, *_ = condition(m, kt); need = bus_kw(m, m["mass_kg"], kt, rho, flap) * 1000 / m["wing_area_m2"]
        rub = .5 * rho * (kt * KT) ** 3 * .008 / m["propeller_efficiency"] / m["electric_drive_efficiency"]
        print(f"  {kt} kt: wing needs {need:,.0f} W/m2; full sun is 1,000; today's cells give {panel_w_m2(m):.0f}, the best case {panel_w_m2(V['high']):.0f}. An extra m2 of surface costs {rub:,.0f} W to drag along")
        add("physics", "wing", kt, "middle", "power_needed_per_m2", need, "W/m2"); add("physics", "added surface, drag coefficient 0.008", kt, "middle", "power_cost_per_m2", rub, "W/m2")
    eta = m["propeller_efficiency"] * m["electric_drive_efficiency"]
    cl = m["max_lift_clean"] / 1.25 ** 2; ours = cl ** 1.5 / (m["drag_area_m2"] / m["wing_area_m2"] + cl ** 2 / (math.pi * m["span_m"] ** 2 / m["wing_area_m2"] * m["span_efficiency"]))   # at 1.25 x stall
    for n, s in (("today's cells", panel_w_m2(m)), ("best case", panel_w_m2(V["high"]))):
        fast = (2 * s * eta / (density(CRUISE_ALT_M) * .008)) ** (1 / 3) / KT
        print(f"  Speed below which an added solar surface repays its own skin friction, {n}: {fast:.0f} kt"); add("physics", n, "", "middle", "added_surface_pays_below", fast, "kt")
        for f, w in ((ours, "our shape"), (30, "clean, long wing (estimate)")):
            ld = (s * eta * f * math.sqrt(density(CRUISE_ALT_M) / 2)) ** (2 / 3) / G
            print(f"  Heaviest wing loading that {n} can hold up at midday, {w}: {ld:.0f} kg/m2 (ours is {m['mass_kg'] / m['wing_area_m2']:.0f})"); add("physics", f"{n}, {w}", "", "middle", "wing_loading_sun_can_hold", ld, "kg/m2")

    print("\nREACHING 100 KM AND MORE at 115 kt")
    rho, flap, *_ = condition(m, 115); P = bus_kw(m, m["mass_kg"], 115, rho, flap) + m["cruise_electrical_load_w"] / 1000; per_km = P / (115 * 1.852)
    for km in (100, 300, 500):
        for c in CASES:
            v = V[c]; rr, ff, *_ = condition(v, 115); p = bus_kw(v, v["mass_kg"], 115, rr, ff) + v["cruise_electrical_load_w"] / 1000; e = km * p / (115 * 1.852)
            days = e / v["battery_round_trip"] / day_kwh(v); pack = e / v["battery_usable_share"] * 1000 / v["battery_wh_kg"]
            shore = e / v["battery_round_trip"] / (v["parked_sun_kwh_m2_day"] * v["panel_efficiency"] * v["parked_system_factor"])
            live = p * km / (TRIP_KM + km) * 1000 / panel_w_m2(v)
            for q, x, u in (("energy", e, "kWh"), ("days_parked", days, "days"), ("battery_mass", pack, "kg"), ("shore_panels_for_one_day", shore, "m2"), ("area_if_gained_live_in_flight", live, "m2")): add("reach", f"{km} km", 115, c, q, x, u)
            if c == "middle": print(f"  +{km} km: {e:,.0f} kWh = {days:.0f} days parked, {pack:,.0f} kg of battery, or {shore:,.0f} m2 of shore panels for one day. Live in flight: {live:,.0f} m2 of panel")
    form = TRIP_KM * (1 / .9 - 1); print(f"  Flying behind another aircraft, 10% less power (measured on C-17s): +{form:.0f} km on {TRIP_KM:.0f} km"); add("reach", "formation, 10% less power", 115, "middle", "extra_km", form, "km")
    light = load("middle", mass_kg=6500); r1, f1, _, _ = condition(light, 115)
    x = bus_kw(light, 6500, 115, r1, f1); print(f"  Same aircraft uncrewed at 6,500 kg: {x:.0f} kW, solar share {100 * solar_kw(m) / x:.1f}%"); add("reach", "same aircraft uncrewed, 6,500 kg", 115, "middle", "drive_kw", x, "kW")
    push = m["separate_battery_kwh"] * m["battery_usable_share"]; add("reach", "10 kWh battery used for thrust", 115, "middle", "level_km", push / per_km, "km"); print(f"  The 10 kWh separate battery, all used for thrust: {push / per_km:.1f} km of level flight")

    print("\nOTHER AIRCRAFT BUILT AROUND THE SUN (assumed weights, not designed; panels cover 80% of the wing at 24%)")
    print(f"{'':38}{'kg':>6}{'span':>6}{'m2':>5}{'kg/m2':>7}{'L/D':>6}{'kt':>5}{'kW':>7}{'sun %':>7}{'battery km':>11}{'sunny day km':>13}{'km/day parked':>14}")
    for n, mass, span, wing, cd0, bat in (("Our aircraft, whole wing covered", 8618, 22.9, 61, .034, 1816), ("Slow version, long wing", 6000, 36, 120, .028, 1500), ("Light two-seat flying boat", 900, 24, 40, .025, 250),
                                         ("Uncrewed cargo drone", 400, 20, 22, .022, 120), ("Uncrewed watch drone", 120, 16, 13, .020, 40)):
        for c, sun in (("low", 450), ("middle", 700), ("high", 950)):
            r = solar_aircraft(m, mass, span, wing, cd0, .8, .24, bat, sun)
            for q, x in r.items(): add("solar_family", n, round(r["kt"]), c, q, x, "kg/m2" if "loading" in q else "kt" if q == "kt" else "kW" if q.endswith("kw") else "%" if "pct" in q else "km" if "km" in q else "-")
            if c == "middle": print(f"{n:38}{mass:6}{span:6}{wing:5}{r['loading_kg_m2']:7.0f}{r['lift_to_drag']:6.1f}{r['kt']:5.0f}{r['needs_kw']:7.1f}{r['share_pct']:7.0f}{r['km_battery_only']:11.0f}{r['km_one_sunny_day']:13.0f}{r['km_per_day_parked']:14.0f}")

    print("\nWHICH INPUTS MATTER: middle case at 115 kt, one input moved from low to high")
    for q, kind in (("extra_km_if_simply_heavier", "hydrogen"), ("extra_km_if_simply_heavier", "hydrogen+battery"), ("km_per_day_parked", "battery")):
        t = []
        for n in [k for k in V["low"] if V["low"][k] != V["high"][k]]:
            x = [one(load("middle", **{**over, n: V[c][n]}), kind, 115)[q] for c in ("low", "high")]; t.append((abs(x[1] - x[0]), n, x))
        print(f"  {kind}, {q}: " + "; ".join(f"{n} {x[0]:+.1f} to {x[1]:+.1f}" for _, n, x in sorted(t, reverse=True)[:5]))
        for _, n, x in sorted(t, reverse=True)[:8]: [add("sensitivity", f"{kind}: {n}", 115, c, q, y, "km") for c, y in zip(("low", "high"), x)]

    checks(m, V)
    with open(o.out, "w", newline="") as f: w = csv.writer(f); w.writerow("section item speed_kt case quantity value unit note".split()); w.writerows(rows)
    print(f"\n{len(rows)} rows written")


def checks(m, V):
    print("\nCHECKS BY A SECOND ROUTE")
    p = bus_kw({**m, "drag_area_m2": 2.25}, m["mass_kg"], 115, density(3000), 0); print(f"  Cruise power with 2.25 m2 drag area: {p:.0f} kW; the first estimate was about 560")
    rho = density(3000); scan = min(range(700, 1700), key=lambda k: sum(drag(m, m["mass_kg"], k / 10, rho))) / 10
    exact = math.sqrt(2 * m["mass_kg"] * G / (rho * math.sqrt(m["drag_area_m2"] * math.pi * m["span_m"] ** 2 * m["span_efficiency"]))) / KT; print(f"  Least-drag speed: {scan:.1f} kt by search, {exact:.1f} by formula")
    d = 1000 * (bus_kw(m, m["mass_kg"] + .5, 115, rho, 0) - bus_kw(m, m["mass_kg"] - .5, 115, rho, 0)); print(f"  Cost of 1 kg at 115 kt: {d:.1f} W by difference, {carry_w_per_kg(m, 115):.1f} by formula")
    def fly(sun, kg, mass0, area):       # hydrogen flight in one-minute steps with weight falling as hydrogen is used
        km, mass = 0, mass0
        while kg > 0:
            use = (bus_kw(m, mass, 115, rho, area) + m["cruise_electrical_load_w"] / 1000 - sun) / 60 / 33.3 / m["fuel_cell_efficiency"]; f = min(1, kg / use); kg -= use; mass -= use; km += 115 * 1.852 / 60 * f
        return km
    r = one(m, "hydrogen", 115); h2 = r["range_without_km"] / (115 * 1.852) * (r["drive_kw"] + m["cruise_electrical_load_w"] / 1000) / 33.3 / m["fuel_cell_efficiency"]
    a = m["panel_drag_share"] * m["drag_area_m2"] * m["usable_panel_area_m2"] / m["wing_area_m2"]; gain = fly(solar_kw(m), h2, m["mass_kg"], a) - fly(0, h2, m["mass_kg"] - r["added_kg"], 0)
    print(f"  Hydrogen, simply heavier: {gain:+.1f} km by one-minute steps, {r['extra_km_if_simply_heavier']:+.1f} by formula ({h2:.0f} kg hydrogen)")
    # Solar Impulse 2: 11,000 kWh over 43,041 km, 2,300 kg, 72 m span. Drag coefficient, wing area and speed are estimates.
    s = solar_aircraft(m, 2300, 72, 200, .013, 1, .2, 0, 700, .9, kt=70 / 1.852); print(f"  Solar Impulse 2: model {s['needs_kw'] / 70:.2f} kWh/km, reported total {11000 / 43041:.2f}")


if __name__ == "__main__": main()
