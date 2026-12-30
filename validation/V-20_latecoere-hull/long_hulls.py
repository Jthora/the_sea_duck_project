"""Measured best-angle drag of NACA models 145 and 146 (NACA ARR 3J23, figures 25 and 26), read from the graphs, as a small library.

drag(model, cd, cv) gives drag/load, or None outside the tested range. python long_hulls.py writes measured_long.csv.
Points are pixels read by eye from a 170 dpi page: 21.25 px = 1 lb of drag, 17.04 px = 1 ft/s. Estimated reading error: 0.1 lb and 0.2 ft/s.
"""
import csv, math, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
PIX = {"145": (1023, 252, 14.24, {
 120: [(507,635),(530,595),(553,550),(575,510),(590,497),(601,494),(620,505),(640,515),(675,541),(705,554)],
 100: [(506,686),(530,655),(553,627),(568,606),(583,600),(600,606),(640,625),(680,640),(725,652),(770,655),(820,653),(872,645)],
 80: [(507,736),(530,712),(555,703),(575,705),(600,713),(640,722),(690,727),(740,729),(790,726),(840,720),(900,711),(958,700)],
 60: [(504,801),(518,792),(533,790),(555,795),(590,801),(640,804),(700,802),(760,798),(830,788),(900,776),(970,764),(1040,748)],
 40: [(528,874),(580,875),(640,873),(700,868),(760,859),(840,843),(900,830),(960,812),(1020,792),(1070,773),(1123,756)],
 20: [(757,923),(840,899),(920,878),(1000,857),(1100,833),(1200,811)], 10: [(842,932),(920,918),(1000,905),(1100,889),(1202,871)], 5: [(842,952),(920,945),(1000,939),(1100,932),(1182,929)]}),
 "146": (1002, 249.5, 13.00, {
 120: [(543,610),(565,567),(585,526),(600,500),(615,486),(627,482),(640,487),(660,500),(680,510),(696,514)],
 100: [(538,655),(560,627),(585,597),(600,584),(616,579),(635,585),(660,600),(690,612),(720,618),(766,623)],
 80: [(538,725),(560,697),(580,682),(595,678),(620,681),(660,690),(700,699),(740,704),(790,704),(840,698),(890,690),(941,684)],
 60: [(538,774),(568,768),(590,772),(640,775),(700,777),(760,775),(820,770),(880,761),(940,751),(990,741),(1035,729)],
 40: [(540,854),(600,853),(660,849),(720,842),(780,834),(850,823),(930,806),(1000,786),(1060,767),(1108,753)],
 20: [(738,891),(790,889),(850,880),(930,858),(1010,833),(1090,809),(1190,783)], 10: [(838,910),(920,893),(1000,880),(1100,865),(1208,854)], 5: [(836,932),(920,927),(1000,921),(1100,914),(1207,906)]})}
W = 63.5                                                              # lb per cubic foot, NACA tank no. 1 (ARR 3J23, page 6)
DATA = {}
for n, (zero, x0, width, curves) in PIX.items():
    b = width / 12; DATA[n] = {lb / (W * b ** 3): (np.array([(x - x0) / 17.04 for x, _ in p]) / math.sqrt(32.2 * b), np.array([(zero - y) / 21.25 for _, y in p]) / lb, lb) for lb, p in curves.items()}


def drag(model, cd, cv, slack=.12):
    """Drag/load at the best nose angle, straight-line between the two nearest load curves. None outside the test."""
    loads = sorted(DATA[model]); v = {}
    for c in loads:
        x, r, _ = DATA[model][c]
        if x[0] - slack <= cv <= x[-1] + slack: v[c] = float(np.interp(cv, x, r))
    lo, hi = [c for c in v if c <= cd], [c for c in v if c >= cd]
    if not lo or not hi: return None
    a, b = max(lo), min(hi)
    if loads.index(b) - loads.index(a) > 1: return None                # never bridge over a curve that has ended
    CR = v[a] * a if a == b else v[a] * a + (v[b] * b - v[a] * a) * (cd - a) / (b - a)
    return CR / cd


if __name__ == "__main__":
    with open(HERE / "measured_long.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow("model load_lb load_coefficient speed_coefficient drag_over_load".split())
        for n in DATA:
            for c in sorted(DATA[n]): w.writerows([[n, DATA[n][c][2], round(c, 4), round(float(a), 3), round(float(r), 4)] for a, r in zip(*DATA[n][c][:2])])
