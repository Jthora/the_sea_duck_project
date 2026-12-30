"""Draws the concept and the new aircraft at one scale, from the same station tables the sums use.

    source tools/setup/activate.sh
    python analysis/AP-010_light-airframe/draw.py        writes shapes.png and results/shapes.svg, 5 s
Hull, wing, tail and booms are the calculated shapes. Wheel legs, cockpit glass, door and ramp are sketched.
"""
import json, math, pathlib, shutil, sys
sys.dont_write_bytecode = True
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import members as M
K = M.K; HERE = M.HERE; OUT = M.ROOT / "docs/research/airframe-think-tank/old-and-new-shape.png"
INK, WATER, OLD, NEW, GREY = "#22313a", "#2f7fa3", "#d9a441", "#4fa08b", "#8a959b"
J = json.load(open(HERE / "results/aircraft.json"))


def shape(p, wheel=None):
    b = K.set_shape(p); C, ST = K.C, K.ST; R = np.array([[v * b for v in r] for r in C.FORE + C.AFT]); s0 = 22.9; nx = C.PROP_X * b - .255 * s0       # nacelle tables are written for the concept's propeller position
    nac = [(.266, .0275), (.272, .0305), (.295, .0325), (.35, .0325), (.42, .0275), (.48, .0205)]; top = R[:, 6]
    F = K.Float(b); return dict(b=b, R=R, wx=C.WING_X * b, wz=C.WING_Z * b, cr=C.ROOT * b, ct=C.TIP * b, by=C.BOOM_Y * b, ez=C.ENGINE_Z * b, px=C.PROP_X * b, pd=p["propeller_m"], tx=ST.TAIL_X * b, tc=ST.TAIL_C * b,
                nac=[(x * s0 + nx, r * s0) for x, r in nac], fin=[(z * b, x * b, c * b) for z, x, c in ST.FIN], fy=C.FLOAT_Y * b, braced=p["braced"], F=F, W=p["takeoff_kg"], new=bool(p.get("hull_stations_m")), step=C.STEP_X * b)


def boom(s): x0, x1 = s["nac"][-1][0], s["fin"][0][1] + s["fin"][0][2] * .9; r = np.interp(np.linspace(0, 1, 5), (0, .4, 1), (.47, .35, .16)); return np.linspace(x0, x1, 5), r


def side(ax, s, col, cg, name):
    R = s["R"]; x = R[:, 0]; ax.fill(np.r_[x, x[::-1]], np.r_[R[:, 1], R[::-1, 6]], fc=col, ec=INK, lw=1.3, zorder=3); ax.plot(x, R[:, 3], c=INK, lw=.8, zorder=4)
    xb, rb = boom(s); z0, z1 = s["ez"], s["ez"] + .15; zb = np.linspace(z0, z1, 5); ax.fill(np.r_[xb, xb[::-1]], np.r_[zb + rb, (zb - rb)[::-1]], fc="#eef1f2", ec=INK, lw=1, zorder=5)
    n = np.array(s["nac"]); ax.fill(np.r_[n[:, 0], n[::-1, 0]], np.r_[s["ez"] + n[:, 1], s["ez"] - n[::-1, 1]], fc="#eef1f2", ec=INK, lw=1, zorder=6)
    up, lo = K.C.airfoil(s["cr"], .15, .03); q = np.array(up + lo[::-1]); ax.fill(q[:, 0] + s["wx"] - .25 * s["cr"], q[:, 1] + s["wz"], fc="#cfd8dc", ec=INK, lw=1, zorder=7)
    f = s["fin"]; ax.fill([v[1] for v in f] + [v[1] + v[2] for v in f[::-1]], [v[0] for v in f] + [v[0] for v in f[::-1]], fc="#eef1f2", ec=INK, lw=1, zorder=4)
    ax.plot([s["px"]] * 2, [s["ez"] - s["pd"] / 2, s["ez"] + s["pd"] / 2], c=INK, lw=2.2, zorder=8)
    r = s["F"].balance(s["W"], *cg); xs = np.array([-1., 20.5]); ax.plot(xs, r["level"] + (xs - cg[0]) * r["tan"], c=WATER, lw=1.6, zorder=9); ax.text(-1.0, r["level"] - cg[0] * r["tan"] - .62, f"water, at rest\n{r['deg']:.0f}° tail-down", color=WATER, fontsize=9, va="top")
    # sketched parts
    hx, hz = (R[np.searchsorted(x, 2.6)][[0, 6]]); ax.plot([hx - .75, hx + .35], [hz - .42, hz - .28], c=INK, lw=3, alpha=.55, zorder=5)
    if s["new"]:
        ax.plot([M.HINGE] * 2, [M.FLOOR, np.interp(M.HINGE, x, R[:, 6])], c="#b3402f", lw=2.4, zorder=5); ax.plot([M.HINGE, M.TAIL_END - .05], [M.FLOOR] * 2, c="#b3402f", lw=2, zorder=5)
        ax.annotate("watertight door", (M.HINGE, 2.4), (8.1, 6.2), fontsize=9, arrowprops=dict(arrowstyle="-", color=GREY), zorder=9); ax.annotate("cover lifts,\nlow loading deck", (12.0, 1.75), (12.1, 5.0), fontsize=9, arrowprops=dict(arrowstyle="-", color=GREY), zorder=9)
    else: ax.annotate("ramp opening\nunder water", (11.3, .75), (12.6, -1.55), fontsize=9, arrowprops=dict(arrowstyle="-", color=GREY), zorder=9)
    ax.set_title(name, loc="left", fontsize=13, fontweight="bold", color=INK); ax.set(xlim=(-1.2, 20.8), ylim=(-2.1, 7.2))


