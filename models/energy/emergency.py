"""What batteries and solar cells are worth in an emergency. Estimates for comparing ideas, not flight planning.

Run:  python3 models/energy/emergency.py          prints a summary, writes emergency_results.csv beside this file

Shared numbers come from inputs.json. EXTRA holds numbers that file does not have; if a name in EXTRA is later
added to inputs.json, the shared value wins. Each entry is (low, middle, high) and "low" is always the bad day:
a draggy aircraft, a cold worn battery, little sun and large loads.
"One failure" sums assume still air unless a wind is named. An engineer must review this before anyone relies on it.
"""
import csv, json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
G, SEA, KT, KWH = 9.81, 1.225, 1852 / 3600, 3.6e6
CASES = ("low", "middle", "high")
SMALLER_IS_BETTER = {"drag_area_m2", "panel_mass_kg_m2", "essential_load_w", "cruise_electrical_load_w"}
HEIGHTS = (500, 1000, 2000, 3000)
STRETCH = (5, 10, 20)
PACKS = (5, 10, 20, 40)
R5, R6, T3 = ("docs/research/" + n for n in ("future-energy/5-solar-surfaces.md", "future-energy/6-water-processing.md",
                                             "propulsion-think-tank/3-batteries-and-electric-architecture.md"))
EXTRA = {
    "propeller_diameter_m": ((3.32, 3.32, 3.32), "0.145 x span, models/concept/concept.py"),
    "feathered_drag_per_disc": ((.015, .010, .005), "estimate, drag area / propeller disc area"),
    "unfeathered_drag_per_disc": ((.50, .39, .15), "middle: worked back from an AOPA Caravan flight, see caravan_check(); others estimates"),
    "max_lift_clean": ((1.3, 1.4, 1.5), "estimate, same as range.py; the glide is never flown slower than 1.2 x stall"),
    "headwind_kt": ((20, 0, 0), "estimate"),
    "height_kept_back_m": ((300, 150, 100), "estimate: noticing the failure, turning into wind, flaring"),
    "pack_wh_kg": ((143, 176, 235), "docs/research/future-energy/2-batteries-and-electric.md: flown packs"),
    "certified_small_battery_wh_kg": ((49, 49, 49), "models/systems/electrical_sizing.py: True Blue Power TB44, 1.16 kWh in 23.5 kg"),
    "pack_kw_kg": ((.41, 1.0, 2.0), T3 + ": Velis; flown demonstrators; unproven target"),
    "keep_age": ((.80, .90, .97), "estimate: share left after ageing"),
    "keep_cold": ((.70, .90, .98), "estimate: share left when cold"),
    "keep_rate": ((.85, .93, .97), "estimate: share left at a fast discharge"),
    "keep_floor": ((.90, .95, .97), "estimate: share the pack's protection lets you use"),
    "power_when_cold_or_low": ((.60, .80, .95), "estimate: share of rated power near empty or cold"),
    "motor_system_kw_kg": ((1.0, 1.7, 2.5), "estimate: motor, controller, gearing, cables, cooling. EASA lists one certified motor with its controller at 51.6 kg for 114 kW, 2.2 kW/kg"),
    "flight_sun_w_m2": ((400, 700, 1000), "estimate"),
    "flight_system_factor": ((.75, .80, .85), "estimate, same as range.py"),
    "sun_afloat_kwh_m2_day": ((1.26, 4.17, 5.71), R5 + ": St. Louis worst 1 day in 10; St. Louis year; Galapagos year"),
    "afloat_system_factor": ((.65, .70, .75), R5),
    "panels_still_working_afloat": ((.40, .60, .80), "estimate: salt, tilt, wet or broken panels"),
    "small_panel_m2": ((8, 8, 8), R5 + ": recommended small fit"),
    "people": ((6, 4, 2), "estimate"),
    "water_l_person_day": ((3, 3, 2.5), R6 + ": Sphere survival figure"),
    "water_wh_per_l": ((8.4, 8.4, 4), R6 + ": small units"),
    "one_pump_share_of_day": ((.25, .10, .02), "estimate: slow leak"),
    "taxi_water_drag_n_at_2_5": ((1700, 1350, 1000), "analysis/AP-002_hull-and-takeoff/takeoff.csv near 2.5 m/s; spread is an estimate"),
    "taxi_wind_m_s": ((8, 4, 0), "estimate"),
    "parked_monitor_wh_day": ((504, 213, 213), "models/systems/electrical_results.json: moored; parked"),
    "rat_efficiency": ((.20, .28, .35), "estimate: wind power turned into electricity"),
    "turbine_kg_per_kwh": ((.50, .40, .353), "tools/sizing/sea_duck_sizing.py 0.353 at high power; more at low power is an estimate"),
}
rows = []


