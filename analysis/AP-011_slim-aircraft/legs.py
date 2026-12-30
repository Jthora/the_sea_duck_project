"""AP-011: three ways to put the main wheels far enough apart, sized by the same method.

    python3 analysis/AP-011_slim-aircraft/legs.py        2 s, needs NumPy

A: each wheel swings out from the hull side on two parallel arms, as on the Grumman amphibians.
B: each wheel hangs on a long leg below a tail boom and folds backward into the boom.
C: each wheel sits on a short leg in a stub float on the hull side. The stub floats replace the wing-tip floats.
Metres, newtons, kilograms. y is outward, z is up from the keel. Loads follow the 2016 edition of 14 CFR Part 23
(23.473 to 23.493), which is free to use as guidance. "est" marks our own estimate. Screening only: nothing here may be built.
"""
import json, math, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
W, G = 8618, 9.81
STEEL, E, RHO, SAFE = 1.79e9, 2.0e11, 7850, 1.5        # 4340 steel at 260 ksi (handbook value, recalled); 1.5 between limit and ultimate load
FIT = 1.5                                              # est: ends, pins, lugs, pistons and oil, times the plain tube
GROUND, WHEEL, AXLE = -.25, .652, .009                 # ground and axle height with the shock absorber pressed in; tyre 8.50-10
TRACK_A, HULL_WELL = 3.64, 1.72                        # AP-010 tip-over guide; middle of the wheel folded beside the load (AP-006)
WHEEL_SET = 48                                         # est, kg: tyre, wheel, brake and axle, same for both

# ---- loads on one main wheel, limit, N: (up, sideways, backward)
def load_cases(ng=2.5):
    """ng: landing gear load factor. A 10 ft/s sink needs about 0.25 m of stroke at 2.5 (est from energy)."""
    w = W * G
    return {"level landing": (ng * w / 2, 0, .25 * ng * w / 2), "side load inward": (1.33 * w / 2, -.5 * w, 0), "side load outward": (1.33 * w / 2, .33 * w, 0), "braking": (1.33 * w / 2, 0, .8 * 1.33 * w / 2)}


def tube(force, length, od):
    """Lightest round tube for an end load (minus = squeezed). Returns kg. Minimum wall 2 mm."""
    area = SAFE * abs(force) / STEEL; t = max(.002, area / (math.pi * od))
    if force < 0:
        while math.pi ** 2 * E * math.pi / 8 * od ** 3 * t / length ** 2 < SAFE * abs(force): t += .0002
    return math.pi * od * t * length * RHO


def beam(moment, n, length, od, taper=True):
    """Tube in bending, sized at 20 points if tapered. Returns kg and the thickest wall in mm."""
    ms = [moment * (i + .5) / 20 for i in range(20)] if taper else [moment] * 20; walls = [max(.0025, SAFE * (m / (math.pi * od ** 2 / 4) + n / (math.pi * od)) / STEEL) for m in ms]
    return sum(math.pi * od * t * length / 20 * RHO for t in walls), 1000 * max(walls)