def plan(ax, s, col):
    R = s["R"]; b = s["b"]; half = lambda y: s["cr"] if y <= s["by"] else s["cr"] + (s["ct"] - s["cr"]) * (y - s["by"]) / (b / 2 - s["by"]); ys = [-b / 2, -s["by"], s["by"], b / 2]
    ax.fill(np.r_[R[:, 0], R[::-1, 0]], np.r_[R[:, 4], -R[::-1, 4]], fc=col, ec=INK, lw=1.3, zorder=3); ax.fill([s["wx"] - .25 * half(abs(y)) for y in ys] + [s["wx"] + .75 * half(abs(y)) for y in ys[::-1]], ys + ys[::-1], fc="#cfd8dc", ec=INK, lw=1.1, zorder=5, alpha=.93)
    xb, rb = boom(s); n = np.array(s["nac"])
    for k in (1, -1):
        y = k * s["by"]; ax.fill(np.r_[xb, xb[::-1]], np.r_[y + rb, (y - rb)[::-1]], fc="#eef1f2", ec=INK, lw=1, zorder=4); ax.fill(np.r_[n[:, 0], n[::-1, 0]], np.r_[y + n[:, 1], y - n[::-1, 1]], fc="#eef1f2", ec=INK, lw=1, zorder=6)
        ax.plot([s["px"]] * 2, [y - s["pd"] / 2, y + s["pd"] / 2], c=INK, lw=2.2, zorder=7); fx = np.linspace(-1, 1, 30); ax.fill(np.r_[fx, fx[::-1]] * 1.9 + s["wx"] + .3, k * s["fy"] + np.r_[np.sqrt(1 - fx ** 2), -np.sqrt(1 - fx[::-1] ** 2)] * .36, fc="none", ec=INK, lw=.9, ls="--", zorder=6)
    t = .245 * 22.9; c = s["tc"]; ax.fill([s["tx"] - .25 * c, s["tx"] - .25 * c, s["tx"] + .75 * c, s["tx"] + .75 * c], [-t, t, t, -t], fc="#cfd8dc", ec=INK, lw=1, zorder=5)
    ax.set(xlim=(-1.2, 20.8), ylim=(-13.2, 13.2)); ax.annotate("", (19.9, -b / 2), (19.9, b / 2), arrowprops=dict(arrowstyle="<->", color=GREY)); ax.text(19.75, 8.6, f"{b:.1f} m", rotation=90, ha="right", va="center", fontsize=10, color=INK)


