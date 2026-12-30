"""Pictures of the larger Sea Duck: a three-view and a cut-open side view with a person for scale.

    source tools/setup/activate.sh
    python models/large/pictures.py          about 1 min on the processor; writes three_view.png and inside.png beside this script

The three-view is drawn straight from the 3D solids: every triangle is placed on a flat grid and the nearest one wins.
Our own colours and lines. Nothing here copies the television aircraft.
"""
import math, pathlib, sys
import numpy as np
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle
import large as A
PAPER, INK, SOFT = "#f6f3ec", "#23333b", "#6f7f86"
WHITE, TEAL, SAND, DARK, GLASS, METAL, RUBBER = (.93, .94, .92), (.13, .44, .47), (.87, .65, .31), (.23, .30, .34), (.20, .30, .38), (.62, .66, .68), (.16, .17, .18)


def colour(name, p, s):
    """Paint by part and by place. p is an array of points."""
    c = np.tile(np.array(WHITE), (len(p), 1)); x, y, z = p.T
    if name.startswith("hull") or name == "cover":
        c[z < .62 + .055 * np.maximum(0, x - s.step)] = TEAL; band = (z > s.floor + .30) & (z < s.floor + .48) & (x > s.glass[1]); c[band] = SAND
        lo, hi = s.glass; glass = (x > lo - .02) & (x < hi + .10) & (z > s.eye - .30) & (z < s.row(s.hip)[5] - .10) | (x > hi) & (x < s.hip + .15) & (z > s.eye - .25) & (z < s.eye + .18); c[glass & (np.abs(y) > .04)] = GLASS
        d = s.px + .15; door = (y < 0) & (x > d) & (x < d + A.SIDE_DOOR[0]) & (z > s.floor) & (z < s.floor + A.SIDE_DOOR[1]); edge = door & ((x < d + .05) | (x > d + A.SIDE_DOOR[0] - .05) | (z < s.floor + .05) | (z > s.floor + A.SIDE_DOOR[1] - .05)); c[edge] = DARK
        h = s.hip + .55; c[(z > s.row(h + .4)[5] - .12) & (x > h) & (x < h + A.HATCH[0]) & (np.abs(y) < A.HATCH[1] / 2)] = SAND
        for w in (4.6, 5.5, 8.5, 9.9): c[(np.hypot(x - w * s.L / 1.164, z - s.floor - 1.05) < .17)] = GLASS
        if name == "cover": c[(x < s.cover + .05)] = DARK
    elif name.startswith("wheel"): c[:] = RUBBER
    elif name.startswith(("leg", "float_leg", "wing_strut")): c[:] = METAL
    elif name.startswith("blade"): c[:] = DARK; c[np.hypot(np.abs(y) - s.by, z - s.pz) > s.pd / 2 - .16] = SAND
    elif name.startswith("spinner"): c[:] = TEAL
    elif name.startswith("strip"): c[:] = SAND
    elif name.startswith("fin"): c[z > s.ez + 1.9 * s.L] = TEAL
    elif name.startswith("wing"): c[np.abs(y) > s.b / 2 - 1.1] = TEAL
    elif name.startswith("tailplane"): c[np.abs(y) > s.th - .5] = TEAL
    elif name.startswith("float"): c[z < s.float_z + .05] = TEAL
    return c


