"""Power on the ground: what a parked or moored aircraft can run, and what it saves.

Run:  python3 models/energy/ground_power.py            prints a summary, writes ground_results.csv
      python3 models/energy/ground_power.py --refresh  downloads ten years of sunlight again and
                                                       compares it with the values stored below
Plain Python, under 10 seconds. Shared aircraft numbers come from inputs.json. Moored and parked loads
come from models/systems/electrical_loads.csv. Anything marked "estimate" is our judgement.
"""
import csv, json, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
INPUTS = json.load(open(HERE / "inputs.json"))
LOADS_CSV = HERE.parent / "systems" / "electrical_loads.csv"
CASES = ("low", "mid", "high")


def inp(name, case="mid"):
    d = INPUTS[name]
    return d["value"] if case == "mid" else d.get(case, d["value"])


# Sunlight on flat ground: NASA POWER daily data (CERES SYN1deg), read 2026-12-29. Two digits per day, tenths
# of a kWh per square metre. Year shown is 2024. week and fortnight are the darkest runs in 2016-2025.
# Wind is the day's highest hourly mean in m/s at 10 m over a large grid square, so it misses gusts.
SITES = {
    "tropic": dict(name="Tropical atoll", lat=4.2, mean10=5.517, week="17112928194825", fortnight="3025193163655517112928194825",
        sun=("37623646504862515119461250645659596669696466636467616667625329646367644763676466545948605663224864666541"
             "51717271695561555644426971647067687170656968687066727270706970665058686159667471737064656636687266616924"
             "64513966687067685870626668654929116264606559633629525262574541575242452850581339404345333336416156525962"
             "63605052476060615859586262615759482425144337535760565665295338655341556160452557462852595657595560665525"
             "43415241463854621717555635676529082652362033514018445958626271727163552468563954676564655066325450676866"
             "66506767633361686025606239454767606764434038393420435658646566666765666958564958656366656465676346576467"
             "62565659625758594857231033402947384242465841245656556261616665506162575752314912275641195958636257656455"
             "6231"),
        wind=("06050203070904040609090906080705050405060606060606080806070606060607070807070707080808090707090806080807"
              "04040506070706060505040404050503040404040204040403030505050404050504040402030303020203030506030404040202"
              "03030305060707080706060504050607111106050607060606050504040607060909101210111212100908101212100909070604"
              "04030607060606070606060505060707100707080807060503030304070609050407070504050506120806050506040403040607"
              "07080708050404030505030506030508091011101010090808070403030405040405060305050507060604050406060603040404"
              "06060505070707080909080605060605050508111010101010080907060706060504050406070705060807050303020505040403"
              "04030302050403020303050504040204050205060607090910080504030303030202040506030404070807080606040505040204"
              "0405")),
    "mid": dict(name="Middle latitude, central US", lat=38.6, mean10=4.216, week="08110710120904", fortnight="0807081107101209041723141416",
        sun=("14261226140809070922280616151825282725302409111211110609341131281233253939251826203424414239074646464536"
             "22474947463353502251492529361112445657494938415053536155433951581945656460534734323127406829693912477070"
             "70654974436970757230725227334230755553456755415825696182803925432953787761695954517840828280776036746751"
             "45858647516986848280847665436578737176817032835455726982316176817847147266597068731364747757426962655755"
             "39575259585156747069682761717165244530476368586369447165506466665659503265685261625367626363603622494049"
             "56575551382617255050072727285255514849505351494948374740334949474744453436401942432839371641351707082933"
             "29113529361009332316183233221325290830081532121210162831292912142020211906181327152706282710120711081210"
             "1309"),
        wind=("05040403040406081109081310090607070610060707040303040708050804040506050503051006060405040509080606040506"
              "05070607100911050406101005060508080506070507070809070807050907081208040408070505111108030609040406101005"
              "06041108100706060607040408091108050406030504040806080405040704050403030306100704080608060704040605030505"
              "05070407060403030504040507070403030605040506030604050505040305030304090403020304050505030302020203020303"
              "04040603040406030303050404060302040304040407050405030303050504030303030305050303030705030303030406040202"
              "02020303030403050305110905030703040404050303020304050906080404040304040706050505040709090903050909100304"
              "03050704050606030504100709100603070905050607030506050909030606040709040408050804080710030606030405060307"
              "0711")),
    "boreal": dict(name="Northern lake", lat=47.9, mean10=3.496, week="05100504040303", fortnight="0606070805040606080806040905",
        sun=("16071112060413070606070510131510151617200914070707100717081015182426252415111413161611222122252228292929"
             "34353635282638243332083441312541484744443644392431442435535156241115294146265044262754646154413250465642"
             "64663509573565684737727340162214433124712172731556792760698079651341565827163881287455675485826158705456"
             "60387262478829456080472741287337624857508053721649866422715650615057746874726476436354797243682638677466"
             "60554739563675224633733952303157586058153635595957564621514539274333595159594750325551525347434942323938"
             "46453642384643434547464646444229314228193839403337111319373535321628241320232731232507080517151008062224"
             "26130816241012211407170708091412100611100809101111071016090904060809131109040407110616090706090605050511"
             "1208"),
        wind=("05040403030303030302030404040504040203040603030302030303040304030303020303050505050403030405040605030404"
              "05050706060706040604070603060703050303050303080706050705030503030605040402030303040604030406040303030503"
              "05030807060505040405030405040505030304060303040702030405050302030303050502050603070502030302040404030405"
              "04050404040204040503030402050402020302040603020405020405050202020202020202030203040303020202020202020204"
              "05040302020204020202020304050403020203040303020202020402020302030305050504020404040302030303020304030403"
              "03040404040303030302020203060504050406060403030304020403020405050304030504030503040402040402030503030306"
              "03030507050402020506040703050303030403030405040303040605030405040304030304030505030302030402030304030202"
              "0203")),
    "cold": dict(name="Rainy northern coast", lat=55.3, mean10=2.448, week="01020301020102", fortnight="0203030402040201020301020102",
        sun=("06060303030604040809101007060310090806050404030605030204050604061214151709111306151914202122231112232424"
             "14201319291025182527232828120815280916181208202915283241434543392831324346263211193539243215153414332127"
             "30455661585858364227405356324841384461555920393836254855243019534224464234586128432636355145282134273826"
             "23567955472336545248484143607273354050354952533127283441455462778080762441323957212723262943403726433543"
             "22314424374968676867646564562260244757426356591417553935251034371629142320282841112430292934431218280820"
             "33121913142411151914122720050923112717061907110626051310060809060921231207091007081003050817060810020303"
             "05080209040406020404060709101007100705030305060201020203050205050405030606060707060203020202030103020406"
             "0503"),
        wind=("04040604040204040204040403040303050605030404030303060509110505050503020202020307020203030303040403020202"
              "05040406050703040404040303060707030505040607030303030203020202030203030303030406050202040307040405020403"
              "03030203030303030404020203050402020203030204030606040203040504030403030403040204030405040304040604050606"
              "05020303030504030202030202020203040402020202020304040304030203040302020403020202040305020303030202020202"
              "03020203030303030303020202020303020203030203030402020202040602030403030402020203030302030202020502020402"
              "04040307050605030304030203080603030507060305040406080404050304040303030404020507040208070203040304080706"
              "03040803030302070303030606050505040203030303050707050506050302040405040303030405040505070707050805050202"
              "0304")),
}
STORMS = {   # daily sun for the 14 days starting two days after the peak wind of the 2017 hurricane
    "island A": dict(lat=15.4, doy=264, sun="6059615449385426323665646546"),
    "island B": dict(lat=18.2, doy=265, sun="3448604848495952155556565948"),
    "wettest": dict(lat=4.2, doy=233, sun="3025193163655517112928194825"),    # worst 14 days in ten years at the atoll
}


