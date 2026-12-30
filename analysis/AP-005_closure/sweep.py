"""AP-005, second part: does a nearby design close?   python analysis/AP-005_closure/sweep.py [performance|shape]

performance: wing, span, hull width, struts, engine, propeller, wing angle and tail. Writes results/sweep_performance.csv
shape:       where the wing sits, hull length, width and depth, for balance and floating. Writes results/sweep_shape.csv
"""
import csv, itertools, sys
from closure import *

ENGINE_SETS = [("PT6A-60A", 3.32, 6), ("PT6A-60A", 2.69, 4), ("PT6A-60A", 3.0, 4), ("PT6A-67D", 2.8, 4), ("PT6A-67R", 2.8, 4), ("PT6A-67F", 3.0, 4)]


def save(name, rows):
    with open(HERE / "results" / name, "w", newline="") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)


def performance():
    out = []
    for S, b, wf, stern, br, tail in itertools.product((45, 50, 55, 61, 68, 75), (20.7, 22.9, 25.0, 27.0), (.85, .92, 1.0), ("concept", "long low"), (False, True), (.6, .8, 1.0)):
        if not 7 <= b * b / S <= 12: continue
        for eng, d, bl in ENGINE_SETS:
            p = {**BASE, "wing_area_m2": S, "span_m": b, "hull_width_factor": wf, "stern": stern, "braced": br, "tail_factor": tail, "engine": eng, "propeller_m": d, "blades": bl}
            bb, f, g, e = quick(p); m = {n: most_cargo(p, f, bb, e, n) for n in (200, 300, 600)}
            r = dict(wing_m2=S, span_m=b, hull_width=wf, stern=stern, braced=br, tail=tail, engine=eng, propeller_m=d, empty_kg=round(e), drag_m2=round(f, 2), cargo_200nm=round(m[200]), cargo_300nm=round(m[300]), cargo_600nm=round(m[600]), climb_pct=round(climb_one_engine(p, f, bb), 1))
            for a in (0, 4):
                t = takeoff({**p, "wing_angle_extra_deg": a}, f, bb); r[f"least_spare_angle_{a}"] = round(t.get("least_spare", -99)); r[f"run_m_angle_{a}"] = round(t["run_m"]) if t["lifts_off"] else ""
            out.append(r)
    save("sweep_performance.csv", out); ok = [r for r in out if r["least_spare_angle_4"] >= 25 and r["climb_pct"] >= 2]
    print(f"{len(out)} designs. Carry 1,000 kg over 600 nm: {sum(r['cargo_600nm'] >= 1000 for r in out)}. Enough takeoff thrust and climb: {len(ok)}")
    for title, key, pool in (("best over 600 nm, any", "cargo_600nm", out), ("best over 600 nm that also takes off and climbs", "cargo_600nm", ok), ("same with the long low stern", "cargo_600nm", [r for r in ok if r["stern"] != "concept"]), ("best over 200 nm", "cargo_200nm", ok)):
        print(title); [print("  ", {k: v for k, v in r.items()}) for r in sorted(pool, key=lambda r: -r[key])[:3]]


SHAPE = dict(stern="long low", rear_opening="above the floor", side_door_height_m=1.22, standing_room_m=1.7, load="three Euro pallets in a row", load_centre_m="auto", engine="PT6A-60A", propeller_m=2.69, blades=5, sill_lip_m=.10,
             wing_angle_extra_deg=4, braced=True, extra_batteries=1, hull_width_factor=.85, cargo_kg=500, range_nm=200)


def shape():
    out = []
    for S, b, df, cut, sh, tail in itertools.product((55, 61), (22.9, 25.0), (1.0, 1.08, 1.15), (.6, 1.2), (0, .2, .4), (.7, .85, 1.0)):
        p = {**BASE, **SHAPE, "wing_area_m2": S, "span_m": b, "hull_depth_factor": df, "wing_height_factor": df, "nose_cut_m": cut, "wing_shift_m": sh, "tail_factor": tail}
        try: rows, D, _ = evaluate(p, 0, True)
        except (ZeroDivisionError, ValueError, TypeError, IndexError) as e: print("skipped", S, b, df, cut, sh, tail, repr(e)); continue
        v = {r["check"]: r for r in rows}; m = lambda s: next(r for k, r in v.items() if k.startswith(s))
        out.append(dict(wing_m2=S, span_m=b, tail=tail, hull_depth=df, nose_cut_m=cut, wing_shift_m=sh, empty_kg=D["empty_kg"], cargo_200nm=round(float(m("Most cargo")["value"].split()[0].replace(",", ""))), rest_deg=round(D["rest_deg"], 1), sill_m=m("Lowest edge")["value"].split()[0], floor_m=m("Hold floor")["value"].split()[0],
                        balance_a=m("Every loading inside the limits, AP")["margin"], balance_b=m("Every loading inside the limits, lay")["margin"], fit=m("People")["margin"], misses=sum(r["result"] == "MISS" for r in rows), missed="; ".join(r["check"][:28] for r in rows if r["result"] == "MISS")))
    save("sweep_shape.csv", out)
    for r in sorted(out, key=lambda r: (r["misses"], -r["cargo_200nm"]))[:10]: print(r)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["performance", "shape"]: globals()[n]()