def shade(P, s, view, ppm):
    """Flat picture of all solids. view: side (from the left), front or top. Returns an image and its extent in metres."""
    U, V, D = dict(side=((-1, 0, 0), (0, 0, 1), (0, -1, 0)), front=((0, 1, 0), (0, 0, 1), (-1, 0, 0)), top=((0, 1, 0), (-1, 0, 0), (0, 0, 1)))[view]; U, V, D = (np.array(v, float) for v in (U, V, D)); light = np.array([-.35, -.45, .82]); light /= np.linalg.norm(light); tri, cols = [], []
    for n, p in P.items():
        if n.startswith("load"): continue
        v, f = p.tessellate(.012, .25); v = np.array([(q.X, q.Y, q.Z) for q in v]); f = np.array(f); t = v[f]; tri.append(t); cols += [n] * len(t)
    T = np.concatenate(tri); pts = T.reshape(-1, 3); u, w = pts @ U, pts @ V; u0, u1, w0, w1 = u.min() - .1, u.max() + .1, w.min() - .1, w.max() + .1; W, H = int((u1 - u0) * ppm), int((w1 - w0) * ppm); Zb = np.full((H, W), -1e9); Id = np.full((H, W), -1); img = np.ones((H, W, 3)); names = sorted(P); N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); L = np.linalg.norm(N, axis=1); N /= np.maximum(L, 1e-12)[:, None]; X, Y, Z = (T @ U - u0) * ppm, (w1 - T @ V) * ppm, T @ D; Nf = np.zeros((H, W)); face = N @ D > 0
    for k in range(len(T)):
        if L[k] < 1e-10: continue
        x, y, z = X[k], Y[k], Z[k]; a, b, c, d = max(0, int(x.min())), min(W - 1, int(x.max()) + 1), max(0, int(y.min())), min(H - 1, int(y.max()) + 1); q = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if abs(q) < 1e-9 or b < a or d < c: continue
        gx, gy = np.meshgrid(np.arange(a, b + 1), np.arange(c, d + 1)); l0 = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / q; l1 = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / q; l2 = 1 - l0 - l1; m = (l0 >= -1e-6) & (l1 >= -1e-6) & (l2 >= -1e-6); zz = l0 * z[0] + l1 * z[1] + l2 * z[2]; sub = Zb[c:d + 1, a:b + 1]; m &= zz > sub + 1e-6
        if not m.any(): continue
        sub[m] = zz[m]; Id[c:d + 1, a:b + 1][m] = names.index(cols[k]); n = N[k] if face[k] else -N[k]; Nf[c:d + 1, a:b + 1][m] = .94 if cols[k].startswith(("wing_left", "wing_right", "wing_centre", "tailplane")) and n[2] > .5 else .60 + .40 * max(0, float(n @ light))
    gy, gx = np.nonzero(Id >= 0); world = np.outer(gx / ppm + u0, U) + np.outer(w1 - gy / ppm, V) + np.outer(Zb[gy, gx], D); ids = Id[gy, gx]; flat = np.zeros((len(ids), 3))
    for j in np.unique(ids): m = ids == j; flat[m] = colour(names[j], world[m], s)
    img[gy, gx] = flat * Nf[gy, gx][:, None]; group = np.array([n.split("_")[0] + n.split("_")[-1] if not n.startswith(("hull", "cover")) else "hull" for n in names] + ["none"]); G = np.unique(group, return_inverse=True)[1][Id]; e = np.zeros((H, W), bool)
    for ax in (0, 1): d = np.diff(G, axis=ax) != 0; z = np.abs(np.diff(Zb, axis=ax)) > .25; q = d | z; sl = [slice(None)] * 2; sl[ax] = slice(1, None); e[tuple(sl)] |= q; sl[ax] = slice(None, -1); e[tuple(sl)] |= q
    img[e] = (.14, .20, .23); alpha = ((Id >= 0) | e).astype(float); return np.dstack([img, alpha]), (u0, u1, w0, w1)


def person(ax, x, z, h=1.8, c="#d2553a"):
    k = h / 1.8; ax.add_patch(Circle((x, z + 1.66 * k), .13 * k, color=c, zorder=6)); ax.add_patch(FancyBboxPatch((x - .17 * k, z + .82 * k), .34 * k, .62 * k, boxstyle=f"round,pad=0,rounding_size={.10 * k}", color=c, zorder=6))
    for d in (-.15, .02): ax.add_patch(Rectangle((x + d * k, z), .13 * k, .9 * k, color=c, zorder=6))


def dim(ax, a, b, text, off=0, side="below"):
    ax.annotate("", a, b, arrowprops=dict(arrowstyle="<->", color=SOFT, lw=1)); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); flat = abs(a[1] - b[1]) < 1e-6
    ax.text(m[0] + (0 if flat else .25), m[1] - (.3 if flat else 0), text, color=INK, fontsize=10.5, ha="center" if flat else "left", va="top" if flat else "center")


both = lambda m: f"{m:.1f} m ({m / .3048:.0f} ft)"


