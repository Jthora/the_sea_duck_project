"""AP-012: front views of the six hydrogen layouts, to scale.   python analysis/AP-012_hydrogen-flotation/picture.py"""
import json
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Polygon
import compare as A
R = json.load(open(A.HERE / "results/compare.json"))["layouts"]; HULL, TANK, SEA, FLOAT = "#d9dee3", "#e8743b", "#8fc4de", "#f2c14e"; INK = "#26323d"
z = np.linspace(.005, 3.14, 90); y = np.array([A.half(7.0, q) for q in z]); fig, axs = plt.subplots(3, 2, figsize=(12, 8.1), dpi=110); on = y > 0; ball = A.BALL ** (1 / 3) * (6 / np.pi) ** (1 / 3) / 2
sub = {"HF-01": "keep as the first choice", "HF-02": "only 90 to 140 of 210 kg fits", "HF-03": "best afloat, costs range", "HF-04": "rejected: draggy, and heavy at the wing tips", "HF-05": "rejected: the heaviest", "HF-06": "rejected: two systems to carry"}
for ax, (n, r) in zip(axs.flat, R.items()):
    k = n[:5]; ax.axhspan(-.6, .79, color=SEA, alpha=.55, lw=0); w = A.K.C.WING_Z * A.SPAN
    if k == "HF-03":
        f = A.sponson(.45); zz = np.linspace(.451, 1.749, 60); s = np.array([max(1.03, f(7.5, q)) for q in zz])
        for sd in (1, -1): ax.add_patch(Polygon(np.c_[sd * np.r_[1.0, s, 1.0], np.r_[.451, zz, 1.749]], fc=FLOAT, ec=INK, lw=1)); ax.add_patch(Circle((sd * 1.65, 1.17), .5, fc=TANK, ec=INK, lw=1))
    ax.add_patch(Polygon(np.r_[np.c_[y[on], z[on]], np.c_[-y[on][::-1], z[on][::-1]]], fc=HULL, ec=INK, lw=1.2)); ax.plot([-12.5, 12.5], [w, w], color=INK, lw=5, solid_capstyle="round")
    for sd in (1, -1):
        ax.add_patch(Circle((sd * 3.55, 3.47), .55, fc="#b7c0c8", ec=INK, lw=1)); ax.add_patch(Circle((sd * 3.55, 3.47), 1.345, fc="none", ec=INK, lw=.6, ls=":"))
        if k != "HF-03": big = k == "HF-04"; ax.plot([sd * 9.75] * 2, [1.5, w], color=INK, lw=1.5); ax.add_patch(Ellipse((sd * 9.75, 1.33), 1.25 if big else .8, 1.35 if big else .82, fc=FLOAT, ec=INK, lw=1))
        if k == "HF-04": ax.add_patch(Circle((sd * 9.75, 1.33), .47, fc=TANK, ec=INK, lw=1))
    if k in ("HF-01", "HF-06"): ax.add_patch(Ellipse((0, 4.35), 2.0, 1.45, fc=HULL, ec=INK, lw=1)); ax.add_patch(Circle((0, 4.35), ball, fc=TANK, ec=INK, lw=1))
    if k in ("HF-02", "HF-06"): ax.add_patch(Circle((0, .75), .5, fc=TANK, ec=INK, lw=1))
    if k == "HF-05":
        for q in ((0, .72), (-.5, 1.85), (.5, 1.85)): ax.add_patch(Circle(q, .46, fc=TANK, ec=INK, lw=1))
    ax.text(-12.5, 8.3, f"{k}  {n[6].upper()}{n[7:]}", fontsize=14, weight="bold", color=INK, va="top"); ax.text(-12.5, 6.95, sub[k].capitalize(), fontsize=12, color=INK, va="top", style="italic")
    ax.text(0, -.95, f"{round(r['cargo_limit_kg'], -1)} kg of cargo  ·  {round(r['hydrogen_range_nm'], -1)} nm on hydrogen  ·  {r['lean_in_25_kt_side_wind_deg']['full']}° lean in side wind", fontsize=11.5, color=INK, ha="center", va="top"); ax.set(xlim=(-12.9, 12.9), ylim=(-2.3, 8.4), aspect="equal"); ax.axis("off")
fig.tight_layout(pad=.6); fig.savefig(A.AN.parent / "docs/images/hydrogen-places.png"); print("saved")
