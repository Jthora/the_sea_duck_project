"""V-21: predict NASA TM X-3552's 6:1 centrifugal compressor at design speed, at four tip gaps, before opening its results.

    python3 validation/V-21_small-compressor/predict.py       seconds; writes prediction.json
"""
import json, pathlib
import meanline as M
HERE = pathlib.Path(__file__).resolve().parent; GAPS = [3.9, 6.4, 8.9, 11.3]       # percent of exit blade height, from the test procedure
keys = ("eff", "pr", "work", "eff_impeller", "poly"); run = lambda c, **k: {a: round(M.stage(M.X3552, gap=c / 100 * M.X3552["b2"], **k)[a], 4) for a in keys}
pts = {str(c): run(c) for c in GAPS}; mean = lambda v: sum(v) / len(v); x, y = GAPS, [100 * p["eff"] for p in pts.values()]; slope = sum((a - mean(x)) * (b - mean(y)) for a, b in zip(x, y)) / sum((a - mean(x)) ** 2 for a in x)
open_case = {n: {a: round(v, 3) for a, v in M.stage(M.CC3, vaned=f).items() if a in keys} for n, f in (("NASA CC3 stage, measured 0.832 and 3.97", True), ("NASA CC3 with vaneless diffuser, measured peak 0.867", False))}
json.dump(dict(saved_before_opening=True, target="NASA TM X-3552, vaned diffuser, 100% equivalent speed: peak overall total-to-total efficiency at each gap, and pressure ratio at that peak",
    pass_mark=dict(efficiency_points="within 2 on average and 4 at worst", slope="points of efficiency for each 1% of gap, straight-line fit, within 30%", pressure_ratio="reported beside a mark of 5% on average, not part of the pass"),
    flow_kg_s=M.X3552["m"], points=pts, slope_points_per_percent_gap=round(slope, 3),
    seen_before_sealing=["TM X-3552: geometry, design figures (efficiency goal 0.769, pressure ratio 5.91), measured blade angles and thickness. A search also showed scraps of its text about choke flow and a diffuser mismatch, without efficiencies",
      "TP-1091: a careless search showed that its impeller efficiency would be 0.854 at no gap. It is therefore an open case here, not a blind one", "NASA CC3 results, used openly to choose exit blockage 0.10 and the friction formula. Nothing was adjusted after the first TM X-3552 run"],
    open_check=open_case), open(HERE / "prediction.json", "w"), indent=1)
for c, p in pts.items(): print(c, p)
print("slope", round(slope, 3), open_case)