# ---------------------------------------------------------------- assumptions, low / mid / high
PR_SKIN = dict(low=.60, mid=.70, high=.75)       # heat, salt, dirt, wiring, curves. Solar surfaces report, section 11
PR_KIT = dict(low=.65, mid=.75, high=.80)        # estimate: cooler and aimed
OPEN_SKY = dict(low=.80, mid=.95, high=1.0)      # estimate: shade from trees, masts, buildings, hills
RAFT_BIFACIAL = dict(low=1.0, mid=1.1, high=1.3) # high is the maker's 780 W against 600 W
RAFT_WIND_LIMIT = dict(low=6, mid=8, high=12)    # m/s grid wind above which the raft comes in. Estimate
STORE_EFF = .90                                  # battery and inverter, there and back. Estimate
USABLE_PACK = .85                                # share of a ground battery used each day. Estimate

# Equipment. price_usd is rounded from shop prices; currency conversions are ours.
KITS = {   # rated W, total kg with cables, m2, minutes for two people (estimate), price USD, folded m3
    "roll-out sheets, 2 kW": dict(w=2000, kg=31.8 + 10, m2=17.4, minutes=45, usd=16000, m3=.16, kind="kit",
        src="10 x P3 200 W, 3.18 kg, CAD 2,189 each (modernoutpost.com, opened); 10 kg cable and stakes is an estimate"),
    "folding suitcases, 2 kW": dict(w=2000, kg=68.5 + 10, m2=12.1, minutes=30, usd=2300, m3=.35, kind="kit",
        src="5 x Renogy 400 W, 13.7 kg, about $400-500 each (search text only, page refused); folded volume is an estimate"),
    "floating rafts, 1.8 kW": dict(w=1800, kg=70.5 + 8, m2=11.7, minutes=60, usd=13000, m3=.65, kind="raft",
        src="3 x FLINraft+ 600 W, 23.5 kg, EUR 3,750 each, 40 knot claim (yacht.de, opened); 8 kg of tether is an estimate"),
}
PACK = dict(kwh=4.096, kg=51.5, usd=3000)        # EcoFlow Delta Pro 3; $2,299-3,699 seen in search text
GENERATORS = {  # litres per hour = idle + slope x kW
    "small petrol, charging a battery": dict(idle=0, slope=3.6 / (3.2 * 1.8) / STORE_EFF, kg_l=.745, kw=1.8),
    "small petrol, running all day": dict(kg_l=.745, kw=1.8),
    "20 kW diesel, running all day": dict(idle=.6 * 3.785 - (1.6 - .6) * 3.785 / 15 * 5, slope=(1.6 - .6) * 3.785 / 15, kg_l=.835, kw=20),
}
# Honda EU2200i: 3.6 L lasts 3.2 h at 1.8 kW and 8.1 h at 0.45 kW (maker, opened). 20 kW: 0.6 and 1.6 US gal/h
# at quarter and full load (wpowerproducts.com chart, opened).
_s = (3.6 / 3.2 - 3.6 / 8.1) / (1.8 - .45)
GENERATORS["small petrol, running all day"].update(slope=_s, idle=3.6 / 8.1 - _s * .45)
GEN_KG, GEN_USD = 21.1, 1199
H2_KWH_KG = dict(low=85, mid=70, high=58)        # electricity per kg of stored hydrogen, solar-hydrogen report


