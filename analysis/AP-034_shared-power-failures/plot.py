"""AP-034: the chart. Needs matplotlib and results/search.json."""
import json, pathlib
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = pathlib.Path(__file__).resolve().parent; R = json.load(open(H / "results/search.json")); INK, GREY = "#191919", "#666666"; plt.rcParams.update({"font.family": "sans-serif", "font.size": 10.5, "text.color": INK})
rows = [("Two halves, one in each nacelle", "two halves, nothing shared but the tank"), ("Four sections, two in each nacelle", "four sections, two in each nacelle"), ("Three sections, one away from the nacelles", "three sections, one in the hull"), ("Four sections, two away from the nacelles", "four sections, two in separate hull bays")]
f, a = plt.subplots(figsize=(8.4, 3.7), dpi=150); now = 2308
for y, (n, k) in enumerate(reversed(rows)):
    v = R["layouts"][k]["least_installed_kw"]; a.barh(y, v, height=.5, color="#257de0" if v <= now else "#f47230"); a.text(40, y, f"{v:,} kW" + ("" if v <= now else ": more than we carry"), va="center", color="#ffffff" if v <= now else "#0b0b0b", weight="bold")
a.axvline(now, color="#999999", lw=1.2, ls=(0, (4, 3))); a.text(now + 15, 3.45, f"installed in our design: {now:,}", color=GREY, fontsize=9.5); a.set(yticks=range(4), yticklabels=[n for n, _ in reversed(rows)], xlim=(0, 3300), ylim=(-.5, 3.75), xlabel="Fuel cell power needed to climb after any single loss, kW"); a.tick_params(length=0); a.xaxis.label.set_color(GREY); a.tick_params(axis="x", colors=GREY)
for s in ("top", "right", "left"): a.spines[s].set_visible(False)
a.spines["bottom"].set_color("#cccccc"); f.suptitle("Where the fuel cells sit matters more than how many there are", x=.02, ha="left", fontsize=13.5, weight="bold"); f.tight_layout(); f.savefig(H / "results/places.png")