def front(ax, s, col, wheels):
    R = s["R"]; r = R[np.argmax(R[:, 4] * (R[:, 6] - R[:, 1]))]; _, k, cy, cz, sy, sz, t = r; b = s["b"]; u = np.linspace(0, 1, 40); y = np.r_[0, cy, sy, sy * (1 - u ** 2) ** (1 / 2.6)]; z = np.r_[k, cz, sz, sz + (t - sz) * u]
    ax.fill(np.r_[y, -y[::-1]], np.r_[z, z[::-1]], fc=col, ec=INK, lw=1.3, zorder=4); d = math.tan(math.radians(2.5)) * (b / 2 - s["by"]); w = [(-b / 2, s["wz"] + d), (-s["by"], s["wz"]), (s["by"], s["wz"]), (b / 2, s["wz"] + d)]
    ax.fill([q[0] for q in w] + [q[0] for q in w[::-1]], [q[1] + .2 for q in w] + [q[1] - .12 for q in w[::-1]], fc="#cfd8dc", ec=INK, lw=1, zorder=5); th = np.linspace(0, 2 * math.pi, 60)
    for g in (1, -1):
        ax.plot(g * s["by"] + s["pd"] / 2 * np.cos(th), s["ez"] + s["pd"] / 2 * np.sin(th), c=GREY, lw=.9, ls=":", zorder=6); ax.fill(g * s["by"] + .72 * np.cos(th), s["ez"] + .72 * np.sin(th), fc="#eef1f2", ec=INK, lw=1, zorder=6); f = s["fin"]; ax.plot([g * s["by"]] * 2, [f[0][0], f[-1][0]], c=INK, lw=3, zorder=3)
        ax.plot(g * (s["fy"] + .36 * np.cos(th)), s["wz"] - 1.75 + .4 * np.sin(th), c=INK, lw=.9, ls="--"); ax.plot([g * s["fy"]] * 2, [s["wz"] - 1.35, s["wz"]], c=INK, lw=.9, ls="--")
        if s["braced"]: ax.plot([g * cy * 1.0, g * 5.5], [1.2, s["wz"] - .05], c=INK, lw=2, zorder=3)
        ax.plot([g * cy * .95, g * wheels / 2], [.75, .12], c=INK, lw=2.2, zorder=3); ax.fill(g * wheels / 2 + .11 * np.cos(th), .08 + .33 * np.sin(th), fc="#444", ec=INK, zorder=4)
    ax.text(0, -1.25, f"hull {2 * R[:, 4].max():.1f} m wide", ha="center", fontsize=10, color=INK); ax.set(xlim=(-13, 13), ylim=(-1.8, 7.2))


def main():
    fig = plt.figure(figsize=(15, 15.2), facecolor="white"); gs = fig.add_gridspec(3, 2, height_ratios=(9.3, 26.4, 8.0), hspace=.08, wspace=.04, left=.02, right=.98, top=.90, bottom=.05)
    c = K.load(); n = {**M.params("PROVEN"), "nose_cut_m": J["PROVEN"]["params"]["nose_cut_m"]}; bal = J["PROVEN"]["details"]["balance layout"]["loadings"]["cargo in place, trip fuel"]
    for j, (p, col, cg, name, wh) in enumerate(((c, OLD, (8.05, 2.3), "Concept, 29 December 2026", 3.0), (n, NEW, (bal["x"], 2.4), "New aircraft (PROVEN case)", J["PROVEN"]["details"]["track_m"]))):
        s = shape(p); ax = [fig.add_subplot(gs[i, j]) for i in range(3)]; side(ax[0], s, col, cg, name); plan(ax[1], s, col); front(ax[2], s, col, wh)
        for a in ax: a.set_aspect("equal"); a.axis("off")
    pr = J["PROVEN"]; fig.suptitle("Old shape, new shape", x=.02, y=.975, ha="left", fontsize=20, fontweight="bold", color=INK)
    fig.text(.02, .932, f"Empty weight about 7,220 → {round(pr["empty_kg"], -1):,} kg (estimates). Drag area, both by the same method, 3.2 → {pr['drag_m2']:.1f} m². Calculated, not tested. One scale.", fontsize=12.5, color=INK)
    fig.text(.02, .018, "Dashed: folding wing-tip floats. Wheels, legs, windscreen and struts are sketched. The new hold no longer takes the wide military pallet, and no leg is designed yet.", fontsize=10.5, color="#55636b")
    fig.savefig(OUT, dpi=95); fig.savefig(HERE / "results/shapes.svg"); print("wrote", OUT.name, round(OUT.stat().st_size / 1e6, 2), "MB")


if __name__ == "__main__": main()