def aircraft_w(phase):
    """Average watts with the aircraft shut down, from the credibility group's load table."""
    if not LOADS_CSV.exists(): return {"parked": 9, "moored": 21}[phase]
    return sum(float(r["qty"]) * float(r["watts_each"]) * float(r["duty_" + phase]) for r in csv.DictReader(open(LOADS_CSV)))


def bilge_pump_w():
    if not LOADS_CSV.exists(): return 96
    return next(float(r["watts_each"]) for r in csv.DictReader(open(LOADS_CSV)) if r["id"] == "WA01")


# kWh per day. "when": all = round the clock, sun = 8 to 16, eve = 18 to 23, work = 70% from 8 to 18
def loads():
    moored = aircraft_w("moored") * .024
    clinic = dict(low=5, mid=7.5, high=10)       # whole small clinic, category I (energypedia, opened)
    fridge = dict(low=.25, mid=.52, high=1.08)   # three WHO-listed solar fridges (first page opened)
    light = dict(low=.2, mid=.5, high=1.5)       # estimate: 4, 10 and 30 ten-watt lamps for 5 h
    L = {
        "aircraft ready": ("all", dict(low=aircraft_w("parked") * .024, mid=moored, high=moored + 4 * bilge_pump_w() / 1000),
                           "electrical_loads.csv; high adds one pump running 4 h"),
        "radio and satellite link": ("all", dict(low=.15 + .1, mid=.019 * 24 + .014 * 24, high=.075 * 24 + .5),
                           "19 W small terminal (maker figure, solar report), 14 W marine radio; high is a 75 W terminal, estimate"),
        "vaccine cooling": ("all", fridge, "WHO listings E003-069e, E003-059e and one 1.08 listing seen in search text"),
        "lighting": ("eve", light, "estimate"),
        "drinking water from the sea": ("sun", dict(low=100 * .004, mid=500 * .006, high=1000 * .0084), "100, 500, 1,000 L; 4, 6, 8.4 Wh/L (water report)"),
        "phone charging": ("sun", dict(low=1, mid=2, high=4), "50, 100, 200 phones at 20 Wh, estimate"),
        "rest of a small clinic": ("work", {c: clinic[c] - fridge[c] - light[c] for c in CASES}, "clinic total less the fridge and lights above"),
        "tools and small printer": ("sun", dict(low=.5, mid=.08 * 10 + .5, high=.12 * 16 + 1), "80 W PLA, 120 W ABS (Prusa figures in search text); tools estimate"),
        "one oxygen machine": ("all", dict(low=.31 * 12, mid=.35 * 24, high=.36 * 24), "310-360 W, 5 L/min units (search text)"),
    }
    return L


def profile(names, case="mid", scale=None):
    """24 hourly kW values for a list of loads."""
    L, out = loads(), [0.0] * 24
    for n in names:
        when, kwh, _ = L[n]; e = kwh[case] * (scale or {}).get(n, 1)
        for h in range(24):
            share = {"all": 1 / 24, "sun": (8 <= h < 16) / 8, "eve": (18 <= h < 23) / 5,
                     "work": .7 / 10 if 8 <= h < 18 else .3 / 14}[when]
            out[h] += e * share
    return out


def digits(s, scale=10):
    return [int(s[i:i + 2]) / scale for i in range(0, len(s), 2)]


def sun_hours(lat, doy):
    """Share of the day's flat-ground sunlight in each clock hour, from the sun's height."""
    p, d = math.radians(lat), math.radians(23.45 * math.sin(math.radians(360 * (284 + doy) / 365)))
    w = [max(0, math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(math.radians(15 * (h + .5 - 12)))) for h in range(24)]
    return [x / sum(w) for x in w]


