"""V-18: compare the sealed prediction with the report's fuel figures, typed in after the prediction was committed (86bf342).

    python3 validation/V-18_heat-saving-turboprop/score.py
"""
import hashlib, json, pathlib
from cycle import engine
HERE = pathlib.Path(__file__).resolve().parent
P = json.load(open(HERE / "prediction.json"))["points"]
REPORT = dict(zip(P, [.466, .495, .469, .396, .371, .341, .362, .343, .318, .346, .328, .306, .326, .305, .279, .303, .301]))      # lb/hp-h, NASA CR-175077 tables 4 and 10 and section 4.1
sealed = [l.split() for l in open(HERE / "prediction.sha256")]; ok = all(hashlib.sha256((HERE.parents[1] / n).read_bytes()).hexdigest() == s for s, n in sealed); print("sealed files unchanged:", ok)
rows = {k: dict(predicted=P[k]["sfc_lb_hp_h"], report=v, miss_pct=round(100 * (P[k]["sfc_lb_hp_h"] / v - 1), 1), power_miss_pct=round(100 * (P[k]["hp_per_lb_s"] / P[k]["report_hp_per_lb_s"] - 1), 1)) for k, v in REPORT.items()}
for k, r in rows.items(): print(f'{k:38s} {r["predicted"]:.3f} against {r["report"]:.3f}  {r["miss_pct"]:+.1f}%   power {r["power_miss_pct"]:+.1f}%')
e = [abs(r["miss_pct"]) for r in rows.values()]; ref = "reference, cruise installed"; new = [k for k in rows if k.startswith(("level 3", "level 5", "final engine, cruise"))]
s = [100 * ((1 - P[k]["sfc_lb_hp_h"] / P[ref]["sfc_lb_hp_h"]) - (1 - REPORT[k] / REPORT[ref])) for k in new]; ms = sum(abs(x) for x in s) / len(s)
mean = sum(e) / len(e); passed = mean <= 4 and max(e) <= 8 and ms <= 3; print(f"average size of error {mean:.1f}%, worst {max(e):.1f}%, savings off by {ms:.1f} points: {'PASS' if passed else 'MISS'}")
# not blind, and not a pass mark: a recuperated engine in production. Pressure ratio, temperature and part qualities are recalled or estimated
m = engine(9.9, 1436, .89, .89, .90, eff=.90, air_loss=.02, gas_loss=.03, exit_p=1.02, cool=(.03, .02, 0, 0), bleed=0.); el = 3600 / m["sfc"] / 42800 * .95
mercury = dict(efficiency_pct=round(100 * el, 1), maker_pct=38.5, power_kw=round(m["kw_per_kg_s"] * 17.4 * .95), maker_kw=4600, exhaust_c=round(m["t5"] - .9 * (m["t5"] - m["t3"]) * .95 - 273), maker_exhaust_c=366); print("Mercury 50, not blind:", mercury)
json.dump(dict(passed=passed, mean_pct=round(mean, 2), worst_pct=max(e), saving_points=round(ms, 2), sealed_ok=ok, rows=rows, mercury_50_not_blind=mercury), open(HERE / "result.json", "w"), indent=1)