def density(h): return SEA * (1 - 2.25577e-5 * h) ** 4.2559


def load(case):
    raw = json.loads((HERE / "inputs.json").read_text()); v = {"case": case}
    for n, d in raw.items():
        if not isinstance(d, dict): continue
        key = {"low": "high", "high": "low"}.get(case, case) if n in SMALLER_IS_BETTER else case
        v[n] = d["value"] if case == "middle" else d.get(key, d["value"])
    for n, (t, _) in EXTRA.items(): v.setdefault(n, t[CASES.index(case)])
    v["weight_n"] = v["mass_kg"] * G
    v["disc_m2"] = math.pi * v["propeller_diameter_m"] ** 2 / 4
    v["drive"] = v["propeller_efficiency"] * v["electric_drive_efficiency"]
    v["usable"] = v["keep_age"] * v["keep_cold"] * v["keep_rate"] * v["keep_floor"]
    v["solar_kw"] = v["usable_panel_area_m2"] * v["panel_efficiency"] * v["flight_sun_w_m2"] * v["flight_system_factor"] / 1000
    v["panel_kg"] = v["usable_panel_area_m2"] * v["panel_mass_kg_m2"]
    return v


def put(section, item, quantity, unit, values, note=""):
    """One result line holding low, middle and high."""
    values = [round(x, 3) if isinstance(x, (int, float)) and x is not None else x for x in values]
    rows.append([section, item, quantity, unit, *values, note]); return values


# ---------- gliding ----------
def polar(v, feathered=True):
    """Glide ratio, the air pressure (q) it is flown at, and the drag there. Speed is held at or above 1.2 x stall."""
    per = v["feathered_drag_per_disc" if feathered else "unfeathered_drag_per_disc"]
    area = v["drag_area_m2"] + 2 * v["disc_m2"] * per
    k = math.pi * v["span_m"] ** 2 * v["span_efficiency"]
    q = max(v["weight_n"] / math.sqrt(k * area), 1.44 * v["weight_n"] / (v["wing_area_m2"] * v["max_lift_clean"]))
    drag = q * area + v["weight_n"] ** 2 / (q * k)
    return v["weight_n"] / drag, q, drag


def glide(v, h, feathered=True, step=10.0):
    """Still-air distance (m) and time (s) from h to the surface at best glide speed."""
    ld, q, _ = polar(v, feathered); t = 0.0; n = int(h / step)
    for i in range(n):
        speed = math.sqrt(2 * q / density((i + .5) * step))
        t += step * math.hypot(1, ld) / speed
    return h * ld, t


def practical(v, h, feathered=True):
    x, t = glide(v, max(0, h - v["height_kept_back_m"]), feathered)
    return max(0, x - v["headwind_kt"] * KT * t)


# ---------- thrust from a battery ----------
def pack(v, kwh):
    """Weight, usable energy and dependable power of a pack of this label size."""
    kg = kwh * 1000 / v["pack_wh_kg"]
    return kg, kwh * v["usable"], kg * v["pack_kw_kg"] * v["power_when_cold_or_low"]


def pack_for(v, kwh_out, kw_out):
    """Weight needed to deliver both an energy and a power on the bad day."""
    return max(kwh_out / v["usable"] * 1000 / v["pack_wh_kg"], kw_out / (v["pack_kw_kg"] * v["power_when_cold_or_low"]))


def stretch_need(v, h, km):
    """Battery energy (kWh) and least steady power (kW) to add km to a feathered glide from h."""
    _, _, drag = polar(v); x, t = glide(v, h)
    e = drag * km * 1000 / v["drive"] / KWH
    return e, e * 3600 / (t * (1 + km * 1000 / x))


def stretch_given(v, h, kwh, kw):
    """Extra km when both the energy and the power are limited. Power can run out of time before energy runs out."""
    _, _, drag = polar(v); x, t = glide(v, h)
    by_energy = kwh * KWH * v["drive"] / drag
    r = kw * 1000 * v["drive"] / (drag * x / t)
    by_power = x * r / (1 - r) if r < 1 else math.inf
    return min(by_energy, by_power) / 1000


