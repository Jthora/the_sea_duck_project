"""Runs every solar and energy script in order, then joins the main results in one place. Estimates only.

Run from the project folder:
  source tools/setup/activate.sh
  python models/energy/run_all.py              about a minute and 400 MB, because of the sunlight model
  python models/energy/run_all.py --no-sun     a few seconds, plain Python; uses the sun_results.csv already here
  python models/energy/run_all.py --compare    also repeats everything with the first-round inputs, one change at a time
  python models/energy/run_all.py --out FILE   also saves the joined table as CSV

Every script reads inputs.json. An entry's 'before' holds its first-round value, which --compare uses in a
temporary copy, so nothing here is overwritten with old results. Values are low / middle / high, and low is
always the least favourable case for solar.
"""
import argparse, contextlib, csv, importlib.util, io, json, math, pathlib, re, shutil, subprocess, sys, tempfile, time

ROOT = pathlib.Path(__file__).resolve().parents[2]
E, SOLAR = "models/energy", "docs/research/solar-think-tank"
CASES = ("low", "middle", "high")
ELECTRICAL_JSON = f"{E}/electrical_system_results.json"
AIRCRAFT = (("battery", "Battery-electric"), ("hydrogen", "Hydrogen-electric"), ("hydrogen+battery", "Hydrogen, separate battery"), ("turboprop", "Turboprop"))
STAGES = (("first round", ()),                                       # inputs changed, one group at a time
          ("+ panel area and parked output (member 1)", ("usable_panel_area_m2", "parked_system_factor")),
          ("+ panel weight and efficiency (member 2)", ("panel_mass_kg_m2", "panel_efficiency")),
          ("+ electrical loads (credibility group)", ("essential_load_w", "cruise_electrical_load_w")),
          ("+ empty weight (credibility group) = now", ("empty_mass_kg",)))
SMALL_FIT, TRIP_KM = 8, 555.6                                        # m2, member 3; km, 300 nautical miles
EDGE_DRAG_M2_PER_M2 = .00015                                         # member 2, "Changes for the shared inputs": 0.0001 to 0.0002


# ---------------------------------------------------------------- running
def steps(sun):
    py = sys.executable
    return ([("1 sun and surfaces", [py, f"{E}/sun.py"])] if sun else []) + [
        ("2 skin and structure", None),                              # its script lives inside the report
        ("3 electrical system", [py, f"{E}/electrical_system.py", "--no-svg", "--json", ELECTRICAL_JSON]),
        ("4 range and cruise", [py, f"{E}/range.py"]),
        ("5 emergencies", [py, f"{E}/emergency.py"]),
        ("6 ground power", [py, f"{E}/ground_power.py"])]


