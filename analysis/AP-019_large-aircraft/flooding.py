"""AP-019: does the larger aircraft float level enough with any two neighbouring spaces, or one space and the hold, open to the sea?

    source tools/setup/activate.sh
    python analysis/AP-019_large-aircraft/flooding.py        2 min; writes results/flooding.json

Uses the floating code of AP-010 (closure.py, class Float) on the hull of models/large/large.py. The wheel bays are always full of water, and
the space under the rear cover always counts as flooded, because neither is sealed. Calm fresh water, no wind. Screening only.
"""
import json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parents[1] / "models/large"), str(HERE.parent / "AP-010_light-airframe")]
import numpy as np
import closure as K, large as A, balance as B


class Hull(K.Float):
    """AP-010's floating sums on this hull. Lost spaces are given as half widths of water, so that a space may be narrower than the hull."""
    def __init__(s, a, nx=150, nz=150):
        s.a = a; s.dx, s.dz = a.tail / nx, a.top / nz; s.x, s.z = (np.arange(nx) + .5) * s.dx, (np.arange(nz) + .5) * s.dz; s.h = np.array([[a.half(x, z) for z in s.z] for x in s.x]); s.full = s.h.copy(); X, Z = np.meshgrid(s.x, s.z, indexing="ij"); s.X, s.Z = X, Z
        deck = np.where(X > a.door, a.floor + (a.edge - a.floor) * (X - a.door) / (a.tail - a.door), a.floor); s.above = (Z > deck) & (X > a.h0 - .06); s.cover = s.above & (X > a.door); s.hold = s.above & ~s.cover; s.low = ~s.above
        s.h = np.where(s.cover, 0, s.h); bay = (X > a.bay_x[0]) & (X < a.bay_x[1]) & (Z > a.bay_z[0]) & (Z < a.bay_z[1]); r = a.tyre["d"] / 2; N = a.nose; nose = (X > N["folded_x"] - r - .05) & (X < N["x"] + .15) & (Z < N["pivot"] + r + .05)
        s.h = np.where(bay, np.minimum(s.h, a.bay_y[0]), s.h); s.h = np.where(nose, np.maximum(0, s.h - .19), s.h); s.dry = s.h.copy()      # wheel bays, and a 0.38 m wide nose wheel well
    def at(s, d, tan, xg, lost=()):
        s.h = s.dry.copy()
        for q in lost: s.h = np.where(q["where"], s.h * q["keep"], s.h)
        return K.Float.at(s, d, tan, xg)
    def cell(s, x0, x1, keep=0.): return dict(where=s.low & (s.X > x0) & (s.X < x1), keep=keep)
    def volume(s, q): return float((2 * s.dry * q["where"]).sum() * s.dx * s.dz)


def study(a, H, walls, foam, loads, exits):
    """foam: {space number: share of its volume kept dry}."""
    cells = [H.cell(p, q, foam.get(i, 0.)) for i, (p, q) in enumerate(zip(walls, walls[1:]))]; hold = dict(where=H.hold, keep=0.); touch = [i for i, (p, q) in enumerate(zip(walls, walls[1:])) if q > a.h0 - .2 and p < a.door + .2]; rows = []
    for i, j in [(i, i + 1) for i in range(len(cells) - 1)] + [("hold", i) for i in touch]:
        lost = (hold if i == "hold" else cells[i], cells[j]); worst = None
        for n, (kg, x, z) in loads.items():
            q = H.balance(kg, x, z, lost)
            if q is None: worst = dict(pair=f"{i if i == 'hold' else i + 1} + {j + 1}", floats=False, loading=n); break
            wet = {e: round(ez - (q["level"] + (ex - x) * q["tan"]), 2) for e, (ex, ez) in exits.items()}
            if worst is None or abs(q["deg"]) > abs(worst["deg"]): worst = dict(pair=f"{i if i == 'hold' else i + 1} + {j + 1}", floats=True, loading=n, deg=round(q["deg"], 1), roll_stiffness_m=round(q["gm"], 2), above_water_m=wet)
        rows.append(worst)
    ok = [r for r in rows if r["floats"]]; w = max(ok, key=lambda r: abs(r["deg"])) if ok else None
    return dict(walls_x=[round(v, 2) for v in walls], sealed_share={f"space {k + 1}": v for k, v in foam.items()}, sealed_m3=round(sum(v * H.volume(cells[k]) for k, v in foam.items()), 2), foam_kg=round(30 * sum(v * H.volume(cells[k]) for k, v in foam.items())), space_m3=[round(H.volume(c), 2) for c in cells], hold_m3=round(H.volume(hold), 1),
                pairs=len(rows), pairs_that_float=len(ok), worst=w, lowest_hatch_m=min(r["above_water_m"]["roof hatch"] for r in ok) if ok else None, rows=rows)


def exits(a): return {"roof hatch": (a.hip + .75, a.row(a.hip + .75)[5]), "cockpit side windows": (a.hip - .35, a.eye - .15), "side door sill": (a.px + .15 + .63, a.floor), "inner rear door sill": (a.door, a.floor)}


