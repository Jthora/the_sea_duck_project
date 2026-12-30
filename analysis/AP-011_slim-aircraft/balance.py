"""AP-011: does the slimmer aircraft balance and float well with every known part in place?

    source tools/setup/activate.sh
    python analysis/AP-011_slim-aircraft/balance.py        about 1 minute

Uses AP-010's weights at 6,200 kg empty, and both of its lists of part positions. Tries three changes:
the wing slid along the hull, the main wheels further back, and a higher edge on the rear deck.
"%" is the position of the balance point along the wing's average chord, from its front edge. Screening only.
"""
import csv, json, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-010_light-airframe"))
import members as M, legs
K = M.K; EMPTY, FRONT, AERO_REAR = 6200, 12, 47          # rear limit for stability after the blind test V-11
M.switch()


def extras(p, which):
    """AP-010's skeptic: parts left out, and equipment weighed too heavy. (kg, x, z)"""
    A = M.places(p, which); w = M.wheel_x()
    return [(100, w, .8), (45, w, .8), (45, (M.HINGE + M.TAIL_END) / 2, 2.6), (40, A["booms"][0], 3.4), (38, M.TAIL_END + .4, 1.6), (35, A["fuel_system"][0], 3.4), (-81, A["propellers"][0], 3.4), (-94, A["gear"][0], .8)]


def run(cut, wheel_pct, lip):
    M.WHEEL_LIMIT = wheel_pct; out = []
    for cargo, trip in ((500, 600), (1000, 700)):
        p = M.params("PROVEN", nose_cut_m=cut, cargo_kg=cargo); b = K.set_shape(p); ST = K.ST; g = M.weights(p, b); F = K.Float(b); total = sum(g.values()); e0 = 1.05 * total
        for which in ("layout", "AP-001"):
            A, ex = M.places(p, which), extras(p, which)
            mean = lambda i: ((EMPTY - sum(q[0] for q in ex)) * sum(m * A[n][0 if i == 1 else 2] for n, m in g.items()) / total + sum(q[0] * q[i] for q in ex)) / EMPTY
            xe, ze = mean(1), mean(2); x0, z0 = (sum(m * A[n][i] for n, m in g.items()) / total for i in (0, 2)); cases, limit, *_ = M.balance(p, g, e0, trip, AERO_REAR, which)
            for name, c in cases.items():
                kg = c["kg"] - e0 + EMPTY; x = (c["kg"] * c["x"] - e0 * x0 + EMPTY * xe) / kg; z = (c["kg"] * c["z"] - e0 * z0 + EMPTY * ze) / kg; q = F.balance(kg, x, z)
                out.append(dict(wing_forward_m=round(cut - 1, 2), wheel_limit_pct=wheel_pct, cargo_kg=cargo, positions=which, loading=name, kg=round(kg), x=round(x, 3), z=round(z, 2), pct=round(100 * (x - ST.LE) / ST.MAC, 1), tip_limit_pct=round(limit, 1),
                                rest_deg=round(q["deg"], 1), edge_above_water_m=round(M.FLOOR + lip - q["level"] - (M.TAIL_END - x) * q["tan"], 2), step_behind_balance_m=round(p["hull_step_m"] - x, 2), wheel_x=round(M.wheel_x(), 2), sideways_tip_deg=round(legs.tip_over(legs.TRACK_A, x, z, M.wheel_x(), M.HIP - .9), 1)))
    return out


def verdict(rows):
    lo, hi = min(r["pct"] for r in rows), max(r["pct"] for r in rows); tip = min(r["tip_limit_pct"] for r in rows); edge = min(r["edge_above_water_m"] for r in rows if r["loading"].startswith("cargo"))
    empty = max(r["edge_above_water_m"] for r in rows if r["loading"] == "empty"); step = [r["step_behind_balance_m"] for r in rows]; ok = lo >= FRONT and hi <= min(tip, AERO_REAR)
    return dict(front_pct=lo, rear_pct=hi, tip_limit_pct=tip, balances=ok, edge_loaded_m=edge, step_m=[min(step), max(step)], wheel_x=rows[0]["wheel_x"], sideways_tip_deg=max(r["sideways_tip_deg"] for r in rows), wheel_clear_of_door=round(M.HOLD[1] - rows[0]["wheel_x"] - .38, 2), good=bool(ok and edge >= .30 and min(step) >= .15 and max(step) <= .9 and M.HOLD[1] - rows[0]["wheel_x"] - .38 >= 0))


if __name__ == "__main__":
    table, keep = [], None
    print("wing moved forward m | wheel limit % | balance range % | tips at % | edge above water, loaded m (0.10 lip / 0.20 lip) | step behind balance m | wheel to door m | sideways tip-over deg")
    coarse = [(c, w) for c in (1.3, 1.0, .7) for w in (27, 33)]; fine = [(c, w) for c in (1.0, 1.05, 1.1) for w in (32.5, 33.5, 34.5)]
    for cut, wp in coarse + fine:
        r = run(cut, wp, .20); v = verdict(r); table.append(dict(wing_forward_m=round(cut - 1, 2), wheel_limit_pct=wp, **{k: x if not isinstance(x, list) else f"{x[0]} to {x[1]}" for k, x in v.items()}))
        print(f"{cut - 1:+.2f} | {wp} | {v['front_pct']} to {v['rear_pct']} | {v['tip_limit_pct']} | {v['edge_loaded_m'] - .1:.2f} / {v['edge_loaded_m']:.2f} | {v['step_m'][0]} to {v['step_m'][1]} | {v['wheel_clear_of_door']} | {v['sideways_tip_deg']} | {'GOOD' if v['good'] else ''}", flush=True)
    with open(HERE / "results/balance.csv", "w", newline="") as h: w = csv.DictWriter(h, table[0], lineterminator="\n"); w.writeheader(); w.writerows(table)
