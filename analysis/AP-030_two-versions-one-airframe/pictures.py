"""AP-030: three pictures. The versions beside each other, the balance chart, and the paths of broken parts seen from above.

    source tools/setup/activate.sh
    python analysis/AP-030_two-versions-one-airframe/pictures.py       about 1 min; writes results/versions.png, balance.png and zones.png

Our own colours and lines. Nothing here copies the television aircraft. No Blender.
"""
import json, math, sys
import weigh as W
import numpy as np
A, V, HERE = W.A, W.V, W.HERE
P = W.load("large_pictures", "models/large/pictures.py")       # the drawing routines of models/large
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
INK, SOFT, PAPER = P.INK, P.SOFT, P.PAPER; ICE = (.56, .72, .80); plain = P.colour; NAMES = dict(K1="K1  Kerosene", F2="F2  Hydrogen fuel cells", H1="H1  Hydrogen turboprops"); COL = dict(K1="#2a78d6", F2="#1baf7a", H1="#eb6834")


def colour(name, p, s):
    c = plain(name, p, s)
    if name == "pod": c[:] = ICE; band = (p[:, 0] > s.pod.x0) & (p[:, 0] < s.pod.x0 + .12) | (p[:, 0] > s.pod.x1 - .12) & (p[:, 0] < s.pod.x1); c[band] = P.DARK
    elif name.startswith("pylon"): c[:] = P.METAL
    elif name.startswith("radiator"): c[:] = P.SAND
    return c


def versions(out):
    P.colour = colour; fig = plt.figure(figsize=(17, 11.6), facecolor=PAPER); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 68); ax.set_ylim(0, 46.4); ax.set_aspect("equal"); ax.axis("off"); ppm = 30
    ax.text(1.5, 44.4, "One airframe, kerosene or hydrogen", fontsize=24, weight="bold", color=INK, va="center"); ax.text(1.5, 42.6, "17-tonne study at one scale. Hull, wing, tail, floats and wheels are the same in all three. Cargo is for 650 nautical miles each way, at the most likely weight. Not a design to build.", fontsize=12.5, color=SOFT, va="center")
    say = dict(K1="Fuel in the wing: 3,844 kg\nCargo about 2,110 kg", F2="Tank above the wing: 821 kg of hydrogen, weighing 637 kg empty\nFuel cells and motors in the nacelles, radiators below them\nCargo about 3,820 kg if every breakthrough part arrives. Balances", H1="Fatter tank, set back behind the turbines: 1,431 kg of hydrogen\nCargo about 2,810 kg. Does not balance as drawn:\nits engines would have to sit 1.2 m further forward")
    for i, code in enumerate(("K1", "F2", "H1")):
        s = A.current(version=W.CODES[code], shared=True); B = A.build(s, 0, "down", False); base = 29.6 - 13.4 * i
        for view, cx in (("side", 24.2), ("front", 47.2)):
            img, (u0, u1, w0, w1) = P.shade(B, s, view, ppm); dy = base - s.ground; ax.imshow(img, extent=(cx + u0, cx + u1, dy + w0, dy + w1), zorder=3, interpolation="lanczos")
        ax.plot([1.2, 66.8], [base, base], color="#cfc8b8", lw=1, zorder=1); P.person(ax, 24.2 - 17.9, base); ax.text(1.5, base + 11.2, NAMES[code], fontsize=16, weight="bold", color=INK, va="center"); ax.text(17.2, base + 11.75, say[code], fontsize=11, color=INK, va="top", linespacing=1.4)
    ax.text(6.3, 31.7, "1.8 m", fontsize=9.5, color="#d2553a", ha="center"); fig.savefig(out, dpi=110, facecolor=PAPER); plt.close(fig)


