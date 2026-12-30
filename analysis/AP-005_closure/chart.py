"""Draws results/cargo-range.png from the two result files. Run closure.py for both aircraft first."""
import json, pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
H = pathlib.Path(__file__).parent / "results"; fig, ax = plt.subplots(figsize=(8.6, 5))
for f, c, n in (("best_candidate", "#0B5563", "Best candidate"), ("concept", "#E8593B", "Concept as drawn")):
    m = json.load(open(H / f"{f}.json"))["details"]["missions"]; x = m["distances_nm"]; y = m["best estimate"]["cargo_kg"]; ax.plot(x, y, c=c, lw=2)
    if f == "best_candidate": ax.fill_between(x, m["heavy end"]["cargo_kg"], m["light end"]["cargo_kg"], color=c, alpha=.12, lw=0); ax.text(606, 690, "Candidate, light end", color=c, fontsize=9); ax.text(606, -1320, "Candidate, heavy end", color=c, fontsize=9)
    ax.text(x[-1] + 8, y[-1], n, color=c, va="center", fontsize=10)
ax.axhline(0, c="#444", lw=1); ax.plot(600, 1000, "o", c="#222", ms=8); ax.text(610, 1090, "Goal: 1,000 kg over 600 nm", ha="right", fontsize=10)
ax.set(xlabel="Distance with full reserves, nautical miles", ylabel="Cargo at the 8,618 kg limit, kg", xlim=(40, 730), ylim=(-1450, 1900), title="Neither shape reaches the goal"); ax.grid(alpha=.25)
ax.text(60, 40, "Below this line it is too heavy even without cargo", fontsize=8, color="#444")
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(H / "cargo-range.png", dpi=110)
