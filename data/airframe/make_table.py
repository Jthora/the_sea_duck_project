#!/usr/bin/env python3
"""Materials, joints and making: what really comes off a finished airframe?

python3 data/airframe/make_table.py            print the results (about 5 seconds)
python3 data/airframe/make_table.py --write    also write materials-and-joints.csv

Python 3.9 or newer, nothing to install. SI units: kg, m, MPa, GPa. Skin thickness and bolt size in mm.
Everything marked est is an estimate and can be changed here. For early design only, never for approval.
"""
import csv, math, os, random, statistics as st, sys

# ---------------------------------------------------------------- sources
S = {
 "ACEE84": "NASA ACEE summary, NTRS 19830003878, component table on printed page 12 (opened)",
 "ACEE78": "NASA ACEE status 1978, NTRS 19780019240, tables III to VI (opened, read from page images)",
 "AGATE": "AGATE-WP3.3-033051-134, Toray T700SC/2510 fabric, table 3.1.1 (opened)",
 "DLR": "Chadwick and others 2025, elib.dlr.de/212551, tables 1 and 7 (opened)",
 "PBY": "data/group-weights.csv, PBY-5A actual weights 1941",
 "TWI": "twi-global.com, friction stir welding of airframe structures (opened)",
 "BILBAO": "2002 conference paper, sites.ualberta.ca/~pmendez, second-hand estimate (search summary)",
 "VELO": "Velo3D Scalmalloy data sheet (search summary; page refused)",
 "RAAB": "Raab and others, quoted in a later paper (search summary)",
 "VDA": "mdpi.com/1996-1944/16/17/5964 (page read by a summarising tool)",
 "THIN": "ESAFORM 2024 thin AlSi10Mg specimens, munin.uit.no/handle/10037/35846 (search summary)",
 "EQUI": "Powder supplier estimate in metal-am.com (search summary; page refused)",
 "NCAMP": "NCAMP material specification NMS 085/1 Rev A (search summary)",
 "UTEX": "SFF 2024 paper 58, University of Texas archive (opened)",
 "HDBK": "Commonly quoted MIL-HDBK-5J value, recalled, not opened",
 "RECALL": "Recalled textbook or data-sheet value, not opened",
 "SWAN": "Swansea University, cronfa.swansea.ac.uk/Record/cronfa64683 (search summary)",
 "QUAL": "3dprint.com trade article, 2 to 10 million USD for a new alloy (search summary)",
 "ACAP": "Sikorsky S-75 archive page, sikorskyarchives.com (search summary)",
 "MRJ": "Mitsubishi statements on its regional jet, americanmachinist.com and flyingmag.com (search summary)",
 "LJ85": "flyingmag.com on the Learjet 85 (search summary)",
 "SEASTAR": "AP-001 blind_test.txt: metal formula 3,391 kg, published 3,800 kg",
 "UDIN": "Udin and Anderson 1992 wing mass formula, coefficient table (search summary)",
 "WIND": "osti.gov/pages/biblio/1840617, 250 m blade study, abstract (opened)",
 "EST": "Estimate made for this study",
}

