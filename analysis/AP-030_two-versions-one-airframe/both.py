"""AP-030: do the kerosene and hydrogen versions fit one airframe? Balance on land and water, and clearances in 3D.

    source tools/setup/activate.sh
    python analysis/AP-030_two-versions-one-airframe/both.py             about 3 min in all; writes results/balance.json and results/space.json
    python analysis/AP-030_two-versions-one-airframe/both.py --balance   the balance part alone
    python analysis/AP-030_two-versions-one-airframe/both.py --space     the 3D part alone

K1 = kerosene, F2 = shared fuel cells, H1 = turboprops burning hydrogen, all from AP-026. Screening only.
"""
import json, math, sys, time
import weigh as W
import numpy as np
A, B, F, V, HERE = W.A, W.B, W.F, W.V, W.HERE; ARMS = A.Large.fold_arms; NOW = dict(shared=False, wing_forward=0., wheel_pct=37., track=4.3)      # today's kerosene drawing
save = lambda n, d: (HERE / f"results/{n}.json").write_text(json.dumps(dict(status="estimate, not approved for any use", **d), indent=1, default=float) + "\n")


# ------------------------------------------------------------------ balance
def every(s, code):
    """All loadings, both weights, both guesses of where the equipment sits."""
    out = []
    for w in ("likely", "planning"):
        for plan in (True, False):
            for n, c in {**W.loadings(s, code, w, plan), **W.worst_places(s, code, w, plan)}.items(): out.append(dict(loading=n, weight=w, equipment="forward" if plan else "further back", too_heavy=c[0] > W.RUN, **W.judge(s, c), c=c))
    return out


def limits(rows):
    m = lambda r: r["guide_pct"] - r["pct"]; ok = [r for r in rows if not r["too_heavy"]]; a, b, g, t = min(ok, key=lambda r: r["pct"]), max(ok, key=lambda r: r["pct"]), min(ok, key=m), max(ok, key=lambda r: r["sideways_deg"]); name = lambda r: f'{r["loading"]}, {r["weight"]} weight, equipment {r["equipment"]}'
    return dict(front_pct=a["pct"], front_case=name(a), rear_pct=b["pct"], rear_case=name(b), margin_to_15_degree_guide_pct=round(m(g), 1), margin_case=name(g), sideways_deg=t["sideways_deg"], sideways_case=name(t), nose_wheel_share=[min(r["nose_wheel_share"] for r in ok), max(r["nose_wheel_share"] for r in ok)], main_tyre_kg=max(r["main_tyre_kg"] for r in ok), loadings=len(rows), over_17000_kg=len(rows) - len(ok),
                all_within=bool(a["pct"] >= W.FRONT and b["pct"] <= W.STABLE and m(g) >= 0))


def water(s, code):
    """Float every loading that is light enough. The same sums as AP-019 and AP-024."""
    H = F.Hull(s); out = {}; need = 0
    for w in ("likely", "planning"):
        cargo = W.ROWS[code]["water_on_island_kg"] if w == "likely" else max(0, W.trip_cargo(code, w) - (W.trip_cargo(code) - W.ROWS[code]["water_on_island_kg"])); E, _ = W.empty(s, code, w); crew = (W.CREW, s.hip + .05, s.cf + .7)
        for f, fn in ((1, "full"), (.5, "half"), (0, "empty")):
            b = W.mix(E, crew, W.fuel(s, code, f, w)); mid = W.mix(E, crew, W.fuel(s, code, .5, w)); x = W.cargo_at(s, mid, cargo)[0]
            for k, kn in ((0, "no cargo"), (cargo / 2, "half cargo"), (cargo, "cargo")):
                c = W.mix(b, (k, x, s.floor + .65)); q = H.balance(*c); at = lambda z, x: round(z - q["level"] - (x - c[1]) * q["tan"], 2); lean = math.atan(max(.02, s.float_z + .3 - q["level"] - (s.step - c[1]) * q["tan"]) / s.float_y); need = max(need, 1.5 * -q["gm"] * math.sin(lean) * c[0] / (s.float_y * math.cos(lean)) / 1000)
                out[f"{fn} tank, {kn}, {w}"] = dict(kg=round(c[0]), may="take off and land" if c[0] <= W.WATER else "land only" if c[0] <= W.WATER_LAND else "float only: over both water limits", nose_up_deg=round(q["deg"], 1), draft_at_step_m=round(q["level"] + (s.step - c[1]) * q["tan"], 2), rear_edge_above_water_m=at(s.edge, s.tail), propeller_above_water_m=at(s.pz - s.pd / 2, s.px), roll_stiffness_m=round(q["gm"], 2), **({"radiator_above_water_m": at(s.power.core_z - s.power.core_h / 2, s.power.core_x)} if code == "F2" else {}))
    return dict(cases=out, nose_up_deg=[min(v["nose_up_deg"] for v in out.values()), max(v["nose_up_deg"] for v in out.values())], tip_float_needed_m3=round(need, 2), tip_float_drawn_m3=round(A.float_volume(s), 2))


