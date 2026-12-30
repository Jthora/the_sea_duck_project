"""AP-009: compares aircraft layouts on one weight, drag, takeoff and mission method.

    source tools/setup/activate.sh
    python analysis/AP-009_configurations/configs.py          everything, writes results/ (about a minute)
    python analysis/AP-009_configurations/configs.py --check  known answers and real aircraft only

weights_v1.py, weights_v2.py and takeoff.py are unchanged copies from AP-001 and AP-002. fuel, takeoff and climb
repeat AP-005's closure.py. New here: a drag sum built up from parts, a hull sized by NACA's length and width
rule, and the layouts. SI units. "est" marks our own estimate. Screening only: not for building or flying.
"""
import csv, json, math, pathlib, random, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import takeoff as T
from weights_v1 import calibrate
from weights_v2 import predict, score
G, KT, RHO0, FRESH = 9.80665, .514444, 1.225, 1000.
A1 = json.load(open(HERE / "inputs/sea_duck.json")); M = A1["mission"]
CFG = json.load(open(HERE / "inputs/layouts.json"))
FACT, _ = calibrate()
MID = {k: v[1] for k, v in CFG["rates"].items() if k != "about"}
RANGES = (100, 200, 300, 400, 600); HIGH = 1.2
NACA_K = 75000 / 64 / 5.84 ** 3 / 15 ** 2           # load coefficient / (length/width)^2, NACA TN 1570 table I, sea water at 64 lb/ft3


# ---------------------------------------------------------------- drag
def hull_rate(slender):
    """Drag area per m2 of hull skin against length/width. NACA TN 1305 tables: drag x wing area / skin area, fixed transition."""
    x = [6, 9, 12, 15]; y = [c * 18.264 * 144 / a for c, a in zip((.0075, .0066, .0059, .0053), (4540, 4581, 4554, 4760))]
    return y[0] + (6 - slender) * (y[0] - y[1]) / 3 if slender < 6 else float(np.interp(slender, x, y))


def drag(d, r=MID):
    """Drag area in m2, part by part. d holds sizes, r the rates."""
    p = dict(wing=r["wing"] * d["S"], tail=r["wing"] * (d["Sh"] + d["Sv"]), body=r["hull_scale"] * d.get("body_rate", hull_rate(d["L_drag"] / d["w"])) * d["wet"],
             rear_opening=r["upsweep"] * d["w"] * d["d"] * .85 * d.get("upsweep_share", 0), booms=r["boom"] * d.get("boom_wet", 0), nacelles=.07 * d.get("nacelle_count", 2) * (d["kw"] / 783) ** .7,
             struts=.12 * d["S"] / 61 * d["braced"], fixed=d.get("fixed_drag", 0), windscreen=.05, wheel_wells=.05 if not d.get("fixed_gear") else r["fixed_gear"])
    p["gaps_and_junctions"] = (r["junctions"] - 1) * sum(p.values())
    return sum(p.values()), p


# ---------------------------------------------------------------- mission, takeoff, climb (AP-005's sums)
def fuel(f, b, nm, w0, kw, e=M["span_efficiency"], eta=M["prop_efficiency"], kt=130, rho=M["air_density"], wind=M["headwind_kt"], reserves="ours"):
    v = kt * .5144; qd = .5 * rho * v * v; full = M["full_power_kw"] * kw / 783; i = M["idle_share"]
    slope = M["sfc_at_400kw"] * 400 / (i * M["full_power_kw"] + (1 - i) * 400); w = w0; hrs = lambda n: n / (kt - wind)
    res = {"ours": [M["hold_hours"], hrs(M["alternate_nm"])], "45 min": [.75], "none": []}[reserves]
    for h in res + [hrs(nm * (1 + (M["contingency"] if reserves == "ours" else 0)))]:
        for _ in range(20):
            dr = qd * f + (w * 9.81) ** 2 / (qd * math.pi * b * b * e); w += 2 * slope * (i * full + (1 - i) * dr * v / eta / 2000) * h / 20
    return w / (1 - M["climb_taxi_share"]) - w0


