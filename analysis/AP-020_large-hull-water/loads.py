"""AP-020 part 1: what 14 CFR 25.521 to 25.535 ask of the hull at four water weights, and what that weighs.

    source tools/setup/activate.sh && python analysis/AP-020_large-hull-water/loads.py      a few seconds; writes results/loads.json
"""
from common import *
import sizing as Z
Z.version2(); WEIGHTS = (12000, 13600, 15100, 17000); S, CLL, CLT = 17000 / 165, 2.2, 1.9; SPAN = math.sqrt(10.25 * S)
EMPTY, CREW, CARGO = 11218, 200, 1619                              # AP-018 PACKAGE at 17 t
WINGBORNE = 1890 + 845 + 534 + 302 + 257 + 444 + 463 + 248 + 69    # wing, engines, propellers, systems, nacelles, booms, tail, floats, fuel system: AP-018 groups_kg


def fuel_aboard(kg): return max(300, kg - EMPTY - CREW - min(CARGO, max(0, kg - 13600)))      # above 13.6 t the extra is taken to be cargo


def rule(kg, h, take=None):
    """Limit loads. kg = landing weight on water, take = takeoff weight on water. The text sets local pressure by takeoff weight and everything else by landing weight."""
    take = take or kg; vs0, vs1 = Z.stall_kt(kg, S, CLL), Z.stall_kt(take, S, CLT); b = h["beta"]; lam = h["step"] / 8.016; t = math.tan(math.radians(b)) ** (2 / 3)
    fl = min(Z.float_load(kg, vs0, 20, K.C.FLOAT_Y * SPAN / (3.5 * SPAN / 22.9)), 3 * 1000 * .5 * lam ** 3 * G)      # est: float of 0.5 m3 on the 8.6 t aircraft, grown with weight; 20 degree bottom
    return dict(stall_landing_kt=vs0, stall_takeoff_kt=vs1, step_g=Z.water_n(kg, vs0, b), takeoff_g=.004 * vs1 ** 2 / (t * (take / LB) ** (1 / 3)), keel_kPa=Z.keel_pressure(vs1, b, 1) / 1e3, chine_kPa=.75 * Z.keel_pressure(vs1, b, 1) / 1e3,
                frame_kPa=Z.frame_pressure(vs0, b, 1) / 1e3, step_load_kN=Z.water_n(kg, vs0, b) * kg * G / 1e3, float_kN=fl / 1e3)


def hull_kg(kg, h, take=None):
    """AP-008's hull sizing with this hull and these water weights. Returns parts and total, metal, without fixed items."""
    take = take or kg; lam = h["step"] / 8.016; vs0, vs1 = Z.stall_kt(kg, S, CLL), Z.stall_kt(take, S, CLT); fuel = fuel_aboard(kg); up = WINGBORNE + fuel; n = Z.water_n(kg, vs0, h["beta"]); fly = 2.61 * (17000 - up)
    heavy = max(fly, (n + .667) * up - .667 * kg) * G; wx = K.C.WING_X * SPAN
    r = Z.hull(dict(rows=h["rows"], x_step=h["step"], x_stern=h["post"], x_cg=h["step"] - .35 * lam, x_wing=wx, k_pitch=3.35 * lam, kg=kg, contents_kg=kg - up, vs0=vs0, vs1=vs1, frame=.4, stringer=.10, heavy_load=heavy, floor_z=1.01 * lam,
                    bulkheads=[(x * lam, f) for x, f in ((.93, True), (3.62, True), (6.02, False), (7.94, False), (8.82, False), (10.3, False))]), Z.MAT["metal"])
    return r, max(fly, 0) * G < heavy


