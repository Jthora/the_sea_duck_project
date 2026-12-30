"""Rebuild the data files of test T01 from the typed offsets and the sealed pixel readings.

Run:  python validation/library/T01_tn635-savoia-hull/scripts/build.py
It prints checks on the offsets only. It never prints a measured result.
"""
import csv, json, sys
from pathlib import Path
T = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(T.parent / "tools"), str(T / "sealed" / "raw")]
from graph import Panel
import pixels
IN, FT, LBF = 0.0254, 0.3048, 4.4482216
HELD_BACK_TRIMS = (3, 9)     # chosen by trim before any prediction; the free-to-trim run is held back too

# --- shape -------------------------------------------------------------------
rows = list(csv.DictReader(open(T / "inputs/offsets_in.csv")))
with open(T / "inputs/offsets_m.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow([k.replace("_in", "_m") if k != "station" else k for k in rows[0]])
    for r in rows:
        w.writerow([r["station"]] + [f"{float(v)*IN:.5f}" if v != "" else "" for k, v in r.items() if k != "station"])
old = {}
src = T.parents[2] / "data/hull-offsets.csv"
name = {"keel below base line": "keel_in", "chine below base line": "chine_in", "deck below base line": "deck_in",
        "chine half-breadth": "chine_half_breadth_in", "deck half-breadth": "deck_half_breadth_in",
        "half-breadth at waterline 5.10": "half_breadth_at_5.10_in", "half-breadth at waterline 2.70": "half_breadth_at_2.70_in",
        "bottom below base line at buttock 1.80": "buttock_1.80_in", "bottom below base line at buttock 3.60": "buttock_3.60_in",
        "bottom below base line at buttock 5.40": "buttock_5.40_in"}
mine = {r["station"]: r for r in rows}; same = diff = 0
for r in csv.DictReader(open(src)):
    if "Savoia" in r["hull"]:
        a = mine[r["station"]][name[r["measurement"]]]
        ok = a != "" and abs(float(a) - float(r["value"])) < 1e-9
        same += ok; diff += not ok
print(f"offsets: {same} values agree with an earlier typing in data/hull-offsets.csv, {diff} differ")

# --- measured points -----------------------------------------------------------
val = {n: {L: [Panel(*pixels.PANELS[n][4:]).value(*p) for p in pts] for L, pts in d.items()} for n, d in pixels.P.items()}
runs, n = [], 0
for a, b in (("4a","4b"),("5a","5b"),("6R","6M"),("7R","7M"),("8R","8M"),("9a","9b"),("10a","10b")):
    trim = pixels.PANELS[a][2]
    for load in sorted(val[a]):
        m = list(val[b].get(load, [])); same_count = len(m) == len(val[a][load])
        for i, (v, r) in enumerate(val[a][load]):
            if same_count:          # both graphs show the same number of points: pair them in order
                runs.append([trim, load, v, r, m[i]]); continue
            j = min(range(len(m)), key=lambda k: abs(m[k][0] - v), default=None)
            pair = m.pop(j) if j is not None and abs(m[j][0] - v) < 0.35 else None
            runs.append([trim, load, v, r, pair])
        for v, mm in ([] if same_count else m): runs.append([trim, load, None, None, (v, mm)])
out = {"practice": [], "held-back": []}; cond = []
for k, (trim, load, v, r, p) in enumerate(sorted(runs, key=lambda q: (q[0], q[1], q[2] or q[4][0])), 1):
    rid = f"R{k:03d}"; hb = "held-back" if trim in HELD_BACK_TRIMS else "practice"
    speed = p[0] if v is None else v if p is None else (p[0] if abs(p[0]-v) > .35 else (v+p[0])/2)
    cond.append([rid, hb, trim, load, f"{speed:.1f}", f"{load*LBF:.1f}", f"{speed*FT:.3f}"])
    out[hb].append([rid, trim, load, f"{speed:.1f}", "" if r is None else f"{r:.2f}", "" if p is None else f"{p[1]:.1f}",
                    "" if r is None else f"{r*LBF:.2f}", "" if p is None else f"{p[1]*LBF*FT:.2f}",
                    "" if v is None else f"{v:.2f}", "" if p is None else f"{p[0]:.2f}"])
def write(path, head, body):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(body)
write(T/"inputs/runs_fixed_trim.csv", ["run","set","trim_deg","load_lb","speed_fps","load_N","speed_m_s"], cond)
for s in out:
    write(T/f"sealed/{s}/results_fixed_trim.csv", ["run","trim_deg","load_lb","speed_fps","resistance_lb","moment_lbft","resistance_N","moment_Nm","speed_read_on_resistance_graph_fps","speed_read_on_moment_graph_fps"], out[s])
free = [["resistance_lb",f"{x:.2f}",f"{y:.2f}"] for x,y in val["13R"][0]] + [["trim_deg",f"{x:.2f}",f"{y:.2f}"] for x,y in val["13T"][0]] + [["rise_in",f"{x:.2f}",f"{y:.2f}"] for x,y in val["13Z"][0]]
write(T/"sealed/held-back/results_free_to_trim.csv", ["quantity","speed_fps","value"], free)
print("fixed-trim runs:", len(cond), "| practice", len(out["practice"]), "| held back", len(out["held-back"]), "| free-to-trim readings held back", len(free))