def cargo(W, empty, nm, crew=200, **k):
    lo, hi = -5000., 6000.
    for _ in range(40):
        m = (lo + hi) / 2; z = empty + crew + m; lo, hi = (m, hi) if z + fuel(nm=nm, w0=z, **k) < W else (lo, m)
    return lo


def water(a, f):
    """AP-005's takeoff. The tank data run right through to liftoff only up to a load coefficient of 0.478, so a narrower hull is run at that limit with drag raised by the narrow_hull factor."""
    W, S, b = a["W"], a["S"], a["b"]; wide = (W / FRESH / .478) ** (1 / 3); beam = max(a["beam"], wide); worse = MID["narrow_hull"] if a["beam"] < wide else 1.
    cl5 = 1.26 + .0775 * 4 + a.get("cl_extra", 0); ground = 1.92 ** 2 / (1 + 1.92 ** 2); cl = lambda tr: cl5 + .10 * (tr - 5)
    cd = lambda tr: f / S + .02 + ground * cl(tr) ** 2 / (math.pi * .8 * b * b / S); vs = math.sqrt(2 * W * G / (RHO0 * S * a["clmax"])); shp = a["kw"] / .7457
    try: rows, t, s = T.run(W * G, beam, S, cl, cd, lambda v: T.thrust_2(v, shp, a["prop"], .70, RHO0), 1.1 * vs, RHO0, 1000, 1.15 * worse, best_by="total")
    except ValueError as err: return dict(spare=float("nan"), run=None, time=None, off_kt=1.1 * vs / KT, why=str(err))
    v, R = rows[:, 0], rows[:, 1] + rows[:, 2]; m = v > 6; sp = 100 * (rows[:, 3] / R - 1)
    return dict(spare=float(sp[m].min()) if t else 0., run=s, off_kt=1.1 * vs / KT, time=t)


def climb(a, f):
    W, S, b = a["W"] * G, a["S"], a["b"]; vs = math.sqrt(2 * W / (RHO0 * S * a["clmax"])); best = -99
    for r in np.arange(1.2, 1.8, .05):
        v = r * vs; q = .5 * RHO0 * v * v; disc = math.pi * a["prop"] ** 2 / 4; lean = 1.0 if a.get("centreline") else 1.03
        d = q * (f + .015 * S + .06 * disc) * lean + W * W / (q * math.pi * b * b * .75 * a.get("e_gain", 1))
        best = max(best, 100 * (T.thrust_2(v, a["kw"] / .7457, a["prop"], .74, RHO0, 1) - d) / W)
    return best


def engine_kg(kw):
    """Dry weight against power: PT6A-27, -60A, -67D and -67F class (AP-001 inputs, AP-005 engine table), straight lines between and beyond."""
    x, y = (462, 783, 954, 1268), (149, 221, 233.5, 259.3)
    return y[0] * (kw / x[0]) ** .75 if kw < x[0] else y[3] * kw / x[3] if kw > x[3] else float(np.interp(kw, x, y))


