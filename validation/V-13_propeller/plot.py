"""Draw comparison.png from comparison.csv.        python validation/V-13_propeller/plot.py"""
import csv
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import method as M
INK, SOFT, GRID = "#0b0b0b", "#52514e", "#e1e0d9"
GROUPS = [("scored", "Climb-like: decides pass or miss", "#2a78d6", "o"), ("slow", "Slow, like a takeoff run", "#1baf7a", "s"), ("loaded harder", "Loaded harder than ours", "#eda100", "^")]
rows = list(csv.DictReader(open(M.HERE / "comparison.csv")))
fig, ax = plt.subplots(figsize=(8, 4.6), dpi=150, facecolor="#fcfcfb"); ax.set_facecolor("#fcfcfb")
ax.axhspan(-5, 5, color="#f0efec", zorder=0); ax.axhline(0, color="#c3c2b7", lw=1)
for g, name, c, m in GROUPS:
    p = [(float(r["CP_per_blade_area"]), float(r["error_pct"])) for r in rows if r["group"] == g]; ax.scatter(*zip(*p), s=58, color=c, marker=m, edgecolor="#fcfcfb", linewidth=1.2, label=name, zorder=3)
ax.text(.1085, 0, "within 5%", color=SOFT, fontsize=9, ha="right", va="bottom"); ax.set_xlim(.015, .11); ax.set_ylim(-12, 16)
ax.set_xlabel("Power carried by each unit of blade width (CP / blades / 0.81)", color=SOFT); ax.set_ylabel("Predicted thrust minus measured, %", color=SOFT)
ax.set_title("Good in the climb, too hopeful when the blades are overloaded", loc="left", color=INK, fontsize=12, fontweight="bold")
ax.grid(color=GRID, lw=.6); ax.set_axisbelow(True); ax.tick_params(colors=SOFT, length=0); [s.set_visible(False) for s in ax.spines.values()]
ax.legend(frameon=False, loc="upper left", labelcolor=INK, fontsize=9); fig.tight_layout(); fig.savefig(M.HERE / "comparison.png", facecolor=fig.get_facecolor())
