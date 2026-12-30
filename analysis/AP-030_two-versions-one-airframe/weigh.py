"""AP-030: where every kilogram of the kerosene and hydrogen versions sits. Used by both.py.

Positions of the parts that all versions share come from AP-019 and AP-024, unchanged. Weights come from AP-026. "est" marks our own estimate.
"""
import importlib.util, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]


def load(name, path): k = importlib.util.spec_from_file_location(name, ROOT / path); m = importlib.util.module_from_spec(k); k.loader.exec_module(m); return m


AP24 = load("ap24_layout", "analysis/AP-024_long-wing/layout.py"); A, B, F = AP24.A, AP24.B, AP24.F       # another package is also called layout.py, so load this one by path
import numpy as np
import versions as V
ROWS = json.load(open(ROOT / "analysis/AP-026_breakthrough-sea-duck/results/variants.json"))["variants"]
CODES = dict(K1="kerosene", F2="fuel_cell", H1="hydrogen_turbine"); CREW = 200.; LEFT = .04      # share of the hydrogen that is never used, AP-026
RUN, LAND, WATER, WATER_LAND = 17000., 16150., 14400., 15100.      # limits, kg. AP-022, and decisions.md for the water limit
FRONT, STABLE = 12., 47.     # balance limits in % of the average chord. 12: est, AP-011. 47: AP-019, neutral point less 10 points and less V-11's miss
HALF = 1.3                   # half the length of a load, m, as in AP-019


def aircraft(code, **over):
    """One version with the wing and wheels in the places that all versions share (SHARED in models/large/versions.py), unless told otherwise."""
    return AP24.aircraft("long", version=CODES[code], **{"shared": True, **over})


def mix(*items): m = sum(i[0] for i in items); return (m, *(sum(i[0] * i[j] for i in items) / m for j in (1, 2)))


def empty(s, code, weight="likely", plan=True):
    """Empty aircraft: (kg, x, z) and a table of what the version adds or removes."""
    q, P = s.q, B.places(s, plan); g = q["groups_kg"]; known = {k: v for k, v in g.items() if k in P}; W = sum(known.values()); xz = [sum(v * P[k][i] for k, v in known.items()) / W for i in (0, 1)]
    target = q["empty_kg"] + s.foam_kg if weight == "frozen" else ROWS["K1"][weight]["empty_without_tank_kg"]; base = mix((target - s.foam_kg, *xz), (s.foam_kg, (s.bay_x[1] + s.tail) / 2.06, xz[1])); t = {}
    if code != "K1":
        p, d = ROWS[code]["likely"]["parts_kg"], s.pod; t["wing without the relief of fuel in it"] = (p["wing_without_fuel_relief"], *P["wing"]); t["kerosene system removed"] = (p["kerosene_system_removed"], *P["fuel_system"])
        if code == "F2":
            w = s.power; t["turboprops removed"] = (p["turboprops_removed"], *P["engines"]); t["engine systems removed"] = (p["engine_systems_removed"], *P["propulsion_systems"]); t["motors and inverters"] = (p["motors_and_inverters"], s.px + .15 + V.MOTOR[0] / 2, s.pz); t["fuel cells"] = (p["fuel_cells"], (w.x0 + w.x1) / 2, s.pz - .05); t["radiators"] = (p["radiators"], w.core_x, w.core_z); t["cables and switches"] = (p["cables_and_switches"], s.wx, s.wz); t["hydrogen pipes"] = (p["hydrogen_pipes"], s.wx - .1 * s.root, s.wz + .3)
        else: t["hydrogen burners"] = (p["hydrogen_burners"], s.px + .15 + s.engine["l"] - .35 * V.CORE, s.pz); t["hydrogen pumps and pipes"] = (p["hydrogen_pumps_pipes"], s.wx - .1 * s.root, s.wz + .3)
        k = d.rows[weight if weight != "frozen" else "likely"]["tank_kg"]; u = d.sums["parts_kg"]; shell, mount = u["pod_skin"], u["pylon"] + u["mounts"]; t["pod skin"] = (shell, (d.nose + d.tail) / 2, d.z); t["pylon and mounts"] = (mount, .5 * (s.wx - .08 * s.root + s.wx + .75 * s.root), d.z - d.R); t["tank, foam, valves"] = (k - shell - mount, d.x, d.z)
    return mix(base, *t.values()) if t else base, {n: [round(float(v), 2) for v in r] for n, r in t.items()}