# ---- A: parallel arms on the hull side
def arms(gap=.30, base=.60):
    down, up = np.array([TRACK_A / 2, AXLE]), np.array([.87, HULL_WELL]); lift = np.array([0, .40])          # the upright is bent over the tyre
    Q1, U1 = down + lift, up + lift; mid = (Q1 + U1) / 2; n = np.array([(Q1 - U1)[1], -(Q1 - U1)[0]]); n = n / np.linalg.norm(n); n *= np.sign(-n[0]); s = (mid[0] - .95) / -n[0]
    P1 = mid + s * n; d = gap * np.array([math.cos(math.radians(119)), math.sin(math.radians(119))]); P2, Q2 = P1 + d, Q1 + d; S = np.array([.95, 1.90])       # S: shock absorber's hull end, est
    L = np.linalg.norm(Q1 - P1); out = dict(arm_m=L, lower_pivot=P1.round(3).tolist(), upper_pivot=P2.round(3).tolist(), swing_deg=math.degrees(math.acos(np.dot(Q1 - P1, U1 - P1) / L ** 2))); worst = {k: [0, 0] for k in ("lower", "upper", "shock")}
    for name, (V, Y, D) in load_cases().items():
        g = np.array([down[0], GROUND]); rows = []
        for a, q in ((P1, Q1), (P2, Q2), (S, Q1)): u = (a - q) / np.linalg.norm(a - q); r = q - g; rows.append([u[0], u[1], r[0] * u[1] - r[1] * u[0]])
        F = np.linalg.solve(np.array(rows).T, -np.array([Y, V, 0.]))                                         # plus = pulled
        h = Q1[1] - (GROUND if name == "braking" else AXLE); side = {"lower": D * (h + d[1]) / d[1], "upper": -D * h / d[1]}      # backward load twists the upright between the arms
        for k, f in zip(worst, F):
            for sgn in (1, -1): leg = f / 2 + sgn * side.get(k, 0) * L / base if k != "shock" else f; worst[k][0] = max(worst[k][0], leg); worst[k][1] = min(worst[k][1], leg)
    kg = {k: sum(max(tube(f, math.hypot(L, base / 2), .065) for f in worst[k]) for _ in range(2)) for k in ("lower", "upper")}
    kg["shock"] = max(tube(f, np.linalg.norm(S - Q1), .09) for f in worst["shock"]); V, Y, D = load_cases()["side load inward"]; kg["upright"] = beam(max(abs(Y), load_cases()["braking"][2]) * (Q1[1] - GROUND), V, .95, .10, False)[0]
    out["worst_kN"] = {k: [round(v / 1000) for v in w] for k, w in worst.items()}; out["tubes_kg"] = kg; steel = FIT * sum(kg.values())
    parts = {"arms, shock absorber, upright": steel, "wheel, tyre, brake": WHEEL_SET, "door in the hull side, seals": 14, "folding jack and locks": 9, "stronger hull frames at the pivots": 20}      # last three est
    return dict(out, side_kg={k: round(v, 1) for k, v in parts.items()}, both_kg=2 * sum(parts.values()), track_m=TRACK_A)


# ---- B: long leg under each boom
SWAY = .10                                             # est: most sideways movement of the wheel at limit load, m. A looser leg would shimmy
def boom_leg(boom_y=3.55, boom_z=3.47):
    return min((one_boom_leg(boom_y, boom_z, od) for od in (.16, .18, .20, .22, .24, .26)), key=lambda d: d["both_kg"])


def one_boom_leg(boom_y, boom_z, od):
    top = boom_z - .12; best = None; C = load_cases()
    for zb in np.arange(1.0, 2.9, .05):                                      # where the backward brace meets the leg
        Mx = max(abs(Y) for _, Y, _ in C.values()) * (top - GROUND)          # no side brace: the leg carries sideways load up to a wide pivot in the boom
        Mbrake = C["braking"][2] * (zb - GROUND); m, wall = beam(math.hypot(Mx, 0), C["level landing"][0], top - AXLE, od); m2, wall2 = beam(Mbrake, C["level landing"][0], top - AXLE, od)
        reach = 1.1; Lb = math.hypot(reach, top - zb); F = C["braking"][2] * (top - GROUND) / (top - zb) * Lb / reach; brace = max(tube(-F, Lb, .08), tube(F, Lb, .08)); pivot = beam(Mx / 4, 0, .60, .12, False)[0]
        if best is None or max(m, m2) + brace < best[0]: best = (max(m, m2) + brace, dict(leg=max(m, m2), brace=brace, pivot_tube=pivot), zb, max(wall, wall2), Mx, F)
    _, kg, zb, wall, Mx, F = best; Y = max(abs(v[1]) for v in C.values()); span = top - GROUND
    stiff = Y * span ** 3 / (3 * E * SWAY) * 8 / (math.pi * od ** 3); sway_strong = Y * span ** 3 / (3 * E * math.pi * od ** 3 * wall / 1000 / 8); extra = max(0, math.pi * od * stiff * (top - AXLE) * RHO - kg["leg"])
    kg["leg made stiff enough"] = extra; wall = max(wall, 1000 * stiff); steel = FIT * sum(kg.values())
    parts = {"leg, brace, pivot": steel, "wheel, tyre, brake": WHEEL_SET, "doors in the boom": 9, "folding jack and locks": 12, "boom made good around a 3.7 m opening": 18}                       # last three est
    return dict(leg_m=top - AXLE, leg_diameter_m=od, sway_if_only_strong_enough_m=round(sway_strong, 2), brace_joint_z=round(float(zb), 2), thickest_wall_mm=round(wall, 1), side_bending_kNm=round(Mx / 1000), brace_kN=round(F / 1000), tubes_kg=kg, side_kg={k: round(v, 1) for k, v in parts.items()}, both_kg=2 * sum(parts.values()), track_m=2 * boom_y)


