"""AP-008: our wing, booms, tail and hull sized from loads, with the comparisons asked for.   python3 ours.py      (about 20 s)"""
import copy, csv, json, math, pathlib
import sizing as Z
from validate import surface
Z.version2()                                                       # the two hull corrections explained in README, validation
HERE = pathlib.Path(__file__).resolve().parent; SH = json.load(open(HERE / "inputs/our_shapes.json")); G, KG = Z.G, 8618
O = dict(  # every value here is an estimate unless a source is given
 VC=165, VD=230,          # kt. VD from AP-003; VC = VD / 1.39, the smallest ratio in 23.335(b)
 clmax_landing=2.2, clmax_takeoff=1.9,       # takeoff value from AP-005
 tail_up=31.8e3, fin_side=27.2e3,            # N limit on the whole tail, AP-003 (lift coefficient 0.8 at 129 kt)
 side_group=850, float_kg=68, fuel=425,      # kg per side at the boom (AP-003), one float, fuel in the worst case
 boom_stiffness=121e3,                       # N/m at the tail, AP-003's 1.6 mm boom
 frame=.5, stringer=.15, k_pitch=3.35, k_roll=3.5, strut_y=5.5, strut_foot_z=1.2, tc=.15, gust_relief=0.0,
 water=True, chine=1.0, tail_torque=True, landing=True,
 mats=dict(wing="metal", booms="metal", tail="metal", hull="metal"), boom_type="two", one_boom_r=.45, one_boom_tip=.6, engine_scale=1.0)
FIXED = {"cockpit glass and frame": 35, "windows and hatches": 47, "side door and its edge": 35, "nose wheel well and door": 51, "main wheel wells": 65, "wing-to-hull fairing": 30, "extra keels at the wheels": 26, "paint and sealant": 30}
# FIXED: PBY-5A actual items (ZW-28-052 pages 9-10) scaled to our 8,618 kg by weight where they carry load, else unchanged. Side door: estimate.


