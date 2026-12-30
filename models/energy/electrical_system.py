"""How solar panels, batteries, generators and fuel cells share the electrical work. First estimates only.

Run from the project folder (plain Python 3, under ten seconds):
  python3 models/energy/electrical_system.py                 all tables, and rewrites wiring-diagram.svg
  python3 models/energy/electrical_system.py --hours T       hour-by-hour flight, aircraft T, H or S
  python3 models/energy/electrical_system.py --hours S --site "St. Louis, December" --start 18 --ice
  python3 models/energy/electrical_system.py --failures S    every single and double failure, one line each
  python3 models/energy/electrical_system.py --loads shared  use the placeholder loads in inputs.json instead
  python3 models/energy/electrical_system.py --json FILE     also save every result

Aircraft:  T turboprop with two engine-driven generators
           H hydrogen fuel cells and electric motors; the propulsion supply also runs the house loads
           S the same, but house loads run from their own solar-charged batteries
"House loads" means instruments, radios, pumps, lights and controls: everything except the propellers.

Shared numbers come from inputs.json. Loads and approved-battery data come from models/systems.
The numbers only this script needs are in OWN, each with a source or marked as an estimate.
"""
import argparse, functools, itertools, json, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "systems"))
import electrical_sizing as es                                       # noqa: E402

SHARED = json.loads((HERE / "inputs.json").read_text())
R5 = "future-energy/5-solar-surfaces.md"
# name: (worst for solar, middle, best for solar, source)
OWN = {
    "small_fit_m2": (4, 8, 12, R5 + " section 11"),
    "full_cover_drag": (0.03, 0.01, 0.0, R5 + " section 11: share of zero-lift drag if the full area is covered"),
    "flight_performance": (0.70, 0.80, 0.88, "estimate: dirt, curve, heat, mismatch; panels run cooler in flight"),
    "flight_sky": (0.50, 0.85, 1.00, "estimate: share of clear-sky light that reaches the aircraft"),
    "parked_performance": (0.60, 0.70, 0.75, R5 + " section 11"),
    "controller_efficiency": (0.94, 0.96, 0.98, "Genasun GVB-8 data sheet lists 95-99%"),
    "generator_chain": (0.80, 0.70, 0.60, R5 + " section 6 uses 0.70, shaft to 28 V"),
    "fuel_kg_per_shaft_kwh": (0.33, 0.353, 0.38, R5 + " section 6 uses 0.353"),
    "fuel_cell_efficiency": (0.55, 0.50, 0.45, "future-energy report 7 uses 0.50, lower heating value"),
    "dcdc_efficiency": (0.96, 0.94, 0.92, "Vicor 270 to 28 V part: 96% peak; less in service, estimate"),
    "flights_per_year": (100, 200, 400, "estimate"),
    "night_share": (0.4, 0.2, 0.0, "estimate: share of flights after dark"),
    "idle_kg_h_per_engine": (45, 66, 95, "24% of full-power fuel (propulsion README) x 783 kW; 95 is a PT6A-67 forum report"),
    "camp_kwh_day": (1, 4, 8, R5 + " section 11, parked load with people using the aircraft"),
}
CRUISE_KT, CRUISE_M = 120, 3000                                      # propulsion README section 6; altitude is ours
FLIGHT_H, H2_KWH_KG = 2.5, 33.3                                      # 300 nm at 120 kt; hydrogen lower heating value
H2_CONTROL_W = 500                                                   # hydrogen valves, sensors, controls. Estimate
LIGHT_PACK_WH_KG = 176                                               # finished aircraft pack, future-energy report 5
BUFFER_KWH = 5                                                       # battery beside each fuel cell, usable. Estimate
H2_TANK_FRACTION = 0.21                                              # hydrogen / (hydrogen + tank), propulsion README
SITES = {                                                            # latitude, day of year, kWh/m2/day (NASA POWER, R5)
    "Galapagos, average": (-0.9, 80, 5.71), "Galapagos, 1 day in 20": (-0.9, 80, 4.26),
    "St. Louis, June": (38.6, 172, 6.42), "St. Louis, December": (38.6, 355, 1.81),
    "St. Louis, poor day": (38.6, 355, 1.26)}
CASES = ("low", "mid", "high")
G, STEP_H = 9.81, 0.1


def own(name, case="mid"): return OWN[name][CASES.index(case)]


def shared(name, case="mid", big_is_good=True):
    d = SHARED[name]
    if case == "mid" or "low" not in d: return d["value"]
    return d["high" if (case == "high") == big_is_good else "low"]


# ---------------------------------------------------------------- sunlight and flight
@functools.lru_cache(None)
def clear_sky(lat, day, hour, alt_m=0.0):
    """Clear-sky light on a level surface, W/m2: Meinel beam formula plus 10% scattered light."""
    dec = math.radians(23.45) * math.sin(2 * math.pi * (284 + day) / 365)
    la = math.radians(lat)
    s = math.sin(la) * math.sin(dec) + math.cos(la) * math.cos(dec) * math.cos(math.radians(15 * (hour - 12)))
    if s <= 0.01: return 0.0
    el = math.degrees(math.asin(s)); am = 1 / (s + 0.50572 * (el + 6.07995) ** -1.6364)
    k = 0.14 * alt_m / 1000
    return 1.1 * s * 1353 * ((1 - k) * 0.7 ** (am ** 0.678) + k)


def rho(alt_m): return 1.225 * (1 - 2.25577e-5 * alt_m) ** 4.2559


def shaft_kw(mass=None, kt=CRUISE_KT, drag_add=0.0):
    m = mass or SHARED["mass_kg"]["value"]; v = kt * 0.514444; q = 0.5 * rho(CRUISE_M) * v * v
    d = q * shared("drag_area_m2") * (1 + drag_add) + (m * G) ** 2 / (q * math.pi * shared("span_m") ** 2 * shared("span_efficiency"))
    return d * v / shared("propeller_efficiency") / 1000