def wing_kg(kg, h):
    """AP-008's wing in 2026 carbon: flight at 17 t, landing on water at kg. Shows whether water or air sizes it."""
    k = SPAN / 22.9; n = Z.water_n(kg, Z.stall_kt(kg, S, CLL), h["beta"]); fuel = fuel_aboard(kg); f = rule(kg, h)["float_kN"] * 1e3; r = kg / 17000
    a = dict(span=SPAN, S=S, taper=.6, y_break=K.C.BOOM_Y * SPAN, tc=.15, y_side=1.05, kg=17000, points=[(K.C.BOOM_Y * SPAN, 1870), (K.C.FLOAT_Y * SPAN, 124)], fuel_kg=fuel, fuel_y=(4.5 * k, 7.5 * k), strut_y=5.5 * k, strut_angle=.45)
    fly = [dict(lift_n=2.61, inertia_n=2.61, VD=165, cm=.05), dict(lift_n=1, inertia_n=1, VD=230, cm=.05), dict(lift_n=-1, inertia_n=-1)]; sea = [dict(lift_n=.667 * r, inertia_n=n + .667 * 1), dict(lift_n=.667 * r, inertia_n=1, tip=(K.C.FLOAT_Y * SPAN, f))]
    return Z.wing({**a, "cases": fly + sea}, Z.MAT["carbon 2026"])["kg"], Z.wing({**a, "cases": fly}, Z.MAT["carbon 2026"])["kg"]


def main():
    c = package(); d = X.design(**c); X.shape(d); lam0 = (13600 / 8618) ** (1 / 3); rows = []
    for w in WEIGHTS:
        own, same = hull((w / 8618) ** (1 / 3)), hull(lam0); r1, sea1 = hull_kg(w, same); r2, _ = hull_kg(w, own); wg, wf = wing_kg(w, same)
        rows.append(dict(water_kg=w, loads=rule(w, own), same_hull_kg=r1["kg"], same_hull_parts={k: v[0] for k, v in r1["parts"].items()}, plate_mm_at_step=1e3 * min(r1["plating"], key=lambda q: abs(q[0] - same["step"] + .3))[2], thickest_plate_mm=1e3 * r1["t_bottom_max"], bow_landing_kNm=r1["bow_moment"] / 1e3, strong_frames_sized_by_water=bool(sea1), grown_hull_kg=r2["kg"], wing_kg=wg, wing_without_water_kg=wf))
    a, z = rows[1], rows[2]; t = (z["water_kg"] - a["water_kg"]) / 1e3
    split = {k: hull_kg(l, hull(lam0), t_)[0]["kg"] for k, l, t_ in (("both 13.6 t", 13600, 13600), ("takeoff limit raised to 15.1 t only", 13600, 15100), ("landing limit raised to 15.1 t only", 15100, 13600), ("both 15.1 t", 15100, 15100))}
    j = PUB["jrs1"]; v = j["stall_flap_down_mph"] * .868976; kg = j["test_weight_lb"] * LB; g = sorted(x / j["test_weight_lb"] for x in j["max_load_lb"])
    jrs = dict(landings=len(g), rule_step_g=Z.water_n(kg, v, 20), measured_highest_g=g[-1], measured_mean_g=sum(g) / len(g), rule_keel_psi=Z.keel_pressure(v, 20, 1) / Z.PSI, measured_highest_gauge_psi=j["highest_gauge_psi"], rule_frame_psi=Z.frame_pressure(v, 20, 1) / Z.PSI, measured_average_under_psi=j["highest_average_over_beam_psi"])
    save("loads.json", dict(rows=rows, per_tonne=dict(same_hull=(z["same_hull_kg"] - a["same_hull_kg"]) / t, grown_hull=(z["grown_hull_kg"] - a["grown_hull_kg"]) / t, wing=(z["wing_kg"] - a["wing_kg"]) / t), which_limit_costs=split, jrs1=jrs, hull_13600={k: v for k, v in hull(lam0).items() if k != "rows"}))
    for r in rows: print(r["water_kg"], {k: round(v, 2) for k, v in r["loads"].items()}, "\n    same hull", round(r["same_hull_kg"]), {k: round(v) for k, v in r["same_hull_parts"].items()}, "plate", round(r["plate_mm_at_step"], 2), round(r["thickest_plate_mm"], 2), "bow kNm", round(r["bow_landing_kNm"]), "frames by water", r["strong_frames_sized_by_water"], "| grown hull", round(r["grown_hull_kg"]), "| wing", round(r["wing_kg"]), round(r["wing_without_water_kg"]))
    print("per tonne", (z["same_hull_kg"] - a["same_hull_kg"]) / t, (z["grown_hull_kg"] - a["grown_hull_kg"]) / t, (z["wing_kg"] - a["wing_kg"]) / t); print(split); print({k: round(v, 2) for k, v in jrs.items()})


if __name__ == "__main__": main()