def three_view(s, out):
    P = A.build(s, 0, "down", False); ppm = 46; fig = plt.figure(figsize=(16, 11.4), facecolor=PAPER); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 62); ax.set_ylim(0, 44.2); ax.axis("off"); ax.set_aspect("equal")
    def put(view, cx, base):
        img, (u0, u1, w0, w1) = shade(P, s, view, ppm); dy = base - (s.ground if view != "top" else w0); ax.imshow(img, extent=(cx + u0, cx + u1, dy + w0, dy + w1), zorder=3, interpolation="lanczos"); return lambda u, w: (cx + u, dy + w)
    t = put("top", 18.6, 13.9); f = put("front", 18.6, 2.6); q = put("side", 60.9, 24.4)
    for at, x0, x1 in ((f, -s.b / 2 - .4, s.b / 2 + .4), (q, -23, .4)): a, b = at(x0, s.ground), at(x1, s.ground); ax.plot([a[0], b[0]], [a[1], b[1]], color=SOFT, lw=1.2, zorder=2)
    dim(ax, f(-s.b / 2, -.95), f(s.b / 2, -.95), "Wing span " + both(s.b)); dim(ax, q(-s.length, -1.0), q(0, -1.0), "Length " + both(s.length)); top = s.fins[-1][0]; dim(ax, q(-s.length - .6, s.ground), q(-s.length - .6, top), ""); a = q(-s.length + .1, top + .45); ax.text(a[0], a[1], both(top - s.ground) + " tall", color=INK, fontsize=10.5, ha="left")
    for at, u in ((q, -17.6), (f, 9.2)): p = at(u, s.ground); person(ax, p[0], p[1])
    p = q(-17.6, s.ground); ax.text(p[0], p[1] + 2.0, "1.8 m", color="#d2553a", fontsize=10.5, ha="center")
    ax.text(1.6, 42.0, "Sea Duck, 17-tonne study", color=INK, fontsize=25, weight="bold", va="center"); ax.text(1.6, 40.3, "Drawn from calculated sizes. Not a design to build.", color=SOFT, fontsize=13, va="center")
    h = s.hold(); rows = [("Runway takeoff weight", f"{s.kg:,.0f} kg ({s.kg / .45359237:,.0f} lb)"), ("Water takeoff limit", f"{s.q['water_kg']:,.0f} kg"), ("Wing area", f"{s.area:.0f} m²"), ("Engines", f"2 × {s.engine['name']}, {s.q['kw']:,.0f} kW"), ("Propellers", f"{s.pd:.2f} m, five blades"), ("Hull", f"{s.tail:.1f} m long, {s.width:.2f} m wide"), ("Hold", f"{h['length_m']:.1f} m long, {h['headroom_m']:.2f} m high inside"), ("Main wheels", f"{s.track:.1f} m apart, two in line per side")]
    for i, (a, b) in enumerate(rows): y = 19.6 - 1.45 * i; ax.text(39.2, y, a, color=SOFT, fontsize=13, va="center"); ax.text(48.4, y, b, color=INK, fontsize=13, va="center"); ax.plot([39.2, 60.6], [y - .72] * 2, color="#d9d4c7", lw=.8)
    ax.text(39.2, 21.6, "Main numbers, all estimates", color=INK, fontsize=15, weight="bold", va="center"); ax.text(39.2, 6.6, "Top and front views show the wheels and floats down.\nThe main wheels fold into the hull under the hold floor.", color=SOFT, fontsize=11, va="center", linespacing=1.5)
    fig.savefig(out, dpi=100, facecolor=PAPER); plt.close(fig)