def carry_w_per_kg(kt=CRUISE_KT):
    """Extra shaft watts for each kilogram, at the same speed. Only lift drag grows with weight."""
    m = SHARED["mass_kg"]["value"]; return shaft_kw(m, kt) * 1000 - shaft_kw(m - 1, kt) * 1000


def fit(size, case):
    a = shared("usable_panel_area_m2", case) if size == "full" else own("small_fit_m2", case) if size == "small" else 0.0
    kg = a * shared("panel_mass_kg_m2", case, big_is_good=False)
    drag = own("full_cover_drag", case) * a / shared("usable_panel_area_m2", case)
    return {"m2": a, "kg": kg, "drag": drag, "peak_kw": a * shared("panel_efficiency", case), "eff": shared("panel_efficiency", case)}


def flight_solar_w(f, case, site, hour, alt):
    la, d, _ = SITES[site]
    return clear_sky(la, d, hour % 24, alt) * f["m2"] * f["eff"] * own("flight_performance", case) * own("flight_sky", case) * own("controller_efficiency", case)


def parked_solar_w(f, case, site, hour):
    la, d, kwh = SITES[site]
    clear = sum(clear_sky(la, d, (i + .5) * STEP_H) for i in range(round(24 / STEP_H))) * STEP_H / 1000
    return clear_sky(la, d, hour % 24) * kwh / clear * f["m2"] * f["eff"] * own("parked_performance", case) * own("controller_efficiency", case)


# ---------------------------------------------------------------- loads
ROWS = es.loads(); LOADS = "sheet"
FLYING = ("taxi_water", "takeoff_climb", "cruise_day", "cruise_night_ice", "approach_landing")


def load_w(phase, craft="T", keep=None):
    if LOADS == "shared" and phase in FLYING: return SHARED["cruise_electrical_load_w"]["value"]
    if LOADS == "shared" and phase == "emergency_flight": return SHARED["essential_load_w"]["value"]
    ok = es.after_shedding(2 if phase == "emergency_flight" else 0)
    w = es.average_w(ROWS, phase, lambda r: ok(r) and (craft == "T" or r["system"] != "Fuel and engine") and (keep is None or keep(r)))
    return w + (H2_CONTROL_W if craft != "T" and keep is None and phase in FLYING + ("start", "emergency_flight") else 0)


def profile(ice=False, cruise_h=FLIGHT_H):
    """(phase, hours, altitude in m). Loading follows the flight."""
    return [("preflight", .5, 0), ("start", .1, 0), ("taxi_water", .2, 0), ("takeoff_climb", .3, CRUISE_M / 2),
            ("cruise_night_ice" if ice else "cruise_day", cruise_h, CRUISE_M), ("approach_landing", .3, CRUISE_M / 2), ("loading", 1.0, 0)]


def fly(craft, size="full", case="mid", site="Galapagos, average", start=10.0, ice=False, bank_kwh=None, cruise_h=FLIGHT_H):
    """One flight in 6-minute steps. Returns energy totals in kWh and an hour-by-hour list."""
    f = fit(size, case); steps = [(p, a) for p, h, a in profile(ice, cruise_h) for _ in range(round(h / STEP_H))]
    cap = bank_kwh if bank_kwh is not None else (3 * es.usable_wh("lithium") / 1000)
    soc, t = cap, start
    tot = dict.fromkeys(("load", "solar", "solar_direct", "solar_stored", "solar_to_propulsion", "solar_wasted", "battery", "source", "short"), 0.0); hours = {}
    for phase, alt in steps:
        L = load_w(phase, craft) * STEP_H / 1000; S = flight_solar_w(f, case, site, t + STEP_H / 2, alt) * STEP_H / 1000
        if craft == "S" and L < 0: L = 0
        x = dict.fromkeys(tot, 0.0); x["load"], x["solar"] = L, S
        x["solar_direct"] = min(L, S); need, extra = L - x["solar_direct"], S - x["solar_direct"]
        room = (cap - soc) / 0.95; x["solar_stored"] = min(extra, room); soc += x["solar_stored"] * 0.95; extra -= x["solar_stored"]
        running = phase in FLYING
        if craft == "H" and running: x["solar_to_propulsion"], extra = extra, 0.0
        x["solar_wasted"] = extra
        if craft != "S" and running: x["source"] = need                                   # generator or fuel cell carries the rest
        else: x["battery"] = min(need, soc); soc -= x["battery"]; x["short"] = need - x["battery"]
        for k in tot: tot[k] += x[k]
        h = hours.setdefault(int(t), dict.fromkeys(tot, 0.0) | {"phases": [], "soc": 0})
        for k in tot: h[k] += x[k]
        h["soc"] = 100 * soc / cap if cap else 0
        if phase not in h["phases"]: h["phases"].append(phase)
        t += STEP_H
    return tot | {"soc_end": soc, "cap": cap}, hours


# ---------------------------------------------------------------- what it saves, after paying for weight and drag
def h2_kg(kwh_bus, case="mid"): return kwh_bus / (own("fuel_cell_efficiency", case) * H2_KWH_KG)


def carry(kg, drag, craft, case, cruise_h=FLIGHT_H):
    """Fuel or hydrogen burned per flight to carry extra weight and drag."""
    kwh = (carry_w_per_kg() * kg / 1000 + shaft_kw(drag_add=drag) - shaft_kw()) * cruise_h
    return kwh * own("fuel_kg_per_shaft_kwh", case) if craft == "T" else h2_kg(kwh / shared("electric_drive_efficiency"), case)