# ---------------------------------------------------------------- materials
# name: density, E GPa, tested strength, scatter %, design strength after knockdown, fatigue figure, least skin mm, notes
MATERIALS = [   # tested strength of the carbon fabric is its hot, wet crushing strength, the case that sizes it
 ("2024-T3 aluminium sheet", 2780, 72.4, 450, 3, 345, "about 138 MPa at 10 million cycles, smooth", 0.5, "HDBK",
  "Pits in salt water; needs cladding, primer and rinsing", "Eye, eddy current", "Riveted patch, any workshop",
  "300 (150-600) USD/kg finished, est", "Lowest: published design values"),
 ("7075-T6 aluminium sheet", 2800, 71.0, 560, 3, 380, "about 159 MPa at 500 million cycles, smooth", 0.5, "HDBK",
  "Stress-corrosion cracks across the grain; poor choice below the waterline", "Eye, eddy current", "Riveted patch",
  "300 (150-600) USD/kg finished, est", "Lowest"),
 ("5083-H116 marine aluminium", 2660, 71.0, 317, 4, 215, "low when welded, about 100 MPa range", 1.0, "HDBK",
  "Best sheet choice for bare salt water; keep below 65 C", "Eye, ultrasound at welds", "Weld or patch",
  "250 (120-500) USD/kg finished, est", "Low for sheet, medium for welds"),
 ("Carbon/epoxy fabric, vacuum cured", 1520, 39.9, 473, 5, 160, "little loss below 0.4% strain", 0.66, "AGATE",
  "Does not rust, but eats bare aluminium beside it; glass layer needed", "Ultrasound, tap test", "Scarf or bolted patch, clean dry shop",
  "500 (250-1000) USD/kg finished, est", "Medium: shared public data, then own equivalence tests"),
 ("Carbon/epoxy tape, aimed fibres", 1560, 68.0, 900, 5, 272, "little loss below 0.4% strain", 0.55, "RECALL",
  "As above", "Ultrasound", "As above", "600 (300-1200) USD/kg finished, est", "Medium"),
 ("Carbon/PPS tape, placed and welded by robot", 1600, 45.0, 652, 5, 170, "good; delamination resistant", 0.55, "DLR",
  "Low water uptake; same aluminium problem", "Ultrasound at welds", "Reheat or bolt",
  "700 (350-1500) USD/kg finished, est", "High: weld process has little light-aircraft history"),
 ("Scalmalloy, laser printed", 2670, 70.0, 503, 5, 300, "130 MPa as printed, 265 MPa turned", 1.0, "VELO",
  "Beat 5182 in one salt test; no long service record", "CT scan for small parts only", "Bolt-on patch; no approved weld repair found",
  "450 (300-1500) USD/kg printed, plus finishing", "High: about 2 to 10 million USD if new"),
 ("AlSi10Mg or F357, laser printed", 2670, 70.0, 355, 6, 200, "45 to 63 MPa as printed, 2 million cycles", 1.0, "UTEX",
  "Pits; salt spray lowered fatigue life", "CT scan for small parts only", "Bolt-on patch",
  "450 (300-1500) USD/kg printed", "High"),
 ("Ti-6Al-4V, laser printed, hot pressed", 4430, 114.0, 950, 3, 700, "about 550 MPa machined, 200 MPa as printed, recalled", 0.8, "RECALL",
  "Excellent in salt water, safe beside carbon", "CT scan, dye", "Replace the part",
  "1500 (800-4000) USD/kg", "Medium: public data set in progress at NIAR"),
 ("Continuous carbon in nylon, desktop printed", 1400, 23.0, 300, 8, 60, "little data", 0.5, "RECALL",
  "Nylon takes up water", "CT scan", "Replace the part", "400 (200-900) USD/kg", "High: no public design values found"),
 ("ULTEM 9085, printed plastic", 1270, 2.2, 63, 6, 30, "creeps under steady load", 1.0, "NCAMP",
  "Not harmed by salt", "Eye, weighing", "Replace the part", "400 (200-900) USD/kg", "Low: free public data exists"),
 ("Short carbon in ABS, large-format print", 1140, 10.0, 60, 10, 8, "layers part first", 4.0, "RECALL",
  "Softens near 100 C, burns", "Eye, tap", "Cut out and glue", "30 (15-60) USD/kg", "Not suitable for main structure; good for moulds"),
]
AL_RHO, AL_E, AL_SIG = 2780.0, 72.4, 345.0     # yardstick: 2024/7075 mix, est design ultimate with fatigue and holes

def carbon_fabric_qi(E1=55.0, E2=55.0, nu=0.042, G=4.2):
    """Equal-in-all-directions stiffness of the AGATE fabric from its tested layer values."""
    d = 1 - nu * nu * E2 / E1; q11, q22, q12 = E1 / d, E2 / d, nu * E2 / d
    u1 = (3 * q11 + 3 * q22 + 2 * q12 + 4 * G) / 8; u4 = (q11 + q22 + 6 * q12 - 4 * G) / 8
    return (u1 * u1 - u4 * u4) / u1

def role_ratios(rho, E, sig, t_min, coating=0.0, form=1.0):
    """Weight against aluminium for the three things that set thickness. form < 1 credits better stiffener shape."""
    return {"strength": rho / sig * AL_SIG / AL_RHO,
            "buckling": rho / AL_RHO * (AL_E / E) ** (1 / 3) * form,
            "thin": (rho * t_min / 1000 + coating) / (AL_RHO * 0.00064)}