def level_kw(v):
    """Battery power to hold height near the sea at best glide speed. Flying slower would save little before 1.2 x stall."""
    _, q, drag = polar(v); return drag * math.sqrt(2 * q / SEA) / v["drive"] / 1000


def soften(v, h, sink):
    _, q, drag = polar(v); s0 = drag * math.sqrt(2 * q / SEA) / v["weight_n"]
    kw = v["weight_n"] * (s0 - sink) / v["drive"] / 1000
    return kw * h / sink / 3600, kw, s0


def go_around(v, climb=1.5, top=150.0, circuit_s=180.0):
    """Climb to 150 m at 300 ft/min with approach flap, then a 3 minute circuit at best glide speed."""
    speed = 1.3 * math.sqrt(2 * v["weight_n"] / (SEA * v["wing_area_m2"] * 1.9)); q = SEA * speed ** 2 / 2
    drag = q * (v["drag_area_m2"] + .6) + v["weight_n"] ** 2 / (q * math.pi * v["span_m"] ** 2 * v["span_efficiency"])
    kw = (drag * speed + v["weight_n"] * climb) / v["drive"] / 1000
    return (kw * top / climb + level_kw(v) * circuit_s) / 3600, kw


def fan_power(thrust, area, speed, merit):
    """Shaft power (W) for a thrust, from momentum theory: air is pushed back through a disc."""
    w = (-speed + math.sqrt(speed ** 2 + 2 * thrust / (SEA * area))) / 2
    return thrust * (speed + w) / merit


def taxi(v, speed=2.5, area=None):
    drag = v["taxi_water_drag_n_at_2_5"] * (speed / 2.5) ** 2 + SEA / 2 * (speed + v["taxi_wind_m_s"]) ** 2 * 6.0   # 6 m2: estimate, hull and wing head-on, engines stopped
    return fan_power(drag, area or 2 * v["disc_m2"], speed, .65) / v["electric_drive_efficiency"] / 1000


# ---------- electricity ----------
def survival_wh_day(v):
    """After a water landing: radios, lights and sensors from the load list, one pump part of the day, drinking water."""
    base = sum(float(r["qty"]) * float(r["watts_each"]) * float(r["duty_after_ditching"])
               for r in csv.DictReader(open(ROOT / "models/systems/electrical_loads.csv")) if r["essential"] == "yes" and r["system"] != "Bilge")
    return 24 * (base + 96 * v["one_pump_share_of_day"]) + v["people"] * v["water_l_person_day"] * v["water_wh_per_l"], base


def solar_afloat(v, area=None):
    return (area or v["usable_panel_area_m2"]) * v["panel_efficiency"] * v["sun_afloat_kwh_m2_day"] * v["afloat_system_factor"] * v["panels_still_working_afloat"]


def days(store, use, make): return store / (use - make) if use > make else math.inf


def rat(v, watts):
    """Ram-air turbine diameter, and the share of glide distance its drag costs."""
    _, q, drag = polar(v); speed = math.sqrt(2 * q / SEA)
    area = watts / (SEA / 2 * speed ** 3 * v["rat_efficiency"])
    return math.sqrt(4 * area / math.pi), q * area * .8 / drag


def caravan_check():
    """AOPA: 500 ft/min feathered, 1,500 unfeathered at 95 kt, about 7,000 lb. 2.69 m propeller is an estimate."""
    speed = 95 * KT; extra = 7000 * .4536 * G * 1000 * .3048 / 60 / speed
    return extra / (SEA / 2 * speed ** 2) / (math.pi * 2.69 ** 2 / 4)


# ---------- failure table ----------
AIRCRAFT = {  # what turns the propellers, and what is left after each failure
    "turboprop": {"no fuel": 0, "one engine": .5, "both engines": 0, "both generators": 1, "main battery": 1, "hydrogen shut": None, "all electrics": 1},
    "all-electric": {"no fuel": 0, "one engine": .5, "both engines": 0, "both generators": None, "main battery": 0, "hydrogen shut": None, "all electrics": 0},
    "hydrogen hybrid": {"no fuel": 0, "one engine": .5, "both engines": 0, "both generators": None, "main battery": 1, "hydrogen shut": 0, "all electrics": 0},
}
LOSES_GENERATORS = {"no fuel", "both engines", "both generators", "main battery", "hydrogen shut"}