def design(name="concept", **ch):
    o = copy.deepcopy(O); s = copy.deepcopy(SH[name]); mats = ch.pop("mats", {}); o["mats"].update(mats)
    for k, v in ch.items(): (s if k in s else o)[k] = v
    if "+" in o["mats"]["hull"]: lower, o["mats"]["hull"] = o["mats"]["hull"].split("+")
    else: lower = None
    M = {k: Z.MAT[v] for k, v in o["mats"].items()}; b, S = s["span"], s["S"]; k = b / SH[name]["span"]
    by, fy = s["boom_y"], s["float_y"] * k; vs0, vs1 = Z.stall_kt(KG, S, o["clmax_landing"]), Z.stall_kt(KG, S, o["clmax_takeoff"])
    n_m, n_g = Z.manoeuvre_n(KG), Z.gust_n(KG, S, b, o["VC"], Z.slope(b, S)); n_g = 1 + (n_g - 1) * (1 - o["gust_relief"]); n = max(n_m, n_g) if not o["gust_relief"] else max(2.93 * (1 - .5 * o["gust_relief"]), n_g)
    step = min(s["hull_rows"], key=lambda r: abs(r[0] - s["x_step"])); beta = math.degrees(math.atan2(step[3] - step[1], step[2])) ; nw = Z.water_n(KG, vs0, beta)
    arm = s["tail_x"] - s["wing_x"]; two = o["boom_type"] == "two"; Pf = min(Z.float_load(KG, vs0, 20, fy / o["k_roll"]), 3 * 500 * G)      # float of 0.5 m3, 25.535(b) cap
    tq = [(by, o["tail_up"] / 2 * arm)] if two and o["tail_torque"] else []
    grp = (o["side_group"] - (0 if two else 270)) * o["engine_scale"]
    a = dict(span=b, S=S, taper=s["tip"] / s["root"], y_break=by, tc=o["tc"], y_side=.9, kg=KG, points=[(by, grp), (fy, o["float_kg"])], fuel_kg=o["fuel"] * 2, fuel_y=(4.5, 7.5),
             cases=[dict(lift_n=n, inertia_n=n, VD=o["VC"], cm=.05), dict(lift_n=1.0, inertia_n=1.0, torque=tq, VD=129, cm=.05), dict(lift_n=1, inertia_n=1, VD=o["VD"], cm=.05), dict(lift_n=-.4 * n_m, inertia_n=-.4 * n_m),
                    dict(lift_n=.667, inertia_n=nw + .667), dict(lift_n=.667, inertia_n=1.0, tip=(fy, Pf))])
    if not o["landing"]: a["cases"] = a["cases"][:4]
    if s["braced"]: a.update(strut_y=o["strut_y"] * k, strut_angle=math.atan((s["wing_z"] - o["strut_foot_z"]) / (o["strut_y"] * k - 1.2)))
    w = Z.wing(a, M["wing"]); tail = surface(.49 * 22.9, s["SH"], .5 * o["tail_up"], M["tail"]); fin = surface(5.6, s["SV"], o["fin_side"], M["tail"], taper=.7, tc=.11)
    tl = dict(parts={}, kg=tail["kg"] + fin["kg"])
    for r in (tail, fin):
        for q, v in r["parts"].items(): tl["parts"][q] = [i + j for i, j in zip(tl["parts"].get(q, [0, 0]), v)]
    X0, X1 = s["wing_x"] + 1.6, s["tail_x"]                         # rear spar to tailplane
    if two:
        c = lambda z: [(.0, .515), (.2972, .389), (.703, .298), (1, .23)]; rr = lambda x: _in((x - X0) / (X1 - X0), c(0))
        bm = Z.boom((X0, X1), rr, o["tail_up"] / 2, o["fin_side"] / 2, 1.03, M["booms"], stiffness=o["boom_stiffness"], tail_kg=150, inertia_n=nw + 2); nb = 2
    else:
        rr = lambda x: o["one_boom_r"] * (1 - (1 - o["one_boom_tip"]) * (x - X0) / (X1 - X0))
        bm = Z.boom((X0, X1), rr, o["tail_up"], o["fin_side"], 1.6, M["booms"], stiffness=2 * o["boom_stiffness"], tail_kg=300, inertia_n=nw + 2); nb = 1
    bm["parts"] = {q: [i * nb for i in v] for q, v in bm["parts"].items()}; bm["kg"] *= nb; bm["wet"] *= nb
    upper = w["kg"] + 2 * grp + 2 * o["float_kg"] + 2 * o["fuel"]; heavy = max(n * (KG - upper), (nw + .667) * upper - .667 * KG) * G
    rows = [[r[0], r[1], r[2] * o["chine"], *r[3:]] for r in s["hull_rows"]]; xs = next((r[0] for r in rows if r[0] > s["x_step"] + .3 and r[1] > 1.0), rows[-1][0])
    if not o["water"]: vs0 = vs1 = 15; heavy = n * (KG - upper) * G
    H = lambda mm: Z.hull(dict(rows=rows, x_step=s["x_step"], x_stern=xs, x_cg=s["wing_x"], x_wing=s["wing_x"], k_pitch=o["k_pitch"], kg=KG, contents_kg=KG - upper, vs0=vs0, vs1=vs1, frame=o["frame"], stringer=o["stringer"],
                     heavy_load=heavy, bulkheads=[(.93, True), (3.62, True), (6.02, False), (7.94, False), (8.82, False), (10.3, False)], floor_z=1.01, fixed=FIXED), mm)
    hl = H(M["hull"])
    if lower:                                                       # metal below the chine, carbon above it
        h2 = H(Z.MAT[lower]); hl["parts"].update({q: h2["parts"][q] for q in ("bottom plating", "bottom stringers", "bottom frames", "keel and chines", "watertight bulkheads")}); hl["kg"] = sum(v[0] for v in hl["parts"].values())
    # one-wheel landing 23.483: half the 2.67 g ground load less 2/3 lift, on one side, 0.5 m outside the frame line; two frames
    R = (2.67 - .667) * KG * G / 2; gear = Z.NONOPT * 2 * 2 * 2.5 * M["hull"]["rho"] * (1.5 * R / 2 * .5 / (.15 * .8 * M["hull"]["com"]) * 2 * .7 + .15 * 1.6e-3 * 1.3); hl["parts"]["wheel frames"] = [gear, 0]; hl["kg"] += gear
    strut_drag = 0
    if s["braced"]: strut_drag = 4 * w["strut_len"] * .07 * .10 + 4 * .07**2 * 1.5                  # est: 0.10 on frontal area, plus the joints
    return dict(kg=dict(wing=w["kg"], booms=bm["kg"], tail=tl["kg"], hull=hl["kg"]), wing=w, booms=bm, tail=tl, hull=hl, n=n, n_man=n_m, n_gust=n_g, nw=nw, beta=beta, vs0=vs0, vs1=vs1, float_N=Pf, ground_N=R, strut_drag=strut_drag,
                pk=Z.keel_pressure(vs1, beta, 1), pf=Z.frame_pressure(vs0, beta, 1), total=w["kg"] + bm["kg"] + tl["kg"] + hl["kg"])