# ---------------------------------------------------------------- joints
def joint(kind, t=1.2, load=0.6, rho=AL_RHO, sig=434.0, frame_credit=0.0):
    """kg per metre of a joint that carries `load` times the strength of a skin t mm thick. One strap, both sides added."""
    N = load * t * sig * 1.15                            # N/mm, with the 1.15 fitting factor
    d = max(3.2, min(6.4, 3.2 * t ** 0.5 + 0.5))         # fastener size, mm, est rule
    area = math.pi / 4 * d * d
    one = min(area * 215, d * t * 690)                   # N, 2117 rivet in shear or sheet bearing (recalled)
    bolt = 2.8e-6 * area * (2 * t + 3.2 * d)             # kg each, aluminium rivet with both heads
    g = rho * 1e-6                                       # kg per metre for each mm2 of cross-section
    if kind == "riveted or bolted strap":
        rows = max(2, math.ceil(N * 5 * d / one)); half = 4 * d + (rows - 1) * 4 * d
        m = 2 * half * t * 1.1 * g + 2 * half * 0.25 * t * g            # strap, thicker land under the holes
        m += 2 * rows * 1000 / (5 * d) * bolt + 2 * half * 0.15e-3 * 1.6 + 0.04   # fasteners, sealant, fillets
        n = 2 * rows * 1000 / (5 * d)
    elif kind == "bonded and bolted strap":
        half = max(25.0, 30 * t); n = 2 * 1000 / (6 * d)
        m = 2 * half * t * 1.0 * g * 0.85 + n * bolt + 2 * half * 0.4e-3 * 1.2 + 0.03  # tapered strap, one bolt row each side, glue
    elif kind == "friction stir butt weld":
        n = 0; m = 40 * t * (1 / 0.75 - 1) * g + 0.02                   # thicker land to repay 75% strength, paint
    elif kind == "carbon bolted strap":
        half = 6 * 4.8 + 4 * 4.8; n = 2 * 2 * 1000 / (5 * 4.8)          # titanium bolts, thick pads against hole crushing
        tp = max(2.4, 1.6 * t); m = 1.56e-3 * (2 * half * tp + 2 * half * (tp - t)) + n * 2.0e-3 + 0.06
    else: raise ValueError(kind)
    if kind != "friction stir butt weld": m *= 1.25      # splices where stiffeners cross the joint, est 10 to 40%
    return m * (1 - frame_credit), n

def seam(L, W=None):
    """metres of joint per square metre when panels are L by W; each edge is shared by two panels."""
    return 1 / L + 1 / (W or L)

HULL_M2, HULL_KG = 128.8, 1424.0                         # AP-005 self check, AP-001
BASE = seam(1.2, 3.6)                                    # joints already inside a sheet-metal aircraft, est sheet size

ROUTES = {  # joint kind, skin mm, joint cost USD/m, USD/kg, kg/m2 made, USD per part, size premium length m, scrap length m, largest m
 "printed aluminium, bolted": ("riveted or bolted strap", 1.2, 1500, 450, 6.0, 400, 0.8, 2.0, 0.8),
 "printed aluminium, bonded and bolted": ("bonded and bolted strap", 1.2, 1100, 450, 6.0, 400, 0.8, 2.0, 0.8),
 "printed aluminium, friction stir": ("friction stir butt weld", 1.2, 500, 450, 6.0, 400, 0.8, 2.0, 0.8),
 "aluminium sheet, riveted": ("riveted or bolted strap", 1.2, 1500, 300, 5.0, 300, 4.0, 6.0, 3.6),
 "aluminium sheet, friction stir": ("friction stir butt weld", 1.2, 500, 300, 5.0, 300, 4.0, 6.0, 3.6),
 "carbon on printed moulds, bolted": ("carbon bolted strap", 1.6, 1800, 500, 4.0, 1500, 5.0, 6.0, 8.0),
 "carbon on printed moulds, bonded and bolted": ("bonded and bolted strap", 1.6, 1300, 500, 4.0, 1500, 5.0, 6.0, 8.0),
}
SIZES = [0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0]

def cost_per_m2(route, L, value=1000.0, k=None):
    """USD per m2: making, scrap, part handling, joining, and the value of each kg of joint carried for life."""
    kind, t, cj, ckg, m2, part, Lp, Ls, _ = ROUTES[route]
    k = k or [1] * 7
    mj = joint(kind, t, rho=1560 if "carbon" in route and "bonded" in route else AL_RHO)[0] * k[0]
    p = 1 - math.exp(-(L / (Ls * k[1])) ** 2)
    make = ckg * k[2] * m2 * (1 + (L / (Lp * k[3])) ** 2) / max(0.05, 1 - p)
    return make + part * k[4] / L ** 2 + seam(L) * (cj * k[5] + mj * value * k[6])

def best_size(route, tries=600, seed=1):
    r = random.Random(seed); grid = [0.1 * 1.04 ** i for i in range(120)]
    centre = min(grid, key=lambda L: cost_per_m2(route, L)); out = []
    for _ in range(tries):
        k = [r.triangular(.6, 1.6, 1), r.triangular(.5, 1.7, 1), r.triangular(.5, 2.5, 1), r.triangular(.5, 1.9, 1),
             r.triangular(.4, 2.5, 1), r.triangular(.4, 2.2, 1), r.triangular(.3, 3, 1)]
        out.append(min(grid, key=lambda L: cost_per_m2(route, L, k=k)))
    q = st.quantiles(out, n=10); return centre, q[0], q[8]

