"""AP-024 part 1: does each 17-tonne aircraft balance, stand, clear and float, with the certified engine and the generator's foam and water limits?

    source tools/setup/activate.sh
    python analysis/AP-024_long-wing/layout.py             90 s; writes results/layout.json
    python analysis/AP-024_long-wing/layout.py --search    tries wing, wheel and engine positions, no flooding, 1 min

Uses AP-019's own balance and flooding sums, unchanged, on the drawing in models/large/large.py. Screening only.
"""
import importlib.util, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; OLD = HERE.parent / "AP-019_large-aircraft"; sys.path[:0] = [str(OLD), str(HERE.parents[1] / "models/large"), str(HERE.parent / "AP-010_light-airframe")]
import numpy as np
import large as A, balance as B, flooding as F
WINGS = ("long", "short"); TRAPPED = "trapped_fuel_and_oil"; _places = B.places


def places(s, plan=True):
    """AP-019's places, with the engines at their new height and places for the three weights that AP-019 did not have."""
    P = _places(s, plan); up = s.pz - s.ez
    for k in ("engines", "propellers", "propulsion_systems"): P[k] = (P[k][0], P[k][1] + up)
    P["nacelles"] = (P["nacelles"][0], P["nacelles"][1] + .6 * up); P[TRAPPED] = (s.wx + .15 * s.root, s.wz); P["stronger_hull_frames"] = (.5 * (s.step + s.wx), .6); return P


B.places = places; B.foam_kg = lambda s: s.foam_kg                 # weigh the generator's 136 kg, not the drawing's own figure


def aircraft(wing, **over):
    """AP-019's scripts add the stern foam themselves and take it out of the cargo. The generator now does that already, so hand them the aircraft without it."""
    s = A.current(wing, **over); q = s.q; f = s.foam_kg = q["groups_kg"].pop("stern_foam"); q["empty_kg"] -= f; q["home_kg"] -= f; t = q["trip"]; t["cargo_kg"] += f; t["leave_island_kg"] -= f; s.drawn_foam_kg = drawn_foam(s); return s


def drawn_foam(s):
    w = A.walls(s); xs = np.linspace(w[A.FOAMED[0]], s.tail, 60); area = lambda x: 2 * float(np.trapezoid([s.half(x, z) for z in np.linspace(0, s.deck_z(x), 60)], dx=s.deck_z(x) / 59)); return A.FOAM_SHARE * A.FOAM_KG_M3 * float(np.trapezoid([area(x) for x in xs], xs))


