"""V-15, part 2: compare AP-018's climb, fuel and drag rules with published answers. Run after predict.py.

    source tools/setup/activate.sh
    python validation/V-15_generator-vs-real-aircraft/score.py      a few seconds; writes results/score.json

Answers were opened after results/frozen.txt was written. Rows marked "frozen" use only frozen numbers. Rows marked "formula only" use the
generator's untouched functions on inputs that came from the same sheet as the answer, so they are not blind.
"""
import copy, json, math
import predict as P
X = P.X; G = X.G; MI = X.MI; A = json.load(open(P.HERE / "inputs.json"))["aircraft"]; F = json.load(open(P.HERE / "results/prediction.json")); out = dict(climb=[], fuel=[], drag=[])
LB, HP, KT = .45359, .7457, .5144


def flow(cont_kw, kw_each, rho, sfc=1.):
    """Generator's fuel flow for two engines, kg/h (the bracket inside burn())."""
    i = MI["idle_share"]; full = X.FULL * cont_kw / 783 * rho / X.AIR; return 2 * MI["sfc_at_400kw"] * 400 / (i * X.FULL + (1 - i) * 400) * sfc * (i * full + (1 - i) * kw_each)
def power(f, b, kg, kt, rho, e=None):
    v = kt * KT; q = .5 * rho * v * v; return (q * f + (kg * 9.81) ** 2 / (q * math.pi * b * b * (e or MI["span_efficiency"]))) * v / MI["prop_efficiency"] / 2000
def add(kind, name, pred, pub, unit, how, ok): out[kind].append(dict(case=name, predicted=round(pred, 3), published=pub, unit=unit, how=how, passed=bool(ok))); print(f"{kind:6}{name:66}{pred:9.2f} {str(pub):>9} {unit:9}{'pass' if ok else 'MISS'}  {how}")
def fuel(name, pred, pub, unit, how): add("fuel", f"{name} ({100 * (pred / pub - 1):+.0f}%)", pred, pub, unit, how, abs(pred / pub - 1) <= .10)


# ---------------- climb on one engine
def best_rate(a, f, e=None):
    """Best rate of climb, ft/min, and the slope and speed where it happens."""
    top = (-9e9, 0, 0); d = {**P.as_design(a, X.AIR)}
    for r in [1.13 + .02 * i for i in range(50)]:
        v = r * math.sqrt(2 * a["mtow_kg"] * G / (1.225 * a["area_m2"] * a["cl_clean"])); s = X.gradient(d, f, a["mtow_kg"], a["cl_clean"], [r], a["cont_kw"], 0, 0, P.ISA); top = max(top, (s / 100 * v * 196.85, s, v))
    return top
def rate(name, a, f, pub, how):
    r, s, v = best_rate(a, f); s2 = 100 * pub / 196.85 / v; add("climb", f"{name}: {pub} ft/min published, {r:.0f} predicted; slope at {v / KT:.0f} kt", s, round(s2, 2), "%", how, abs(s - s2) <= .8)
rate("Do 228 NG", A["Do 228 NG"], F["Do 228 NG"]["drag_m2"], 400, "frozen")
OTTER = dict(mtow_kg=5670, span_m=19.81, area_m2=39.0, cont_kw=462, prop_m=2.59, cl_clean=1.5)
rate("Twin Otter 400", OTTER, .045 * 39, 340, "formula only; drag from NASA TM-83564")
ATR = {**A["ATR 42-300"], "cont_kw": 1900 * HP, "oei_kw": 2100 * HP, "cl_takeoff": 2 * 16700 * G / (1.225 * 54.5 * (108 * KT / 1.13) ** 2)}
rho17 = P.rho_at(17000); v = 270 * KT; q = .5 * rho17 * v * v; W = .95 * 16700 * 9.81
def drag_at(kw): return (2000 * kw * MI["prop_efficiency"] / v - W * W / (q * math.pi * 24.57 ** 2 * MI["span_efficiency"])) / q
i = MI["idle_share"]; full = X.FULL * ATR["cont_kw"] / 783 * rho17 / X.AIR; slope = MI["sfc_at_400kw"] * 400 / (i * X.FULL + (1 - i) * 400)
ATR_F = [drag_at(full), drag_at(1700 * HP)]                       # low: generator's power at 17,000 ft. High: the sheet's 1,700 shp, a sea-level rating
def floor(name, a, f, kg, how):
    b = {**a, "mtow_kg": kg}; s = P.climb(b, f)["takeoff_flap_pct"]; add("climb", f"{name}: certified at {kg:,} kg, so at least 2.4% at 15 C", s, ">=2.4", "%", how, s >= 1.6)