def balance():
    t0 = time.time(); A.Large.fold_arms = lambda s, *a: None; R = {}      # the wheel arms do not change the balance: look for them once, at the end
    old = json.load(open(HERE.parent / "AP-024_long-wing/results/layout.json"))["long"]; s = W.aircraft("K1", shared=False); E, _ = W.empty(s, "K1", "frozen"); H = F.Hull(s); L = B.loads(s); t4 = L["trip"]["4 takeoff from water"]; q = H.balance(s.q["water_kg"], t4["x"], t4["z"]); o = old["intact"]["at the takeoff limit on water"]; p = old["balance"]["positions"]["plan"]
    R["repeats_AP024"] = dict(empty_x=[round(E[1], 3), p["empty_x"]], empty_z=[round(E[2], 2), p["empty_z"]], nose_up_on_water_deg=[round(q["deg"], 1), o["nose_up_deg"]], draft_m=[round(q["level"] + (s.step - t4["x"]) * q["tan"], 2), o["draft_at_step_m"]]); print("repeats AP-024 [ours, theirs]", R["repeats_AP024"])
    R["wing_places"] = {}
    for fwd in (0., -.1, -.2, -.3, -.4, -.6, -.8, -1.):
        r = {}
        for code in W.CODES: r[code] = {k: v for k, v in limits(every(W.aircraft(code, **{**V.SHARED, "wing_forward": fwd}), code)).items() if k in ("front_pct", "rear_pct", "margin_to_15_degree_guide_pct", "all_within")}
        R["wing_places"][f"{-fwd:.1f} m back"] = r; print(f"wing {-fwd:.1f} m back", {c: list(v.values()) for c, v in r.items()}, flush=True)
    R["today"] = {c: limits(every(W.aircraft(c, **NOW), c)) for c in ("K1", "F2")}; print("today's wing and wheels", {c: (v["front_pct"], v["rear_pct"], v["margin_to_15_degree_guide_pct"], v["sideways_deg"]) for c, v in R["today"].items()})
    R["shared"] = {}
    for code in W.CODES:
        s = W.aircraft(code); rows = every(s, code); E, parts = W.empty(s, code); R["shared"][code] = dict(limits=limits(rows), changed_parts_kg_x_z=parts, cargo_kg=W.trip_cargo(code), cargo_middle_x=round(s.load_x, 2), cargo_middle_may_be_x=[round(v, 2) for v in s.load_room], rows=[{k: v for k, v in r.items() if k != "c"} for r in rows]); print(code, json.dumps(R["shared"][code]["limits"], default=float))
    # stability: AP-003's AVL run on the wing in its new place, then the pod's own push, by the slender-body rule: moment = 2 x volume x air pressure x angle
    s = W.aircraft("K1"); st = B.stable(s); R["stability_without_pod"] = st
    for code in ("F2", "H1"):
        a = W.aircraft(code); x = np.linspace(a.pod.nose, a.pod.tail, 2000); vol = float(np.trapezoid(math.pi * a.pod.radius(x) ** 2, x)); lift = 2 * math.pi * 11.8 / (2 + math.sqrt(4 + 11.8 ** 2)); R["shared"][code]["pod_effect"] = dict(pod_volume_m3=round(vol, 1), neutral_point_moves_forward_pct=round(100 * 2 * vol / (a.area * a.mac * lift), 1), yaw_stiffness_lost=round(2 * vol / (a.area * a.b), 4), yaw_stiffness_before=st and st["yaw_stiffness"]); print(code, R["shared"][code]["pod_effect"], st)
    for code in ("K1", "F2"): R["shared"][code]["water"] = w = water(W.aircraft(code), code); print(code, "nose up on water", w["nose_up_deg"], "tip floats", w["tip_float_needed_m3"], w["tip_float_drawn_m3"])
    # what the hydrogen turboprop version would need
    R["H1_options"] = {}
    for n, o in {"slim tank behind the turbines": dict(pod=dict(inside_d=1.8)), "fat tank behind the turbines": {}, "slim tank as far forward as in F2, across the turbines": dict(pod=dict(inside_d=1.8, clear=("propeller", 15.))), "fat tank, engines 1.2 m further ahead": dict(engine_forward=1.45), "medium tank, engines 1.6 m further ahead": dict(engine_forward=1.85, pod=dict(inside_d=2.2)), "fat tank, wing 0.8 m back instead of 0.2": dict(wing_forward=-.8), "fat tank, wing 0.8 m back, wheels at 44%": dict(wing_forward=-.8, wheel_pct=44.)}.items():
        s = W.aircraft("H1", **o); l = limits(every(s, "H1")); z = V.zones(s, "hydrogen_turbine")["power_turbine_right"]; g = V.zones(s, "hydrogen_turbine")["compressor_right"]; c = V.capsule(s.pod.x0, s.pod.L, s.pod.r, s.pod.z); R["H1_options"][n] = dict(tank_x=[round(s.pod.x0, 2), round(s.pod.x1, 2)], pod_tail_x=round(s.pod.tail, 2), pod_ends_before_tailplane_m=round(s.tx - .25 * 1.05 * s.tc - s.pod.tail, 2), pod_drag_m2=s.pod.drag, behind_5_degree_turbine_zone_m=round(float(V.ahead_or_behind(z, 5., c).min()), 2), front_pct=l["front_pct"], rear_pct=l["rear_pct"], margin_to_15_degree_guide_pct=l["margin_to_15_degree_guide_pct"], all_within=l["all_within"]); print("H1", n, R["H1_options"][n], flush=True)
    A.Large.fold_arms = ARMS; k = A.current(shared=True); n = A.current(); f = lambda s: dict(wing_quarter_chord_x=round(s.wx, 3), main_wheels_x=round(s.gx, 3), track_m=round(s.track, 3), wheel_bay_x=[round(v, 2) for v in s.bay_x], arm_found=bool(s.arm), least_arm_angle_deg=s.arm and round(s.arm["least_angle_deg"], 1), gap_in_swing_m=s.arm and round(s.arm["gap_to_floor_beams_in_swing_m"], 3), room_under_folded_wheel_m=round(s.bay_room_under, 3), cover_hinge_x=round(s.cover, 2), tail_strike_deg=round(s.clear()["tail_strike_deg"], 1))
    R["layout"] = dict(today=f(n), shared=f(k)); print(R["layout"]); R["seconds"] = round(time.time() - t0); save("balance", R); print("seconds", R["seconds"])