def saving(craft, size, case, start=10.0, ice=False, bank=None, extra_kg=0.0):
    """Gross and net kg per flight against the same aircraft with no solar. S is compared with H without solar."""
    f = fit(size, case); t, _ = fly(craft, size, case, start=start, ice=ice, bank_kwh=bank)
    if craft == "T":
        base = fly("T", "none", case, start=start, ice=ice)[0]
        gross = (base["source"] - t["source"]) / own("generator_chain", case) * own("fuel_kg_per_shaft_kwh", case)
    else:
        base = fly("H", "none", case, start=start, ice=ice)[0]; dc = own("dcdc_efficiency", case)
        gross = h2_kg((base["source"] - t["source"]) / dc + t["solar_to_propulsion"] * dc, case)
    cost_kg, cost_drag = carry(f["kg"] + extra_kg, 0, craft, case), carry(0, f["drag"], craft, case)
    return {"gross": gross, "weight": cost_kg, "drag": cost_drag, "net": gross - cost_kg - cost_drag, "panel_kg": f["kg"]}


def separate_bank(ice=True, reserve_h=0.5):
    """Battery that runs every house load for a dark flight, then the emergency load for a reserve."""
    kwh = fly("S", "none", ice=ice, start=20, bank_kwh=1e9)[0]["battery"] + load_w("emergency_flight", "S") / 1000 * reserve_h
    approved = es.BATTERIES["lithium"]; base = 2 * approved[1]                            # two main batteries it replaces
    out = {"usable_kwh": kwh}
    for name, whkg in (("approved", approved[0] / approved[1]), ("light", LIGHT_PACK_WH_KG)):
        kg = kwh * 1000 / es.USABLE / whkg; out[name + "_kg"] = kg; out[name + "_added_kg"] = max(0, kg - base)
    return out


def yearly(craft, size, case, bank=None, extra_kg=0.0):
    n, night = own("flights_per_year", case), own("night_share", case)
    d, k = saving(craft, size, case, bank=bank, extra_kg=extra_kg), saving(craft, size, case, start=20, bank=bank, extra_kg=extra_kg)
    return {"net": n * ((1 - night) * d["net"] + night * k["net"]), "flush": n * ((1 - night) * (d["net"] + d["drag"]) + night * (k["net"] + k["drag"])),
            "gross": n * ((1 - night) * d["gross"] + night * k["gross"])}


def days_away(craft, size, case, site, bank_kwh, every=2, ice=False, days=14, camp=0.0, start=10.0):
    """Hour-by-hour life of the house battery: a flight every few days, moored in between."""
    f = fit(size, case); soc = bank_kwh; use = sun = backup = wasted = 0.0; low = bank_kwh; trace = []
    for day in range(days):
        plan = [(p, a) for p, h, a in profile(ice) for _ in range(round(h / STEP_H))] if day % every == 0 else []
        for i in range(round(24 / STEP_H)):
            t = i * STEP_H; j = i - round(start / STEP_H); flying = 0 <= j < len(plan)
            w = load_w(plan[j][0], craft) if flying else load_w("moored", craft) + camp * 1000 / 24
            s = flight_solar_w(f, case, site, t + .05, plan[j][1]) if flying else parked_solar_w(f, case, site, t + .05)
            use += w * STEP_H / 1000; net = (s - w) * STEP_H / 1000
            soc += net * (0.95 if net > 0 else 1)
            if soc > bank_kwh: wasted += (soc - bank_kwh) / .95; soc = bank_kwh
            if soc < 0: backup += -soc; soc = 0.0
            sun += s * STEP_H / 1000; low = min(low, soc)
            if i % 10 == 9: trace.append(round(soc, 2))
    return {"use": use, "sun": sun, "backup": backup, "solar_share": 1 - (backup + bank_kwh - soc) / use, "lowest_kwh": low, "wasted": wasted, "trace": trace}


# ---------------------------------------------------------------- failures
def network(craft, tie=True, links=False):
    """Parts that can fail, and what feeds what. Each arrow passes current one way only."""
    feeds = [("BUS_L", "BUS_E"), ("BUS_R", "BUS_E"), ("BUS_E", "BUS_S"), ("BAT_A", "BUS_E"), ("BAT_B", "BUS_R"), ("BAT_S", "BUS_S"),
             ("PV_E", "BUS_E"), ("PV_R", "BUS_R"), ("PV_S", "BUS_S")]
    if craft == "T": feeds += [("ENG_L", "GEN_L"), ("ENG_R", "GEN_R"), ("GEN_L", "BUS_L"), ("GEN_R", "BUS_R"), ("GEN_L", "TIE"), ("GEN_R", "TIE"), ("TIE", "BUS_L"), ("TIE", "BUS_R")]
    else:
        feeds += [("FC_1", "HV_1"), ("FC_2", "HV_2"), ("BUF_1", "HV_1"), ("BUF_2", "HV_2")]
        if craft == "H": feeds += [("HV_1", "DCDC_1"), ("HV_2", "DCDC_2"), ("DCDC_1", "BUS_L"), ("DCDC_2", "BUS_R"), ("DCDC_1", "TIE"), ("DCDC_2", "TIE"), ("TIE", "BUS_L"), ("TIE", "BUS_R")]
        else: feeds += [("BAT_A", "BUS_L")] + ([("HV_1", "DCDC_1"), ("DCDC_1", "BUS_E")] if tie else [])
    if links: feeds += [("BAT_S", "BUS_E"), ("BAT_A", "BUS_R")]        # two crew-operated links, normally open
    return feeds, sorted({p for e in feeds for p in e})


def upstream(node, feeds, dead):
    if node in dead: return set()
    out = {node}
    for a, b in feeds:
        if b == node: out |= upstream(a, feeds, dead)
    return out


PRIMARY = {"T": ("ENG_L", "ENG_R"), "H": ("FC_1", "FC_2"), "S": ("FC_1", "FC_2")}