def flood(a):
    """The same steps as AP-019's flooding.py, at this aircraft's weights and water limits."""
    H = F.Hull(a); L = B.loads(a); P = {**L["trip"], **L["more"]}; pick = lambda n: (P[n]["kg"], P[n]["x"], P[n]["z"]); t4 = pick("4 takeoff from water"); R = dict(intact={})
    cases = {**{k: pick(k) for k in P}, **{k: (v["kg"], v["x"], v["z"]) for k, v in L["on_deck"].items()}, "at the takeoff limit on water": (a.q["water_kg"], *t4[1:]), "at the landing limit on water": (a.q["water_landing_kg"], *pick("2 arrival at the islands")[1:])}
    for n, c in cases.items():
        q = H.balance(*c); at = lambda z, x: round(z - q["level"] - (x - c[1]) * q["tan"], 2)
        R["intact"][n] = dict(kg=round(c[0]), draft_at_step_m=round(q["level"] + (a.step - c[1]) * q["tan"], 2), nose_up_deg=round(q["deg"], 1), rear_edge_above_water_m=at(a.edge, a.tail), side_door_sill_m=at(a.floor, a.px + .8), propeller_above_water_m=at(a.pz - a.pd / 2, a.px), roll_stiffness_m=round(q["gm"], 2))
    LOADS = {"leaving island water, 14,300 kg": cases["at the takeoff limit on water"], "arriving with cargo, 15,100 kg": cases["at the landing limit on water"], "just after runway takeoff": pick("1 runway takeoff")}
    R["flooded"] = r = F.study(a, H, A.walls(a), {k: A.FOAM_SHARE for k in A.FOAMED}, LOADS, F.exits(a)); R["no_foam_pairs_that_float"] = F.study(a, H, A.walls(a), {}, LOADS, F.exits(a))["pairs_that_float"]
    worst = 0
    for gm, kg, lev in [(v["roll_stiffness_m"], v["kg"], v["draft_at_step_m"]) for v in R["intact"].values()] + [(q["roll_stiffness_m"], a.kg, 1.3) for q in r["rows"] if q["floats"]]:
        lean = math.atan(max(.02, a.float_z + .3 - lev) / a.float_y); worst = max(worst, 1.5 * -gm * math.sin(lean) * kg / (a.float_y * math.cos(lean)) / 1000)
    d = R["intact"]["at the takeoff limit on water"]["draft_at_step_m"]; bottom = a.float_z - .37 * a.float_size
    R["tip_floats"] = dict(out_from_centre_m=round(a.float_y, 2), share_of_half_span=round(2 * a.float_y / a.b, 3), drawn_m3=round(A.float_volume(a), 2), needed_by_the_1_5_rule_m3=round(worst, 2), bottom_above_water_upright_m=round(bottom - d, 2), lean_when_float_touches_deg=round(math.degrees(math.atan((bottom - d) / a.float_y)), 1), bottom_above_ground_m=round(bottom - a.ground, 2))
    return R


def show(s, j): return dict(trip=j["range_trip_pct"], all=j["range_all_pct"], margin=j["margin_to_guide_pct"], nose=j["nose_wheel_share"], side=j["sideways_tip_deg"], step=j["step_behind_balance_m"], tyre=j["most_on_one_main_tyre_kg"], gaps={k: round(v, 2) for k, v in s.clear().items()}, under_wheel=round(s.bay_room_under, 3), arm=bool(s.arm), door=round(s.door, 2), step_x=round(s.step, 2), bay=[round(v, 2) for v in s.bay_x])


if __name__ == "__main__":
    if "--search" in sys.argv:
        A.Large.fold_arms = lambda s, *a: None                      # arms do not change the balance; look for them only in the chosen layout
        for w in WINGS:
            for fwd in (-.15, 0., .15):
                for wp in (33, 35, 37, 39):
                    s = aircraft(w, wing_forward=fwd, wheel_pct=wp); r = show(s, B.judge(s)); print(w, fwd, wp, {k: v for k, v in r.items() if k not in ("gaps", "arm")}, r["gaps"]["engine_back_to_front_spar_m"], r["gaps"]["cover_to_wing_m"], flush=True)
        sys.exit()
    R = dict(status="estimate, not approved for any use")
    for w in WINGS:
        s = aircraft(w); j = B.judge(s); j["stability"] = B.stable(s); h = s.hold(); R[w] = dict(balance=j, clearances=s.clear(), room_under_folded_wheel_m=s.bay_room_under, wheel_arms_found=bool(s.arm), hold=h, engine=s.engine, foam=dict(weighed_kg=s.foam_kg, drawn_kg=round(s.drawn_foam_kg)), **flood(s)); print(w, json.dumps(show(s, j), default=float), "\n ", j["stability"], "\n ", {k: v for k, v in h.items() if k != "fits"}, {k: v["fits"] for k, v in h["fits"].items()}, "\n ", R[w]["foam"], "flooded", R[w]["flooded"]["pairs_that_float"], "of", R[w]["flooded"]["pairs"], R[w]["flooded"]["worst"], "no foam", R[w]["no_foam_pairs_that_float"], "\n ", R[w]["tip_floats"], flush=True)
        for n, c in R[w]["intact"].items(): print("   ", n, c)
    (HERE / "results/layout.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
