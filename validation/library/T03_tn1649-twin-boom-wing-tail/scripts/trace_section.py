"""Trace the typical wing section (NACA MR L6C13, figure 4) from a page image.

Make the image first, from the free NASA PDF named in ../README.md:
    pdftoppm -r 300 -gray -png -f 35 -l 35 mr-l6c13.pdf page
Run:  python trace_section.py page-35.png      (needs numpy and Pillow)
Writes inputs/section_trace.csv. The all-wing model used the section as drawn, with the
tail turned up. The twin-boom model used the same wing upside down, so y is reversed here.
"""
import csv, sys
from pathlib import Path
import numpy as np
from PIL import Image
a = np.array(Image.open(sys.argv[1]).convert("L")) < 140
LE, TE = 493.5, 2723.5                      # nose and tail, pixel columns
chord_y = lambda x: 1127.5 + (x-480) * (1147.0-1127.5) / (2720-480)     # the drawn chord line leans slightly
def lines(x):
    ys = np.where(a[870:1390, x])[0] + 870; g = []
    for y in ys:
        if g and y - g[-1][-1] <= 1: g[-1].append(y)
        else: g.append([y])
    return [float(np.mean(q)) for q in g]
out = []
for frac in [.0075,.0125,.025,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.84,.86,.88,.9,.92,.94,.98,.995]:
    x = int(round(LE + frac*(TE-LE))); c = chord_y(x); near = lines(x)
    if frac < .85:      # symmetrical part: outermost pair of lines at equal distance from the chord line
        pairs = [(abs((y-c)+(z-c)), y, z) for y in near for z in near if y < c-8 and z > c+8 and z-y > 40]
        _, up, lo = min(pairs)
    else:               # tail: nearest lines, leaving out the chord line and the lettering
        q = [y for y in near if abs(y-c) > 3.2 and abs(y-c) < 65] 
        up, lo = min(q), max(q)
        if lo - up < 4: lo = up
    out.append((frac, (lo-c)/(TE-LE), (up-c)/(TE-LE)))       # upside down: drawn lower side becomes the top
T = Path(__file__).resolve().parents[1]
with open(T/"inputs/section_trace.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["x_over_chord","upper_y_over_chord","lower_y_over_chord","mean_line_y_over_chord","thickness_over_chord"])
    for x, u, l in out: w.writerow([x, f"{u:.4f}", f"{l:.4f}", f"{(u+l)/2:.4f}", f"{u-l:.4f}"])
