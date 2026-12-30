"""Runs AP-005's full aircraft check on a hull from this folder. AP-005's own files are imported, never changed.

    python analysis/AP-006_hull-shape/closure_run.py inputs/stern_deck.json      one hull, about 20 s
    python analysis/AP-006_hull-shape/closure_run.py --write                     rebuild every file in inputs/ from results/shape_*.json

A hull file is an AP-005 parameter file with three extra keys: hull_stations_m, hull_step_m and hull_skin_centre_m.
Two things are replaced in memory: the hull stations, and where the hull's own weight sits.
"""
import argparse, contextlib, io, json, math, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "AP-005_closure")]
import closure as K, hull as H
C = K.C; plain_shape, plain_positions = K.set_shape, K.positions


def set_shape(p):
    b = plain_shape(p)
    if p.get("hull_stations_m"):
        rows = [tuple(v / b for v in r) for r in p["hull_stations_m"]]; s = p["hull_step_m"] / b; C.STEP_X = s
        C.FORE, C.AFT = [r for r in rows if r[0] <= s + 1e-9], [r for r in rows if r[0] > s + 1e-9]; C.AFT[0] = (s, *C.AFT[0][1:])
    return b


def positions(p, I, which):
    pos = plain_positions(p, I, which)
    if p.get("hull_skin_centre_m"): pos["body"][0] = p["hull_skin_centre_m"]
    return pos


K.set_shape, K.positions = set_shape, positions
LEVEL = -.0456 * .132 * 22.9                    # lowest point of the wing section below its line at the 22.9 m root chord


def concept_rows(): p = K.load(); b = set_shape(p); return np.array([[v * b for v in r] for r in C.FORE + C.AFT]), b
def best_rows():
    p = K.load(K.HERE / "inputs/best_candidate.json"); b = set_shape(p); return np.array([[v * b for v in r] for r in C.FORE + C.AFT]), b


FAIR = .05                                      # est: m2 for fairing the wing on top of the hull, where the concept buries it
def write():
    best = json.load(open(K.HERE / "inputs/best_candidate.json")); con, _ = concept_rows(); d0 = H.drag(H.measure(con)); set_shape(K.load()); s0 = K.hull_size(22.9)[0]
    for f in sorted((HERE / "results").glob("shape_*.json")):
        z = json.load(open(f)); q, o = z["variables"], z["options"]; R = np.array(H.make(q, o)); need, w = H.place(q, o, R); m = H.measure(R); r = np.array(R); g = np.array([sum(H.girth(i)[:2]) for i in r]); gx = (g[1:] + g[:-1]) / 2 * np.diff(r[:, 0]); xc = float((gx * (r[1:, 0] + r[:-1, 0]) / 2).sum() / gx.sum())
        cut = 8.644 - w["qc"]                    # AP-005 shifts the wing 0.4 m back; this puts its quarter chord where the empty aircraft balances
        p = {k: v for k, v in best.items() if k not in ("hull_width_factor", "hull_depth_factor", "rear_opening", "stern", "about")}
        p.update(name=f"Hull family {z['name']}, wing and tail of AP-005's best candidate", about="AP-006 hull. Extra keys are read by AP-006 closure_run.py. drag_area_m2 is set so that AP-005's own rates add up to the AP-006 hull drag. Every value is a proposal to test.",
                 stern="concept", rear_opening="above the floor", nose_cut_m=round(cut, 3), hull_step_m=q[3], hull_skin_centre_m=round(xc, 2), hull_stations_m=[[round(v, 4) for v in i] for i in R.tolist()],
                 wing_height_factor=round((w["floor"] + o["stand"] + .05 - LEVEL + .02) / (K.ORIG["WING_Z"] * 22.9), 4), standing_room_m=o["stand"], planing_beam_m=max(2.5, round(((q[4] ** 2 * 2 * q[1]) / 4.60 ** 2) ** (1 / 3), 3)))      # see README, line 7
        if o["load"] == "463L pallet": p["load"] = "463L pallet"
        q_ = K.load(); q_.update(p); q_["drag_area_m2"] = 2.1; set_shape(q_); s = K.hull_size(q_["span_m"])[0]
        p["drag_area_m2"] = round(2.1 + H.drag(m) - d0 + FAIR - .0045 * (s - s0), 3)
        (HERE / "inputs" / f"{z['name']}.json").write_text(json.dumps(p, indent=1).replace("\n   ", " ").replace("\n  ]", "]") + "\n"); print("wrote", z["name"], p["drag_area_m2"], p["planing_beam_m"], "worst gap", min(need.items(), key=lambda i: i[1]))


FILES = ["concept (AP-005)", "best_candidate (AP-005)", "slim", "narrow_bottom", "short_wide", "stern_deck", "deck_with_wide_pallet", "deck_with_1.9m_room", "deck_without_rear_door"]
def table():
    """AP-005's numbers for every hull, unchanged except for the hull. Its cargo floor group shrinks with the hull, which we do not claim."""
    out = [f"{'hull':26}{'empty kg':>9}{'drag m2':>9}{'cargo 200nm':>12}{'cargo 600nm':>12}{'rest deg':>9}{'level m':>8}{'opening m':>10}{'flooded pairs':>14}{'run m':>7}{'spare %':>8}"]
    for n in FILES:
        old = "AP-005" in n; p = K.load((K.HERE if old else HERE) / "inputs" / f"{n.split()[0]}.json"); 
        try: rows, D, _ = K.evaluate(p, 0)
        except Exception as e: out.append(f"{n:26} AP-005 stopped: {type(e).__name__} {e}"); continue
        b, f, g, e = K.quick(p); v = lambda s: next(r["value"] for r in rows if r["check"].startswith(s)); t = K.takeoff(p, f, b); m = K.most_cargo
        out.append(f"{n:26}{e:9,.0f}{f:9.2f}{m(p, f, b, e, 200):12,.0f}{m(p, f, b, e, 600):12,.0f}{D['rest_deg']:9.1f}{float(v('Deepest').split()[0]):8.2f}{float(v('Lowest edge').split()[0]):10.2f}{' '.join(v('Two neigh').split()[:3]):>14}{t['run_m'] if t['lifts_off'] else float('nan'):7.0f}{t.get('least_spare', float('nan')):8.0f}")
    text = "\n".join(out); print(text); (HERE / "results/closure_table.txt").write_text(text + "\n")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("params", nargs="?"); a.add_argument("--write", action="store_true"); a.add_argument("--all", action="store_true"); a.add_argument("--samples", type=int, default=0); z = a.parse_args()
    if z.write: write(); sys.exit()
    if z.all: table(); sys.exit()
    path = pathlib.Path(z.params); path = path if path.exists() else HERE / z.params; p = K.load(path); rows, D, notes = K.evaluate(p, z.samples); K.show(rows, D, notes); D["missions"] = K.mission_table(p); K.show_missions(D["missions"])
    (HERE / "results" / f"closure_{path.stem}.json").write_text(json.dumps(dict(status="estimate, not approved for any use", checks=rows, details=D), indent=1, default=float) + "\n")