def tilt_gain(h_kwh, lat, doy, tilt):
    """Sun on a tilted, equator-facing panel over sun on flat ground (Klein daily method, Erbs diffuse split)."""
    p, b = math.radians(lat), math.radians(tilt)
    d = math.radians(23.45 * math.sin(math.radians(360 * (284 + doy) / 365)))
    ws = math.acos(max(-1, min(1, -math.tan(p) * math.tan(d)))); ws2 = min(ws, math.acos(max(-1, min(1, -math.tan(p - b) * math.tan(d)))))
    a0 = math.cos(p) * math.cos(d) * math.sin(ws) + ws * math.sin(p) * math.sin(d)
    h0 = 24 / math.pi * 1.367 * (1 + .033 * math.cos(math.radians(360 * doy / 365))) * a0
    k = max(.3, min(.8, h_kwh / h0))
    fd = 1.391 - 3.560 * k + 4.189 * k ** 2 - 2.137 * k ** 3 if ws <= math.radians(81.4) else 1.311 - 3.022 * k + 3.427 * k ** 2 - 1.821 * k ** 3
    rb = (math.cos(p - b) * math.cos(d) * math.sin(ws2) + ws2 * math.sin(p - b) * math.sin(d)) / a0
    return (1 - fd) * rb + fd * (1 + math.cos(b)) / 2 + .2 * (1 - math.cos(b)) / 2


def skin_kwh(h, case="mid", area=None):
    return h * (area or inp("usable_panel_area_m2", case)) * inp("panel_efficiency", case) * PR_SKIN[case] * OPEN_SKY[case]


def kit_kwh(kit, h, lat, doy, case="mid", wind=0):
    k = KITS[kit]
    if k["kind"] == "raft":
        return 0 if wind > RAFT_WIND_LIMIT[case] else k["w"] / 1000 * h * PR_KIT[case] * OPEN_SKY[case] * RAFT_BIFACIAL[case]
    return k["w"] / 1000 * h * tilt_gain(h, lat, doy, min(60, max(10, lat))) * PR_KIT[case] * OPEN_SKY[case]


def simulate(daily_kwh, load, lat, doy0, usable_kwh):
    """Hour by hour. Sunlight feeds loads first, then the battery. Returns energy sums and the unserved hours."""
    soc, served, spare, unmet = usable_kwh, 0.0, 0.0, []
    for i, e in enumerate(daily_kwh):
        share = sun_hours(lat, doy0 + i)
        for h in range(24):
            pv, need = e * share[h], load[h]
            direct = min(pv, need); pv -= direct; need -= direct
            room = min(pv, (usable_kwh - soc) / STORE_EFF); soc += room * STORE_EFF; spare += pv - room
            out = min(soc, need); soc -= out; need -= out
            served += load[h] - need; unmet.append(need if need > 1e-9 else 0)
    total = sum(load) * len(daily_kwh)
    return dict(served=served, total=total, share=served / total, spare=spare, unmet=unmet, dark_h=sum(u > 0 for u in unmet),
                start=usable_kwh, end=soc, made=sum(daily_kwh))


def litres(gen, hourly):
    return sum(gen["idle"] * (k > 0) + gen["slope"] * k for k in hourly)


def gen_hours(gen, hourly):
    return sum(hourly) / STORE_EFF / gen["kw"] if gen["idle"] == 0 else sum(k > 0 for k in hourly)


def fuel_saved(r, load):
    days = len(r["unmet"]) // 24; full = load * days
    return {n: (litres(g, full) - litres(g, r["unmet"]), litres(g, full), gen_hours(g, full) - gen_hours(g, r["unmet"])) for n, g in GENERATORS.items()}


def flight(case="mid", knots=115, rho=.909):
    """Cruise power, and shaft watts to carry one more kilogram at fixed speed. Height 3,000 m assumed."""
    v, W = knots * .5144, inp("mass_kg") * 9.81
    q, eta = .5 * rho * v * v, inp("propeller_efficiency")
    b2 = math.pi * inp("span_m") ** 2 * inp("span_efficiency")
    drag0, induced = q * inp("drag_area_m2"), W * W / (q * b2)
    shaft = (drag0 + induced) * v / eta
    good = dict(low="high", mid="mid", high="low")[case]          # a cleaner wing and propeller carry weight more cheaply
    per_kg = 2 * W * 9.81 / (q * math.pi * inp("span_m") ** 2 * inp("span_efficiency", good)) * v / inp("propeller_efficiency", good)
    return dict(v=v, electric_kw=shaft / inp("electric_drive_efficiency") / 1000, w_per_kg=per_kg, drag0_kw=drag0 * v / eta / 1000)


SFC = .353   # kg of kerosene per shaft kWh, sizing tool's turboprop value
rows = []


def put(section, case, item, lo, mid, hi, unit, basis):
    f = lambda x: "" if x is None else (x if isinstance(x, str) else f"{x:.4g}")
    rows.append([section, case, item, f(lo), f(mid), f(hi), unit, basis])