# ---------------------------------------------------------------- one aircraft from one layout
def size(name, W=8618, S=None, hold=5.2, kw=783, span=None, r=MID, **over):
    """Returns sizes, weight groups, empty weight and drag area. Everything scales from 8,618 kg."""
    c = {**CFG["layouts"][name], **over}; n = W / 8618; a = dict(name=name, W=W, kw=kw, c=c)
    S = S or c.get("wing", CFG["common"]["wing_m2"]) * n; b = span or c.get("span", CFG["common"]["span_m"]) * math.sqrt(n)
    w, stern = c.get("width", CFG["common"]["hull_width"]), CFG["common"]["nose"] + hold; beam = w - .1
    stern = c.get("stern") or max(stern + CFG["common"]["behind_hold"], math.sqrt(W / FRESH / NACA_K / beam))       # long enough by the NACA rule, or long enough for the hold
    d = c.get("depth", CFG["common"]["hull_depth"]); tail_len = c.get("cone", 0) * n ** (1 / 3); L = stern + tail_len
    skin = lambda l: .785 * .93 * (2 * d + 2.08 * w) * l                       # 0.785 makes the as-drawn hull match its 3D model, 128.8 m2
    cone = .6 * .93 * (2 * d + 2.08 * w) * .75 * tail_len                      # est: a tapering cone, 45% of the full girth
    ts = S / 61 * math.sqrt(b * b / S / (22.9 ** 2 / 61)) ** -1 * c.get("tail_scale", 1); Sh, Sv = 14.7 * ts * c.get("htail", 1), 12.6 * ts * c.get("fin", 1)
    bl, bd = 9.83 * n ** (1 / 3), .675 * n ** (1 / 3); braced = c.get("braced", True)
    ac = {**A1["aircraft"], "mtow_kg": W, "span_m": b, "wing_area_m2": S, "braced": braced, "body_width_m": w, "body_depth_m": d, "body_length_m": stern, "body_wet_m2": skin(stern),
          "htail_area_m2": Sh, "vtail_area_m2": Sv, "engine_kw": kw, "engine_dry_kg": engine_kg(kw), "blades": c.get("blades", 5), "prop_m": c.get("prop", 3.0) * math.sqrt(kw / 783),
          "boom_length_m": bl, "boom_diameter_m": bd, "fuel_capacity_kg": 1700 * n, "retracting_floats": c.get("floats", "retracting") == "retracting", "cabin_length_m": hold}
    g = predict(ac, FACT); g["salt_protection"] = 40 * n
    g["wing"] *= c.get("wing_weight", 1) * (r["box_wing"] if c.get("box") else 1) * (r["blown_flap"] if c.get("blown") else 1)
    g["cargo_body"] *= {"ramp": 1, "side": r["side_door"], "nose": r["nose_door"]}[c["door"]]
    g["booms"] *= r["boom_kg"] if c["booms"] else 0
    if c.get("cone"): g["tail_cone"] = cone * g["body"] / skin(stern) * r["cone_kg"] * c.get("cone_weight", 1)
    g["nacelles"] *= c.get("nacelle_weight", 1)
    if c.get("floats") == "sponsons": g["floats"] = r["sponson_kg"] * W
    for k, v in c.get("extra", {}).items(): g[k] = r[v] * n
    if c.get("foils"): g["body"] *= r["foil_hull_saving"]
    empty = sum(g.values()) * 1.05
    fx = {"retracting": .03, "fixed": .12, "sponsons": r["sponson_drag"]}[c.get("floats", "retracting")] * n ** (2 / 3) + c.get("extra_drag", 0)
    f, parts = drag(dict(S=S, Sh=Sh, Sv=Sv, L_drag=L, w=w, d=d, wet=skin(stern) + cone, upsweep_share={"ramp": 1, "side": 0, "nose": .5}[c["door"]], boom_wet=2 * math.pi * bd * bl if c["booms"] else 0,
                         nacelle_count=c.get("nacelle_count", 2), kw=kw, braced=braced, fixed_drag=fx), r)
    e = M["span_efficiency"] * (r["box_e"] if c.get("box") else 1); eta = M["prop_efficiency"] * c.get("prop_eff", 1)
    a.update(S=S, b=b, beam=beam, L=L, stern=stern, d=d, width=w, wet=skin(stern) + cone, prop=ac["prop_m"], clmax=c.get("clmax", 1.9), cl_extra=c.get("cl_extra", 0), centreline=c.get("centreline"), e=e, eta=eta, e_gain=e / M["span_efficiency"])
    return a, g, empty, f, parts


def pay(a, empty, f, nm): return cargo(a["W"], empty, nm, f=f, b=a["b"], kw=a["kw"], e=a["e"], eta=a["eta"])