# ---------------------------------------------------------------- weight groups
# kg, then the share of each group set by strength, buckling, least thickness, fittings, and bought-in or unchangeable items. est
GROUPS = {
 "hull": (1424, .22, .28, .25, .15, .10), "wing": (1264, .42, .25, .13, .12, .08), "booms": (398, .25, .45, .12, .13, .05),
 "tail": (296, .20, .35, .25, .12, .08), "cargo floor, ramp, doors": (363, .25, .25, .10, .25, .15),
 "nacelles": (149, .05, .25, .35, .20, .15), "floats": (136, .10, .20, .30, .25, .15),
 "wheels": (639, 0, 0, 0, .35, .65), "engine and fuel systems": (197, 0, 0, 0, .20, .80), "controls and hydraulics": (195, 0, 0, 0, .30, .70),
 "furnishings": (315, 0, 0, .15, .15, .70), "engines": (442, 0, 0, 0, 0, 1), "propellers": (300, 0, 0, 0, 0, 1), "electrics": (291, 0, 0, 0, 0, 1),
 "air and anti-ice": (211, 0, 0, 0, 0, 1), "avionics": (181, 0, 0, 0, 0, 1), "anchor gear": (36, 0, 0, 0, 0, 1), "salt protection": (40, 0, 0, 0, 0, 1),
}
# strain limit, stiffness GPa of aimed and even laminates, thinnest skin mm, shape credit, fittings: cut per part and share of parts redesigned
CASES = {
 "PROVEN": dict(strain=.0040, Ex=68, Eq=39.9, t=.87, coat=.25, form=1.00, cut=.35, cover=.10, protect=.03, joints=1.0),
 "IMPROVED": dict(strain=.0050, Ex=68, Eq=45, t=.66, coat=.20, form=.93, cut=.35, cover=.40, protect=.025, joints=.7),
 "RADICAL": dict(strain=.0060, Ex=80, Eq=52, t=.50, coat=.12, form=.85, cut=.45, cover=.70, protect=.015, joints=.4),
}
FORECAST = {  # part: (promised saving %, delivered saving %, metal kg, composite kg delivered)
 "DC-10 upper rudder": (40, 26.4, 91, 67), "727 elevator": (26, 24.6, 130, 98), "L-1011 aileron": (25, 23.6, 140, 107),
 "DC-10 vertical stabiliser": (26.8, 22.6, 1005, 779), "737 horizontal stabiliser": (29.7, 22.1, 262, 204), "L-1011 vertical fin": (27.6, 28.4, 858, 622)}
DELIVERED = [b / a for a, b, _, _ in FORECAST.values()]

def carbon_ratios(c):
    a = role_ratios(1560, c["Ex"], c["Ex"] * 1000 * c["strain"], c["t"], c["coat"], c["form"])
    b = role_ratios(1560, c["Eq"], 1, c["t"], c["coat"], c["form"])
    return {"strength": a["strength"], "buckling": b["buckling"], "thin": a["thin"]}

def group_multiplier(name, case, shrink=None, wobble=None):
    c, (kg, s, b, g, f, n) = CASES[case], GROUPS[name]
    w = wobble or (1, 1, 1, 1); r = carbon_ratios(c)
    shell = s + b + g
    thin = r["thin"] * (1.10 if name in ("hull", "floats") else 1)      # wear and pebble layer on the bottom, est
    x = s * r["strength"] * w[0] + b * r["buckling"] * w[1] + g * thin * w[2] + shell * c["protect"]
    x += f * (1 - c["cut"] * min(1, c["cover"] * w[3])) + n
    return 1 - (1 - x) * (st.mean(DELIVERED) if shrink is None else shrink)

def group_ranges(case, tries=4000, seed=2):
    """Middle value and 80% range. One shared delivery factor makes the groups rise and fall together.
    Its low end covers small aircraft that gained nothing (Learjet 85, Mitsubishi jet) or came out heavier (Seastar).
    Its high end was raised from 1.05 to 1.7 after the S-75 check, where the method promised too little.
    The best-estimate method itself was not changed."""
    r = random.Random(seed); rows = {g: [] for g in GROUPS}; total = []
    lo, hi = {"PROVEN": (-.45, 1.7), "IMPROVED": (0.0, 1.4), "RADICAL": (.25, 1.2)}[case]
    for _ in range(tries):
        sh = r.triangular(lo, hi, .86); tot = 0
        for g in GROUPS:
            m = group_multiplier(g, case, sh, [r.triangular(.85, 1.2, 1), r.triangular(.88, 1.15, 1), r.triangular(.85, 1.25, 1), r.triangular(.4, 1.6, 1)])
            rows[g].append(m); tot += GROUPS[g][0] * m
        total.append(tot * 1.05)
    q = lambda v: (st.quantiles(v, n=10)[0], st.median(v), st.quantiles(v, n=10)[8])
    return {g: q(v) for g, v in rows.items()}, q(total)