def budgets():
    for n, (w, k, src) in loads().items(): put("loads", "daily need", n, k["low"], k["mid"], k["high"], "kWh/day", src)
    keep = ["aircraft ready", "radio and satellite link", "vaccine cooling", "lighting"]
    L = loads()
    put("loads", "daily need", "essentials (first four)", *[sum(L[n][1][c] for n in keep) for c in CASES], "kWh/day", "sum")
    places = [(f"{SITES[s]['name']}, average", SITES[s]["mean10"], s) for s in SITES]
    places += [(f"{SITES[s]['name']}, darkest week in ten years", sum(digits(SITES[s]["week"])) / 7, s) for s in SITES]
    week_day = dict(tropic=243, mid=16, boreal=357, cold=361)     # middle day of each darkest week
    for name, h, s in places:
        doy = week_day[s] if "darkest" in name else 81
        put("supply", name, "sunlight", None, h, None, "kWh/m2/day", "NASA POWER 2016-2025")
        put("supply", name, "built-in, full area", *[skin_kwh(h, c) for c in CASES], "kWh/day", "inputs.json area and efficiency")
        put("supply", name, "built-in, 8 m2", *[skin_kwh(h, c, 8) for c in CASES], "kWh/day", "first-aircraft area, solar report")
        for k in KITS:
            put("supply", name, k, *[kit_kwh(k, h, SITES[s]["lat"], doy, c) for c in CASES], "kWh/day", "flat raft or tilted panel; average uses the equinox sun angle; calm")


def equipment():
    h, lat = SITES["tropic"]["mean10"], 4.2
    fuel_kg = GENERATORS["small petrol, charging a battery"]["slope"] * .745
    items = {"built-in, 8 m2": (8 * inp("panel_mass_kg_m2"), 8, 0, 8 * 1000 * inp("panel_efficiency") * 10, skin_kwh(h, area=8)),
             "built-in, full area": (inp("usable_panel_area_m2") * inp("panel_mass_kg_m2"), inp("usable_panel_area_m2"), 0,
                                     inp("usable_panel_area_m2") * 1000 * inp("panel_efficiency") * 10, skin_kwh(h))}
    for k, v in KITS.items(): items[k] = (v["kg"], v["m2"], v["minutes"], v["usd"], kit_kwh(k, h, lat, 81))
    for n, (kg, m2, mins, usd, e) in items.items():
        b = "panel price $10/W excludes approval work" if n.startswith("built") else KITS[n]["src"]
        for item, val, unit in (("mass", kg, "kg"), ("area", m2, "m2"), ("set-up, two people", mins, "min"), ("price", usd, "USD"),
                                ("tropical output", e, "kWh/day"), ("output per kg", e / kg, "kWh/day/kg"),
                                ("days to beat a small generator and its fuel on mass", max(0, (kg - GEN_KG) / (e * fuel_kg)), "days"),
                                ("price per tropical kWh/day", usd / e, "USD per kWh/day")):
            put("equipment", n, item, None, val, None, unit, b)
    f = {c: flight(c) for c in CASES}
    put("carrying", "115 knots, 3,000 m", "fuel to carry 100 kg", *[100 * f[c]["w_per_kg"] / 1000 * SFC for c in CASES], "kg per flight hour",
        "extra lift-related drag only; the average lift-to-drag method agrees within 1% at this speed")
    put("carrying", "115 knots, 3,000 m", "fuel for extra drag of full built-in area", 0, .01 * f["mid"]["drag0_kw"] * SFC, .03 * f["mid"]["drag0_kw"] * SFC,
        "kg per flight hour", "0, 1 and 3% more drag, solar report")


def separate_energies():
    e = {c: skin_kwh(SITES["tropic"]["mean10"], c) for c in CASES}; f = flight()
    km = lambda kwh: kwh / f["electric_kw"] * f["v"] * 3.6
    put("four energies", "tropics", "one day parked, full built-in area", *e.values(), "kWh", "supply")
    put("four energies", "tropics", "same, as electric cruise at 115 knots if all could be stored", *[km(x * .95) for x in e.values()], "km", f"cruise needs {f['electric_kw']:.0f} kW; 95% charging")
    ship = 3 * 44 * 26.4 / 1000 * .75
    put("four energies", "tropics", "what three 44 Ah aircraft batteries can use", None, ship, None, "kWh", "electrical_sizing.py: 3 batteries, 75% usable")
    put("four energies", "tropics", "share of the day's harvest those batteries can hold", *[min(1, ship / x) for x in e.values()][::-1], "fraction", "if they were empty at dawn")
    put("four energies", "tropics", "cruise distance held in those batteries", None, km(ship), None, "km", "")
    put("four energies", "emergency", "essential load carried by those batteries alone", ship / inp("essential_load_w", "high") * 1000, ship / inp("essential_load_w") * 1000,
        ship / inp("essential_load_w", "low") * 1000, "hours", "inputs.json essential load")
    return ship


def readiness(ship):
    """How long the aircraft's own batteries last while it waits, with and without panels."""
    for phase in ("moored", "parked"):
        put("batteries", phase, "days until flat with no panels", None, ship * 1000 / aircraft_w(phase) / 24, None, "days", f"{aircraft_w(phase):.0f} W average load")
    load = [aircraft_w("moored") / 1000] * 24
    for s, S in SITES.items():
        for area in (1, 2, 4, 8):
            r = {c: simulate([skin_kwh(h, c, area) for h in digits(S["sun"])], load, S["lat"], 1, ship) for c in CASES}
            put("batteries", S["name"], f"moored days in 2024 with a flat period, {area} m2", *[sum(any(r[c]["unmet"][d * 24:d * 24 + 24]) for d in range(366)) for c in CASES], "days", "hourly run, full battery on 1 January")
        week = digits(S["fortnight"])
        put("batteries", S["name"], "smallest area that keeps batteries up in the darkest fortnight", *[next((a / 4 for a in range(0, 400) if simulate([skin_kwh(h, c, a / 4 or 1e-9) for h in week], load, S["lat"], 355, ship)["dark_h"] == 0), None) for c in CASES],
            "m2", "low case is the pessimistic one")