floor("ATR 42-320, low drag", ATR, ATR_F[0], 16700, "formula only"); floor("ATR 42-320, high drag", ATR, ATR_F[1], 16700, "formula only")
floor("Dash 8-100", A["Dash 8-100"], F["Dash 8-100"]["drag_m2"], 15600, "frozen"); floor("CASA C-212-400", A["CASA C-212-400"], F["CASA C-212-400"]["drag_m2"], 7700, "frozen; rule basis recalled")
floor("DHC-515 utility (CL-415 airframe)", A["CL-415"], 4.37, 18597, "formula only; drag from US Army CL-215 tests")
rho = P.rho_at(10940) * (288.15 - 1.9812 * 10.94) / (298.15 - 1.9812 * 10.94); d = P.as_design(ATR, X.AIR)
for lapse in (1., .7): s = X.gradient(d, ATR_F[0], .95 * 16700, 1.5, [1.18 + .08 * k for k in range(8)], ATR["cont_kw"] * (rho / 1.225) ** lapse, 0, 0, dict(rho=rho, power=1.)); add("climb", f"ATR 42-320 one-engine net ceiling 10,940 ft, power ~ density^{lapse}", s, 1.1, "%", "formula only; 25.123 net = gross - 1.1", abs(s - 1.1) <= .8)

# ---------------- fuel
fuel("ATR 42-320 cruise flow, FL170, all cruise power", 2 * slope * (i * full + (1 - i) * full), 584, "kg/h", "formula only")
air = P.rho_at(20000)
for nm, pub in ((200, 504), (300, 682)):
    for tag, f in zip(("low", "high"), ATR_F): a = {**ATR, "trip_ft": 20000}; d = P.as_design(a, air); fu = X.FULL * a["cont_kw"] / 783 * air / X.AIR; w0 = 10900 + 4560 + 700; w1 = X.burn(d, f, w0, [(nm, 0)], 250, 0, air, fu) / (1 - MI["climb_taxi_share"] - .003); fuel(f"ATR 42-320 block fuel {nm} nm, 250 kt, {tag} drag", w1 - w0, pub, "kg", "formula only")
rho10 = P.rho_at(10000)
fuel("Twin Otter 400 flow at 182 kt, 10,000 ft", flow(462, power(.045 * 39, 19.81, 5500, 182, rho10, .7635), rho10), 600 * LB, "kg/h", "formula only; NASA drag")
fuel("Twin Otter 400 loiter flow at 94 kt indicated, 10,000 ft", flow(462, power(.045 * 39, 19.81, 5200, 94 / math.sqrt(rho10 / 1.225), rho10, .7635), rho10), 360 * LB, "kg/h", "formula only; NASA drag")
OT = {**OTTER, "empty_kg": 3558, "fuel_kg": 1182, "cruise_kt": 182, "cruise_ft": 10000, "trip_ft": 10000}
for nm, pay in ((250, 1476),):
    d = P.as_design(OT, rho10); fu = X.FULL * 462 / 783 * rho10 / X.AIR; e = X.burn(d, .045 * 39, 3558 + pay, [(None, .75)], 182, 0, rho10, fu); s = X.burn(d, .045 * 39, e, [(nm, 0)], 182, 0, rho10, fu) / .99; fuel(f"Twin Otter 400 fuel for {nm} nm and 45 min with {pay} kg", s - 3558 - pay, 5670 - 3558 - pay, "kg", "formula only; empty 7,845 lb")