def hull_routes():
    """Hull multiplier by making route, best estimate. Shell roles plus the change in joint weight."""
    s, b, g, f, n = GROUPS["hull"][1:]; out = {}
    def total(r, size, kind, t=1.2, w=None, extra=0):
        shell = s * r["strength"] + b * r["buckling"] + g * r["thin"]
        dj = (seam(size, w) * joint(kind, t)[0] - BASE * joint("riveted or bolted strap")[0]) * HULL_M2 / HULL_KG
        return shell + extra + f + n + dj, dj * HULL_KG
    one = {"strength": 1, "buckling": 1, "thin": 1}
    out["riveted sheet, 1.2 by 3.6 m (today)"] = total(one, 1.2, "riveted or bolted strap", w=3.6)
    out["friction stir sheet, same size"] = total(one, 1.2, "friction stir butt weld", w=3.6)
    pr = role_ratios(2670, 70, 300, 1.2, 0, .85); pr2 = role_ratios(2670, 70, 300, 1.2, 0, .85)
    for L in (.4, .8):
        for k in ("riveted or bolted strap", "bonded and bolted strap", "friction stir butt weld"):
            out[f"printed aluminium, {L} m, {k}"] = total(pr, L, k)
    cr = carbon_ratios(CASES["PROVEN"]); cr["thin"] *= 1.1
    m, dj = total(cr, 3.0, "carbon bolted strap", 1.6, extra=.03 * (s + b + g))
    out["carbon on printed moulds, 3 m, bolted"] = (1 - (1 - m) * st.mean(DELIVERED), dj)
    return out

# ---------------------------------------------------------------- checks against real parts
def checks():
    out = []
    # 1. rivets in the PBY-5A hull. Rivets per m2 from stiffener and frame spacing (est), 3.2 mm rivets
    n = (1 / .15 + 1 / .5) / .025 + BASE * 2 * 50; one = 2.8e-6 * 8.04 * (2.0 + 3.2 * 3.2)
    out.append(("PBY-5A hull rivets and bolts, kg", n * one * 130, 26.2, "PBY", "hull skin 130 m2 est"))
    # 2. L-1011 fin assembly hardware: 5 mm titanium or steel pins, 27 m2 of skin est from 2.7 x 7.6 m, 17 ribs
    n = (1 / .15 + 17 / 7.6) / .025; one = 4.8e-6 * 19.6 * (6 + 3.2 * 5)
    out.append(("L-1011 metal fin assembly hardware, kg", n * one * 27, 16.1, "ACEE78", "skin area est"))
    # 3. Eclipse 500: riveted lap swapped for welded lap. 7,000 rivets, 128 m, 1.2 mm skin est
    d = 4.0; riv = 7000 / 128 * 2.8e-6 * 12.57 * (2.4 + 3.2 * d) + (24 - 14) * 1.2 * 2.78e-3 + .024 * .15 * 1.6 + .03
    out.append(("Eclipse 500 saving from 128 m of weld, kg", riv * 128, 22.7, "BILBAO", "lap 24 mm to 14 mm est; the 22.7 kg is itself second-hand"))
    # 4. six carbon tail and control parts that were built: same role method, 1970s material, before the delivery factor
    r = carbon_ratios(CASES["PROVEN"]); mix = dict(strength=.40, buckling=.38, thin=.10, fixed=.12)
    x = sum(mix[k] * r[k] for k in ("strength", "buckling", "thin")) + mix["fixed"] + .88 * .03
    out.append(("Mean saving of six NASA carbon parts, %", 100 * (1 - x), st.mean(v[1] for v in FORECAST.values()), "ACEE84", "role shares est; no delivery factor"))
    # 5. whole carbon airframe of an 8,470 lb helicopter. The hull figure, 12%, was chosen before the search,
    #    but the programme's goal of about 22% was half remembered, so this is not a clean blind test
    out.append(("S-75 carbon helicopter airframe saving, %", 100 * (1 - group_multiplier("hull", "PROVEN")), 23.0, "ACAP", "chosen before the search, but the programme goal was half remembered"))
    return out