def outcome(craft, dead, solar_w, bank_kwh=None, tie=True, links=False):
    """What is still powered, and for how long, after the listed parts have failed."""
    feeds, _ = network(craft, tie, links); each = es.usable_wh("lithium")
    store = {"BAT_A": each, "BAT_B": each, "BAT_S": each, "BUF_1": BUFFER_KWH * 1000, "BUF_2": BUFFER_KWH * 1000}
    if bank_kwh: store["BAT_A"] = store["BAT_B"] = bank_kwh * 500
    share = {"PV_E": .4, "PV_R": .4, "PV_S": .2}
    up = {b: upstream(b, feeds, dead) for b in ("BUS_E", "BUS_R", "BUS_S")}
    def live(bus):                                                     # a solar controller needs a battery beside it to hold the voltage
        u = up[bus]; return bool(u & (set(store) | set(PRIMARY[craft])))
    bus = "BUS_E" if live("BUS_E") else "BUS_R" if live("BUS_R") else None
    pushes = {"T": sum(e not in dead for e in ("ENG_L", "ENG_R"))}.get(craft, sum(h not in dead and (f not in dead) for h, f in (("HV_1", "FC_1"), ("HV_2", "FC_2"))))
    if not bus: return {"side": "none", "minutes": 0, "propulsion": pushes}
    if up[bus] & set(PRIMARY[craft]): return {"side": "pilot" if bus == "BUS_E" else "copilot", "minutes": math.inf, "propulsion": pushes}
    need = load_w("emergency_flight", craft) if bus == "BUS_E" else 1.25 * es.average_w(ROWS, "cruise_day", lambda r: r["bus"] == "RIGHT" and r["system"] == "Avionics" and r["id"] != "AV15")
    wh = sum(store[s] for s in up[bus] if s in store); sun = solar_w * sum(share[p] for p in up[bus] if p in share)
    return {"side": "pilot" if bus == "BUS_E" else "copilot", "minutes": math.inf if sun >= need else 60 * wh / (need - sun), "propulsion": pushes}


def failures(craft, solar_w, n, fuel_out=False, bank_kwh=None, tie=True, links=False):
    """Counts results over every combination of n failed parts."""
    feeds, parts = network(craft, tie, links); base = PRIMARY[craft] if fuel_out else ()
    parts = [p for p in parts if p not in base and (solar_w or not p.startswith("PV"))]
    r = {"cases": 0, "unlimited": 0, "over_60": 0, "30_to_60": 0, "under_30": 0, "dark": 0, "dark_list": [], "shortest_min": math.inf}
    for c in itertools.combinations(parts, n):
        o = outcome(craft, set(c) | set(base), solar_w, bank_kwh, tie, links); m = o["minutes"]; r["cases"] += 1
        k = "dark" if m == 0 else "unlimited" if m == math.inf else "over_60" if m >= 60 else "30_to_60" if m >= 30 else "under_30"
        r[k] += 1; r["shortest_min"] = min(r["shortest_min"], m)
        if m == 0: r["dark_list"].append("+".join(c))
    return r


# ---------------------------------------------------------------- panels, wires and breakers
def string_design(cells=66):
    """Silicon string kept under 60 V on the coldest day and above charging voltage on the hottest."""
    voc, vmp, co_v, co_p = 0.73, 0.62, -0.0028, -0.0038               # typical good silicon cell per volt; estimate
    return {"cells": cells, "coldest_open_V": cells * voc * (1 + co_v * (-40 - 25)), "hottest_working_V": cells * vmp * (1 + co_p * (75 - 25)), "charge_V": 28.5}


def wires(peak_w, volts=28.0, metres=8.0, groups=3, drop=0.02):
    """Copper needed from the controllers to the bus. Checks voltage drop only; heating needs AC 43.13-1B charts."""
    amp = peak_w / volts / groups; area = 2.25e-8 * 2 * metres * amp / (drop * volts)
    return {"amps_per_group": amp, "mm2": area * 1e6, "kg_all": groups * area * 2 * metres * 8960 * 1.3, "breaker_A": amp * 1.25}