# ---- C: short leg in a stub float (sponson)
def stub_leg(pivot_z=.90):
    C = load_cases(); Mx = max(abs(Y) for _, Y, _ in C.values()) * (pivot_z - GROUND); Mb = C["braking"][2] * (pivot_z - GROUND)
    leg = max(beam(M, C["level landing"][0], pivot_z - AXLE, .11)[0] for M in (Mx, Mb)); spar = beam(C["level landing"][0] * (TRACK_A / 2 - 1.0), 0, TRACK_A / 2 - 1.0, .16, False)[0]
    parts = {"leg, brace, pivot": FIT * (leg + 4), "wheel, tyre, brake": WHEEL_SET, "beam through the stub float": FIT * spar, "doors and seals": 10, "folding jack and locks": 7, "stronger hull frames": 15}                 # last three est
    return dict(side_kg={k: round(v, 1) for k, v in parts.items()}, both_kg=2 * sum(parts.values()), track_m=TRACK_A, note="The stub floats are taken to weigh the same as the wing-tip floats they replace, and add about 0.09 m2 of drag area (airframe think tank, estimates)")


def fits_in_boom(leg, pivot_x=8.35, clear=.05):
    """Does the folded wheel fit the boom? Boom radius from the AP-010 drawing: 0.47 m at x = 10.2, 0.35 at 13.5, 0.16 at 18.4."""
    x = pivot_x + leg; r = float(np.interp(x, (10.2, 13.5, 18.4), (.47, .35, .16))); need = math.hypot(WHEEL / 2, .221 / 2) + clear
    return dict(wheel_middle_x=round(x, 2), boom_radius_m=round(r, 3), needed_radius_m=round(need, 3), spare_m=round(r - .04 - need, 3))        # 0.04: skin and frame, est


def tip_over(track, cg_x=7.34, cg_z=2.43, wheel_x=8.25, nose_x=2.67):
    """Sideways tip-over angle in degrees. The usual guide is 63 or less."""
    l = wheel_x - nose_x; arm = (cg_x - nose_x) * math.sin(math.atan(track / 2 / l)); return math.degrees(math.atan((cg_z - GROUND) / arm))


if __name__ == "__main__":
    a, b, c = arms(), boom_leg(), stub_leg(); c["tip_over_deg"] = tip_over(c["track_m"]); a["tip_over_deg"], b["tip_over_deg"] = tip_over(a["track_m"]), tip_over(b["track_m"]); b["fit"] = fits_in_boom(b["leg_m"])
    r = dict(status="estimate, not approved for any use", loads_kN={k: [round(x / 1000, 1) for x in v] for k, v in load_cases().items()}, A_arms_on_hull=a, B_legs_under_booms=b, C_stub_floats=c)
    (HERE / "results/legs.json").write_text(json.dumps(r, indent=1, default=float) + "\n"); print(json.dumps(r, indent=1, default=float))