# ---------------------------------------------------------------- published parts
PARTS = [
 ("DC-10 upper rudder, carbon", 41.3, 30.4, "ACEE84", "flew with airlines, certified 1976"),
 ("727 elevator, carbon", 59.0, 44.5, "ACEE84", "flew with airlines, certified 1980"),
 ("L-1011 aileron, carbon", 63.5, 48.5, "ACEE84", "flew with airlines, certified 1981"),
 ("737 horizontal stabiliser, carbon", 118.8, 92.5, "ACEE84", "certified 1982"),
 ("DC-10 vertical stabiliser, carbon", 455.9, 353.4, "ACEE84", "flight check-out 1984"),
 ("L-1011 vertical fin, carbon", 389.2, 282.1, "ACEE84", "ground test only"),
 ("C-17 tail box, carbon", 1134, 907, "Boeing press releases 1999 (search summary)", "in production; 213 to 227 kg saved, about 20%; before and after derived from those"),
 ("A350 door shafts, set of 16, printed titanium", 8.9, 4.9, "eos.info (search summary)", "maker's figures: 45% lighter, more than 4 kg a set; before and after derived"),
 ("A320 cabin partition, printed aluminium", 65, 35, "autodesk.com (search summary)", "maker's figures; 45%"),
 ("SkyGuardian air inlet, printed titanium", None, None, "ge.com additive (search summary)", "over 30% lighter, flew February 2020; no kg published"),
]