def fuel(s, code, share, weight="likely"):
    """Fuel for the benchmark trip: full, half, or what is left when the tank reads empty."""
    if code == "K1": m = max(share * ROWS["K1"][weight]["kerosene_kg"], 1.); k = s.tank(m); return (m, k["x"], k["z"])
    full = ROWS[code][weight]["hydrogen_kg"]; m = max(share, LEFT) * full; fill = m / full; d = s.pod; z = d.z - d.r * (1 - fill) * .9; return (m, d.x, z)       # liquid lies in the bottom of the tank; along the tank it is taken as level


def trip_cargo(code, weight="likely"): return float(ROWS[code][weight]["cargo_kg"]["expected"])


def cargo_at(s, base, kg, aim=27.):
    """Middle of the load that brings the balance nearest to `aim`, within the hold, as AP-019 does."""
    lo, hi = s.h0 + .6 + HALF, s.door - .1 - HALF; want = s.le + aim / 100 * s.mac; return float(np.clip(((base[0] + kg) * want - base[0] * base[1]) / kg, lo, hi)), lo, hi


def judge(s, c):
    """Percent of chord and every margin for one loading c = (kg, x, z)."""
    d = dict(kg=c[0], x=c[1], z=c[2]); pct = 100 * (c[1] - s.le) / s.mac; nose = (s.gx - c[1]) / (s.gx - s.nose["x"]); return dict(kg=round(c[0]), x=round(c[1], 3), z=round(c[2], 3), pct=round(pct, 1), guide_pct=round(B.tail_tip_pct(s, c[2]), 1), tips_pct=round(100 * (s.gx - s.le) / s.mac, 1), nose_wheel_share=round(nose, 3), sideways_deg=round(B.tip_over(s, d), 1), main_tyre_kg=round(c[0] * (1 - nose) / 4))


def loadings(s, code, weight="likely", plan=True):
    """name -> (kg, x, z). Every fuel state with no, half and full trip cargo, and the load badly placed."""
    E, _ = empty(s, code, weight, plan); crew = (CREW, s.hip + .05, s.cf + .7); C = trip_cargo(code, weight); out = {"parked, nobody aboard": E, "parked with full tank, nobody aboard": mix(E, fuel(s, code, 1, weight))}; load = lambda kg, x: (kg, x, s.floor + .65)
    mid = mix(E, crew, fuel(s, code, .5, weight)); x, lo, hi = cargo_at(s, mid, C); xh = cargo_at(s, mid, C / 2)[0]
    for f, n in ((1, "full"), (.5, "half"), (0, "empty")):
        b = mix(E, crew, fuel(s, code, f, weight)); out[f"{n} tank, no cargo"] = b; out[f"{n} tank, half cargo"] = mix(b, load(C / 2, xh)); out[f"{n} tank, cargo"] = mix(b, load(C, x))
    s.load_x, s.load_room = x, (lo, hi); return out


def worst_places(s, code, weight="likely", plan=True):
    """The same load 1 m ahead of its best place, and hard against the rear door."""
    E, _ = empty(s, code, weight, plan); crew = (CREW, s.hip + .05, s.cf + .7); C = trip_cargo(code, weight); out = {}; x, lo, hi = cargo_at(s, mix(E, crew, fuel(s, code, .5, weight)), C)
    for f, n in ((1, "full"), (0, "empty")):
        b = mix(E, crew, fuel(s, code, f, weight))
        for w, at in (("1 m forward", max(lo, x - 1)), ("against the rear door", hi)): out[f"{n} tank, cargo {w}"] = mix(b, (C, at, s.floor + .65))
    return out