# ------------------------------------------------------------------ space, in 3D
def space():
    from build123d import Pos, Rot
    t0 = time.time(); R = {}; near = lambda P, a, b: round(min(P[i].distance_to(P[j]) for i in P for j in P if i.startswith(a) and j.startswith(b)), 3); k = A.current(shared=True); K = A.build(k, 0, "down", True); shut = K["cover"]; hz = k.row(k.cover)[5]; lift = lambda d: Pos(k.cover, 0, hz) * Rot(0, -d, 0) * Pos(-k.cover, 0, -hz) * shut
    xs = np.linspace(k.cover, k.tail, 60); roof = np.array([k.row(x)[5] - .06 for x in xs]); slope = (k.edge - k.floor) / (k.tail - k.door)
    def height(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); x = k.cover + (xs - k.cover) * c - (roof - hz) * s; z = hz + (xs - k.cover) * s + (roof - hz) * c; return float((z - k.floor - (x - k.door) * slope).min())
    R["lifting_cover"] = dict(opening_for_a_1_65_m_load_deg=next(d for d in range(90) if height(d) >= 1.65 + .05), clear_height_at_55_deg_m=round(height(55), 2))
    for code in ("F2", "H1"):
        s = A.current(version=W.CODES[code]); P = A.build(s, 0, "down", True); bad = [n for n, p in P.items() if not p.is_valid or p.volume <= 0]; r = R[code] = dict(parts=len(P), invalid=bad, pod=dict(tank_x=[round(s.pod.x0, 2), round(s.pod.x1, 2)], pod_x=[round(s.pod.nose, 2), round(s.pod.tail, 2)], tank_diameter_m=round(2 * s.pod.r, 2), pod_diameter_m=round(2 * s.pod.R, 2), middle_z=round(s.pod.z, 2), tank_solid_m3=round(P["load_tank"].volume, 2), pod_solid_m3=round(P["pod"].volume, 2), mounts_x=[round(v, 2) for v in s.mounts], tank_inside_pod=round((P["load_tank"] & P["pod"]).volume / P["load_tank"].volume, 4)))
        lo, hi = 0., 55.                                             # largest opening of today's lifting cover that leaves 0.10 m to the pod
        for _ in range(7): m = (lo + hi) / 2; lo, hi = (m, hi) if lift(m).distance_to(P["pod"]) >= .10 else (lo, m)
        r["todays_cover_opens_only_deg"] = round(lo, 1); r["clear_height_then_m"] = round(height(lo), 2)
        stop = V.COVER_STOP[W.CODES[code]]; up = lift(stop); r["cover_at_its_stop"] = dict(deg=stop, clear_height_m=round(height(stop), 2), gap_to_pod_m=round(up.distance_to(P["pod"]), 2), gap_to_tailplane_m=round(up.distance_to(P["tailplane"]), 2), gap_to_booms_m=round(up.distance_to(P["boom_right"]), 2), gap_to_wing_m=round(up.distance_to(P["wing_centre"]), 2), gap_to_rear_mount_m=round(min(up.distance_to(P[f"pylon_rear_{q}"]) for q in ("right", "left")), 2))
        r["gaps_m"] = dict(pod_to_wing=near(P, "pod", "wing_centre"), pod_to_blades=near(P, "pod", "blade"), pod_to_tailplane=near(P, "pod", "tailplane"), pod_to_fins=near(P, "pod", "fin"), pod_to_booms=near(P, "pod", "boom"), pod_to_nacelles=near(P, "pod", "nacelle"), pod_to_pilots=near(P, "pod", "load_pilot"))
        if code == "F2": r["gaps_m"].update(radiator_to_blades=near(P, "radiator", "blade"), radiator_to_hull=near(P, "radiator", "hull"), radiator_to_strut=near(P, "radiator", "wing_strut"), radiator_above_ground=round(min(P[f"radiator_{q}"].bounding_box().min.Z for q in ("right", "left")) - s.ground, 2))
        r["zones"] = {}; items = [n for n in P if n.startswith(("load_tank", "pod", "load_pilot", "load_cells", "load_motor"))]
        for n, z in V.zones(s, W.CODES[code]).items():
            for a in z[4]:
                Z = V.solid_zone(z, a, 10.); inside = {i: round((lambda q: 0. if q is None else sum(o.volume for o in q) if isinstance(q, (list, tuple)) else q.volume)(Z & P[i]) / P[i].volume, 3) for i in items}; r["zones"][f"{n} {a:g} deg"] = dict(share_inside={i: v for i, v in inside.items() if v > 0}, tank_gap_m=round(Z.distance_to(P["load_tank"]), 2), pilots_gap_m=round(min(Z.distance_to(P[i]) for i in items if "pilot" in i), 2))
        for n in ("load_tank",):                                     # the same question answered with points instead of solids
            c = V.capsule(s.pod.x0, s.pod.L, s.pod.r, s.pod.z); r["zones_by_points"] = {f"{n} {a:g} deg": round(float(V.ahead_or_behind(z, a, c).min()), 2) for n, z in V.zones(s, W.CODES[code]).items() for a in z[4]}
        hatch = s.hip + .55; r["exits"] = dict(roof_hatch_x=[round(hatch, 2), round(hatch + A.HATCH[0], 2)], pod_nose_behind_hatch_m=round(s.pod.nose - hatch - A.HATCH[0], 2), tank_behind_hatch_m=round(s.pod.x0 - hatch - A.HATCH[0], 2), side_door_x=[round(s.px + .15, 2), round(s.px + .15 + A.SIDE_DOOR[0], 2)], side_door_to_pod_m=round(math.hypot(max(0, s.pod.nose - s.px - .15 - A.SIDE_DOOR[0]), s.pod.z - s.pod.R - s.floor - A.SIDE_DOOR[1]), 2), rear_deck_under_pod_m=round(s.pod.tail - s.door, 2))
        r["lifting_the_tank_out"] = dict(pod_top_above_ground_m=round(s.pod.z + s.pod.R - s.ground, 2), hook_needed_m=round(s.pod.z + s.pod.R - s.ground + .3 + 2.0, 1), gap_to_each_propeller_circle_m=round(s.by - s.pd / 2 - s.pod.R, 2), note="0.3 m of lift and 2.0 m of slings, est")
        # wake: straight-line sums only
        dx = s.tx - .25 * 1.05 * s.tc - s.pod.tail; r["wake"] = dict(pod_tail_to_tailplane_m=round(dx, 2), pod_middle_above_tailplane_m=round(s.pod.z - s.tz, 2), flow_angle_down_that_puts_its_middle_on_the_tailplane_deg=round(math.degrees(math.atan((s.pod.z - s.tz) / dx)), 1), the_same_for_a_wake_as_wide_as_the_pod_deg=round(math.degrees(math.atan((s.pod.z - s.tz - s.pod.R - .1) / dx)), 1), sideslip_that_puts_that_wake_on_a_fin_deg=round(math.degrees(math.atan((s.by - s.pod.R - .15) / (s.fins[1][1] - s.pod.tail))), 1))
        # vent outlet on top of the pod's tail; lightning on the ground by the rolling-ball rule for buildings, radius 45.7 m
        vx = s.pod.tail - .8; vent = np.array([vx, 0., s.pod.z + float(s.pod.radius(vx)) + .30]); tips = np.array([[s.fins[-1][1] + .5 * s.fins[-1][2], q * s.by, s.fins[-1][0]] for q in (1, -1)]); pts = np.vstack([tips, s.pod.points()]); hit = 0; n = 0; RB = 45.7
        for el in np.radians(np.arange(0, 91, 3)):
            for az in np.radians(np.arange(0, 360, 6)):
                c = vent + RB * np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
                if c[2] < RB + s.ground: continue                    # the ball would be under the ground
                n += 1; hit += bool((np.linalg.norm(pts - c, axis=1) >= RB - 1e-3).all())
        r["vent"] = dict(outlet=[round(float(v), 2) for v in vent], fin_tips_above_outlet_m=round(float(tips[0, 2] - vent[2]), 2), to_propeller_circle_m=round(math.dist(vent, (s.px, s.by, s.pz)) - s.pd / 2, 1), to_engine_or_radiator_outlet_m=round(math.dist(vent, (s.wx + .6 * s.root, s.by, s.pz)), 1) if code == "H1" else round(math.dist(vent, (s.power.core_x + 1.05, s.by, s.power.core_z)), 1), to_pilots_m=round(math.dist(vent, (s.hip, 0, s.eye)), 1), ball_positions_that_reach_it=hit, ball_positions_tried=n)
        if code == "F2":
            w = s.power; M = V.MODULE; r["nacelle"] = dict(room_for_cells_m3_each=round(w.room, 2), power_kw_each=round(w.kw / 2), power_per_litre_needed_kw=round(w.kw / 2 / w.room / 1000, 2), toyota_module_kw_per_litre=[round(M["kw"] / M["m3"] / 1000, 2), round(M["kw"] / M["m3_flat"] / 1000, 2)], cells_kg_each=round(s.pod.parts["fuel_cells"] / 2), density_if_it_fills_the_room_kg_m3=round(s.pod.parts["fuel_cells"] / 2 / w.room), toyota_module_density_kg_m3=[round(M["kg"] / M["m3"]), round(M["kg_flat"] / M["m3_flat"])], room_with_a_0_75_m_nacelle_m3=round(math.pi * .67 ** 2 * .85 * (w.x1 - w.x0), 2), radiator_face_m2_each={f"{t:g} C coolant": [round(V.radiator_face(w.heat / 2, t, used=u, speed=v), 2) for u, v in ((.7, 16.), (.6, 12.), (.5, 8.))] for t in (160., 90.)}, drawn_core_m=[round(w.core_w, 2), round(w.core_h, 2)], nacelle_front_m2=round(math.pi * s.nac_r ** 2, 2), heat_kw_each=round(w.heat / 2))
        print(code, json.dumps(r, indent=1, default=float), flush=True)
    R["seconds"] = round(time.time() - t0); save("space", R); print("lifting cover", R["lifting_cover"], "seconds", R["seconds"])


if __name__ == "__main__":
    if "--space" not in sys.argv: balance()
    if "--balance" not in sys.argv: space()