def inside(s, out):
    """Cut along the middle, nose to the left, and a plan of the hold below it."""
    fig = plt.figure(figsize=(16, 11), facecolor=PAPER); ax = fig.add_axes([.01, .01, .98, .98]); ax.set_xlim(-.9, 17.2); ax.set_ylim(-7.0, 5.4); ax.set_aspect("equal"); ax.axis("off"); xs = np.unique(np.r_[np.linspace(0, s.tail, 300), s.step, s.step + .0011]); low, high = [s.row(x)[0] for x in xs], [s.row(x)[5] for x in xs]
    ax.add_patch(Polygon(list(zip(xs, high)) + list(zip(xs[::-1], low[::-1])), fc="#e9e4d6", ec=INK, lw=2, zorder=1)); w = A.walls(s)
    for i, (a, b) in enumerate(zip(w, w[1:])):
        X = np.linspace(a, b, 30); roof = [s.row(x)[5] if x < s.h0 - .035 else s.deck_z(x) if x > s.door else s.floor for x in X]; foam = i in A.FOAMED; bay = a > s.bay_x[0] - .1 and b < s.bay_x[1] + .1
        ax.add_patch(Polygon(list(zip(X, roof)) + [(x, s.row(x)[0]) for x in X[::-1]], fc="#f0cf8e" if foam else "#a9cdd0" if bay else "#cfe0df", ec=INK, lw=1.4, zorder=2)); m = (a + b) / 2; ax.text(m, s.row(m)[0] - .10, str(i + 1), ha="center", va="top", fontsize=11, color=INK)
    ax.plot([s.h0, s.door], [s.floor] * 2, color=INK, lw=4, zorder=4); ax.plot([s.door, s.tail], [s.floor, s.edge], color=INK, lw=4, zorder=4); ax.plot([s.door] * 2, [s.floor, s.row(s.door)[5]], color="#d2553a", lw=5, zorder=4); ax.plot([s.cover] * 2, [s.row(s.cover)[5] - .22, s.row(s.cover)[5] + .1], color=INK, lw=3, zorder=5)
    x4 = s.root; up = lambda c: 5 * .15 * (.2969 * c ** .5 - .126 * c - .3516 * c ** 2 + .2843 * c ** 3 - .1015 * c ** 4); c = np.linspace(0, 1, 60); cam = np.where(c < .4, .03 / .16 * (.8 * c - c * c), .03 / .36 * (.2 + .8 * c - c * c)); le = s.wx - .25 * x4; ax.add_patch(Polygon(list(zip(le + c * x4, s.wz + (cam + up(c)) * x4)) + list(zip(le + c[::-1] * x4, s.wz + (cam - up(c))[::-1] * x4)), fc="#fbfaf6", ec=INK, lw=1.6, zorder=5)); ax.text(s.wx + .7, s.wz + .1, "wing", ha="center", va="center", fontsize=11, color=SOFT, zorder=6)
    r = s.tyre["d"] / 2
    for dx in (-s.pitch / 2, s.pitch / 2): ax.add_patch(Circle((s.gx + dx, s.up_z), r, fc="#4a5358", ec=INK, zorder=4)); ax.add_patch(Circle((s.gx + dx, s.axle), r, fc="none", ec=SOFT, ls="--", zorder=2))
    ax.add_patch(Circle((s.nose["folded_x"], s.nose["pivot"]), r, fc="#4a5358", ec=INK, zorder=4)); ax.add_patch(Circle((s.nose["x"], s.axle), r, fc="none", ec=SOFT, ls="--", zorder=2)); ax.plot([-.6, 16.4], [s.ground] * 2, color=SOFT, lw=1)
    ax.plot([s.hip - 1.0, s.bulk], [s.cf] * 2, color=INK, lw=3, zorder=4); ax.plot([s.bulk] * 2, [s.cf, s.row(s.bulk)[5]], color=INK, lw=1.2, ls=":", zorder=3); red = "#d2553a"; ax.add_patch(Circle((s.hip, s.head - .13), .13, color=red, zorder=6)); ax.add_patch(FancyBboxPatch((s.hip - .13, s.cf + A.SEAT), .28, .62, boxstyle="round,pad=0,rounding_size=.09", color=red, zorder=6)); ax.add_patch(Rectangle((s.hip - .55, s.cf + A.SEAT), .5, .15, color=red, zorder=6)); ax.add_patch(Rectangle((s.hip - .58, s.cf), .13, .5, color=red, zorder=6)); person(ax, s.h0 + .55, s.floor)
    h = s.hip + .3; ax.plot([h, h + A.HATCH[0]], [s.row(h + .1)[5] + .03, s.row(h + .9)[5] + .03], color="#e0a030", lw=6, zorder=6, solid_capstyle="butt"); ax.annotate("roof hatch", (h + .5, s.row(h + .5)[5] + .05), (h - .1, 4.6), fontsize=11, color=INK, arrowprops=dict(arrowstyle="-", color=SOFT))
    level = s.water; X = np.array([-.7, 16.2]); ax.plot(X, level[0] + (X - level[1]) * level[2], color="#2f7f86", lw=1.6, ls=(0, (6, 3)), zorder=6); ax.text(16.25, level[0] + (16.2 - level[1]) * level[2], f"still water,\n{s.q['water_kg'] / 1000:.1f} t", fontsize=10, color="#2f7f86", va="center")
    y0 = -4.2; X = np.linspace(0, s.tail, 200); half = np.array([max(s.half(x, z) for z in np.linspace(s.floor, s.floor + 1, 8)) if x < s.door else s.half(x, s.deck_z(x) - .02) for x in X]); ax.add_patch(Polygon(list(zip(X, y0 + half)) + list(zip(X[::-1], y0 - half[::-1])), fc="#e9e4d6", ec=INK, lw=2, zorder=1))
    X = np.linspace(s.h0, s.door, 60); hw = np.array([min(s.half(x, z) for z in (s.floor + .05, s.floor + 1.2)) - A.FRAME for x in X]); ax.add_patch(Polygon(list(zip(X, y0 + hw)) + list(zip(X[::-1], y0 - hw[::-1])), fc="#ffffff", ec=SOFT, lw=1, zorder=2))
    trips = [(x, y, l, d) for x, y, l, d in s.pallets(6)]
    for x, y, l, d in trips: ax.add_patch(Rectangle((x, y0 + y), l, d, fc="#d8b27a", ec=INK, lw=1, zorder=3)); ax.add_patch(Rectangle((x, s.floor + .03), l, 1.25, fc="#d8b27a", ec=INK, lw=1, zorder=3))
    for q in (1, -1): ax.add_patch(Circle((s.hip, y0 + q * .45), .22, color=red, zorder=4)); ax.add_patch(Rectangle((s.bay_x[0], y0 + (s.bay_y[0] if q > 0 else -s.bay_y[1])), s.bay_x[1] - s.bay_x[0], s.bay_y[1] - s.bay_y[0], fc="none", ec="#2f7f86", ls="--", lw=1.5, zorder=5))
    d = s.px + .15; ax.plot([d, d + A.SIDE_DOOR[0]], [y0 - s.half(d, s.floor + .7)] * 2, color="#e0a030", lw=7, zorder=5, solid_capstyle="butt"); ax.text(d + .63, y0 - 1.42, "side door", ha="center", va="top", fontsize=11); ax.plot([s.door] * 2, [y0 - 1.05, y0 + 1.05], color=red, lw=5, zorder=5)
    ax.text(s.door + .15, y0 - 1.42, "inner rear door", va="top", fontsize=11, color=INK); ax.text((s.bay_x[0] + s.bay_x[1]) / 2, y0 + 1.36, "wheels fold here, under the floor", ha="center", fontsize=11, color="#2f7f86"); ax.text(12.6, y0, "rear loading deck", ha="center", va="center", fontsize=11, color=SOFT); ax.text(13.4, 3.5, "lifting cover", ha="center", fontsize=11, color=INK)
    ax.text(-.7, 5.05, "Inside the 17-tonne study", fontsize=22, weight="bold", color=INK, va="center"); ax.text(4.9, 5.03, "Six Euro pallets shown. People are 1.8 m tall. All sizes are estimates.", fontsize=12.5, color=SOFT, va="center"); ax.text(-.7, -2.3, "From above", fontsize=14, weight="bold", color=INK); ax.text(-.7, -6.35, "Numbers 1 to 10 are the watertight spaces. Yellow spaces are half filled with foam. Space 7 holds the main wheels. Dashed circles show the wheels down.", fontsize=11.5, color=SOFT)
    fig.savefig(out, dpi=100, facecolor=PAPER); plt.close(fig)


if __name__ == "__main__":
    s = A.current("long"); import json
    f = A.ROOT / "analysis/AP-024_long-wing/results/layout.json"; r = json.load(open(f))["long"]["intact"]["at the takeoff limit on water"]; s.water = (r["draft_at_step_m"], s.step, math.tan(math.radians(r["nose_up_deg"])))
    inside(s, HERE / "inside.png")
    if "--inside" not in sys.argv: three_view(s, HERE / "three_view.png")