def failure_rows(m):
    """Every aircraft, failure, light and place, middle case only. Separate battery 20 kWh, all panels fitted.
    "Flies on" assumes one engine or motor alone can give the level-flight power. All electrics lost assumes a turboprop
    engine whose fuel control needs no aircraft electricity."""
    kg, usable, kw = pack(m, 20)
    for craft, table in AIRCRAFT.items():
        for failure, left in table.items():
            if left is None: continue
            drives = craft != "turboprop" and failure in ("no fuel", "main battery", "hydrogen shut") and left == 0
            for light in ("day", "night"):
                for place, km in (("open sea, 200 km out", 200), ("20 km from an island", 20)):
                    glides = {h: practical(m, h) / 1000 + (stretch_given(m, h, usable, kw) if drives else 0) for h in (1000, 3000)}
                    if left: where = "flies on"
                    else: where = "; ".join(f"from {h} m: " + ("reaches island" if g >= km else "lands on water") for h, g in glides.items())
                    if failure == "all electrics": power = "own-battery standby instrument and beacon only"
                    elif craft != "turboprop" and failure == "main battery" and left: power = "fuel cell"
                    elif craft == "turboprop" and failure == "main battery": power = "generators"
                    elif failure in LOSES_GENERATORS:
                        hours = usable * 1000 / m["essential_load_w"]
                        power = f"{hours:.0f} h from separate battery" + ("; middle-case solar carries essentials in sun" if light == "day" else "")
                    else: power = "normal"
                    rows.append(["failure table", craft + " / " + failure, light + ", " + place, "text", "", where, "", "power: " + power + ("; separate battery also turns the motors" if drives else "")])


def fmt(x): return "no limit" if x == math.inf else x