# ---------------------------------------------------------------- wiring diagram
def diagram(R):
    """The common 28 V system, drawn once, with the source boxes naming what each aircraft puts there."""
    INK, SUN, LOW, HIGH, BAT = "#1f2933", "#b45309", "#1d4ed8", "#b91c1c", "#15803d"; o = []
    size = lambda a: next(s for s in (5, 10, 15, 20, 25, 35, 50, 60, 80, 100, 125, 150, 200, 250) if s >= a)
    def text(x, y, s, px=13, col=INK, bold=False, mid=True):
        o.append(f'<text x="{x}" y="{y}" font-size="{px}" fill="{col}" text-anchor="{"middle" if mid else "start"}"{" font-weight=\"700\"" if bold else ""}>{s}</text>')
    def box(x, y, w, h, col, lines, fill="#ffffff"):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{col}" stroke-width="2"/>')
        top = y + h / 2 - (len(lines) - 1) * 8 + 4
        for i, s in enumerate(lines): text(x + w / 2, top + 16 * i, s, 13 if i == 0 else 12, col if i == 0 else INK, i == 0)
    def wire(pts, col, dash=False, arrow=True, gap=False):
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        if gap: o.append(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="9"/>')
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.5"{" stroke-dasharray=\"7 5\"" if dash else ""}{f" marker-end=\"url(#{col[1:]})\"" if arrow else ""}/>')
    def breaker(x, y, label="", side=1):
        o.append(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
        if label: text(x + 12 * side, y + 4, label, 12, INK, mid=False) if side > 0 else o.append(f'<text x="{x-12}" y="{y+4}" font-size="12" fill="{INK}" text-anchor="end">{label}</text>')
    def bus(x, y, w, name): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="3" fill="{LOW}"/>'); text(x + w / 2, y + 20, name, 14, "#ffffff", True)
    e = R["four_kinds_of_energy"]; amps = {k: size(R["wires"][k + " mid"]["breaker_A"]) for k in ("small", "full")}; s20 = {k: size(e[k + " mid"]["peak_kw"] * 1000 * .2 / 28 * 1.25) for k in amps}
    kw = lambda k, share: f"{e[k + ' mid']['peak_kw'] * share:.1f}"; wh = es.usable_wh("lithium") / 1000; big = R["separate_bank"]["night_and_ice"]["usable_kwh"] / 2
    text(600, 34, "One 28 V house system for all three aircraft", 21, INK, True)
    text(600, 56, "Arrows show the only direction current may flow. A small square is a breaker. Two sizes are given as: small 8 m\u00b2 fit / full 34 m\u00b2 fit.", 13)
    wire([(110, 395), (110, 440), (1090, 440), (1090, 395)], LOW, True, False)
    box(20, 90, 200, 120, HIGH, ["SOURCE 1", "T: engine 1, 28 V generator, 200 A", "H: fuel cell 1, \u00b1270 V bus,", "isolated converter to 28 V", "S: backup converter, normally open"])
    box(980, 90, 200, 120, HIGH, ["SOURCE 2", "T: engine 2, 28 V generator, 200 A", "H: fuel cell 2, \u00b1270 V bus,", "isolated converter to 28 V", "S: not connected"])
    wire([(120, 210), (120, 362)], LOW); breaker(120, 290, "250 A, one-way"); wire([(1080, 210), (1080, 362)], LOW); breaker(1080, 290, "250 A, one-way", -1)
    for x, name, bx, bn, b2 in ((250, "SOLAR GROUP E", 440, "BATTERY A", "pilot side"), (610, "SOLAR GROUP R", 800, "BATTERY B", "copilot side")):
        box(x, 90, 170, 62, SUN, [name, f"{kw('small', .4)} / {kw('full', .4)} kW peak", "each string under 60 V"]); wire([(x + 85, 152), (x + 85, 192)], SUN); breaker(x + 85, 168, "cut-off at tiles")
        box(x, 194, 170, 46, SUN, ["CHARGE CONTROLLER", "arc and hot-cell trip"]); wire([(x + 85, 240), (x + 85, 362)], LOW); breaker(x + 85, 290, f"{amps['small']} / {amps['full']} A")
        box(bx, 90, 160, 82, BAT, [bn, b2, f"T, H: {wh:.1f} kWh usable", f"S: {big:.1f} kWh" + (", also on LEFT" if bn[-1] == "A" else " usable")]); wire([(bx + 60, 172), (bx + 60, 362)], BAT); breaker(bx + 60, 290, "main")
    bus(30, 365, 190, "LEFT BUS"); bus(250, 365, 340, "ESSENTIAL BUS"); bus(620, 365, 550, "RIGHT BUS")
    wire([(220, 380), (247, 380)], LOW); wire([(620, 380), (593, 380)], LOW)
    text(850, 432, "bus tie: closes by itself when one source fails", 12)
    wire([(560, 172), (560, 330), (650, 330), (650, 362)], BAT, True); text(605, 322, "link 1", 12)
    box(20, 480, 210, 74, INK, ["LEFT LOADS", "cabin, lights, windshield heat 1", "dropped first in trouble"]); wire([(60, 395), (60, 478)], LOW); breaker(60, 415)
    box(250, 480, 210, 90, INK, ["ESSENTIAL LOADS", "pilot displays, radio 1, navigator 1,", "autopilot, pitot heat, gear pump", f"{load_w('emergency_flight'):.0f} W average in an emergency"]); wire([(350, 395), (350, 478)], LOW, gap=True); breaker(350, 415)
    box(900, 480, 270, 74, INK, ["RIGHT LOADS", "second set of displays, radio, navigator", "radar, propeller and windshield heat 2"]); wire([(1035, 395), (1035, 478)], LOW, gap=True); breaker(1035, 415)
    wire([(500, 395), (500, 612)], LOW, gap=True); breaker(500, 500, "one-way"); wire([(570, 612), (570, 398)], BAT, True, gap=True); text(610, 550, "link 2", 12)
    bus(440, 615, 420, "SURVIVAL BUS: always on, high in the aircraft")
    box(650, 480, 200, 74, SUN, ["SOLAR GROUP S", f"{kw('small', .2)} / {kw('full', .2)} kW peak", "own controller and cut-off"]); wire([(750, 554), (750, 612)], LOW); breaker(750, 585, f"{s20['small']} / {s20['full']} A")
    box(920, 592, 250, 76, BAT, ["SURVIVAL BATTERY", f"{wh:.1f} kWh usable, sealed, above", "the flooding line"]); wire([(920, 630), (863, 630)], BAT)
    box(150, 592, 240, 76, INK, ["SURVIVAL LOADS", "bilge pumps, water alarms, marine", "radio, tracker, anchor light"]); wire([(440, 630), (393, 630)], LOW); breaker(418, 630)
    o.append(f'<line x1="20" y1="694" x2="1180" y2="694" stroke="#9aa5b1"/>')
    for i, (c, d, s) in enumerate(((SUN, 0, "Panel wiring, under 60 V"), (LOW, 0, "28 V"), (BAT, 0, "Battery cable"), (LOW, 1, "Tie, normally open"), (BAT, 1, "Crew link, guarded switch, normally open"))):
        x = (20, 235, 330, 480, 675)[i]; wire([(x, 716), (x + 36, 716)], c, d, False); text(x + 44, 720, s, 13, INK, mid=False)
    for i, s in enumerate(("Solar never counts as the source that must work. Each controller sits beside a battery, because it cannot hold the bus steady alone.",
                           "Motor and fuel-cell controllers on H and S take power from both their own \u00b1270 V bus and the 28 V system, so flat house batteries cannot stop the motors.",
                           "First layout for discussion, made by electrical_system.py. Breaker sizes are estimates. Not approved for building.")): text(20, 750 + 20 * i, s, 13, INK, mid=False)
    heads = "".join(f'<marker id="{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in (SUN, LOW, HIGH, BAT))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 805" font-family="Helvetica, Arial, sans-serif" role="img">'
            '<title>House electrical system: solar groups, batteries, sources, buses and loads</title>'
            f'<defs>{heads}</defs><rect width="1200" height="805" fill="#ffffff"/>' + "\n".join(o) + "</svg>\n")


# ---------------------------------------------------------------- report
def results():
    R = {}; bank = separate_bank(True); bank_day = separate_bank(False); b = bank["usable_kwh"]
    R["aircraft"] = {f"shaft_kw_{k}kt": shaft_kw(kt=k) for k in (120, 160)} | {f"carry_w_per_kg_{k}kt": carry_w_per_kg(k) for k in (120, 160)}
    R["loads_w"] = {p: [load_w(p, c) for c in "TH"] for p in es.PHASES}
    R["separate_bank"] = {"night_and_ice": bank, "day_loads_only": bank_day}
    R["four_kinds_of_energy"] = {}
    for size in ("small", "full"):
        for c in CASES:
            f = fit(size, c); mean = sum(flight_solar_w(f, c, "Galapagos, average", h + .5, CRUISE_M) for h in range(8, 16)) / 8
            day = {s: sum(parked_solar_w(f, c, s, h + .5) for h in range(24)) / 1000 for s in SITES}
            R["four_kinds_of_energy"][f"{size} {c}"] = f | {"cruise_kw_8_to_16h": mean / 1000, "cruise_share_percent": 100 * mean / 1000 / (shaft_kw() / shared("electric_drive_efficiency")),
                "parked_kwh_day": day, "stored_kwh_three_approved_batteries": 3 * es.usable_wh("lithium") / 1000, "sun_in_30_min_kwh": mean / 2000}
    R["per_flight"], R["per_year"] = {}, {}
    for size in ("small", "full"):
        for c in CASES:
            for craft, kw in (("T", {}), ("H", {}), ("S approved", dict(bank=b, extra_kg=bank["approved_added_kg"])), ("S light", dict(bank=b, extra_kg=bank["light_added_kg"])),
                              ("S light, day size", dict(bank=bank_day["usable_kwh"], extra_kg=bank_day["light_added_kg"]))):
                R["per_flight"][f"{craft} {size} {c}"] = saving(craft[0], size, c, **kw); R["per_year"][f"{craft} {size} {c}"] = yearly(craft[0], size, c, **kw)
    R["fuel_per_flight_kg"] = {"T": shaft_kw() * FLIGHT_H * own("fuel_kg_per_shaft_kwh"), "H": h2_kg(shaft_kw() * FLIGHT_H / shared("electric_drive_efficiency"))}
    for k, v in R["per_flight"].items(): v["net_km"] = v["net"] / R["fuel_per_flight_kg"]["T" if k[0] == "T" else "H"] * CRUISE_KT * FLIGHT_H * 1.852
    out = 1000 * R["four_kinds_of_energy"]["full mid"]["cruise_kw_8_to_16h"] / shared("usable_panel_area_m2"); c = carry_w_per_kg()
    R["break_even"] = {"cruise_W_per_m2": out, "turboprop_kg_per_m2_if_all_used": out / own("generator_chain") / c,
        "hydrogen_kg_per_m2": out * own("dcdc_efficiency") * shared("electric_drive_efficiency") / c, "middle_drag_penalty_W_per_m2": 1000 * (shaft_kw(drag_add=own("full_cover_drag")) - shaft_kw()) / shared("usable_panel_area_m2")}
    R["separate_battery_no_panels"] = {n: saving("S", "none", "mid", bank=1e9, extra_kg=kg, ice=i, start=20 if i else 10)
        for n, kg, i in (("light, night size, night flight", bank["light_added_kg"], True), ("light, night size, day flight", bank["light_added_kg"], False),
                         ("light, day size, day flight", bank_day["light_added_kg"], False), ("approved, day size, day flight", bank_day["approved_added_kg"], False))}
    R["house_h2_per_flight_kg"] = {k: h2_kg(fly("H", "none", ice=i, start=20)[0]["source"] / own("dcdc_efficiency")) for k, i in (("day", False), ("night_ice", True))}
    R["days_away"] = {f"{size}, {s}, {'night and ice' if ice else 'day'}": {k: v for k, v in days_away("S", size, "mid", s, b, ice=ice, start=18.0 if ice else 10.0).items() if k != "trace"}
                      for size in ("small", "full") for s in ("Galapagos, average", "St. Louis, December") for ice in (False, True)}
    R["failures"] = {}
    for craft, tie, links in (("T", True, False), ("H", True, False), ("S", True, False), ("S", False, False), ("T", True, True), ("H", True, True), ("S", True, True)):
        for size in ("none", "small", "full"):
            w = 0 if size == "none" else 1000 * R["four_kinds_of_energy"][f"{size} mid"]["cruise_kw_8_to_16h"]
            for n, out in ((1, False), (2, False), (0, True), (1, True), (2, True)):
                R["failures"][f"{craft}{'' if tie else ' no backup link'}{' + manual links' if links else ''} | solar {size} | {'fuel gone + ' if out else ''}{n} failed"] = failures(craft, w, n, out, b if craft == "S" else None, tie, links)
    each = es.usable_wh("lithium"); moored, parked = load_w("moored") * 24, load_w("parked") * 24
    small = R["four_kinds_of_energy"]["small mid"]["parked_kwh_day"]; start_wh = next(r for r in ROWS if r["id"] == "FU04")["watts_each"] * 60 / 3600
    R["ground"] = {"parked_wh_day": parked, "moored_wh_day": moored, "days_to_flat_parked": 3 * each / parked, "days_to_flat_moored": 3 * each / moored,
        "days_to_flat_moored_survival_battery_only": each / moored, "both_engine_starts_wh": start_wh, "starts_per_day_small_fit": {s: v * 1000 / start_wh for s, v in small.items()},
        "bilge_pumps_nonstop_small_fit": {s: (v * 1000 - moored) / (96 * 24) for s, v in small.items()},
        "battery_heating_kwh_day_25C_colder": 1.5 * 25 * 24 / 1000,
        "idle_fuel_avoided_kg_per_half_hour": [own("idle_kg_h_per_engine", c) / 2 for c in CASES], "loading_kwh_per_hour": load_w("loading") / 1000,
        "camp_year_100_days": {c: {"kwh": 100 * own("camp_kwh_day", c), "hydrogen_kg": h2_kg(100 * own("camp_kwh_day", c) / own("dcdc_efficiency", c), c)} for c in CASES}}
    R["generator_vs_solar"] = {"installed_kw": 2 * R_GEN() * es.BUS_V / 1000, "day_load_kw": load_w("cruise_day") / 1000, "night_ice_load_kw": load_w("cruise_night_ice") / 1000,
        "fuel_for_day_loads_kg_h": load_w("cruise_day") / 1000 / own("generator_chain") * own("fuel_kg_per_shaft_kwh")}
    ld = math.sqrt(math.pi * shared("span_m") ** 2 * shared("span_efficiency") / (4 * shared("drag_area_m2"))); W = SHARED["mass_kg"]["value"] * G
    v = math.sqrt(2 * W / rho(CRUISE_M / 2) * math.sqrt(1 / (math.pi * shared("span_m") ** 2 * shared("span_efficiency") * shared("drag_area_m2")))) ; glide_s = CRUISE_M * ld / v
    chain = shared("electric_drive_efficiency") * shared("propeller_efficiency"); full = R["four_kinds_of_energy"]["full mid"]["cruise_kw_8_to_16h"]
    R["emergency"] = {"best_glide_ratio": ld, "glide_km_from_3000m": CRUISE_M * ld / 1000, "glide_minutes": glide_s / 60, "house_wh_needed_in_glide": load_w("emergency_flight") * glide_s / 3600,
        "extra_m_from_full_solar_as_thrust": full * 1000 * glide_s * chain / (W / ld), "extra_km_per_stored_kwh_as_thrust": 3.6e6 * chain / (W / ld) / 1000,
        "house_minutes_two_batteries_night": 60 * 2 * each / load_w("emergency_flight"), "house_minutes_three_batteries_night": 60 * 3 * each / load_w("emergency_flight")}
    R["string"] = string_design(); R["wires"] = {k: wires(1000 * R["four_kinds_of_energy"][k]["peak_kw"]) for k in ("small mid", "full mid", "full high")}
    R["wires"]["full high at 270 V"] = wires(1000 * R["four_kinds_of_energy"]["full high"]["peak_kw"], volts=270)
    R["checks"] = checks(R)
    return R


def R_GEN(): return es.pick_generator(ROWS)[2]


def checks(R):
    """Each sum done a second way."""
    t, _ = fly("H"); m = SHARED["mass_kg"]["value"]; v = CRUISE_KT * .514444; q = .5 * rho(CRUISE_M) * v * v
    hand = 2 * m * G * G / (q * math.pi * shared("span_m") ** 2 * shared("span_efficiency")) * v / shared("propeller_efficiency")
    e = R["four_kinds_of_energy"]["full mid"]["parked_kwh_day"]["Galapagos, average"]
    f = fit("full", "mid"); sheet = json.loads((HERE.parent / "systems" / "electrical_results.json").read_text())
    c = {"solar energy balances": abs(t["solar"] - t["solar_direct"] - t["solar_stored"] - t["solar_to_propulsion"] - t["solar_wasted"]) < 1e-9,
         "load energy balances": abs(t["load"] - t["solar_direct"] - t["source"] - t["battery"] - t["short"]) < 1e-9,
         "carrying cost matches its formula within 0.1%": abs(hand / carry_w_per_kg() - 1) < 1e-3,
         "parked energy matches area x sun x efficiency within 1%": abs(e / (f["m2"] * 5.71 * f["eff"] * own("parked_performance") * own("controller_efficiency")) - 1) < .01,
         "clear-sky day is brighter than every average day": all(sum(clear_sky(a, d, h + .5) for h in range(24)) / 1000 > k for a, d, k in SITES.values()),
         "night flight gets no solar": fly("H", start=20)[0]["solar"] == 0,
         "string stays under 60 V cold and above charging voltage hot": R["string"]["coldest_open_V"] < 60 and R["string"]["hottest_working_V"] > R["string"]["charge_V"]}
    if LOADS == "sheet": c["loads match the systems group's own totals"] = all(abs(load_w(p) - sheet["phase_average_w"][p]) < 1 for p in ("cruise_day", "cruise_night_ice", "moored"))
    return c


def show(R):
    n = lambda x, d=2: "no limit" if x == math.inf else f"{x:.{d}f}"
    a = R["aircraft"]; print(f"Loads from: {LOADS}. Cruise {CRUISE_KT} kt at {CRUISE_M} m needs {a['shaft_kw_120kt']:.0f} kW of shaft power. Each extra kg costs {a['carry_w_per_kg_120kt']:.0f} W ({a['carry_w_per_kg_160kt']:.0f} W at 160 kt).")
    print("House loads, W (turboprop / hydrogen):", ", ".join(f"{p} {x[0]:.0f}/{x[1]:.0f}" for p, x in R["loads_w"].items()))
    print("\n1. FOUR KINDS OF ENERGY\nfit          m2    kg  peak kW  cruise kW  % of cruise  parked kWh/day: tropics / Dec / poor   in 30 min kWh")
    for k, v in R["four_kinds_of_energy"].items():
        p = v["parked_kwh_day"]; print(f"{k:10s} {v['m2']:4.0f} {v['kg']:5.0f} {v['peak_kw']:7.1f} {v['cruise_kw_8_to_16h']:9.2f} {v['cruise_share_percent']:11.2f}   {p['Galapagos, average']:20.1f} / {p['St. Louis, December']:.1f} / {p['St. Louis, poor day']:.1f} {v['sun_in_30_min_kwh']:18.2f}")
    print(f"Stored aboard in three approved batteries: {v['stored_kwh_three_approved_batteries']:.1f} kWh usable")
    for k, v in R["separate_bank"].items(): print(f"Separate battery, {k}: {v['usable_kwh']:.1f} kWh usable, {v['approved_kg']:.0f} kg approved type (+{v['approved_added_kg']:.0f}), {v['light_kg']:.0f} kg light pack (+{v['light_added_kg']:.0f})")
    fuel = R["fuel_per_flight_kg"]; print(f"\n2. SAVED PER 300 nm DAY FLIGHT, kg (T jet fuel of {fuel['T']:.0f}; H and S hydrogen of {fuel['H']:.0f})   and per year\naircraft and fit               gross  -weight   -drag     net  net km | net/yr  net/yr if panels add no drag")
    for k, v in R["per_flight"].items():
        y = R["per_year"][k]; print(f"{k:28s} {v['gross']:7.3f} {v['weight']:8.3f} {v['drag']:7.3f} {v['net']:7.3f} {v['net_km']:7.1f} | {y['net']:6.0f} {y['flush']:6.0f}")
    print("Hydrogen used by house loads per flight, kg:", {k: round(x, 2) for k, x in R["house_h2_per_flight_kg"].items()})
    print("Separate battery with no panels, charged from shore, net kg of hydrogen per flight:", {k: round(v["net"], 3) for k, v in R["separate_battery_no_panels"].items()})
    print("Break-even panel weight in cruise:", rnd(R["break_even"]))
    print("\n3. FOURTEEN DAYS AWAY, separate battery, flight every second day\ncase                                              used  sun made  backup needed  solar share")
    for k, v in R["days_away"].items(): print(f"{k:48s} {v['use']:5.1f} {v['sun']:9.1f} {v['backup']:12.1f} {100*v['solar_share']:11.0f}%")
    print("\n4. FAILURES: how many combinations leave the pilots with instrument power, by day\ncase                                                    cases no limit  >60   30-60  <30  none  shortest min")
    for k, v in R["failures"].items(): print(f"{k:55s} {v['cases']:4d} {v['unlimited']:7d} {v['over_60']:6d} {v['30_to_60']:6d} {v['under_30']:5d} {v['dark']:5d}  {n(v['shortest_min'],0)}  {', '.join(v['dark_list'][:4])}")
    for t in ("ground", "generator_vs_solar", "emergency", "string", "wires", "checks"): print("\n" + t.upper().replace("_", " ")); [print("  ", k, ":", json.dumps(rnd(v))) for k, v in R[t].items()]


def show_failures(craft):
    solar = 1000 * results()["four_kinds_of_energy"]["small mid"]["cruise_kw_8_to_16h"]; bank = separate_bank(True)["usable_kwh"] if craft == "S" else None
    say = lambda o: f"{o['side']:8s}{'no limit' if o['minutes'] == math.inf else str(round(o['minutes'])) + ' min':>9s}"
    print(f"Aircraft {craft}, small panel fit. Which pilot's instruments have power, and for how long.\nfailed                 engines or motors left   at night            in daylight")
    parts = network(craft)[1]
    for n in (1, 2):
        for c in itertools.combinations(parts, n):
            d, k = outcome(craft, set(c), solar, bank), outcome(craft, set(c), 0, bank); print(f"{'+'.join(c):22s} {d['propulsion']:12d}             {say(k)}   {say(d)}")


def rnd(x):
    if isinstance(x, dict): return {k: rnd(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [rnd(v) for v in x]
    return ("no limit" if x == math.inf else round(x, 3)) if isinstance(x, float) else x


def show_hours(craft, size, case, site, start, ice):
    b = separate_bank(True)["usable_kwh"] if craft == "S" else None
    t, hours = fly(craft, size, case, site, start, ice, b)
    print(f"Aircraft {craft}, {size} fit, {case} case, {site}. kWh in each clock hour. 'source' is the generator or fuel cell.\nhour  load  solar  used now  stored  to propellers  wasted  source  battery  charge  phases")
    for h, v in hours.items(): print(f"{h%24:02d}   {v['load']:5.2f} {v['solar']:6.2f} {v['solar_direct']:8.2f} {v['solar_stored']:7.2f} {v['solar_to_propulsion']:13.2f} {v['solar_wasted']:7.2f} {v['source']:7.2f} {v['battery']:8.2f} {v['soc']:6.0f}%  {', '.join(v['phases'])}")
    print("total", {k: round(v, 2) for k, v in t.items()})


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--hours", choices="THS"); p.add_argument("--failures", choices="THS"); p.add_argument("--fit", default="full", choices=("none", "small", "full")); p.add_argument("--case", default="mid", choices=CASES)
    p.add_argument("--site", default="Galapagos, average", choices=SITES); p.add_argument("--start", type=float, default=10); p.add_argument("--ice", action="store_true")
    p.add_argument("--loads", default="sheet", choices=("sheet", "shared")); p.add_argument("--json"); p.add_argument("--no-svg", action="store_true")
    o = p.parse_args(); LOADS = o.loads
    if o.hours: show_hours(o.hours, o.fit, o.case, o.site, o.start, o.ice); sys.exit()
    if o.failures: show_failures(o.failures); sys.exit()
    r = results(); show(r)
    if not o.no_svg: (HERE / "wiring-diagram.svg").write_text(diagram(r))
    if o.json: pathlib.Path(o.json).write_text(json.dumps(rnd(r), indent=1))
    sys.exit(0 if all(r["checks"].values()) else 1)