def weight_needed(name, kg, nm, add=0., more=1., **k):
    """Smallest takeoff weight that carries kg over nm. Wing loading fixed; engine power in proportion to weight. add = extra empty weight as a share, more = drag multiplier."""
    lo, hi = 2500., 30000.
    def ok(W):
        a, _, e, f, _ = size(name, W, kw=783 * W / 8618, hold=3.4 if kg <= 500 else 5.2, **k); return pay(a, e * (1 + add), f * more, nm) >= kg
    if not ok(hi): return None
    for _ in range(22): m = (lo + hi) / 2; lo, hi = (lo, m) if ok(m) else (m, hi)
    return hi


# ---------------------------------------------------------------- checks
def checks():
    out = []; p = lambda s: (print(s), out.append(s))
    p("KNOWN ANSWERS (AP-001 and AP-005 / here)")
    a, g, e, f, parts = size("as drawn"); p(f"  concept empty weight 7,220 / {e:,.0f} kg; hull skin 128.8 / {a['wet']:.1f} m2; booms 398 / {g['booms']:.0f} kg")
    k = dict(f=2.1, b=22.9, kw=783); p(f"  cargo at 7,220 kg and 2.1 m2: 200 nm 345 / {cargo(8618, 7220, 200, **k):.0f} kg; 600 nm -445 / {cargo(8618, 7220, 600, **k):.0f} kg; empty needed for 1,000 kg over 600 nm 5,775 / {7220 - (1000 - cargo(8618, 7220, 600, **k)):.0f}")
    q = dict(W=8618, S=61, b=22.9, beam=3.069, clmax=1.9, kw=783, prop=3.32, cl_extra=-.31); w = water(q, 2.1); p(f"  least spare thrust 3 / {w['spare']:.0f}%; run 1,778 / {w['run']:.0f} m; one-engine climb 2.2 / {climb(q, 2.1):.1f}%")
    p(f"  drag built up from parts for the concept {f:.2f} m2, project value 2.1, project range 1.78 to 2.25: " + ", ".join(f"{n} {v:.2f}" for n, v in parts.items()))
    lb, ft = .45359, .3048; W = 75000 * lb; q = dict(W=W, S=1826 * ft ** 2, b=139.7 * ft, beam=10.76 * ft * 1.026 ** (1 / 3), clmax=1.9, kw=3250 * .7457, prop=4.9, cl_extra=-.31); w = water(q, 5.0)
    p(f"  NACA TN 1570 flying boat, 75,000 lb, length/width 6: NACA takes off in 22 s and 1,600 ft. Our takeoff sum: " + (f"{w['time']:.0f} s, {w['run'] / ft:,.0f} ft" if w["run"] else "it never leaves the water. A MISS: the 1933 S-40 tank data look too draggy for a 1940s hull (propeller size and drag area here are estimates)"))
    p("\nDRAG AGAINST REAL AIRCRAFT: predicted and published top level speed. Not blind: published speeds were seen first. Nothing was adjusted.")
    p(f"  {'':34}{'drag m2':>8}{'implied':>9}{'predicted':>10}{'published':>10}{'error':>7}"); err, gap = [], []
    for n, x in CFG["real"].items():
        if n == "about": continue
        wet = x.get("wet") or .8 * math.pi * (x["w"] + x["d"]) / 2 * x["L"]
        dd = dict(S=x["S"], Sh=x.get("Sh", .24 * x["S"]), Sv=x.get("Sv", .16 * x["S"]), L_drag=x["L"], w=x["w"], d=x["d"], wet=wet, body_rate=x.get("body_rate", .0040), upsweep_share=x["upsweep"], boom_wet=x.get("boom_wet", 0), kw=x["kw_rated"], braced=x["braced"], fixed_drag=x.get("fixed", 0), fixed_gear=x["fixed_gear"])
        ff = drag(dd)[0]; rho = {0: 1.225, 10000: .905}[x["alt"]]; P = 2 * x["kw"] * 1000 * .82
        def power(v, fa): q = .5 * rho * v * v; return v * (q * fa + (x["W"] * G) ** 2 / (q * math.pi * x["b"] ** 2 * .75))
        lo, hi = 45., 160.
        for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if power(m, ff) < P else (lo, m)
        v = x["kt"] * KT; q = .5 * rho * v * v; imp = (P / v - (x["W"] * G) ** 2 / (q * math.pi * x["b"] ** 2 * .75)) / q; gap.append(imp / ff); err.append(100 * (lo / KT / x["kt"] - 1))
        p(f"  {n:34}{ff:8.2f}{imp:9.2f}{lo / KT:9.0f} {x['kt']:9.0f} {err[-1]:+6.1f}%")
    p(f"  drag needed over drag summed, five landplanes: {np.mean(gap[:1] + gap[2:]):.2f} times. Average speed error {np.mean(err):+.1f}%, spread {np.std(err, ddof=1):.1f}%. Drag error is about three times as large and opposite in sign.")
    p("\nWHOLE CHAIN AGAINST A REAL AMPHIBIAN: Twin Otter Classic 300-G, 5,670 kg, maker's cargo at maximum cruise, 45 minutes' reserve, no wind")
    e0 = sum(predict(json.load(open(HERE / "inputs/blind.json"))["aircraft"]["Twin Otter, wheels"], FACT).values()); r = CFG["real"]
    for tag, e, f, v, pub in (("wheels, our empty weight", e0, None, 180, (2004, 1787)), ("amphibious floats, ours + 708 kg", e0 + 708, "Twin Otter 300-G, floats", 160, (1271, 1038)), ("amphibious floats, maker's 3,888 kg", 3888, "Twin Otter 300-G, floats", 160, (1271, 1038))):
        x = r[f or "Twin Otter 300-G, wheels"]; ff = drag(dict(S=x["S"], Sh=x["Sh"], Sv=x["Sv"], L_drag=x["L"], w=x["w"], d=x["d"], wet=.8 * math.pi * 1.825 * x["L"], body_rate=.0040, upsweep_share=0, kw=x["kw_rated"], braced=1, fixed_drag=x.get("fixed", 0), fixed_gear=x["fixed_gear"]))[0]
        got = [cargo(5670, e, nm, crew=100, f=ff, b=19.81, kw=462, kt=v, wind=0, reserves="45 min") for nm in (100, 250)]
        p(f"  {tag:38} empty {e:5.0f} kg; 100 nm {got[0]:5.0f} / {pub[0]} kg; 250 nm {got[1]:5.0f} / {pub[1]} kg (ours / maker's, one pilot assumed)")
    p("\nWHAT REAL AIRCRAFT SAY ABOUT TWIN BOOMS")
    inp = json.load(open(HERE / "inputs/blind.json"))["aircraft"]["Arava 201"]; g = predict(inp, FACT); t = sum(g.values())
    p(f"  Arava 201: method gives {t:.0f} kg with {g['booms']:.0f} kg of booms, published 3,999 kg. If the whole miss were booms they would weigh {3999 - t + g['booms']:.0f} kg, {(3999 - t + g['booms']) / g['booms']:.1f} times the formula.")
    rows = {(x["aircraft"], x["variant"]): x for x in csv.DictReader(open(HERE.parents[1] / "data/comparable-aircraft.csv"))}
    frac = lambda k: float(rows[k]["empty_weight_kg"]) / float(rows[k]["mtow_land_kg"])
    tb = [("Fairchild C-82 Packet", "C-82A"), ("Fairchild C-119 Flying Boxcar", "C-119C"), ("IAI Arava", "201"), ("Armstrong Whitworth Argosy", "AW.660 C.1"), ("Nord Noratlas", "N.2501")]; sb = [("CASA C-212", "Series 300"), ("Short Skyvan", "SC.7 Series 3"), ("Cessna SkyCourier", "408 Freighter")]
    for n, L in (("five twin-boom freighters", tb), ("three single-body freighters", sb)): p(f"  {n}: empty weight {100 * np.mean([frac(k) for k in L]):.0f}% of takeoff weight ({', '.join(k[0].split()[-1] + f' {100 * frac(k):.0f}' for k in L)})")
    return out