def main():
    write = "--write" in sys.argv; rows = []
    add = lambda kind, item, prop, val, lo, hi, unit, case, ev, src, note="": rows.append(
        [kind, item, prop, val, lo, hi, unit, case, ev, S.get(src, src), note])
    print("1. MATERIALS: per kg, after knockdown (strength / density in kNm/kg; stiffness / density in MNm/kg)")
    for m in MATERIALS:
        name, rho, E, test, cov, des, fat, tmin, src, salt, insp, rep, cost, qual = m
        a, b, c = test / rho * 1000, des / rho * 1000, E / rho * 1000; r = role_ratios(rho, E, des, tmin)
        print(f"  {name:44s} tested {a:4.0f}  design {b:4.0f}  stiffness {c:4.1f}  weight vs aluminium: strength {r['strength']:5.2f} buckling {r['buckling']:4.2f} thin skin {r['thin']:4.2f}")
        for p, v, u, e in (("density", rho, "kg/m3", "observed by others"), ("stiffness", E, "GPa", "observed by others"), ("tested strength", test, "MPa", "observed by others"),
              ("scatter, one standard deviation", cov, "%", "assumed"), ("design strength after knockdown", des, "MPa", "assumed"), ("tested strength per kg", round(a), "kNm/kg", "calculated"),
              ("design strength per kg", round(b), "kNm/kg", "calculated"), ("stiffness per kg", round(c, 1), "MNm/kg", "calculated"), ("thinnest practical skin", tmin, "mm", "assumed"),
              ("weight against aluminium, strength-sized", round(r["strength"], 2), "ratio", "calculated"), ("weight against aluminium, buckling-sized", round(r["buckling"], 2), "ratio", "calculated"),
              ("weight against aluminium, thinnest skin", round(r["thin"], 2), "ratio", "calculated"), ("fatigue", fat, "", "observed by others"), ("salt water", salt, "", "observed by others"),
              ("inspection", insp, "", "assumed"), ("repair", rep, "", "assumed"), ("cost", cost, "", "assumed"), ("effort to qualify", qual, "", "assumed")):
            own = {("Scalmalloy, laser printed", "fatigue"): "RAAB", ("AlSi10Mg or F357, laser printed", "fatigue"): "VDA", ("AlSi10Mg or F357, laser printed", "salt water"): "VDA",
                   ("Scalmalloy, laser printed", "salt water"): "SWAN"}.get((name, p))
            sc = "EST" if e == "assumed" else "CALC" if e == "calculated" else own or ("RECALL" if p in ("fatigue", "salt water") else src)
            if p == "stiffness" and src in ("VELO", "UTEX", "AGATE", "NCAMP", "DLR"): sc = "RECALL" if src != "AGATE" else "AGATE"
            if p == "cost" and "printed" in cost and "aluminium" not in name: sc = "EQUI"
            if p == "effort to qualify" and "million" in qual: sc = "QUAL"
            if p == "thinnest practical skin" and "laser" in name: sc = "THIN"
            add("material", name, p, v, "", "", u, "", e, sc, "hot, wet crushing strength of a layer" if (p == "tested strength" and "fabric" in name) else "")
    qi = carbon_fabric_qi(); print(f"  check: carbon fabric, even layup, from tested layers = {qi:.1f} GPa (table uses 39.9)")

    print("\n2. JOINTS: kg per metre, for 60% of skin strength")
    kinds = ["riveted or bolted strap", "bonded and bolted strap", "friction stir butt weld", "carbon bolted strap"]
    print("  skin mm".ljust(12) + "".join(k.rjust(26) for k in kinds))
    for t in (.8, 1.2, 1.6, 2.4):
        v = [joint(k, t)[0] for k in kinds]; print(f"  {t:<10}" + "".join(f"{x:26.2f}" for x in v))
        for k, x in zip(kinds, v): add("joint", k, f"weight per metre, {t} mm skin", round(x, 3), round(.6 * x, 3), round(1.6 * x, 3), "kg/m", "", "calculated", "CALC", "range is an estimate")
    print(f"  Hull of {HULL_M2} m2: joint kg by square panel size, and the change from riveted sheet ({BASE:.2f} m of joint per m2)")
    base = BASE * joint(kinds[0])[0] * HULL_M2; print(f"  sheet aircraft today: {base:.0f} kg of joints")
    for L in (.25, .4, .6, .8, 1.2, 2.0, 3.0, 5.0):
        v = [seam(L) * joint(k)[0] * HULL_M2 for k in kinds[:3]]
        print(f"  {L:4.2f} m " + "  ".join(f"{x:5.0f} ({x - base:+5.0f}, {100 * (x - base) / HULL_KG:+4.0f}%)" for x in v))
        for k, x in zip(kinds, v): add("joint", k, f"hull joints with {L} m panels", round(x), round(.6 * x), round(1.6 * x), "kg", "", "calculated", "CALC", f"{x - base:+.0f} kg against riveted sheet")

    a, b2 = joint(kinds[0], load=.3)[0], joint(kinds[0])[0]
    print(f"  a lightly loaded seam (30% of skin strength) weighs {a:.2f} kg/m instead of {b2:.2f}")
    add("joint", kinds[0], "weight per metre, 1.2 mm skin, lightly loaded seam", round(a, 3), round(.6 * a, 3), round(1.6 * a, 3), "kg/m", "", "calculated", "CALC")
    ecl = 22.7 / 128 * BASE * HULL_M2
    print(f"  friction stir on sheet: this model saves {base - BASE * HULL_M2 * joint(kinds[2])[0]:.0f} kg on the hull; the Eclipse 500 figure scaled by metres of seam saves {ecl:.0f} kg")
    add("joint", "friction stir on sheet", "hull saving scaled from the Eclipse 500", round(ecl), "", "", "kg", "PROVEN", "calculated", "BILBAO", "0.18 kg/m over 143 m; use this, not the larger model value")
    add("joint", "take-apart wing joint", "share of wing weight", 15, 10, 20, "%", "", "observed by others", "UDIN")
    add("joint", "250 m wind blade cut into segments, bolted", "added weight", "", 4.1, 62, "%", "", "simulated", "WIND")
    add("joint", "250 m wind blade cut into segments, bonded", "added weight", "", 0.4, 3.6, "%", "", "simulated", "WIND")
    print("\n3. CHEAPEST PANEL SIZE, m (80% range), with 1,000 USD for each kg carried")
    for r in ROUTES:
        c, lo, hi = best_size(r); at = cost_per_m2(r, c); mx = ROUTES[r][-1]
        print(f"  {r:46s} {c:4.1f} ({lo:.1f} to {hi:.1f})  {at:6.0f} USD/m2; at 0.4 m {cost_per_m2(r, .4):6.0f}")
        add("cost", r, "cheapest square panel size", round(c, 2), round(lo, 2), round(hi, 2), "m", "", "calculated", "CALC", f"about {at:.0f} USD/m2; largest size assumed practical {mx} m; every price is an estimate")

    print("\n4. HULL MULTIPLIER BY MAKING ROUTE")
    for k, (m, dj) in hull_routes().items():
        print(f"  {k:62s} {m:.2f}   {HULL_KG * (m - 1):+5.0f} kg, of which joints {dj:+4.0f}")
        add("route", "hull: " + k, "weight against today's estimate", round(m, 2), "", "", "ratio", "", "calculated", "CALC", f"joints {dj:+.0f} kg")

    print("\n5. MULTIPLIERS BY GROUP: middle (80% range). Carbon shell on printed moulds, printed fittings")
    res = {c: group_ranges(c) for c in CASES}
    print("  " + "group".ljust(28) + "".join(c.rjust(24) for c in CASES))
    for g in GROUPS:
        print("  " + g.ljust(28) + "".join(f"{res[c][0][g][1]:10.2f} ({res[c][0][g][0]:.2f}-{res[c][0][g][2]:.2f})".rjust(24) for c in CASES))
        for c in CASES: add("multiplier", g, "weight against AP-001 group", round(res[c][0][g][1], 2), round(res[c][0][g][0], 2), round(res[c][0][g][2], 2), "ratio", c, "calculated", "CALC", f"group {GROUPS[g][0]} kg; {group_multiplier(g, c):.2f} with the average delivery factor; do not add another material saving")
    base = sum(v[0] for v in GROUPS.values()) * 1.05
    for c in CASES:
        e = sum(GROUPS[g][0] * group_multiplier(g, c) for g in GROUPS) * 1.05; lo, md, hi = res[c][1]
        ft = sum(v[0] * v[4] * CASES[c]["cut"] * CASES[c]["cover"] for v in GROUPS.values()) * 1.05 * st.mean(DELIVERED)
        print(f"  {c:9s} empty {md:5.0f} kg, saved {base - md:4.0f} (80% range {base - hi:4.0f} to {base - lo:4.0f}), {100 * (base - md) / base:.0f}% of empty weight; {base - e:.0f} with the average delivery factor; printed fittings alone {ft:.0f} kg")
        add("multiplier", "printed and computer-shaped fittings alone", "saved, included in the group figures", round(ft), "", "", "kg", c, "calculated", "CALC", "part saving and share of parts redesigned are estimates")
        add("multiplier", "whole aircraft", "empty weight saved, with 5% growth", round(base - md), round(base - hi), round(base - lo), "kg", c, "calculated", "CALC", f"from {base:.0f} kg; {base - e:.0f} kg with the average delivery factor")
    four = sum(GROUPS[g][0] for g in ("hull", "wing", "booms", "tail")); nasa = st.mean(v[1] for v in FORECAST.values()) / 100
    print(f"  second way: the average saving of the NASA parts ({100 * nasa:.1f}%) on hull, wing, booms and tail ({four} kg) gives {four * nasa * 1.05:.0f} kg; the Learjet 85 and Mitsubishi record gives about 0")
    sheet = 1.05 * (four * .5 * .07 + 22.7 / 128 * BASE * HULL_M2 * four / HULL_KG)
    print(f"  aluminium rival, PROVEN: 7% lighter skins (ATR's figure for newer alloys, half of those groups est) plus Eclipse-style welds: {sheet:.0f} kg")
    add("multiplier", "aluminium rival: newer alloys and welded seams", "empty weight saved instead of the carbon shell", round(sheet), 0, round(1.6 * sheet), "kg", "PROVEN", "calculated", "CALC", "7% from flightglobal.com ATR article (opened); share of skins and range are estimates")
    print(f"  delivery factor: mean {st.mean(DELIVERED):.2f}, from {min(DELIVERED):.2f} to {max(DELIVERED):.2f}")

    print("\n6. CHECKS AGAINST REAL PARTS (none was truly blind; the last was chosen before looking it up)")
    for n, p, a, src, note in checks():
        print(f"  {n:46s} sum {p:6.1f}  published {a:6.1f}  miss {100 * (p / a - 1):+4.0f}%")
        add("check", n, "calculated against published", round(p, 1), "", "", "see item", "", "calculated", src, f"published {a:.1f}; miss {100 * (p / a - 1):+.0f}%; {note}; not blind")

    print("\n7. PREDICTED MEASUREMENT: 1 m2 of 1.2 mm 2024-T3 sheet, whole, then cut into four and rejoined (2 m of joint)")
    for k in kinds[:3]:
        m, n = joint(k); m /= 1.25 if n else 1             # no stiffeners in this test piece
        print(f"  {k:26s} {2 * m:.2f} kg added ({1.2 * m:.2f} to {3.2 * m:.2f}) on a {1.2 * 2.78:.2f} kg sheet, {2 * n:.0f} fasteners")
        add("prediction", k, "weight added by a cross joint in 1 m2 of 1.2 mm sheet", round(2 * m, 2), round(1.2 * m, 2), round(3.2 * m, 2), "kg", "", "calculated", "CALC", "flat sheet, no stiffeners; 80% range is an estimate")
    for n, a, b, src, note in PARTS:
        add("published part", n, "weight before and after", b if b else ">30% lighter", "", "", "kg", "PROVEN", "observed by others", src, (f"before {a} kg; " if a else "") + note)
    for n, v, u, src, note in (("Learjet 85, all carbon", "about 0", "%", "LJ85", "aimed for the same weight as aluminium"),
          ("Mitsubishi regional jet, carbon wing", "about 0", "%", "MRJ", "dropped for aluminium: no saving at that size"),
          ("New Seastar, carbon and glass amphibian", "12% heavier than our metal formula", "", "SEASTAR", "our formula also misses metal aircraft, so this is a warning and not proof"),
          ("S-75, carbon helicopter airframe", 23, "%", "ACAP", "against a metal design, not a metal twin that was built")):
        add("published aircraft", n, "whole-structure saving", v, "", "", u, "PROVEN", "observed by others", src, note)
    for k, (a, b, _, _) in FORECAST.items(): add("published part", k, "saving promised, then delivered", b, "", "", "%", "PROVEN", "observed by others", "ACEE84", f"promised {a}% in earlier reports")
    if write:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "materials-and-joints.csv")
        with open(p, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n"); w.writerow("kind,item,property,value,low,high,unit,case,evidence,source,note".split(","))
            w.writerows([[("This script" if x == "CALC" else x) for x in r] for r in rows])
        print(f"\nwrote {len(rows)} rows")

if __name__ == "__main__": main()
