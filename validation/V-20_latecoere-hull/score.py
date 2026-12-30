"""V-20: compare the sealed prediction with NACA TN 836, figure 8 (best nose angle). Writes result.json and comparison.png.

    source tools/setup/activate.sh && python validation/V-20_latecoere-hull/score.py

Curve points are pixels read by eye from a 300 dpi crop of the figure (150 to 163 px = speed coefficient 1; 9.9 px = 0.001 of drag coefficient).
Estimated reading error: 0.001 in drag coefficient, 0.03 in speed coefficient.
"""
import json, math, sys
sys.dont_write_bytecode = True
import numpy as np, pathlib
HERE = pathlib.Path(__file__).resolve().parent; P = json.load(open(HERE / "prediction.json"))
PIX = {.1: [[(642,1225),(740,1217),(850,1190),(950,1157),(1050,1106),(1140,1040)]],
       .2: [[(460,1127),(550,1105),(650,1071),(750,1049),(850,1019),(960,982),(1060,945),(1110,918),(1200,866),(1275,815)]],
       .3: [[(307,1180),(360,1110),(410,1020),(460,952),(515,903)], [(475,963),(540,934),(600,925),(700,921),(800,914),(900,895),(990,860),(1060,815),(1120,771),(1175,722)]],
       .4: [[(307,1073),(360,1010),(410,935),(455,830),(500,750),(565,672)], [(535,722),(565,715),(610,725),(700,750),(800,767),(850,763),(900,740),(930,724)]],
       .5: [[(343,940),(405,825),(455,640),(500,520),(530,470),(565,462)], [(545,498),(580,487),(640,508),(720,550),(800,581)]],
       .6: [[(355,815),(410,690),(455,520),(500,340),(550,235),(615,158)], [(567,274),(610,249),(655,263)]]}      # two pieces where the best angle jumps


def point(x, y):
    zero, top = 1523 - .0129 * (x - 163), 133 - .0089 * (x - 150); left = 150 + (y - 133) * 13 / 1390
    return 1 + (x - left) / 247.6, .14 * (zero - y) / (zero - top)


CURVES = {c: [np.array([point(*q) for q in piece]) for piece in pieces] for c, pieces in PIX.items()}


def one(c, cv):
    """Measured drag coefficient on a load curve; the lower piece where two overlap."""
    v = [np.interp(cv, p[:, 0], p[:, 1]) for p in CURVES[c] if p[0, 0] - .03 <= cv <= p[-1, 0] + .03]
    return min(v) if v else None


def measured(cd, cv):
    lo, hi = max((c for c in CURVES if c <= cd), default=None), min((c for c in CURVES if c >= cd), default=None)
    if lo is None or hi is None: return None
    a, b = one(lo, cv), one(hi, cv)
    return None if a is None or b is None else a if lo == hi else a + (b - a) * (cd - lo) / (hi - lo)


rms = lambda e: round(float(np.sqrt(np.mean(np.square(e)))), 1)