def main():
    V = [load(c) for c in CASES]; M = V[1]; say = print
    each = lambda f: [f(v) for v in V]
    say("low / middle / high; low is the bad day\n")
    say("Glide ratio feathered", put("glide", "feathered", "glide ratio", "-", each(lambda v: polar(v)[0])))
    say("Glide ratio unfeathered", put("glide", "unfeathered", "glide ratio", "-", each(lambda v: polar(v, False)[0])))
    put("glide", "feathered", "speed at sea level", "kt", each(lambda v: math.sqrt(2 * polar(v)[1] / SEA) / KT))
    put("glide", "feathered", "sink at sea level", "m/s", each(lambda v: soften(v, 1, 1)[2]))
    for h in HEIGHTS:
        for f in (True, False):
            n = "feathered" if f else "unfeathered"
            a = put("glide", f"{n} from {h} m", "still-air distance", "km", each(lambda v: glide(v, h, f)[0] / 1000))
            b = put("glide", f"{n} from {h} m", "time", "min", each(lambda v: glide(v, h, f)[1] / 60))
            c = put("glide", f"{n} from {h} m", "distance after wind and height kept back", "km", each(lambda v: practical(v, h, f) / 1000))
            say(f"  {n:12} {h:5} m  still air {a} km  {b} min  practical {c} km")
    route = 524 * 1.852
    put("glide", "3000 m, 524 nm crossing", "share of route within a glide of either end", "%", each(lambda v: 200 * practical(v, 3000) / 1000 / route))

    say("\nHold height near the sea", put("thrust", "level flight", "battery power", "kW", each(lambda v: level_kw(v)), "at best glide speed"))
    put("thrust", "level flight", "battery energy per km", "kWh/km", each(lambda v: polar(v)[2] * 1000 / v["drive"] / KWH))
    for km in STRETCH:
        for h in HEIGHTS:
            e = put("thrust", f"stretch {km} km from {h} m", "battery energy", "kWh", each(lambda v: stretch_need(v, h, km)[0]))
            p = put("thrust", f"stretch {km} km from {h} m", "least battery power", "kW", each(lambda v: stretch_need(v, h, km)[1]))
            w = put("thrust", f"stretch {km} km from {h} m", "pack weight", "kg", each(lambda v: pack_for(v, *stretch_need(v, h, km))))
            say(f"  +{km} km from {h} m: {e} kWh, {p} kW, pack {w} kg")
        put("thrust", f"stretch {km} km", "kerosene for the same distance", "kg", each(lambda v: polar(v)[2] * km * 1000 / v["propeller_efficiency"] / KWH * v["turbine_kg_per_kwh"]))
    for name, f in (("go around", go_around), ("last 100 m at 0.76 m/s (150 ft/min)", lambda v: soften(v, 100, .76)[:2]), ("last 30 m at 0.76 m/s (150 ft/min)", lambda v: soften(v, 30, .76)[:2])):
        e = put("thrust", name, "battery energy", "kWh", each(lambda v: f(v)[0])); p = put("thrust", name, "battery power", "kW", each(lambda v: f(v)[1]))
        w = put("thrust", name, "pack weight", "kg", each(lambda v: pack_for(v, *f(v)))); g = put("thrust", name, "motor system weight, turboprop only", "kg", each(lambda v: f(v)[1] / v["motor_system_kw_kg"]))
        say(f"{name}: {e} kWh, {p} kW, pack {w} kg, motors {g} kg")
    put("thrust", "100 kW extra with one engine out", "extra climb", "ft/min", each(lambda v: 1e5 * v["drive"] / v["weight_n"] / .3048 * 60))

    say("\nTaxi at 2.5 m/s (4.9 kt)")
    for name, area in (("main propellers", None), ("two 1 m fans", 2 * math.pi / 4)):
        p = put("taxi", name, "battery power", "kW", each(lambda v: taxi(v, area=area))); d = put("taxi", name, "distance per usable kWh", "km", each(lambda v: 9 / taxi(v, area=area)))
        say(f"  {name}: {p} kW, {d} km per kWh")
    put("taxi", "main propellers at 1.5 m/s", "distance per usable kWh", "km", each(lambda v: 5.4 / taxi(v, 1.5)))

    say("\nSeparate packs (turboprop motor weight shown apart)")
    for k in PACKS:
        put("pack", f"{k} kWh", "weight if built from small certified batteries sold today", "kg", each(lambda v: k * 1000 / v["certified_small_battery_wh_kg"]))
        kg = put("pack", f"{k} kWh", "weight", "kg", each(lambda v: pack(v, k)[0])); e = put("pack", f"{k} kWh", "usable energy", "kWh", each(lambda v: pack(v, k)[1]))
        p = put("pack", f"{k} kWh", "dependable power", "kW", each(lambda v: pack(v, k)[2])); mot = put("pack", f"{k} kWh", "motor system to use that power", "kg", each(lambda v: pack(v, k)[2] / v["motor_system_kw_kg"]))
        x = {h: put("pack", f"{k} kWh from {h} m", "extra glide", "km", each(lambda v: stretch_given(v, h, *pack(v, k)[1:]))) for h in HEIGHTS}
        t = put("pack", f"{k} kWh", "essential loads, no sun", "h", each(lambda v: pack(v, k)[1] * 1000 / v["essential_load_w"]))
        tx = put("pack", f"{k} kWh", "taxi distance at 2.5 m/s", "km", each(lambda v: pack(v, k)[1] * 9 / taxi(v)))
        put("pack", f"{k} kWh", "sink taken off while it lasts", "%", each(lambda v: 100 * pack(v, k)[2] / level_kw(v)))
        say(f"  {k:2} kWh: {kg} kg, {e} kWh, {p} kW, motors {mot} kg, essentials {t} h, taxi {tx} km\n         extra glide 1000 m {x[1000]}  3000 m {x[3000]} km")

    say("\nSolar in flight", put("solar", "flight", "power", "kW", each(lambda v: v["solar_kw"])), "panels", put("solar", "flight", "panel weight", "kg", each(lambda v: v["panel_kg"])))
    say("  share of essential load", put("solar", "flight, day", "solar / essential load", "-", each(lambda v: v["solar_kw"] * 1000 / v["essential_load_w"])))
    say("  8 m2 share of essential load", put("solar", "8 m2, flight, day", "solar / essential load", "-", each(lambda v: v["solar_kw"] * 1000 * v["small_panel_m2"] / v["usable_panel_area_m2"] / v["essential_load_w"])))
    say("  extra glide from 3000 m, motors turned by sun alone", put("solar", "sun straight to motors from 3000 m", "extra glide", "m", each(lambda v: 1000 * stretch_given(v, 3000, 1e9, v["solar_kw"]))))
    say("  sun gathered in that glide", put("solar", "glide from 3000 m", "energy gathered", "kWh", each(lambda v: v["solar_kw"] * glide(v, 3000)[1] / 3600)))
    put("solar", "panels parked", "days to refill a flat 20 kWh pack", "days", each(lambda v: 20 / .93 / (v["usable_panel_area_m2"] * v["panel_efficiency"] * v["sun_afloat_kwh_m2_day"] * v["afloat_system_factor"])))
    say("  panel area that keeps batteries full while parked", put("solar", "parked", "area to replace standby drain", "m2", each(lambda v: v["parked_monitor_wh_day"] / 1000 / (v["panel_efficiency"] * v["sun_afloat_kwh_m2_day"] * v["afloat_system_factor"] * .9))))

    say("\nAfloat"); need = put("afloat", "radios, lights, sensors, one pump part-time, water", "use", "kWh/day", each(lambda v: survival_wh_day(v)[0] / 1000)); say("  use", need, "kWh/day")
    for name, a in (("all panels", None), ("8 m2", 8)):
        say(f"  made by {name}", put("afloat", name, "solar", "kWh/day", each(lambda v: solar_afloat(v, a))))
    same = lambda v: v["panel_kg"] * v["pack_wh_kg"] / 1000 * v["usable"]
    say("  hours of flight before panels beat a battery of the same weight", put("solar", "panels against a battery of equal weight", "hours of essential load it would carry", "h", each(lambda v: same(v) * 1000 / v["essential_load_w"]), "panels win only in sun and after this long"))
    say("  days afloat before panels have made more than that battery", put("solar", "panels against a battery of equal weight", "days afloat to break even", "days", each(lambda v: same(v) / solar_afloat(v))))
    for k in (1.16, *PACKS):
        alone = put("afloat", f"{k} kWh", "days on battery alone", "days", each(lambda v: days(k * v["usable"], survival_wh_day(v)[0] / 1000, 0)))
        r = {n: put("afloat", f"{k} kWh + {n}", "days", "days", [fmt(days(k * v["usable"], survival_wh_day(v)[0] / 1000, solar_afloat(v, a))) for v in V]) for n, a in (("all panels", None), ("8 m2", 8))}
        say(f"  {k} kWh: alone {alone}, with all panels {r['all panels']}, with 8 m2 {r['8 m2']} days")

    say("\nAlternatives")
    for w in (1000, 2000):
        d = put("alternatives", f"ram-air turbine, {w} W", "diameter", "m", each(lambda v: rat(v, w)[0])); s = put("alternatives", f"ram-air turbine, {w} W", "glide lost", "%", each(lambda v: 100 * rat(v, w)[1])); say(f"  turbine {w} W: {d} m, glide lost {s} %")
    say("  parachute diameter", put("alternatives", "whole-aircraft parachute", "diameter", "m", [16.5 * math.sqrt(v["mass_kg"] / 1540) for v in V], "scaled from a 16.5 m canopy for 1,540 kg, seen only in a search excerpt"))
    say("  parachute weight", put("alternatives", "whole-aircraft parachute", "weight", "kg", [M["mass_kg"] * f for f in (.04, .025, .015)], "estimate, share of takeoff weight"))
    failure_rows(M)

    say("\nChecks"); ok = []
    x, t = glide(M, 3000); ld, q, drag = polar(M); fine = glide(M, 3000, step=1)[1]
    ok.append(("glide time: coarse and fine steps agree", abs(t / fine - 1) < .001))
    mean = math.sqrt(2 * q / density(1500)); ok.append(("glide time: mean-density hand sum within 1%", abs(x / mean / t - 1) < .01))
    ok.append(("height energy equals drag x distance within 1%", abs(M["weight_n"] * 3000 / (drag * x) - 1) < .01))
    e_nm = 1852 * M["weight_n"] / 11 / .74 / KWH; ok.append((f"energy per nm at glide ratio 11 is {e_nm:.2f} kWh; the battery report says 5.3", abs(e_nm / 5.3 - 1) < .1))
    e, p = stretch_need(M, 2000, 10); ok.append(("stretch: need and given sums invert each other", abs(stretch_given(M, 2000, e, p) - 10) < .01))
    cd = caravan_check(); ok.append((f"Caravan flight gives {cd:.2f} drag area per disc area; script uses {M['unfeathered_drag_per_disc']}", abs(cd - M["unfeathered_drag_per_disc"]) < .02))
    ok.append((f"glide lift coefficient {M['weight_n'] / q / M['wing_area_m2']:.2f} is below a clean wing's 1.4", M["weight_n"] / q / M["wing_area_m2"] < 1.4))
    for n, good in ok: say("  ", "ok  " if good else "FAIL", n)

    with open(HERE / "emergency_results.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow("section item quantity unit low middle high note".split()); w.writerows(rows)
        for n, (t, s) in EXTRA.items(): w.writerow(["assumption", n, "input", "", *t, s])
    say(f"\nWrote {len(rows)} result rows. {sum(g for _, g in ok)} of {len(ok)} checks passed.")
    return all(g for _, g in ok)


if __name__ == "__main__": raise SystemExit(not main())
