"""Published or measured answers for the real aircraft, a NACA hull test, and a second way to size our drag. python3 validate.py [--write]"""
import json, math, statistics as st, sys
import drag as D
H, G, KT, LB, HP = D.HERE, 9.80665, .514444, .45359237, 745.7
def solve(points, b, S):
    """Drag area and span efficiency from two measured points of (density, speed m/s, weight N, drag N)."""
    r = [(d / (.5 * ro * v * v), w * w / ((.5 * ro * v * v) ** 2 * math.pi * b * b)) for ro, v, w, d in points]
    ke = (r[0][0] - r[1][0]) / (r[0][1] - r[1][1]); return (r[0][0] - ke * r[0][1]) / S, 1 / ke
def climbing(ro, v, lb, bhp, eta, fpm): W = lb * LB * G; return ro, v, W, (bhp * HP * eta - W * fpm * .00508) / v
def level(ro, v, lb, bhp, eta): return ro, v, lb * LB * G, bhp * HP * eta / v
ro10, ro18 = D.air(3048)[0], D.air(5486)[0]; v = 105 * KT * math.sqrt(1.225 / ro10)
cl = solve([climbing(ro10, v, 43000, 2690, .80, 500), climbing(ro10, v, 31520, 2690, .80, 1090)], 28.6, 100.33)
W = [level(ro18, k * KT, lb, 4600, .85) for k, lb in ((228, 70025), (235, 56012))]
f119 = [d / (.5 * ro * s * s) - w * w / ((.5 * ro * s * s) ** 2 * math.pi * 33.3 ** 2 * .8) for ro, s, w, d in W]; c119 = sum(f119) / 2 / 134.4
f408 = 2 * 828e3 * .85 / 108.1 / (.5 * ro10 * 108.1 ** 2) - (8618 * G) ** 2 / ((.5 * ro10 * 108.1 ** 2) ** 2 * math.pi * 22.02 ** 2 * .8)
PUB = {"pby-5a": dict(cd0=.0309, counts=True, short="published, but seen before the prediction", source="data/comparable-aircraft.csv, operator page quoting manual data"),
 "twin-otter": dict(cd0=.0450, counts=True, short="NASA flight test, first seen after the freeze", source="NASA TM-83564 (NTRS 19840005105), table III: CD = 0.045 + 0.0414 CL2, e 0.7635"),
 "cl-215": dict(cd0=round(cl[0], 4), counts=True, short="worked out from US Army climb tests", source=f"ADA109513 para 15 and figs 1, 5: 500 and 1,090 ft/min at 10,000 ft, 105 kt indicated, about 1,345 bhp each, maker's 80% propeller. Also gives e {cl[1]:.2f}. Cowl flaps 7 deg open"),
 "c-119": dict(cd0=round(c119, 4), counts=True, short="worked out from a Navy speed table", source="R4Q-1 characteristics sheet, 1949: 228 and 235 kt at 18,000 ft, 2,300 bhp each. est: 85% propeller, e 0.8. The sheet's figures come from XC-82 flight tests"),
 "dc-3": dict(cd0=.0249, counts=False, short="NOT COUNTED: recalled from Loftin SP-468, page not opened", source="recalled")}
json.dump({"about": "counts: used in the average", "aircraft": PUB}, open(H / "inputs/published.json", "w"), indent=1)
load = lambda n: json.load(open(H / f"inputs/{n}.json"))
def wetted(a): return sum(2 * (1 + .2 * s["tc"]) * s["exposed_m2"] for s in a["surfaces"]) + sum(b.get("n", 1) * b["wet_m2"] for b in a["bodies"]) + sum(2 * s["n"] * s["length_m"] * s["chord_m"] for s in a.get("struts", []))
print("ZERO-LIFT DRAG, frozen prediction against the answer"); ratio, cfe = [], []
for n, r in PUB.items():
    a = load(n); f = D.drag(a)[1]; x = f / a["wing_area_m2"]; w = wetted(a); c = r["cd0"] * a["wing_area_m2"] / w
    if r["counts"]: ratio.append(r["cd0"] / x); cfe.append(c)
    print(f"  {a['name']:30} predicted {x:.4f}  answer {r['cd0']:.4f}  miss {100 * (x / r['cd0'] - 1):+4.0f}%  drag per m2 of skin {1000 * c:.1f} thousandths  {r['short']}")
m, s = st.mean(ratio), st.stdev(ratio); print(f"  counted: 4. The answer is on average {m:.2f} times the prediction (spread {s:.2f})")
P, t, _ = D.drag(load("c-130")); a = load("c-130"); q = .5 * D.air(6700)[0] * (290 * KT) ** 2; ind = (58000 * G) ** 2 / (q * q * math.pi * 40.4 ** 2 * .8)
print(f"  C-130 upswept rear: predicted {100 * P['upswept stern'] / (t + ind):.0f}% of cruise drag; Lockheed engineers report up to about 11% (AIAA 2013-105, abstract)")
print(f"  SkyCourier 408: 210 kt on all its power means {f408:.2f} m2 or less, if that speed is at 10,000 ft (est)")
print("\nHULL ALONE, NACA RM L7C18 (not blind; the step and chine shares come from the sister report TN 1307)")
for n, L, wet, step, meas in (("stepped hull 203", 116.65, 4857, 1, .095), ("fully faired hull 221F", 116.65, 4314, 0, .053)):
    A = 182; d = math.sqrt(4 * A / math.pi); plain = wet * D.cf(2.5e6 / 1.377 * L / 12) * D.body_ff(L / d)
    x = plain * (1 + step * (D.k("step") + D.k("chines"))) + step * D.k("upsweep") * math.atan(5.4 / 65.6) ** 2.5 * A - 9.85 * 20 * .012      # NACA's figure leaves out the wing patch inside the hull
    print(f"  {n:24} predicted {x / A:.3f}  measured {meas:.3f} on frontal area  miss {100 * (x / A / meas - 1):+.0f}%")
print("\nOUR AIRCRAFT, m2"); res = {}
for n in ("concept", "best_candidate"):
    a = load(n); t = D.drag(a)[1]; w = wetted(a); second = [w * c for c in (min(cfe), st.mean(cfe), max(cfe))]; plan = (t * m + second[1]) / 2; lo, hi = min(t, second[0] * 1.15), max(t * (m + s), second[2])
    res[n] = dict(sum_of_parts=t, scaled_by_miss=t * m, skin_method=second, plan=plan, floor_smooth_plates=None); print(f"  {a['name']:24} parts {t:.2f}; times {m:.2f} for the miss {t * m:.2f}; second way, {w:.0f} m2 of skin: {second[1]:.2f} ({second[0]:.2f} to {second[2]:.2f}); plan with {plan:.1f}; AP-005 used {a['reference']['ap005_drag_area_m2']:.2f}")
if "--write" in sys.argv: json.dump(dict(miss_factor=m, miss_spread=s, derived=dict(cl215=cl, c119=c119, skycourier_bound_m2=f408), ours=res), open(H / "results/validation.json", "w"), indent=1)
