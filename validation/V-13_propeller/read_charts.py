"""Read thrust and power off the charts of NACA TR 640 (figures 9, 11, 13 and 15). Written after the prediction was sealed.

    python validation/V-13_propeller/read_charts.py TR640.pdf SCRATCH_FOLDER      about 10 s, needs pdftoppm

Each chart is straightened with its own printed grid. A person-style first reading (EYE) says roughly where each curve is.
The script then finds the inked line nearest to it, just left and right of the grid line, and averages.
On the first pass it caught dashed lines of constant thrust instead of the power curve at about 15 places. Those were seen on
the marked-up pictures (check_*.png) and the first readings corrected before anything was compared with the prediction.
"""
import csv, pathlib, subprocess, sys
import numpy as np
from PIL import Image
HERE = pathlib.Path(__file__).parent; JS = (.3, .4, .5, .6, .7, .8, .9, 1., 1.1, 1.2)
# page, value range of the grid used (J0, J1, y0, y1), its corner pixels at 130 dpi (top-left, top-right, bottom-left, bottom-right), grid step in y
CHARTS = {(3, "CT"): (10, (0, 2.9, 0, .19), ((127, 137), (984, 139), (127, 697), (983, 697)), .01),
          (4, "CT"): (12, (0, 2.9, 0, .23), ((122, 133), (976, 134), (122, 811), (975, 811)), .01),
          (3, "CP"): (11, (0, 3.8, 0, .39), ((131, 137), (955, 137), (129, 982), (952, 982)), .01),
          (4, "CP"): (13, (0, 3.8, 0, .50), ((137, 197), (957, 196), (138, 1275), (957, 1271)), .01)}
EYE = {(3, "CT"): {15: (.107, .087, .066, .046, .024), 20: (.140, .127, .111, .093, .073, .051, .028), 25: (.1535, .1515, .146, .133, .115, .096, .078), 30: (.161, .158, .154, .153, .151, .143, .128), 35: (.168, .165, .162, .159, .156, .154, .152)},
       (4, "CT"): {15: (.124, .105, .083, .057, .029), 20: (.175, .162, .140, .119, .097, .0725, .045), 25: (.192, .190, .184, .172, .150, .1265, .104), 30: (.203, .200, .197, .196, .192, .181, .163), 35: (.213, .210, .206, .200, .195, .1935, .192)},
       (3, "CP"): {15: (.0543, .0499, .0435, .0339, .0219), 20: (.0865, .0844, .0804, .0732, .0624, .0487, .0322), 25: (.1314, .1264, .1224, .1173, .1102, .1003, .0870), 30: (.1892, .1830, .1766, .1704, .1635, .1566, .1483), 35: (.245, .2368, .2297, .2222, .2153, .2099, .2050)},
       (4, "CP"): {15: (.0700, .0647, .0563, .0456, .0275), 20: (.1160, .1133, .1073, .0981, .0864, .0696, .0486), 25: (.1660, .1630, .1591, .1533, .1442, .1311, .1145), 30: (.2371, .2287, .2219, .2192, .2133, .2046, .1938), 35: (.3111, .3018, .2938, .2853, .2777, .2743, .2695)}}

# Cruise-like points, added after the scoring to check the cruise table. They are not part of the pass mark.
MORE = {(3, "CT"): {25: (.0605, .039, .019), 30: (.112, .0925, .072), 35: (.146, .134, .117)}, (4, "CT"): {25: (.0785, .053, .025), 30: (.142, .120, .099), 35: (.185, .172, .155)},
        (3, "CP"): {25: (.0704, .0505, .0285), 30: (.1372, .1206, .1017), 35: (.1983, .1884, .1749)}, (4, "CP"): {25: (.0936, .0666, .0378), 30: (.1791, .1609, .1392), 35: (.2596, .2459, .2301)}}
for _k, _v in MORE.items():
    for _a, _t in _v.items(): EYE[_k][_a] += _t


