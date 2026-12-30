"""Rebuild the data files of test T02 from the sealed typed table, and check the typing.

Run:  python3 validation/library/T02_tn2876-planing-plate/scripts/build.py
It prints how many rows fail NACA's own arithmetic, never a measured result.
"""
import csv
from pathlib import Path
T = Path(__file__).resolve().parents[1]
B, G, W, FT, LBF = 4/12, 32.2, 63.4, 0.3048, 4.4482216
HELD_BACK_TRIMS = (2.0, 6.0)      # chosen by trim before any prediction
num = lambda s: None if s == "-" else float(s)
rows = [[num(x) for x in l.split()] for l in open(T/"sealed/raw/table1_typed.txt") if l.strip()]
cond, out, bad = [], {"practice": [], "held-back": []}, {"lift": [], "drag": [], "length": []}
f = lambda v, n=3: "" if v is None else f"{v:.{n}f}"
for k, (t, cd, cv, cr, lc, lm, lk, lp, clb, cdb) in enumerate(rows, 1):
    rid, s = f"P{k:03d}", "held-back" if t in HELD_BACK_TRIMS else "practice"
    if abs(2*cd/cv**2 - clb) > .0012*max(1, clb/.1): bad["lift"].append(rid)
    drag_ok = abs(2*cr/cv**2 - cdb) <= max(.0002, .012/cv**2)
    if not drag_ok: bad["drag"].append(rid)
    if lc is not None and abs((lc+lk)/2 - lm) > .03: bad["length"].append(rid)
    load, speed, drag = cd*W*B**3, cv*(G*B)**.5, cr*W*B**3
    cond.append([rid, s, f"{t:g}", f(cd,2), f(cv,2), f(load,2), f(speed,2), f(load*LBF,2), f(speed*FT)])
    out[s].append([rid, f(cr,2), f(lc,2), f(lm,2), f(lk,2), f(lp,2), f(drag,3), f(drag*LBF), f(cdb,4), "" if drag_ok else "resistance and drag coefficient disagree in the source"])
def write(p, head, body):
    with open(T/p, "w", newline="") as h:
        w = csv.writer(h, lineterminator="\n"); w.writerow(head); w.writerows(body)
write("inputs/runs.csv", ["run","set","trim_deg","load_coefficient","speed_coefficient","load_lb","speed_fps","load_N","speed_m_s"], cond)
for s in out:
    write(f"sealed/{s}/results.csv", ["run","resistance_coefficient","chine_wet_length_beams","mean_wet_length_beams","keel_wet_length_beams","centre_of_pressure_from_stern_beams","resistance_lb","resistance_N","drag_coefficient_on_beam_squared","doubt"], out[s])
print(len(rows), "rows | practice", len(out["practice"]), "| held back", len(out["held-back"]))
print("rows where the source's own numbers disagree:", bad)
