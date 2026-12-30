"""AP-019: the same drawing rules at five weights, to see where they stop working.

    source tools/setup/activate.sh
    python analysis/AP-019_large-aircraft/sizes.py        2 min; writes results/sizes.csv and results/wider_hull.csv
"""
import csv, json, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import flooding as F
A, B = F.A, F.B


def write(name, rows):
    with open(HERE / "results" / name, "w", newline="") as h: w = csv.DictWriter(h, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
    for r in rows: print(r, flush=True)


if __name__ == "__main__":
    rows = []
    for kg in (12000, 14000, 15000, 17000, 20000):
        s = A.chosen(kg); h = s.hold(); j = B.judge(s); c = s.clear(); P = B.loads(s)["trip"]; H = F.Hull(s); get = lambda n: (P[n]["kg"], P[n]["x"], P[n]["z"]); f = F.study(s, H, A.walls(s), {k: A.FOAM_SHARE for k in A.FOAMED}, {"island": get("4 takeoff from water"), "runway": get("1 runway takeoff")}, F.exits(s))
        rows.append(dict(runway_kg=kg, hull_width_m=round(s.width, 2), tyre=s.tyre["name"], hold_length_m=h["length_m"], clear_width_m=h["clear_width_m"], headroom_m=h["headroom_m"], hold_m3=h["volume_m3"], euro_pallets=h["euro_pallets"], vehicles_that_fit="; ".join(n for n in A.CARS if h["fits"][n]["fits"]) or "none", balance_pct=f"{j['range_all_pct'][0]} to {j['range_all_pct'][1]}", room_before_tail_guide_pct=j["margin_to_guide_pct"], sideways_tip_deg=float(j["sideways_tip_deg"]),
                         wheel_arms_found=bool(s.arm), room_under_folded_wheel_m=round(s.bay_room_under, 3), engine=s.engine["name"], propeller_to_hull_m=round(c["propeller_to_hull_m"], 2), engine_to_front_spar_m=round(c["engine_back_to_front_spar_m"], 2), flooded_pairs_that_float=f"{f['pairs_that_float']} of {f['pairs']}", worst_lean_deg=f["worst"]["deg"], foam_kg=f["foam_kg"]))
    write("sizes.csv", rows); rows = []
    for w in (None, 2.50, 2.60, 2.70, 2.72, 2.80):
        s = A.chosen(17000, hull_width=w); h = s.hold(); rows.append(dict(hull_width_m=round(s.width, 2), clear_width_m=h["clear_width_m"], euro_pallets=h["euro_pallets"], **{f"{n}: tallest that goes in, m": round(min(v["tallest_in_hold_m"], v["tallest_through_rear_m"]), 2) for n, v in h["fits"].items()}, loads_that_fit="; ".join(n for n, v in h["fits"].items() if v["fits"])))
    write("wider_hull.csv", rows)