def run(root, sun, say=print):
    """Runs all scripts inside root. Stops at the first failure, because later tables would mix old and new results."""
    printed = {}
    for name, cmd in steps(sun):
        t = time.time()
        if cmd is None:
            code = re.search(r"^```python\n(.*?)^```", (root / SOLAR / "2-skin-and-structure.md").read_text(), re.S | re.M).group(1)
            cmd = [sys.executable, "-c", code]
        r = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
        if r.returncode: sys.exit(f"{name} FAILED\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
        printed[name] = r.stdout; say(f"  ok  {name:22} {time.time() - t:5.1f} s")
    return printed


def module(root, name):
    s = importlib.util.spec_from_file_location("energy_" + name, root / E / (name + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def copy_tree(to, new_names):
    """A temporary copy whose inputs are first-round values, except for the names listed."""
    for d in ("energy", "systems", "concept"): shutil.copytree(ROOT / "models" / d, to / "models" / d, ignore=shutil.ignore_patterns("__pycache__", "*.html"))
    (to / SOLAR).mkdir(parents=True)
    for f in ("2-skin-and-structure.md", "panel-designs.csv"): shutil.copy(ROOT / SOLAR / f, to / SOLAR / f)
    p = to / E / "inputs.json"; d = json.loads(p.read_text())
    for n, e in list(d.items()):
        if isinstance(e, dict) and "before" in e and n not in new_names: d[n] = e["before"]
    p.write_text(json.dumps(d))


# ---------------------------------------------------------------- reading
def table(root, name): return list(csv.DictReader((root / E / name).open()))


def read(root):
    """Pulls the main results out of the files the scripts wrote. Each value is (low, middle, high)."""
    R = {}; num = lambda x: math.inf if x == "no limit" else float(x) if x not in ("", None) else None
    rng = {(r["item"], r["quantity"], r["case"]): r["value"] for r in table(root, "range_results.csv") if r["section"] == "range" and r["speed_kt"] == "115"}
    for kind, _ in AIRCRAFT:
        for q in ("extra_km_if_simply_heavier", "extra_km_if_cargo_gives_way", "range_without_km", "km_per_day_parked", "km_per_week_parked", "saved_per_year_200_flights", "saved_per_year_400_flights", "solar_kw", "added_kg"):
            R[kind, q] = tuple(num(rng[kind, q, c]) for c in CASES)
    rg = module(root, "range")                                       # range.py prints only the full panel area, so ask it for the small fit here
    for kind, _ in AIRCRAFT: R[kind, "small_fit_km"] = tuple(rg.one(rg.load(c, usable_panel_area_m2=SMALL_FIT), kind, 115)["extra_km_if_simply_heavier"] for c in CASES)
    em = {(r["item"], r["quantity"]): tuple(num(r[c]) for c in CASES) for r in table(root, "emergency_results.csv") if r["section"] in ("solar", "afloat", "pack", "glide", "thrust")}
    for k, key in dict(sun_over_essential=("flight, day", "solar / essential load"), small_over_essential=("8 m2, flight, day", "solar / essential load"), sun_glide_m=("sun straight to motors from 3000 m", "extra glide"),
                       pack20_km=("20 kWh from 3000 m", "extra glide"), pack20_h=("20 kWh", "essential loads, no sun"), afloat_alone=("5 kWh", "days on battery alone"), afloat_small=("5 kWh + 8 m2", "days"),
                       panel_vs_battery_h=("panels against a battery of equal weight", "hours of essential load it would carry"), glide_km=("feathered from 3000 m", "still-air distance")).items(): R["emergency", k] = em[key]
    gr = {(r["section"], r["case"], r["item"]): tuple(num(r[c]) for c in ("low", "mid", "high")) for r in table(root, "ground_results.csv")}
    for k, key in dict(parked_kwh=("four energies", "tropics", "one day parked, full built-in area"), small_kwh=("supply", "Tropical atoll, average", "built-in, 8 m2"), clinic=("mission 1", "clinic: built-in full", "share of need met without a generator"),
                       clinic_small=("mission 1", "clinic: built-in 8 m2", "share of need met without a generator"), flat_days=("batteries", "moored", "days until flat with no panels")).items(): R["ground", k] = gr[key]
    for r in table(root, "ground_results.csv"):
        if r["section"] == "worth it" and "atoll" in r["case"] and "ground fuel saved less flight fuel, small petrol, charging" in r["item"]: R["ground", "year_" + ("small" if "8 m2" in r["item"] else "full")] = tuple(num(r[c]) for c in ("low", "mid", "high"))
    el = json.loads((root / ELECTRICAL_JSON).read_text())
    for craft in ("T", "H", "S light", "S approved"):
        for size in ("small", "full"): R["electrical", craft, size] = tuple(el["per_flight"][f"{craft} {size} {c}"]["net_km"] for c in ("low", "mid", "high"))
    hours = lambda k: num(str(el["failures"][k]["shortest_min"])) / 60
    for craft in "THS":
        for size in ("none", "small", "full"): R["electrical", craft, size, "hours"] = hours(f"{craft} | solar {size} | fuel gone + 0 failed")
    R["electrical", "cruise_kw"] = tuple(el["four_kinds_of_energy"][f"full {c}"]["cruise_kw_8_to_16h"] for c in ("low", "mid", "high"))
    R["electrical", "parked_kwh"] = tuple(el["four_kinds_of_energy"][f"full {c}"]["parked_kwh_day"]["Galapagos, average"] for c in ("low", "mid", "high"))
    R["electrical", "json"] = el; sun = table(root, "sun_results.csv"); L = ("low", "mid", "high")
    one = lambda l, **k: next(float(r["value"]) for r in sun if r["level"] == l and all(r[a] == b for a, b in k.items()))
    R["sun", "area"] = tuple(one(l, table="usable_area", part="all") for l in L)
    R["sun", "parked_kwh"] = tuple(one(l, table="energy_per_day", site="galapagos", state="parked", month="year", sky="mean", item="average of 8 headings") for l in L)
    R["sun", "cruise_kw"] = tuple(one(l, table="cruise_power", site="galapagos", month="year", sky="mean", item="09:00 to 15:00 solar time") for l in L)
    for k, n in dict(kg="installed panel weight", weight_kw="power to carry that weight", drag_kw="power for added drag", total_kw="total electric cruise power without panels").items(): R["sun", k] = tuple(one(l, table="carrying_cost", item=n + ", 115 knots") for l in L)
    R["sun", "net_kw"] = tuple(one(l, table="net_cruise_power", site="galapagos") for l in L)
    return R


# ---------------------------------------------------------------- printing
def f(x, d=1, sign=False):
    if x is None: return "-"
    if x == math.inf: return "no limit"
    if abs(x) >= 100: d = 0
    s = f"{x:{'+' if sign else ''},.{d}f}"; return s.lstrip("+-") if float(s.replace(",", "")) == 0 else s


def three(t, d=1, sign=False): return " / ".join(f(x, d, sign) for x in t)


def answers(R):
    """The owner's question for each kind of aircraft: rows of (part, aircraft, text)."""
    unit = {"battery": "kWh", "turboprop": "kg fuel"}; rows = []
    letter = {"hydrogen": "H", "hydrogen+battery": "S", "turboprop": "T"}
    for kind, name in AIRCRAFT:
        g = lambda q, d=1, s=False: three(R[kind, q], d, s)
        rows += [("Range in one flight, all panels, km", name, g("extra_km_if_simply_heavier", 1, True)), ("The same with 8 m2, km", name, g("small_fit_km", 1, True)),
                 ("Range from one parked day, km", name, g("km_per_day_parked")), ("Range from one parked week, km", name, g("km_per_week_parked")),
                 (f"Saved a year, 400 flights ({unit.get(kind, 'kg hydrogen')})", name, g("saved_per_year_400_flights", 0, True))]
        c = letter.get(kind)
        if c: rows.append(("Instruments after all generation stops, hours (night; day with 8 m2; day with all panels)", name, "; ".join(f(R["electrical", c, s, "hours"]) for s in ("none", "small", "full"))))
    allc = "All"
    rows += [("Solar divided by essential load, daylight, all panels", allc, three(R["emergency", "sun_over_essential"])), ("The same with 8 m2", allc, three(R["emergency", "small_over_essential"])),
             ("Extra glide from 3,000 m on sunlight alone, m", "All with motors", three(R["emergency", "sun_glide_m"], 0)), ("Extra glide from a 20 kWh battery, km", "All with motors", three(R["emergency", "pack20_km"])),
             ("Essentials on a 20 kWh battery, no sun, hours", allc, three(R["emergency", "pack20_h"])), ("Days afloat, 5 kWh and 8 m2", allc, three(R["emergency", "afloat_small"])),
             ("Tropical day parked, kWh, member 1", allc, three(R["sun", "parked_kwh"])), ("The same with 8 m2, kWh, member 6", allc, three(R["ground", "small_kwh"])),
             ("Clinic power met for 14 days, all panels, %", allc, three([100 * x for x in R["ground", "clinic"]], 0)), ("The same with 8 m2, %", allc, three([100 * x for x in R["ground", "clinic_small"]], 0)),
             ("Fuel saved a year at a tropical base after flying the panels, all, kg", allc, three(R["ground", "year_full"], 0, True)), ("The same with 8 m2, kg", allc, three(R["ground", "year_small"], 0, True))]
    return rows


def freshness():
    """Do the shared inputs still match the files they came from?"""
    I = json.loads((ROOT / E / "inputs.json").read_text()); out = []
    def check(name, where, get, tol=.01):
        p = ROOT / where
        if not p.exists(): out.append(f"  MISSING  {where}: {name} stays at {I[name]['value']} ({I[name]['status']})"); return
        x = get(p); ok = abs(x / I[name]["value"] - 1) < tol; out.append(f"  {'ok      ' if ok else 'CHANGED '} {name}: inputs {I[name]['value']}, source {x:.4g} ({where})")
    loads = lambda k: lambda p: json.loads(p.read_text())["phase_average_w"][k]
    check("empty_mass_kg", "analysis/AP-001_empty-weight/results/sea_duck.json", lambda p: json.loads(p.read_text())["empty_central"])
    for n, k in (("essential_load_w", "emergency_flight"), ("cruise_electrical_load_w", "cruise_day"), ("cruise_electrical_load_night_ice_w", "cruise_night_ice")): check(n, "models/systems/electrical_results.json", loads(k))
    check("usable_panel_area_m2", f"{E}/sun_results.csv", lambda p: next(float(r["value"]) for r in csv.DictReader(p.open()) if r["table"] == "usable_area" and r["part"] == "all" and r["level"] == "mid"))
    p = ROOT / "analysis/AP-005_closure/results/concept.json"        # whole-aircraft check; it takes our drag area as an input, so it cannot confirm it
    if p.exists():
        d = json.loads(p.read_text()); out.append(f"  compare  AP-005 gives {d['details']['empty_kg']:,} kg empty and uses {d['details']['drag_area_m2']} m2 of drag; inputs have {I['empty_mass_kg']['value']:,} and {I['drag_area_m2']['value']} ({I['drag_area_m2']['status']})" + ("" if (p.parents[1] / "README.md").exists() else ". Its report is not finished"))
    else: out.append(f"  MISSING  analysis/AP-005_closure/: drag_area_m2 stays at {I['drag_area_m2']['value']} ({I['drag_area_m2']['status']})")
    return out


def disagreements(root, R):
    """Where members differ on the same quantity, middle case. Both values stay; the reason is given."""
    rg = module(root, "range"); m = rg.load("middle"); q = .5 * rg.density(3000) * (115 * rg.KT) ** 2; per_m2 = q * 115 * rg.KT / m["propeller_efficiency"] / m["electric_drive_efficiency"] / 1000
    a = m["usable_panel_area_m2"]; share = lambda drag_m2: drag_m2 / (m["drag_area_m2"] * a / m["wing_area_m2"])
    drags = {"none (perfectly flush)": 0, "member 2, edge steps only": EDGE_DRAG_M2_PER_M2 * a, "member 4, 1% of small-parts drag, scaled by wing area": .01 * m["drag_area_m2"] * a / m["wing_area_m2"],
             "member 3, 1% of small-parts drag for whatever 'full' is": .01 * m["drag_area_m2"], "member 1, 1% of all drag at 34 m2, scaled": R["sun", "drag_kw"][1] / per_m2}
    print("\nWHERE MEMBERS DISAGREE (middle case, same shared inputs)")
    print(f"  Solar power in tropical cruise, kW: member 1 {R['sun', 'cruise_kw'][1]:.2f} (09:00-15:00, real shape); member 3 {R['electrical', 'cruise_kw'][1]:.2f} (08:00-16:00); members 4 and 5 {R['hydrogen', 'solar_kw'][1]:.2f} (700 W/m2 assumed)")
    print(f"  One tropical day parked, kWh: member 1 {R['sun', 'parked_kwh'][1]:.1f}; member 3 {R['electrical', 'parked_kwh'][1]:.1f}; member 4 {rg.day_kwh(m):.1f}; member 6 {R['ground', 'parked_kwh'][1]:.1f} (another island)")
    b = m["battery_usable_share"]; print(f"  Usable share of a battery: member 3 0.75; member 4 {b:.2f}; member 5 {R['emergency', 'pack20_h'][1] * json.loads((root / E / 'inputs.json').read_text())['essential_load_w']['value'] / 20000:.2f} (aged and cold)")
    print("  Drag added by the panels, then the net range that one calculator (range.py) gives for it, km in 556 km:")
    print(f"    {'':58}{'m2':>7}{'kW':>6}" + "".join(f"{n[:26]:>28}" for _, n in AIRCRAFT)); out = []
    for n, d in drags.items():
        v = rg.load("middle", panel_drag_share=share(d)); km = [rg.one(v, k, 115)["extra_km_if_simply_heavier"] for k, _ in AIRCRAFT]; out.append((n, d, d * per_m2, km))
        print(f"    {n:58}{d:7.4f}{d * per_m2:6.1f}" + "".join(f"{f(x, 1, True):>28}" for x in km))
    s = R["sun", "net_kw"][1] / R["sun", "total_kw"][1] * TRIP_KM
    print(f"  Net range in 556 km as each member works it out, all panels: hydrogen: member 1 {s:+.1f}, member 3 {R['electrical', 'H', 'full'][1]:+.1f} (120 kt), member 4 {R['hydrogen', 'extra_km_if_simply_heavier'][1]:+.1f};")
    print(f"    separate battery: member 3 {R['electrical', 'S light', 'full'][1]:+.1f} with a 176 Wh/kg pack or {R['electrical', 'S approved', 'full'][1]:+.1f} with approved batteries, sized for a night in ice; member 4 {R['hydrogen+battery', 'extra_km_if_simply_heavier'][1]:+.1f} with 10 kWh;")
    print(f"    turboprop: member 3 {R['electrical', 'T', 'full'][1]:+.1f}, member 4 {R['turboprop', 'extra_km_if_simply_heavier'][1]:+.1f}")
    print(f"  The same with 8 m2: hydrogen: member 3 {R['electrical', 'H', 'small'][1]:+.1f}, member 4 {R['hydrogen', 'small_fit_km'][1]:+.1f}; turboprop: member 3 {R['electrical', 'T', 'small'][1]:+.1f}, member 4 {R['turboprop', 'small_fit_km'][1]:+.1f}")
    return out


def closure(root):
    """What is left for fuel, hydrogen or battery with 1,000 kg of cargo and 200 kg of crew, and how far it goes with no reserve."""
    rg = module(root, "range"); I = json.loads((root / E / "inputs.json").read_text())["empty_mass_kg"]; m = rg.load("middle"); kwh = lambda gen=1.0, to=1.0: (rg.bus_kw(m, m["mass_kg"], 115, rg.density(3000), 0) * to + m["cruise_electrical_load_w"] / 1000 * gen) * TRIP_KM / (115 * 1.852)
    need = {"battery": kwh() / (m["battery_wh_kg"] * m["battery_usable_share"] / 1000), "hydrogen": kwh() / (33.3 * m["fuel_cell_efficiency"]) / m["tank_fraction"], "turboprop": kwh(1 / m["generator_efficiency"], m["electric_drive_efficiency"]) * m["fuel_kg_per_kwh"]}
    kit = m["usable_panel_area_m2"] * m["panel_mass_kg_m2"]; pack = m["separate_battery_kwh"] * 1000 / m["battery_wh_kg"]
    print(f"\nDOES THE AIRCRAFT STILL WORK? 1,000 kg cargo, 200 kg crew, no reserve. All panels weigh {kit:.0f} kg, 8 m2 {SMALL_FIT * m['panel_mass_kg_m2']:.0f} kg, a 10 kWh battery {pack:.0f} kg")
    print(f"  A 556 km trip needs: " + ", ".join(f"{k} {x:,.0f} kg" for k, x in need.items()) + " (hydrogen includes its tank, not its fuel cells)"); rows = []
    for e in sorted({I.get("before", I)["value"], *I.get("range_80_percent", []), I["value"]}):
        left = m["mass_kg"] - e - m["payload_kg"]; km = {k: max(0, left) / x * TRIP_KM for k, x in need.items()}; rows.append((e, left, km))
        print(f"  empty {e:,} kg: {left:+,.0f} kg left; " + (", ".join(f"{k} {x:,.0f} km" for k, x in km.items()) if left > 0 else "over the weight limit before any fuel"))
    return rows


def compare(sun):
    """First-round inputs, then one group of new inputs at a time. Works in temporary copies."""
    new, seen = [], []
    for i, (name, names) in enumerate(STAGES):
        new += names
        with tempfile.TemporaryDirectory() as t:
            root = pathlib.Path(t).resolve(); copy_tree(root, new); print(f"\nRepeating: {name}"); run(root, sun and i == 0, lambda s: None); seen.append((name, read(root)))
    known = {n for _, names in STAGES for n in names}; odd = [n for n, e in json.loads((ROOT / E / "inputs.json").read_text()).items() if isinstance(e, dict) and "before" in e and n not in known]
    if odd: print("  WARNING: changed inputs that no stage covers:", odd)
    if not sun: print("  Note: without the sunlight model, member 1's first-round figures below are a repeat of today's.")
    print("\nWHAT CHANGED EACH RESULT (middle case; range at 115 kt, km)")
    cols = [(f"{n[:22]}, flight", lambda R, k=k: R[k, "extra_km_if_simply_heavier"][1]) for k, n in AIRCRAFT] + [("battery-el., week parked", lambda R: R["battery", "km_per_week_parked"][1]), ("hydrogen, high case", lambda R: R["hydrogen", "extra_km_if_simply_heavier"][2]), ("clinic, all panels, %", lambda R: 100 * R["ground", "clinic"][1])]
    for c, g in cols: print(f"  {c:32}" + " -> ".join(f"{g(R):+.1f}" for _, R in seen))
    print("  order: " + " -> ".join(n for n, _ in seen))
    return seen[0][1]


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--no-sun", action="store_true"); a.add_argument("--compare", action="store_true"); a.add_argument("--out"); o = a.parse_args(); sun = not o.no_sun
    if sun and not importlib.util.find_spec("numpy"): print("numpy is missing, so sun.py is skipped and its last results are used. Run: source tools/setup/activate.sh"); sun = False
    print("SHARED INPUTS AGAINST THEIR SOURCES"); print("\n".join(freshness()))
    print("\nRUNNING"); printed = run(ROOT, sun); R = read(ROOT)
    print("\nPANEL BUILDS (member 2)"); print("\n".join("  " + s for s in printed["2 skin and structure"].splitlines() if re.match(r"[ABCD] |Carrying", s)))
    lines = answers(R); old = dict(((p, n), t) for p, n, t in answers(compare(sun))) if o.compare else {}
    print("\nANSWERS, low / middle / high. Range is at 115 kt with the solar kit carried as extra weight")
    for p, n, t in lines: print(f"  {p[:88]:88} {n:27} " + (f"{old[p, n]:34} -> " if old else "") + t)
    disagreements(ROOT, R); closure(ROOT)
    if o.out:
        with open(o.out, "w", newline="") as h: w = csv.writer(h); w.writerow(["question", "aircraft", "first round", "now"]); w.writerows([p, n, old.get((p, n), ""), t] for p, n, t in lines)


if __name__ == "__main__": main()