def balance(out):
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 11}); R = json.load(open(HERE / "results/balance.json"))["shared"]; f, axes = plt.subplots(1, 3, figsize=(15, 6.6), dpi=130, sharey=True, facecolor="#fcfcfb")
    for a, code in zip(axes, ("K1", "F2", "H1")):
        rows = R[code]["rows"]; guide = min(r["guide_pct"] for r in rows); a.set_facecolor("#fcfcfb"); a.axvspan(0, W.FRONT, color="#eceae4", lw=0); a.axvspan(guide, 60, color="#eceae4", lw=0); a.axvline(W.FRONT, color=SOFT, lw=1); a.axvline(guide, color=SOFT, lw=1)
        for y, t in ((17000, "runway takeoff 17,000 kg"), (W.WATER_LAND, "water landing 15,100"), (W.WATER, "water takeoff 14,400")): a.axhline(y, color="#b9b5aa", lw=1, ls=(0, (4, 3)), zorder=1); a.text(59.5, y + 50, t, ha="right", fontsize=8.6, color=SOFT)
        for w, eq, al in (("planning", "further back", .28), ("planning", "forward", .28), ("likely", "further back", .5), ("likely", "forward", 1.)):
            q = {r["loading"]: r for r in rows if r["weight"] == w and r["equipment"] == eq}
            for load in ("no cargo", "half cargo", "cargo"):
                pts = [q[f"{t} tank, {load}"] for t in ("empty", "half", "full")]; a.plot([p["pct"] for p in pts], [p["kg"] for p in pts], color=COL[code], alpha=al, lw=2 if al == 1 else 1.3, zorder=3)
                if al == 1: a.scatter([p["pct"] for p in pts], [p["kg"] for p in pts], s=[70, 70, 70], c=["#fcfcfb", "#fcfcfb", COL[code]], edgecolors=COL[code], linewidths=1.8, zorder=4); a.text(pts[2]["pct"] + 1.1, pts[2]["kg"], load, fontsize=9, color=INK, va="center", zorder=5)
            p = q["parked with full tank, nobody aboard"]; a.scatter([p["pct"]], [p["kg"]], marker="D", s=30, color=COL[code], alpha=al, zorder=4)
        a.set_title(NAMES[code], loc="left", fontsize=13, weight="bold", color=INK, pad=10); a.set(xlim=(5, 60), ylim=(10300, 17500), xlabel="Balance point, % of the wing's average chord"); a.text(W.FRONT - .5, 10420, "too far\nforward", ha="right", fontsize=8.8, color=SOFT); a.text(guide + .6, 10420, "behind the 15° ground guide", fontsize=8.8, color=SOFT)
        a.grid(color="#ecebe6", lw=.7); a.set_axisbelow(True); a.tick_params(colors=SOFT, length=0); a.xaxis.label.set_color(SOFT)
        for k in ("top", "right", "left"): a.spines[k].set_visible(False)
        a.spines["bottom"].set_color("#cccccc")
    axes[0].set_ylabel("Weight, kg", color=SOFT); f.suptitle("With the wing 0.20 m further back, kerosene and fuel cells both balance. Hydrogen turboprops do not", x=.035, ha="left", fontsize=15, weight="bold", color=INK)
    f.text(.035, .012, "Each line runs from an empty tank (open circle) through half to full (filled circle). Diamonds: parked with a full tank and nobody aboard. Strong lines: most likely weight, equipment placed forward.\nFaint lines: planning weight, or equipment further back. Calculated, not weighed.", fontsize=9.3, color=SOFT, linespacing=1.5); f.tight_layout(rect=(.015, .07, 1, .96)); f.savefig(out, facecolor="#fcfcfb"); plt.close(f)