fuel("Do 228 NG flow at top speed, all power, sea level", flow(579, X.FULL * 579 / 783 * 1.225 / X.AIR, 1.225), .945 * 413, "kg/h", "formula only; height assumed")
def reach(name, n, key, pub, how): r = F[n]["range_nm"][key][0]; add("fuel", f"{name} ({100 * (pub / r - 1):+.0f}% fuel per nm)", r, pub, "nm", how, abs(pub / r - 1) <= .10)
reach("CL-415 ferry with 500 kg, no reserve", "CL-415", "500 kg, no_reserve, best", 1310, "frozen"); reach("CL-415 ferry, no payload, against DHC-515", "CL-415", "0 kg, no_reserve, best", 1260, "frozen")
reach("SkyCourier 408, no payload, 45 min and 100 nm", "SkyCourier 408", "0 kg, min45_and_100nm, best", 920, "frozen; sheet's cruise speed not given"); reach("Do 228 NG, 547 kg, 45 min", "Do 228 NG", "547 kg, min45, fast", 1276, "frozen; reserve not stated")
reach("CASA C-212, 2,700 kg, 45 min", "CASA C-212-400", "2700 kg, min45, fast", 451, "frozen, but answer seen in our own table before")
fuel("CL-415 flow at long-range 140 kt, against DHC-515", flow(1775, power(4.37, 28.6, 15300, 140, rho10), rho10), 597, "kg/h", "formula only; US Army drag")

# ---------------- drag: AP-007's parts, with the generator's total factor
SCALE = 1.15 * 2.6 / 2.388; D7 = X.M.D7; SRC = X.ROOT / "analysis/AP-007_drag/inputs"
def parts(n): return D7.drag(json.load(open(SRC / f"{n}.json")))[1] * SCALE
hu16 = dict(name="G-111", condition=dict(kt=162, alt_m=1524, kg=13500), span_m=29.46, wing_area_m2=96.15,      # est throughout except span, area and length
            surfaces=[dict(name="wing", exposed_m2=86, chord_m=3.26, tc=.16, skin="flush", wash=.25), dict(name="tail", exposed_m2=38, chord_m=2.4, tc=.12, q=1.05, skin="flush")],
            bodies=[dict(name="hull", wet_m2=135, length_m=18.7, frontal_m2=6.3, skin="flush", hull=True, rise_m=1.5, aft_m=9, windscreen_m2=1., windscreen_cd=.12), dict(name="nacelles", n=2, wet_m2=14, length_m=4, frontal_m2=1.6, nacelle=True, q=1.3, skin="flush", wash=1), dict(name="floats", n=2, wet_m2=6, length_m=3.4, frontal_m2=.45, float=True, skin="flush")],
            struts=[dict(name="float struts", n=2, length_m=1.2, chord_m=.8, tc=.15, ends=2)], joints=[], bluff=[], engines=dict(n=2, kw=1063, type="piston", prop_m=3.35))
def g111(kg_nm, kg, sfc=.268, eta=.83): D = kg_nm / sfc * eta * 3.6e6 / 1852; return (D / (2 * kg * 9.81)) ** 2 * math.pi * 29.46 ** 2 * .75       # largest drag area that fits a fuel use per nm
a1, a2 = g111((4000 - 370) * LB / 1200, 13000), g111(1025 * 6 * LB / 1940, 11600)
v = 162 * KT; q = .5 * 1.056 * v * v; a3 = (110 * 6 * LB / .268 * 1000 * .83 / v - (13500 * 9.81) ** 2 / (q * math.pi * 29.46 ** 2 * .75)) / q
ref = (a1 + a2 + a3) / 3; print(f"\nG-111 drag from Grumman's brochure: {a1:.2f}, {a2:.2f}; from 162 kt on 110 gal/h {a3:.2f}")
def drag(n, pred, pub, how): add("drag", f"{n} ({100 * (pred / pub - 1):+.0f}%)", pred, round(pub, 2), "m2", how, abs(pred / pub - 1) <= .15)
drag("Grumman G-111 flying boat", D7.drag(hu16)[1] * SCALE, ref, "not blind; shape est")
drag("CL-215 flying boat", parts("cl-215"), .0436 * 100.33, "AP-007 frozen; US Army climb tests"); drag("PBY-5A flying boat", parts("pby-5a"), .0309 * 130.06, "AP-007; answer seen before"); drag("Twin Otter", parts("twin-otter"), .045 * 39, "AP-007 frozen; NASA flight test")
c = A["CASA C-212-400"]; drag("CASA C-212 box twin, power at height by generator", parts("c-212"), F["CASA C-212-400"]["drag_m2"], "AP-007 frozen; 191 kt at 10,000 ft")
out["g111_drag_m2"] = [a1, a2, a3]; (P.HERE / "results/score.json").write_text(json.dumps(out, indent=1) + "\n")
for k in ("climb", "fuel", "drag"): print(k, sum(r["passed"] for r in out[k]), "of", len(out[k]))
