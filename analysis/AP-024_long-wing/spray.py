"""AP-024 part 2: keep the propellers out of the spray. Spray strips, or engines raised about 0.4 m?

    source tools/setup/activate.sh
    python analysis/AP-024_long-wing/spray.py        5 s; writes results/spray.json

The height of the main spray sheet comes from AP-020 (NACA ARR 5A02), here on the hull as drawn. The effect of strips is a measured one:
NACA ACR L5F07, a 1/10-size powered model of the Boeing XPBB-1. "est" marks our own estimate.
"""
import importlib.util, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; UP = HERE.parent
sys.path[:0] = [str(UP / "AP-020_large-hull-water"), str(HERE.parents[1] / "models/large"), str(UP / "AP-022_generator-2")]
import numpy as np
import spray_waves as W, large as A, generate2 as G2
G, KT = 9.80665, .514444; GOAL = 1.10                                # gap in m that AP-020 asks for: the Albatross had 1.1 to 1.2 m by the same sum, with light spray
TEST = dict(source="NACA ACR L5F07, https://ntrs.nasa.gov/citations/19930093024", load_coefficient=1.14, strip_depth_in_beams=(.032, .064), beam_in=12.5, before="heavy spray in propellers", after="occasional, momentary splashes")


def gap(s, kg):
    beam, fore = 2 * float(s.st[s.st[:, 0] <= s.step + 1e-6][:, 2].max()), s.step; kt, y, z = W.crest(kg, beam, s.step - s.px, s.area); c, k = W.spray_k(kg, beam, fore)
    return dict(kg=kg, load_coefficient=round(c, 3), spray_number=round(k, 4), speed_kt=round(kt, 1), sheet_top_above_keel_m=round(z, 2), lowest_blade_tip_m=round(s.pz - s.pd / 2, 2), gap_m=round(s.pz - s.pd / 2 - z, 2), beam_m=round(beam, 3), nose_length_m=round(fore, 2))


def strips(s, depth):
    """Weight and drag of two flat plates that must carry the rule's pressure at the hull's lower corner sideways, as a small cantilever."""
    p = json.load(open(UP / "AP-020_large-hull-water/results/loads.json"))["rows"][2]["loads"]["chine_kPa"] * 1e3; t = max(.003, math.sqrt(6 * 1.5 * p * depth ** 2 / 2 / 290e6)); L = (1 - A.STRIP_FROM) * s.step      # 290 MPa: AP-008's metal; 1.5: ultimate load
    kg = 2 * L * depth * t * 2780; return dict(depth_m=depth, length_each_m=round(L, 2), thickness_mm=round(1e3 * t, 1), plates_kg=round(kg, 1), fitted_kg=round(1.6 * kg), drag_m2=round(2 * 2 * L * depth * .0035 * 1.5, 3))      # est: 60% for the flange, sealant and bolts; skin friction 0.0035 and half as much again for the edge


def raised(s, up):
    """What a higher engine changes: nacelle metal, thrust line, trim and centre of gravity."""
    q = s.q; g = q["groups_kg"]; skin = 2 * 2 * up * 3.6; per = g["nacelles"] / (2 * 14.0 * (q["kw"] / 783) ** .7); mount = 2 * 8 * up / .4 * 1.5; arm = s.tx - s.wx; rows = []      # est: taller sides 3.6 m long each; 8 kg of longer mount per engine at 0.4 m, half as much again for joints
    for n, v, share in (("hump, 25 kt", 25 * KT, 1), ("lift-off, 73 kt", 73 * KT, 1), ("cruise, 115 kt", 115 * KT, None)):
        d = .5 * 1.225 * v * v; T = G2.thrust(v, q["kw"] / .7457, s.pd, .8, 1.225, 2) if share else d * q["drag_m2"] + (16000 * G) ** 2 / (d * math.pi * s.b ** 2 * .75); M = T * up; rows.append(dict(at=n, thrust_kN=round(T / 1e3, 1), nose_down_kNm=round(M / 1e3, 1), tail_load_kN=round(M / arm / 1e3, 2), tail_lift_coefficient=round(M / arm / d / q["tail_m2"], 3)))
    moved = g["engines"] + g["propellers"] + g["propulsion_systems"]; return dict(up_m=up, nacelle_skin_kg=round(skin * per), mounts_kg=round(mount), total_kg=round(skin * per + mount), drag_m2=round(skin * .003 * 1.3, 3), centre_of_gravity_up_m=round(up * moved / 16000, 3), propeller_axis_above_balance_point_m=round(s.pz + up - 2.95, 2), trim=rows)


if __name__ == "__main__":
    out = dict(status="estimate, not approved for any use", goal_m=GOAL, strips_test=TEST)
    for w in ("long", "short"):
        s = A.current(w, strip=0., engine_up=0.); g = [gap(s, k) for k in (round(s.q["trip"]["leave_island_kg"]), 14300, 15100)]; need = GOAL - min(r["gap_m"] for r in g); b = g[0]["beam_m"]; out[w] = dict(now=g, raise_needed_m={r["kg"]: round(GOAL - r["gap_m"], 2) for r in g}, strips=strips(s, round(.032 * b, 3)), deeper_strips=strips(s, round(.064 * b, 3)), raise_04=raised(s, .4), raise_full=raised(s, round(need, 2)))
    print(json.dumps(out, indent=1)); (HERE / "results/spray.json").write_text(json.dumps(out, indent=1) + "\n")