def _in(u, t):
    for (a, p), (b, q) in zip(t, t[1:]):
        if u <= b: return p + (q - p) * (u - a) / (b - a)
    return t[-1][1]


def boom_hertz(K, tail_kg, boom_kg): return math.sqrt(K / (tail_kg + .24 * boom_kg)) / 2 / math.pi


MIS = json.load(open(HERE.parent / "AP-001_empty-weight/inputs/sea_duck.json"))["mission"]
def fuel(nm, w0, drag, span, kt=130):
    """Copy of AP-001's fuel sum, full reserves. kg."""
    v = kt * .5144; q = .5 * MIS["air_density"] * v * v; i = MIS["idle_share"]; full = MIS["full_power_kw"]; sl = MIS["sfc_at_400kw"] * 400 / (i * full + (1 - i) * 400); w = w0; hrs = lambda n: n / (kt - MIS["headwind_kt"])
    for h in (MIS["hold_hours"], hrs(MIS["alternate_nm"]), hrs(nm * (1 + MIS["contingency"]))):
        for _ in range(40): d = q * drag + (w * 9.81)**2 / (q * math.pi * span**2 * MIS["span_efficiency"]); w += 2 * sl * (i * full + (1 - i) * d * v / MIS["prop_efficiency"] / 2000) * h / 40
    return w / (1 - MIS["climb_taxi_share"]) - w0
def cargo(nm, empty, drag, span):
    lo, hi = -4000., 4000.
    for _ in range(40): m = (lo + hi) / 2; z = empty + 200 + m; lo, hi = (m, hi) if z + fuel(nm, z, drag, span) < KG else (lo, m)
    return lo
def empty(d, name): g = SH[name]["groups"]; return 1.05 * (sum(v for k, v in g.items() if k not in ("wing", "booms", "tail", "body")) + d["total"])      # other groups and 5% growth as AP-001


def wing_hertz(d, grp=850):
    """First up-and-down shake of one wing half, held at the hull, from its own sag under gravity (Rayleigh). Hz."""
    w = d["wing"]; ys, dy, EI = w["ys"], w["dy"], w["EI"]; n = len(ys); area = sum(w["chord"]) * dy
    ms = [(w["kg"] / 2 + O["fuel"] * .5) * c * dy / area for c in w["chord"]]; ms[min(range(n), key=lambda i: abs(ys[i] - 3.55))] += grp; ms[min(range(n), key=lambda i: abs(ys[i] - 8.93))] += O["float_kg"]
    V = M = 0; Ms = [0] * n
    for i in range(n - 1, -1, -1): V += ms[i] * G; M += V * dy; Ms[i] = M
    sl, z, de = Ms[0] / EI[0] * .9, 0, []
    for i in range(n): sl += Ms[i] / EI[i] * dy; z += sl * dy; de.append(z)
    return math.sqrt(G * sum(m * q for m, q in zip(ms, de)) / sum(m * q * q for m, q in zip(ms, de))) / 2 / math.pi