# ---------------------------------------------------------------- the comparison
def compare():
    out = []; p = lambda s="": (print(s), out.append(s)); table = []
    p(f"NACA rule: length squared x width = {8.618 / NACA_K:.0f} m3 at 8,618 kg in fresh water. Concept as drawn {12.82 ** 2 * 3.07:.0f} m3.")
    p("\nALL AT 8,618 KG, same engines (2 x 783 kW). Cargo in kg after full reserves, 130 kt, 10 kt headwind")
    p(f"{'layout':46}{'empty':>7}{'drag':>6}" + "".join(f"{r:>6}" for r in RANGES) + f"{'200*':>7}{'600*':>6}{'spare':>7}{'climb':>7}{'liftoff':>8}{'run':>7}")
    for n in CFG["layouts"]:
        a, g, e, f, parts = size(n); w = water(a, f); c = climb(a, f); py = [pay(a, e, f, r) for r in RANGES]; hd = [pay(a, e, f * HIGH, r) for r in (200, 600)]
        table.append(dict(layout=n, case=CFG["layouts"][n]["case"], empty_kg=round(e), drag_m2=round(f, 2), **{f"cargo_{r}nm_kg": round(v) for r, v in zip(RANGES, py)}, cargo_200nm_high_drag_kg=round(hd[0]), cargo_600nm_high_drag_kg=round(hd[1]), spare_thrust_pct=round(w["spare"]) if w["spare"] == w["spare"] else "", climb_pct=round(c, 1), liftoff_kt=round(w["off_kt"]), run_m=round(w["run"]) if w["run"] else ""))
        p(f"{n:46}{e:7.0f}{f:6.2f}" + "".join(f"{v:6.0f}" for v in py) + f"{hd[0]:7.0f}{hd[1]:6.0f}{w['spare']:6.0f}%{c:6.1f}%{w['off_kt']:6.0f}kt{(w['run'] or float('nan')):6.0f}m")
    p("* = drag 20% higher, the average shortfall of the drag sum on five real landplanes (checks.txt)"); save("layouts.csv", table)
    x = CFG["converted"]; p("\nCONVERTED CERTIFIED AIRCRAFT (weights from makers' figures, float weight scaled from the Twin Otter's 708 kg)")
    conv = []
    for n, y in x.items():
        if n == "about": continue
        py = [cargo(y["W"], y["empty"], r, f=y["drag"], b=y["b"], kw=y["kw"]) for r in RANGES]; conv.append(dict(aircraft=n, takeoff_kg=y["W"], empty_kg=y["empty"], drag_m2=y["drag"], **{f"cargo_{r}nm_kg": round(v) for r, v in zip(RANGES, py)}))
        p(f"{n:46}{y['empty']:7.0f}{y['drag']:6.2f}" + "".join(f"{v:6.0f}" for v in py) + f"   at {y['W']:,} kg")
    save("converted.csv", conv)
    p("\nDIFFERENCES FROM THE FITTED TWIN-BOOM AIRCRAFT, 10% / middle / 90% of 400 mixes. Every rate moves together in all layouts.")
    rnd = random.Random(9); ref = "twin boom, rear ramp"; names = [n for n in CFG["layouts"] if n != ref]; D = {n: [] for n in names}
    for _ in range(400):
        r = {k: rnd.triangular(v[0], v[2], v[1]) for k, v in CFG["rates"].items() if k != "about"}; a0, _, e0, f0, _ = size(ref, r=r); c0 = [pay(a0, e0, f0, q) for q in (200, 600)]
        for n in names: a, _, e, f, _ = size(n, r=r); D[n].append((e - e0, f - f0, pay(a, e, f, 200) - c0[0], pay(a, e, f, 600) - c0[1]))
    p(f"{'':46}{'empty weight, kg':>22}{'drag area, m2':>24}{'cargo at 200 nm, kg':>24}{'600 nm, kg':>24}"); diff = []
    for n in names:
        q = np.percentile(np.array(D[n]), (10, 50, 90), axis=0); diff.append(dict(layout=n, **{f"{k}_{t}": round(float(q[i, j]), 2) for j, k in enumerate(("empty_kg", "drag_m2", "cargo200_kg", "cargo600_kg")) for i, t in enumerate(("p10", "p50", "p90"))}))
        p(f"{n:46}" + "".join(f"{q[0, j]:+8.{2 if j == 1 else 0}f}{q[1, j]:+8.{2 if j == 1 else 0}f}{q[2, j]:+8.{2 if j == 1 else 0}f}" for j in range(4)))
    save("differences.csv", diff)
    p("\nTAKEOFF WEIGHT NEEDED, KG. 8,618 kg is the limit for the small-aircraft rules. Drag as summed / drag 20% higher. Last column: 20% drag and 5% more empty weight (est) for airline-type rules")
    miss = ((500, 200), (500, 300), (1000, 200), (1000, 300), (1000, 600)); p(f"{'':46}" + "".join(f"{f'{k} kg {n} nm':>17}" for k, n in miss) + f"{'1000/600, Part 25':>20}"); need = []
    for n in CFG["sizing"]:
        v = [(weight_needed(n, *m), weight_needed(n, *m, more=HIGH)) for m in miss]; big = weight_needed(n, 1000, 600, add=.05, more=HIGH); need.append(dict(layout=n, **{f"{m[0]}kg_{m[1]}nm{s}": t[i] and round(t[i], -1) for m, t in zip(miss, v) for i, s in enumerate(("", "_high_drag"))}, part25_1000kg_600nm=big and round(big, -1)))
        p(f"{n:46}" + "".join(f"{' / '.join(f'{q:,.0f}' if q else 'none' for q in t):>17}" for t in v) + f"{big or 0:20,.0f}")
    save("takeoff_weight.csv", need)
    p("\nWHERE THE FITTED TWIN BOOM'S SAVING COMES FROM, one step after another: empty kg, drag m2")
    o = {}; last = None
    for tag, new in (("as drawn", {}), ("hull 2.10 m wide, 2.65 m deep, 14.0 m long", dict(width=2.1, depth=2.65, stern=14.0)), ("struts under the wing", dict(braced=True)), ("span 25 m, 5-blade 3.0 m propellers", dict(span=25., blades=5, prop=3.0))):
        o.update(new); _, _, e, f, _ = size("as drawn", **o); p(f"  {tag:46}{e:7,.0f}{f:6.2f}" + (f"   ({e - last[0]:+.0f} kg, {f - last[1]:+.2f} m2)" if last else "")); last = (e, f)
    p("\nCOST OF A WIDER HOLD for a 2.24 m military pallet: hull 2.95 m wide, 2.95 m deep")
    for n in (ref, "single body, side door"): (_, _, e, f, _), (_, _, e1, f1, _) = size(n), size(n, width=2.95, depth=2.95); p(f"  {n:46}{e1 - e:+7.0f} kg{f1 - f:+6.2f} m2")
    p("\nPREDICTED MEASUREMENT: hull, booms and tail only, no wing or engines, two rear ends on one 1:8 front")
    F = lambda n, r: (lambda q: (r["junctions"] * (q["body"] + q["rear_opening"] + q["booms"] + q["tail"])))(size(n, r=r)[4]); rr = []
    for _ in range(400): r = {k: rnd.triangular(v[0], v[2], v[1]) for k, v in CFG["rates"].items() if k != "about"}; x, y = F(ref, r), F("single body, side door", r); rr.append((x, y, y / x))
    q = np.percentile(np.array(rr), (10, 50, 90), axis=0); p(f"  drag ratio, single body with side door / twin boom with ramp: {q[1, 2]:.2f} ({q[0, 2]:.2f} to {q[2, 2]:.2f}). Force gap at 25 m/s about {(q[1, 0] - q[1, 1]) / 64 * .5 * 1.225 * 625:.1f} N out of {q[1, 0] / 64 * .5 * 1.225 * 625:.1f} N, before a model-size correction")
    p("\nTWIN-BOOM AND SIDE-DOOR GROUPS, KG (before 5% growth)"); s = [size(n) for n in ("as drawn", ref, "single body, rear ramp", "single body, side door")]
    for k in dict.fromkeys(k for q in s for k in q[1]): p(f"  {k:28}" + "".join(f"{q[1].get(k, 0):8.0f}" for q in s))
    for k in s[0][4]: p(f"  {k + ' drag, m2':28}" + "".join(f"{q[4][k]:8.2f}" for q in s))
    p("\nLONGEST STIFF BOX THAT TURNS THROUGH A SIDE DOOR into a hold 1.6 m wide (corner formula, a safe-side answer)")
    for t in (.1, .4, .6, .8):
        p(f"  box {t:.1f} m wide: " + ", ".join(f"{D:.1f} m door {min(1.6 / math.sin(q) + D / math.cos(q) - 2 * t / math.sin(2 * q) for q in np.linspace(.05, 1.52, 600)):.1f} m" for D in (1.4, 1.8, 2.2)))
    p("\nSCORES (our judgement, 0 to 5) times weights. Cargo score = middle cargo at 200 nm / 400, held to 0-5")
    crit = CFG["score_weights"]; tot = {}
    for n, sc in CFG["scores"].items():
        c2 = max(0, min(5, next((float(t["cargo_200nm_kg"]) for t in table if t["layout"] == n), None) / 400)) if n != "converted freighter on floats" else max(0, min(5, conv[1]["cargo_200nm_kg"] / 400)); sc = {"cargo": c2, **sc}
        res = []
        for ch in (crit["character"], 0, .30): rest = {k: v * (1 - ch) / (1 - crit["character"]) for k, v in crit.items() if k not in ("character", "about")}; res.append(sum(rest[k] * sc[k] for k in rest) + ch * sc["character"])
        tot[n] = [round(t, 2) for t in res]
    p(f"{'':46}{'as weighted':>12}{'character 0%':>14}{'character 30%':>15}")
    for n, t in sorted(tot.items(), key=lambda q: -q[1][0]): p(f"{n:46}{t[0]:12.2f}{t[1]:14.2f}{t[2]:15.2f}")
    win = {n: 0 for n in tot}; ks = [k for k in crit if k != "about"]
    full = {n: {"cargo": max(0, min(5, (conv[1]["cargo_200nm_kg"] if n not in CFG["layouts"] else next(t["cargo_200nm_kg"] for t in table if t["layout"] == n)) / 400)), **sc} for n, sc in CFG["scores"].items()}
    for _ in range(4000): w = [rnd.expovariate(1) for k in ks]; win[max(full, key=lambda n: sum(a * full[n][k] for a, k in zip(w, ks)))] += 1
    p("Share of 4,000 random sets of weights that each layout wins: " + ", ".join(f"{n} {v / 40:.0f}%" for n, v in sorted(win.items(), key=lambda q: -q[1]) if v))
    json.dump(tot, open(HERE / "results/scores.json", "w"), indent=1)
    return out


def save(n, rows):
    with open(HERE / "results" / n, "w", newline="") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    t = checks(); (HERE / "results/checks.txt").write_text("\n".join(t) + "\n")
    if "--check" not in sys.argv: print(); t = compare(); (HERE / "results/comparison.txt").write_text("\n".join(t) + "\n")