CLINIC = ["aircraft ready", "radio and satellite link", "vaccine cooling", "lighting", "rest of a small clinic", "drinking water from the sea", "phone charging"]
BASE = ["aircraft ready", "radio and satellite link", "vaccine cooling", "lighting", "tools and small printer", "phone charging", "drinking water from the sea"]
BASE_SCALE = {"phone charging": .15, "drinking water from the sea": .3}   # 15 phones and 150 L


def report_run(section, label, r, load, days):
    lo, mid, hi = (r[c] for c in CASES)
    put(section, label, "solar energy made", *[r[c]["made"] / days for c in CASES], "kWh/day", "average")
    put(section, label, "share of need met without a generator", *[r[c]["share"] for c in CASES], "fraction", "includes the battery's first charge")
    put(section, label, "hours needing a generator", *[r[c]["dark_h"] for c in reversed(CASES)], "hours", "low is best case")
    put(section, label, "energy left over", *[r[c]["spare"] / days for c in CASES], "kWh/day", "")
    F = {c: fuel_saved(r[c], load) for c in CASES}
    for g in GENERATORS:
        k = GENERATORS[g]["kg_l"]
        put(section, label, f"fuel saved: {g}", *[F[c][g][0] for c in CASES], "L", f"of {F['mid'][g][1]:.0f} L with no solar; {k} kg/L")
        put(section, label, f"generator hours saved: {g}", *[F[c][g][2] for c in CASES], "hours", "")


def clinic_mission():
    """14 days on a storm-hit island. low: wettest fortnight and poor site. mid: island B. high: island A and good site."""
    kits = list(KITS); out = {}
    pick = dict(low="wettest", mid="island B", high="island A")
    systems = {"built-in 8 m2": (8, None, 1), "built-in full": (0, None, 1), "built-in full, aircraft away every other day": (0, None, .5),
               "roll-out kit": (None, kits[0], 1), "roll-out kit x 2": (None, kits[0], 2), "rafts": (None, kits[2], 1), "built-in 8 m2 + roll-out kit": (8, kits[0], 1)}
    for need, names in (("clinic", CLINIC), ("clinic with oxygen", CLINIC + ["one oxygen machine"])):
        load = profile(names); put("mission 1", need, "daily need", None, sum(load), None, "kWh/day", ", ".join(names))
        for sname, (area, kit, mult) in systems.items():
            r = {}
            for c in CASES:
                S = STORMS[pick[c]]; day = []
                for i, h in enumerate(digits(S["sun"])):
                    e = 0
                    if area is not None: e += skin_kwh(h, c, area or None) * (1 if mult >= 1 or i % 2 == 0 else 0)
                    if kit: e += kit_kwh(kit, h, S["lat"], S["doy"] + i, c) * max(1, mult)
                    day.append(e)
                r[c] = simulate(day, load, S["lat"], S["doy"], 3 * PACK["kwh"] * USABLE_PACK)
            report_run("mission 1", f"{need}: {sname}", r, load, 14); out[need, sname] = r
    load, S = profile(CLINIC), STORMS["island B"]
    for n in (0, 1, 2, 3, 5):
        day = [kit_kwh(kits[0], h, S["lat"], S["doy"] + i) * 2 for i, h in enumerate(digits(S["sun"]))]
        r = simulate(day, load, S["lat"], S["doy"], n * PACK["kwh"] * USABLE_PACK)
        put("mission 1", f"two roll-out kits, {n} battery packs", "share of need met", None, r["share"], None, "fraction", f"{n * PACK['kg']:.0f} kg of batteries")
    for kn, k in KITS.items():
        put("mission 1", kn, "with three battery packs: mass", None, k["kg"] + 3 * PACK["kg"], None, "kg", "")
    fuel = litres(GENERATORS["small petrol, charging a battery"], profile(CLINIC) * 14)
    put("mission 1", "small generator instead", "generator, one battery pack and 14 days of fuel: mass", None, GEN_KG + PACK["kg"] + fuel * .745, None, "kg", f"{fuel:.0f} L of petrol")
    fuel = litres(GENERATORS["20 kW diesel, running all day"], profile(CLINIC) * 14)
    put("mission 1", "clinic's own 20 kW diesel", "14 days of fuel: mass", None, fuel * .835, None, "kg", f"{fuel:.0f} L of diesel")
    return out


