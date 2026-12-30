"""V-05: draws comparison.png from the frozen predictions and both result files. Run after compare.py has been used on both halves."""
import csv, pathlib
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from compare_data import load_all
rows = load_all(); web = [r for r in rows if r["seen"] in ("web", "none", "flange")]; up = [r for r in rows if r not in web]
key = lambda r: r["fe"]; order = sorted(web, key=key) + [None] + sorted(up, key=key)
INK, MUTED, GRID, A, B = "#0b0b0b", "#52514e", "#e1e0d9", "#257de0", "#f47230"
fig, ax = plt.subplots(figsize=(8, 9), facecolor="#fcfcfb"); ax.set_facecolor("#fcfcfb"); lab = []
ax.axvspan(-10, 10, color="#f0efec", zorder=0); ax.axvline(0, color=MUTED, lw=1, zorder=1)
for i, r in enumerate(order):
    y = -i
    if r is None: continue
    ax.plot([r["hand"], r["fe"]], [y, y], color=GRID, lw=2, zorder=1)
    ax.scatter(r["hand"], y, s=70, color=B, marker="s", edgecolor="#fcfcfb", linewidth=1.5, zorder=3, label="NACA hand formulas (partly fitted to these beams)" if i == 0 else None)
    ax.scatter(r["fe"], y, s=80, color=A, marker="o", edgecolor="#fcfcfb", linewidth=1.5, zorder=4, label="CalculiX (blind)" if i == 0 else None); lab.append((y, r["beam"] + (" *" if r["part"] == "held-back" else "")))
ax.set_yticks([y for y, _ in lab]); ax.set_yticklabels([n for _, n in lab], fontsize=8, color=MUTED); ax.tick_params(length=0, labelcolor=MUTED)
ax.text(74, .9, "The web failed first (or nothing, or a flange)", ha="right", fontsize=10, color=INK, weight="bold"); ax.text(74, -len(web), "An upright failed first", ha="right", va="center", fontsize=10, color=INK, weight="bold")
ax.set_ylim(-len(order) + .3, 1.8); ax.set_xlim(-35, 75); ax.set_xticks(range(-30, 71, 10)); ax.set_xticklabels([f"{x:+d}%" if x else "0" for x in range(-30, 71, 10)]); ax.grid(axis="x", color=GRID, lw=.8); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_visible(False)
ax.set_xlabel("Predicted load compared with measured load. The grey band is our 10% target.\n* held-back beam", color=MUTED, fontsize=9)
ax.set_title("Our simulation misses beams whose uprights fail", loc="left", color=INK, fontsize=13, pad=34); ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, frameon=False, fontsize=9, labelcolor=INK)
fig.tight_layout(); fig.savefig(pathlib.Path(__file__).with_name("comparison.png"), dpi=120, facecolor=fig.get_facecolor())