if __name__ == "__main__":
    a = A.chosen(17000); H = Hull(a); L = B.loads(a); P = {**L["trip"], **L["more"]}; pick = lambda n: (P[n]["kg"], P[n]["x"], P[n]["z"]); water = a.q["water_kg"]; t4, t2 = pick("4 takeoff from water"), pick("2 arrival at the islands"); t1 = pick("1 runway takeoff"); dep = (water, *t4[1:])
    R = dict(status="estimate, not approved for any use"); R["intact"] = {}
    for n, c in {**{k: pick(k) for k in P}, **{k: (v["kg"], v["x"], v["z"]) for k, v in L["on_deck"].items()}}.items():
        q = H.balance(*c); R["intact"][n] = dict(kg=round(c[0]), draft_at_step_m=round(q["level"] + (a.step - c[1]) * q["tan"], 2), nose_up_deg=round(q["deg"], 1), rear_edge_above_water_m=round(a.edge - q["level"] - (a.tail - c[1]) * q["tan"], 2), side_door_sill_m=round(a.floor - q["level"] - (a.px + .8 - c[1]) * q["tan"], 2), propeller_above_water_m=round(a.ez - a.pd / 2 - q["level"] - (a.px - c[1]) * q["tan"], 2), roll_stiffness_m=round(q["gm"], 2))
    V = float((2 * H.dry).sum() * H.dx * H.dz); R["sealed_hull_m3"] = round(V, 1); R["whole_hull_m3"] = round(float((2 * H.full).sum() * H.dx * H.dz), 1); R["wheel_bays_m3"] = round(float((2 * (np.where(H.cover, 0, H.full) - H.dry)).sum() * H.dx * H.dz), 2)
    LOADS = {"leaving island water": dep, "arriving with cargo": t2, "just after runway takeoff": t1}; ex = exits(a); k = a.L; scaled = [v * k for v in (0, .93, 3.62, 5.43, 7.24, 8.02, 10.01, 11.42, 13.345)]; R["exits_x_z"] = {n: [round(float(v), 2) for v in e] for n, e in ex.items()}
    R["generator_walls"] = study(a, H, scaled, {}, LOADS, ex); r = R["generator_walls"]; print("generator's walls | float", r["pairs_that_float"], "of", r["pairs"], "| do not:", [q["pair"] for q in r["rows"] if not q["floats"]])
    own = A.walls(a); R["trials"] = {}
    for name, foam in (("our walls, no foam", {}), ("our walls, foam in the last two spaces only", {8: .6, 9: .6}), ("our walls, half foam in three stern spaces", {k: A.FOAM_SHARE for k in A.FOAMED}), ("the same with 70% foam", {k: .7 for k in A.FOAMED})):
        R["trials"][name] = r = study(a, H, own, foam, LOADS, ex); print(name, "| float", r["pairs_that_float"], "of", r["pairs"], "| worst", r["worst"]["pair"], r["worst"]["deg"], r["worst"]["above_water_m"], "| foam", r["foam_kg"], "kg", flush=True)
    # The same foam, first all at the bottom of the space and then all at the top, in the three worst-placed pairs
    R["foam_position"] = {}
    for where in ("bottom", "top"):
        def part(i):
            c = H.cell(own[i], own[i + 1]); 
            if i not in A.FOAMED: return c
            v = (2 * H.dry * c["where"]).sum(0).cumsum(); z = H.z[int(np.searchsorted(v, v[-1] * .5))]; return dict(where=c["where"] & ((H.Z > z) if where == "bottom" else (H.Z <= z)), keep=0.)
        out = {}
        for i, j in ((6, 7), (7, 8), (8, 9)):
            q = [H.balance(*c, (part(i), part(j))) for c in LOADS.values()]; out[f"{i + 1} + {j + 1}"] = None if None in q else round(max((v["deg"] for v in q), key=abs), 1)
        R["foam_position"][where] = out
    print("foam position", R["foam_position"])
    # Tip floats: one float fully under water must push back 1.5 times as hard as the aircraft leans (14 CFR 25.757, recalled)
    vol = A.float_volume(a); worst = 0
    chosen = R["trials"]["our walls, half foam in three stern spaces"]
    for gm, kg, lev in [(v["roll_stiffness_m"], v["kg"], v["draft_at_step_m"]) for v in R["intact"].values()] + [(r["roll_stiffness_m"], a.kg, 1.3) for r in chosen["rows"]]:
        lean = math.atan(max(.02, a.float_z + .3 - lev) / a.float_y); worst = max(worst, 1.5 * -gm * math.sin(lean) * kg / (a.float_y * math.cos(lean)) / 1000)
    R["tip_floats"] = dict(drawn_m3=round(vol, 2), needed_by_the_1_5_rule_m3=round(worst, 2), lean_when_float_touches_deg=round(math.degrees(math.atan((a.float_z - .4 * a.float_size - R["intact"]["4 takeoff from water"]["draft_at_step_m"]) / a.float_y)), 1)); print("tip floats", R["tip_floats"])
    (HERE / "results/flooding.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); print(json.dumps(R["intact"], default=float))