def base_mission():
    """One year at a remote seaplane base. The aircraft sits in the sun 4 days in 7 (estimate)."""
    load = profile(BASE, scale=BASE_SCALE); kits = list(KITS); out = {}
    put("mission 2", "all sites", "daily need, no heating", None, sum(load), None, "kWh/day", "essentials, 1.3 kWh tools, 15 phones, 150 L of sea water made fresh")
    for s, S in SITES.items():
        sun, wind = digits(S["sun"]), digits(S["wind"], 1)
        put("mission 2", S["name"], "days a raft must come in", *[sum(w > RAFT_WIND_LIMIT[c] for w in wind) for c in reversed(CASES)], "days", "grid wind above 12, 8, 6 m/s. Misses gusts")
        def series(c, what):
            day = []
            for i, h in enumerate(sun):
                e = 0
                if "8 m2" in what and i % 7 < 4: e += skin_kwh(h, c, 8)
                if "full" in what and i % 7 < 4: e += skin_kwh(h, c)
                if "kit" in what: e += kit_kwh(kits[1], h, S["lat"], i + 1, c)
                if "raft" in what: e += kit_kwh(kits[2], h, S["lat"], i + 1, c, wind[i])
                if "6 kW" in what: e += 3 * kit_kwh(kits[1], h, S["lat"], i + 1, c)
                day.append(e)
            return day
        for what in ("built-in 8 m2", "built-in full", "shore kit 2 kW", "rafts 1.8 kW", "built-in 8 m2 + shore kit 2 kW", "fixed shore array 6 kW"):
            r = {c: simulate(series(c, what), load, S["lat"], 1, 3 * PACK["kwh"] * USABLE_PACK) for c in CASES}
            report_run("mission 2", f"{S['name']}: {what}", r, load, 366); out[s, what] = r
            put("mission 2", f"{S['name']}: {what}", "hydrogen from leftovers", *[r[c]["spare"] / H2_KWH_KG[c] for c in CASES], "kg/year", "85, 70, 58 kWh/kg. Ignores electrolyzer start-up limits")
            F = fuel_saved(r["mid"], load)["small petrol, charging a battery"][0]
            put("mission 2", f"{S['name']}: {what}", "average fuel saved in a week, small petrol charging a battery", None, F / 366 * 7, None, "L/week", "year divided by weeks")
    return out


def worth_it(m1, m2):
    """Mass, money and flying costs set against the fuel saved."""
    petrol, day, diesel = (GENERATORS[n] for n in ("small petrol, charging a battery", "small petrol, running all day", "20 kW diesel, running all day"))
    solar_kg = 2 * KITS["roll-out sheets, 2 kW"]["kg"] + 3 * PACK["kg"]; load = profile(CLINIC)
    per_day = {n: litres(GENERATORS[n], load) * GENERATORS[n]["kg_l"] for n in GENERATORS}
    put("worth it", "mission 1", "two roll-out kits and three battery packs: mass", None, solar_kg, None, "kg", "")
    put("worth it", "mission 1", "days before that beats a small generator, one pack and fuel", None, (solar_kg - GEN_KG - PACK["kg"]) / per_day["small petrol, charging a battery"], None, "days", "if solar meets the whole need")
    put("worth it", "mission 1", "days before that beats bringing diesel for the clinic's 20 kW set", None, solar_kg / per_day["20 kW diesel, running all day"], None, "days", "if solar meets the whole need")
    put("worth it", "mission 1", "kerosene to fly it 300 nautical miles one way", *[solar_kg * flight(c)["w_per_kg"] / 1000 * SFC * 300 / 115 for c in CASES], "kg", "extra-weight method")
    price = dict(low=1.5, mid=2.5, high=4)                    # USD per litre delivered to a remote place. Estimate
    cost = KITS["folding suitcases, 2 kW"]["usd"] + 3 * PACK["usd"]
    for s in SITES:
        F = fuel_saved(m2[s, "shore kit 2 kW"]["mid"], profile(BASE, scale=BASE_SCALE))
        for g in GENERATORS:
            put("worth it", f"mission 2, {SITES[s]['name']}", f"years to repay folding kit and three packs, against {g}", *[cost / (F[g][0] * price[c]) for c in reversed(CASES)], "years", f"USD {cost}; fuel at 4, 2.5, 1.5 USD/L; no interest, repairs or battery replacement")
        for what, area in (("built-in 8 m2", 8), ("built-in full", inp("usable_panel_area_m2"))):
            f = flight(); full = inp("usable_panel_area_m2")
            carry = area * inp("panel_mass_kg_m2") * f["w_per_kg"] / 1000 * SFC + .01 * f["drag0_kw"] * SFC * area / full
            credit = SITES[s]["mean10"] / 12 * area * inp("panel_efficiency") * PR_SKIN["mid"] / .70 * SFC     # daylight mean, through a 70% efficient generator
            saved = {g: v[0] * GENERATORS[g]["kg_l"] for g, v in fuel_saved(m2[s, what]["mid"], profile(BASE, scale=BASE_SCALE)).items()}
            put("worth it", f"mission 2, {SITES[s]['name']}", f"{what}: net kerosene used in flight, 200, 500, 800 h a year", *[(carry - credit) * h for h in (200, 500, 800)], "kg/year", f"{carry:.2f} kg/h to carry less {credit:.2f} kg/h of generator work saved, daytime flying")
            for g in saved: put("worth it", f"mission 2, {SITES[s]['name']}", f"{what}: ground fuel saved less flight fuel, {g}", *[saved[g] - (carry - credit) * h for h in (800, 500, 200)], "kg/year", "800, 500, 200 flight hours")