def zones(out):
    f, axes = plt.subplots(1, 2, figsize=(14, 7.6), dpi=120, facecolor=PAPER)
    for a, code in zip(axes, ("F2", "H1")):
        s = A.current(version=W.CODES[code]); p = s.pod; a.set_facecolor(PAPER); a.set_aspect("equal"); a.axis("off"); a.set(xlim=(-7.6, 7.6), ylim=(22.6, -1.0)); xs = np.linspace(0, s.tail, 200); h = np.array([max(s.half(x, z) for z in np.linspace(.3, 3.6, 30)) for x in xs]); a.add_patch(Polygon(np.r_[np.c_[h, xs], np.c_[-h[::-1], xs[::-1]]], fc="#e9e4d6", ec=INK, lw=1.3, zorder=1))
        y = np.linspace(-7.5, 7.5, 60); c = np.asarray(s.chord(y), float); a.add_patch(Polygon(np.r_[np.c_[y, s.wx - .25 * c], np.c_[y[::-1], (s.wx + .75 * c)[::-1]]], fc="#fbfaf6", ec=INK, lw=1.1, zorder=2))
        for q in (1, -1): a.add_patch(Polygon([(q * s.by + dx, x) for dx, x in ((-.36, s.px + .1), (-s.nac_r, s.px + 1.1), (-s.nac_r, 9.5), (-.5, 11.6), (-.2, 20.6), (.2, 20.6), (.5, 11.6), (s.nac_r, 9.5), (s.nac_r, s.px + 1.1), (.36, s.px + .1))], fc="#efece2", ec=INK, lw=1.1, zorder=3)); a.plot([q * s.by - s.pd / 2, q * s.by + s.pd / 2], [s.px] * 2, color=INK, lw=3, zorder=4)
        X = np.linspace(p.nose, p.tail, 200); R = p.radius(X); a.add_patch(Polygon(np.r_[np.c_[R, X], np.c_[-R[::-1], X[::-1]]], fc="#dcebf1", ec=INK, lw=1.2, zorder=5)); t = V.capsule(p.x0, p.L, p.r, p.z, 80, 2); a.add_patch(Polygon(np.r_[t[::2, 1::-1][:, :2], t[1::2, 1::-1][::-1][:, :2]], fc="#8fb8c9", ec=INK, lw=1.2, zorder=6)); a.text(0, p.x, "hydrogen\ntank", ha="center", va="center", fontsize=11, color=INK, zorder=9)
        for n, z in V.zones(s, W.CODES[code]).items():
            if not n.endswith("right"): continue
            red = n.startswith("propeller"); col = "#b8860b" if red else "#d2553a"
            if n.startswith("compressor"): continue
            for ang, al in ((15., .13), (5., .30)):
                for q in (1, -1): e = np.array([-7.5 * q, q * s.by]); d = abs(e - q * s.by) * math.tan(math.radians(ang)); a.add_patch(Polygon([(e[0], z[2] - d[0]), (e[1], z[2]), (e[1], z[3]), (e[0], z[3] + d[0])], fc=col, ec="none", alpha=al if q == 1 else al * .8, zorder=7))
        for q in (1, -1): a.plot([q * .45], [s.hip], "o", ms=10, color="#d2553a", zorder=8)
        a.text(1.4, s.hip, "pilots", va="center", fontsize=10.5, color=INK); a.text(-7.5, -.55, NAMES[code], fontsize=14, weight="bold", color=INK); a.text(7.5, s.px - .75, "propeller", ha="right", fontsize=10, color="#7a5a07")
        if code == "H1": a.text(7.5, 9.35, "turbines", ha="right", fontsize=10, color="#a33a22")
        a.text(-7.5, 21.6, "The tank starts just behind the wider zone." if code == "F2" else "The tank starts behind the narrow turbine zone.\nThe wide one, for small pieces, still crosses it.", fontsize=11, color=INK, va="center")
    f.suptitle("Where broken blades and turbine discs could fly, seen from above", x=.03, ha="left", fontsize=17, weight="bold", color=INK); f.text(.03, .925, "Dark: 5° each side, for blades and the larger disc pieces. Light: 15°, for small turbine pieces and our wider check on blades. From the FAA's guidance AC 25.905-1 and AC 20-128A.", fontsize=10.5, color=SOFT); f.subplots_adjust(.01, .01, .99, .91, .02); f.savefig(out, facecolor=PAPER); plt.close(f)


if __name__ == "__main__":
    for n, g in (("zones", zones), ("balance", balance), ("versions", versions)):
        if len(sys.argv) < 2 or n in sys.argv[1:]: g(HERE / f"results/{n}.png"); print(n)