def flatten(img, corners, w, h):
    """Snap each corner to the crossing of the inked grid lines, then stretch the chart into a w x h rectangle."""
    a = 255 - np.asarray(img, float); k = 300 / 130; fixed = []
    for x, y in corners:
        x, y = int(x * k), int(y * k); best = max(((a[y + dy, max(0, x - 60):x + 60].sum() if 0 <= y + dy < a.shape[0] else 0, dy) for dy in range(-12, 13)))[1]
        bx = max((a[max(0, y - 60):y + 60, x + dx].sum(), dx) for dx in range(-12, 13))[1]; fixed.append((x + bx, y + best))
    (tl, tr, bl, br) = fixed
    return img.transform((w, h), Image.QUAD, (*tl, *bl, *br, *tr), Image.BICUBIC), fixed


def snap(a, w, h, rng, step, j, guess):
    """Height of the inked curve nearest the guess, seen at two places beside the grid line."""
    j0, j1, y0, y1 = rng; got = []
    for dj in (-.03, .03):
        x = int((j + dj - j0) / (j1 - j0) * w); col = a[:, x - 2:x + 3].mean(1).copy()
        for g in np.arange(y0, y1 + 1e-9, step):                    # rub out the printed horizontal lines
            r = int(round((y1 - g) / (y1 - y0) * h)); col[max(0, r - 4):r + 5] = np.minimum(col[max(0, r - 4):r + 5], 40)
        r = (y1 - guess[dj]) / (y1 - y0) * h; reach = int((.0055 if y1 < .3 else .002) / (y1 - y0) * h); lo = max(0, int(r) - reach); seg = col[lo:int(r) + reach + 1]
        if len(seg) == 0 or seg.max() <= 70: continue
        c = np.arange(len(seg)); ink = seg > .6 * seg.max(); spots = c[ink]; p = spots[np.argmin(np.abs(spots + lo - r))]
        near = ink & (np.abs(c - p) < 6); mid = (c[near] * seg[near]).sum() / seg[near].sum(); got.append((y1 - (lo + mid) / h * (y1 - y0), dj))
    return got


if __name__ == "__main__":
    pdf, tmp = sys.argv[1], pathlib.Path(sys.argv[2]); tmp.mkdir(parents=True, exist_ok=True); table = {}
    for (b, kind), (page, rng, corners, step) in CHARTS.items():
        subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "300", "-gray", "-png", pdf, str(tmp / "page")], check=True)
        img, fixed = flatten(Image.open(tmp / f"page-{page}.png").convert("L"), corners, w := 2900, h := 2300); a = 255 - np.asarray(img, float); mark = img.convert("RGB"); print(b, kind, "corners", fixed)
        for ang, vals in EYE[b, kind].items():
            js = np.array(JS[:len(vals)]); v = np.array(vals)
            for j, y in zip(js, v):
                sl = np.gradient(v, js)[list(js).index(j)]; g = snap(a, w, h, rng, step, j, {d: y + sl * d for d in (-.03, .03)})
                both = len(g) == 2; val = sum(q for q, _ in g) / 2 if both else (g[0][0] - sl * g[0][1] if g else y); how = "both sides" if both else "one side" if g else "eye only"
                table[b, ang, round(float(j), 1), kind] = (val, how, y); X = int((j - rng[0]) / (rng[1] - rng[0]) * w); Y = int((rng[3] - val) / (rng[3] - rng[2]) * h)
                for d in range(-9, 10):
                    for q in ((X + d, Y + d), (X + d, Y - d)):
                        if 0 <= q[0] < w and 0 <= q[1] < h: mark.putpixel(q, (255, 0, 0))
        mark.crop((0, 0, 1050, h)).save(tmp / f"check_{b}_{kind}.png")
    with open(HERE / "measured.csv", "w", newline="") as fh:
        c = csv.writer(fh); c.writerow("blades blade_angle_deg J CT_measured CP_measured CT_how CP_how CT_eye CP_eye".split())
        for b, ang, j in sorted({k[:3] for k in table}):
            t, p = table.get((b, ang, j, "CT")), table.get((b, ang, j, "CP"))
            if t and p: c.writerow([b, ang, j, f"{t[0]:.4f}", f"{p[0]:.4f}", t[1], p[1], t[2], p[2]])