def main():
    out = {}; line = lambda n, d, x="": print(f"  {n:58}{d['kg']['wing']:7.0f}{d['kg']['booms']:7.0f}{d['kg']['tail']:7.0f}{d['kg']['hull']:7.0f}{d['total']:8.0f}  {x}")
    c, k = design(), design("best candidate")
    print("LOADS (limit)")
    for n, d in (("concept", c), ("best candidate", k)):
        print(f"  {n}: manoeuvre {d['n_man']:.2f} g, 50 ft/s gust at 165 kt {d['n_gust']:.2f} g, water step landing {d['nw']:.2f} g (dead rise {d['beta']:.0f} deg, stall {d['vs0']:.0f} kt), local bottom pressure {d['pk']/1e3:.0f} kPa ({d['pk']/Z.PSI:.0f} psi),"
              f" average {d['pf']/1e3:.0f} kPa, one float {d['float_N']/1e3:.1f} kN, one wheel {d['ground_N']/1e3:.0f} kN, bow landing {d['hull']['bow_n']:.2f} g and {d['hull']['bow_moment']/1e3:.0f} kNm")
        print(f"     wing root skin {d['wing']['t_root_mm']} mm smeared; boom {d['booms']['t_mm']} mm smeared; thickest bottom {d['hull']['t_bottom_max']*1e3:.2f} mm")
    for n, d in (("Concept", c), ("Best candidate", k)):
        for p in ("wing", "booms", "tail", "hull"): Z.show(f"{n}, {p}", d[p])
    share = lambda d: sum(v[1] for p in ("wing", "booms", "tail", "hull") for v in d[p]["parts"].values()) / d["total"]
    print(f"\nHeld up by minimum thickness, share of the four groups: concept {share(c):.0%}, best candidate {share(k):.0%}")
    print(f"\nCOMPARISONS, kg{'':47}wing  booms   tail   hull   total"); a1 = lambda n: {q: SH[n]["groups"][p] for q, p in (("wing", "wing"), ("booms", "booms"), ("tail", "tail"), ("hull", "body"))}
    for n in SH: g = a1(n); line(f"AP-001 formulas, {n}", dict(kg=g, total=sum(g.values()))); out["AP-001 " + n] = g
    V = {"concept, sized": {}, "concept, braced wing": dict(braced=True)}
    for b in (20, 21.5, 22.9, 25, 27): V[f"span {b} m, cantilever"] = dict(span=b); V[f"span {b} m, braced"] = dict(span=b, braced=True)
    for t in (.12, .18): V[f"wing {t:.0%} thick, cantilever"] = dict(tc=t)
    V["wing area 50 m2 (water and stall loads rise)"] = dict(S=50, root=3.02 * .905, tip=1.98 * .905)
    for m in ("carbon 2026", "carbon 2032", "carbon radical"):
        for p in ("wing", "booms", "tail", "hull"): V[f"{m}: {p} only"] = dict(mats={p: m})
    for r in (.35, .45, .55, .65): V[f"one boom, {2*r:.1f} m wide at the root"] = dict(boom_type="one", one_boom_r=r)
    V["two booms, strength only, no stiffness target"] = dict(boom_stiffness=0); V["two booms, twice the stiffness"] = dict(boom_stiffness=242e3)
    V["gust load cut by 30% with active controls"] = dict(gust_relief=.3)
    for y in (4.2, 7.0, 8.0): V[f"braced, strut meets the wing at {y} m"] = dict(braced=True, strut_y=y)
    V["wing without the twist from two tail booms"] = dict(tail_torque=False); V["wing without water landing and float loads"] = dict(landing=False)
    V["hull that never lands on water"] = dict(water=False); V["hull chine 20% narrower, same body"] = dict(chine=.8); V["landing flaps to lift 2.6, takeoff 2.2"] = dict(clmax_landing=2.6, clmax_takeoff=2.2)
    for f in (.35, .4, .5, .6):
        for q in (.08, .10, .15): V[f"hull frames {f} m, stringers {q} m"] = dict(frame=f, stringer=q)
    for n, ch in V.items():
        d = design(**copy.deepcopy(ch)); extra = ""
        if d["strut_drag"]: extra = f"strut {d['wing']['strut_kg']:.0f} kg, {d['strut_drag']:.2f} m2, pushes {d['wing']['strut_push_kN']:.0f} kN"
        if "boom" in n: extra = f"stiffness {d['booms']['stiffness']/1e3:.0f} kN/m each, skin area {d['booms']['wet']:.0f} m2, {boom_hertz(d['booms']['stiffness'], 150 if d['booms']['wet'] and 'one' not in n else 300, d['booms']['kg']/(1 if 'one' in n else 2)):.1f} Hz"
        line(n, d, extra); out[n] = {**{q: round(v) for q, v in d["kg"].items()}, "total": round(d["total"]), "note": extra}
    line("best candidate, sized", k, f"strut {k['wing']['strut_kg']:.0f} kg, {k['strut_drag']:.2f} m2"); out["best candidate, sized"] = {**{q: round(v) for q, v in k["kg"].items()}, "total": round(k["total"])}
    # ---- the three technology cases, all on one shape: AP-005's hull and tail, 22.9 m span, no struts
    base = dict(span=22.9, braced=False, float_y=SH["concept"]["float_y"], stringer=.10, frame=.4); D0 = SH["best candidate"]["drag"] - .12
    CASES = {"METAL, same shape": {}, "METAL, chine 20% narrower": dict(chine=.8), "PROVEN": dict(mats=dict(wing="carbon 2026", booms="carbon 2026", tail="carbon 2026")),
             "PROVEN, chine 20% narrower": dict(mats=dict(wing="carbon 2026", booms="carbon 2026", tail="carbon 2026"), chine=.8),
             "IMPROVED": dict(mats=dict(wing="carbon 2032", booms="carbon 2032", tail="carbon 2032", hull="metal+carbon 2032"), clmax_landing=2.6, clmax_takeoff=2.2),
             "RADICAL": dict(mats={q: "carbon radical" for q in ("wing", "booms", "tail", "hull")}, clmax_landing=2.6, clmax_takeoff=2.2, gust_relief=.3),
             "LIMIT: metal of unlimited strength, same sheets": dict(mats={q: "endless metal" for q in ("wing", "booms", "tail", "hull")}), "LIMIT: carbon of unlimited strength, 2026 sheets": dict(mats={q: "endless carbon" for q in ("wing", "booms", "tail", "hull")})}
    for q, r in (("endless metal", "metal"), ("endless carbon", "carbon 2026")): Z.MAT[q] = {**Z.MAT[r], "ductile": True, **{k_: Z.MAT[r][k_] * 1e4 for k_ in ("E", "ten", "com", "shear", "yld")}}
    print(f"\nTHREE CASES, kg. Reference for savings: metal, same shape{'':1}wing  booms   tail   hull   total"); ref = None
    for n, ch in CASES.items():
        d = design("best candidate", **{**base, **copy.deepcopy(ch)}); e = empty(d, "best candidate"); ref = ref or (d["total"], e); sv = ref[0] - d["total"]; lo, hi = .5 * sv, 1.1 * sv
        line(n, d, f"empty {e:.0f} kg, saves {sv:.0f} ({lo:.0f} to {hi:.0f}), cargo 200/600 nm {cargo(200, e, D0, 22.9):.0f}/{cargo(600, e, D0, 22.9):.0f} kg at {D0:.2f} m2, {share(d):.0%} held by minimum")
        out["case " + n] = {**{q: round(v) for q, v in d["kg"].items()}, "total": round(d["total"]), "empty": round(e), "saves": round(sv), "saves_low": round(lo), "saves_high": round(hi), "held_by_minimum": round(share(d), 2)}
    print("\nWHAT IT DOES TO THE AIRCRAFT (other groups and 5% growth from AP-001). Induced drag shown as m2 at 130 kt, 8,618 kg")
    for n, nm, ch, dr in (("concept, sized", "concept", {}, 0), ("concept, braced", "concept", dict(braced=True), None), ("concept, span 25 m", "concept", dict(span=25), 0), ("concept, span 27 m", "concept", dict(span=27), 0), ("concept, span 25 m braced", "concept", dict(span=25, braced=True), None),
                          ("concept, one boom 0.9 m", "concept", dict(boom_type="one"), "one"), ("concept, one boom 1.1 m", "concept", dict(boom_type="one", one_boom_r=.55), "one")):
        d = design(nm, **ch); b = ch.get("span", SH[nm]["span"]); e = empty(d, nm); f = SH[nm]["drag"] + (d["strut_drag"] if dr is None else .0045 * (d["booms"]["wet"] - design()["booms"]["wet"]) if dr == "one" else 0); q = .5 * .905 * (130 * .5144)**2
        print(f"  {n:34} empty {e:6.0f} kg, drag {f:.2f} m2 + induced {(KG*9.81)**2/(q*q*math.pi*b*b*.75):.2f} m2, cargo over 200 / 600 nm {cargo(200, e, f, b):6.0f} / {cargo(600, e, f, b):6.0f} kg"); out["aircraft " + n] = dict(empty=round(e), drag=round(f, 2), cargo200=round(cargo(200, e, f, b)), cargo600=round(cargo(600, e, f, b)))
    print(f"  Shaking, first bending: metal wing {wing_hertz(c):.1f} Hz, each metal boom with its tail {boom_hertz(c['booms']['stiffness'], 150, c['booms']['kg'] / 2):.1f} Hz, one 0.9 m boom {boom_hertz(design(boom_type='one')['booms']['stiffness'], 300, design(boom_type='one')['booms']['kg']):.1f} Hz")
    print("  Span again, with the PROVEN carbon wing, booms and tail on the best-candidate hull, no struts:")
    for b in (20, 21.5, 22.9, 25, 27):
        d = design("best candidate", **{**base, "span": b, "float_y": 8.93 * b / 22.9 * 1.0}, mats=dict(wing="carbon 2026", booms="carbon 2026", tail="carbon 2026")); e = empty(d, "best candidate")
        print(f"    {b:5} m: wing {d['kg']['wing']:.0f} kg, empty {e:.0f} kg, cargo over 200 / 600 nm {cargo(200, e, D0, b):.0f} / {cargo(600, e, D0, b):.0f} kg"); out[f"proven span {b}"] = dict(wing=round(d["kg"]["wing"]), empty=round(e), cargo200=round(cargo(200, e, D0, b)), cargo600=round(cargo(600, e, D0, b)))
    json.dump(out, open(HERE / "results/ours.json", "w"), indent=1)


if __name__ == "__main__": main()