def main():
    rows = []
    for r in P["design_line"]:
        m = measured(r["cd"], r["cv"])
        if m: rows.append(dict(cv=r["cv"], cd=r["cd"], predicted_CR=r["CR"], measured_CR=round(float(m), 4), error_pct=round(100 * (r["CR"] / m - 1), 1), s40_error_pct=round(100 * (r["s40_only"] * r["cd"] / m - 1), 1), formulas_error_pct=r["formulas_only"] and round(100 * (r["formulas_only"] * r["cd"] / m - 1), 1)))
    for r in rows: print(r)
    pick = lambda a, b, k="error_pct": [r[k] for r in rows if a <= r["cv"] <= b and r[k] is not None]
    fixed = [dict(cd=r["cd"], cv=r["cv"], predicted_CR=r["CR"], measured_CR=round(float(m), 4), error_pct=round(100 * (r["CR"] / m - 1), 1)) for r in P["fixed_loads"] if (m := measured(r["cd"], r["cv"])) and r["cd"] in CURVES]
    # Light loads have no best-angle curve. Lowest drag at the tested angles, read from figure 5 (4, 6 and 8 degrees); the 10 degree test stops at speed coefficient 4.3.
    light = {5.0: .055, 5.25: .055}; extra = [dict(cv=r["cv"], cd=r["cd"], predicted_CR=r["CR"], lowest_tested_CR=light[r["cv"]], error_pct=round(100 * (r["CR"] / light[r["cv"]] - 1), 1)) for r in P["design_line"] if r["cv"] in light]
    hump, fast = pick(2, 3.5), pick(4.5, 5.25)
    res = dict(hump=dict(speeds=len(hump), typical_error_pct=rms(hump), worst_pct=max(hump, key=abs), mark_pct=15, passed=rms(hump) <= 15),
               near_takeoff=dict(speeds=len(fast), of=4, typical_error_pct=rms(fast), worst_pct=max(fast, key=abs), mark_pct=25, passed=rms(fast) <= 25, with_light_load_readings=dict(typical_error_pct=rms(fast + [e["error_pct"] for e in extra]), rows=extra)),
               others=dict(s40_only=dict(hump=rms(pick(2, 3.5, "s40_error_pct")), near_takeoff=rms(pick(4.5, 5.25, "s40_error_pct"))), formulas_only=dict(hump=rms(pick(2, 3.5, "formulas_error_pct")), near_takeoff=rms(pick(4.5, 5.25, "formulas_error_pct")))),
               fixed_loads=dict(hump_2_to_3_5=rms([f["error_pct"] for f in fixed if 2 <= f["cv"] <= 3.5]), over_3_5=rms([f["error_pct"] for f in fixed if f["cv"] > 3.5]), at_5_and_over=[f for f in fixed if f["cv"] >= 5], rows=fixed), rows=rows)
    (HERE / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n"); print(json.dumps({k: v for k, v in res.items() if k != "rows"} | {"fixed_loads": {k: v for k, v in res["fixed_loads"].items() if k != "rows"}}, indent=1, default=float))
    for f in fixed: print(f)
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 4.8)); L = P["design_line"]; x = [r["cv"] for r in L if r["cv"] >= 1.5]
    ax.plot(x, [r["CR"] for r in L if r["cv"] >= 1.5], c="#0B5563", lw=2.2, label="Our sealed prediction")
    ax.plot(x, [r["s40_only"] * r["cd"] for r in L if r["cv"] >= 1.5], c="#8A8A8A", lw=1.2, ls="--", label="S-40 tank data alone")
    f = [r for r in L if r["formulas_only"] and r["cv"] >= 2]; ax.plot([r["cv"] for r in f], [r["formulas_only"] * r["cd"] for r in f], c="#8A8A8A", lw=1.2, ls=":", label="Planing formulas alone")
    ax.plot([r["cv"] for r in rows if r["cv"] >= 1.5], [r["measured_CR"] for r in rows if r["cv"] >= 1.5], "o", c="#E8593B", ms=6, label="Tank, best nose angle"); ax.plot(list(light), list(light.values()), "o", mfc="none", c="#E8593B", ms=6, label="Tank, lowest at 4 to 8 degrees")
    ax.axvspan(2, 3.5, color="#0B5563", alpha=.07, lw=0); ax.axvspan(4.5, 5.25, color="#E8593B", alpha=.07, lw=0); ax.text(2.05, .003, "hump", fontsize=9, color="#444"); ax.text(4.52, .003, "near takeoff", fontsize=9, color="#444")
    ax.set(xlabel="Speed coefficient, speed / √(g × hull width)", ylabel="Drag / weight of a cube of water", ylim=(0, .08), title="Latécoère 521 hull at its design weight"); ax.legend(fontsize=8, ncol=2, frameon=False); ax.grid(alpha=.25); [ax.spines[s].set_visible(False) for s in ("top", "right")]
    fig.tight_layout(); fig.savefig(HERE / "comparison.png", dpi=110)


if __name__ == "__main__": main()