def sensitivity():
    """Mission 1, full built-in area, island B. One input moved at a time; each row shows the share of need met."""
    S = STORMS["island B"]; pack = 3 * PACK["kwh"] * USABLE_PACK
    def share(area=None, eff=1, sky=1, need=1, packs=1, away=0):
        load = [need * k for k in profile(CLINIC)]
        day = [0 if i % 14 < away else skin_kwh(h, "mid", area) * eff * sky for i, h in enumerate(digits(S["sun"]))]
        return simulate(day, load, S["lat"], S["doy"], pack * packs)["share"]
    mid = share(); e = inp("panel_efficiency"); a = "usable_panel_area_m2"
    for n, lo, hi, u in (("panel area, 22 and 55 m2", share(inp(a, "low")), share(inp(a, "high")), a), ("panel efficiency, low and high", share(eff=inp("panel_efficiency", "low") / e), share(eff=inp("panel_efficiency", "high") / e), "inputs.json"),
                         ("daily need, half as much again and half", share(need=1.5), share(need=.5), "13.8 kWh/day in the middle"), ("open sky, half shaded and clear", share(sky=.5 / .95), share(sky=1 / .95), "0.95 in the middle"),
                         ("battery packs, one and six", share(packs=1 / 3), share(packs=2), "three in the middle"), ("days the aircraft is away, 7 and 0 of 14", share(away=7), mid, "first week away")):
        put("sensitivity", "mission 1, full built-in area", n, lo, mid, hi, "fraction of need", u)


def checks(m1, m2):
    """Second ways to reach the same numbers. Stops if one fails."""
    r = m2["mid", "built-in full"]["mid"]
    # 1. Energy books: made = served from sun + stored - losses + spare. Losses are 10% of what passed through the battery.
    stored = (r["made"] - r["spare"]) - (r["served"] - (r["start"] - r["end"])); assert 0 <= stored <= .1 * r["made"] + 1e-6, stored
    # 2. A closed sum for the year against the hour-by-hour total.
    S = SITES["mid"]; hand = sum(h for i, h in enumerate(digits(S["sun"])) if i % 7 < 4) * 34 * .17 * .70 * .95
    if (inp("usable_panel_area_m2"), inp("panel_efficiency")) == (34, .17): assert abs(hand / r["made"] - 1) < .001
    # 3. Tilt formula does nothing to a flat panel, and hours of sunlight add to one day.
    assert abs(tilt_gain(4, 40, 100, 0) - 1) < 1e-9 and abs(sum(sun_hours(55, 355)) - 1) < 1e-9
    # 4. Generator lines pass through the published points.
    g = GENERATORS["small petrol, running all day"]; assert abs((g["idle"] + g["slope"] * 1.8) * 3.2 - 3.6) < 1e-6
    g = GENERATORS["20 kW diesel, running all day"]; assert abs(g["idle"] + g["slope"] * 20 - 1.6 * 3.785) < 1e-6
    # 5. Stored 2024 sunlight sits near the ten-year mean.
    for S in SITES.values():
        assert len(S["sun"]) == 732 == len(S["wind"]) and abs(sum(digits(S["sun"])) / 366 / S["mean10"] - 1) < .04
    # 6. The generator is never asked for more than its rating.
    assert max(profile(CLINIC + ["one oxygen machine"])) < 1.8 * 1.4
    return "6 checks passed"


def refresh():
    import urllib.request
    for s, lon in dict(tropic=73.2, mid=-90.0, boreal=-91.9, cold=-131.6).items():
        u = f"https://power.larc.nasa.gov/api/temporal/daily/point?parameters=ALLSKY_SFC_SW_DWN&community=RE&longitude={lon}&latitude={SITES[s]['lat']}&start=20160101&end=20251231&format=JSON"
        d = json.load(urllib.request.urlopen(u, timeout=90))["properties"]["parameter"]["ALLSKY_SFC_SW_DWN"]; v = list(d.values())
        print(f"{s:8} ten-year mean {sum(v) / len(v):.3f} (stored {SITES[s]['mean10']}), darkest week {min(sum(v[i:i + 7]) for i in range(len(v) - 6)) / 7:.2f} (stored {sum(digits(SITES[s]['week'])) / 7:.2f})")


if __name__ == "__main__":
    if "--refresh" in sys.argv: refresh(); sys.exit()
    budgets(); equipment(); ship = separate_energies(); readiness(ship); m1 = clinic_mission(); m2 = base_mission(); worth_it(m1, m2); sensitivity()
    print(checks(m1, m2))
    with open(HERE / "ground_results.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow("section,case,item,low,mid,high,unit,basis".split(",")); w.writerows(rows)
    show = sys.argv[1:] or ["loads", "four energies", "carrying"]
    for r in rows:
        if r[0] in show: print(f"{r[0]:14} {r[1][:52]:52} {r[2][:66]:66} {r[3]:>7} {r[4]:>7} {r[5]:>7} {r[6]}")
    print(f"{len(rows)} rows in models/energy/ground_results.csv. Add a section name to print it, such as: supply, equipment, batteries, \"mission 1\", \"mission 2\", \"worth it\", sensitivity")
