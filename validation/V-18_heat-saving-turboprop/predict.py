"""V-18: predict the engines of NASA's Small Engine Component Technology study (Textron Lycoming, NTRS 19910014891) before opening their fuel figures.

    python3 validation/V-18_heat-saving-turboprop/predict.py       under a minute; writes prediction.json

Inputs are the report's own cycle and component tables. Fuel use was masked while they were read, except the three savings of level 1 and the
final aircraft's trip fuel, which slipped through. Power per unit of air was seen, so it is a check on the model and not a blind result.
"""
import json, pathlib
from cycle import engine
HERE = pathlib.Path(__file__).resolve().parent; F = lambda f: (f + 459.67) / 1.8
TO = dict(t0=288.15); CR = dict(t0=F(23), ram=1.099, inlet=.995)        # 238 kt at 10,000 ft
out = {}
def add(k, r, seen_hp): out[k] = dict(sfc_kg_kwh=round(r["sfc"], 4), sfc_lb_hp_h=round(r["sfc"] * 1.64399, 4), hp_per_lb_s=round(r["kw_per_kg_s"] / .7457 * .45359, 1), report_hp_per_lb_s=seen_hp)
# reference engine without exchanger, table 4 and 5
add("reference, takeoff", engine(13.25, F(2240), .839, .866, .880, **TO), round(957.5 / 5.74, 1))
add("reference, takeoff installed", engine(12.31, F(2240), .839, .860, .887, **{**TO, "bleed": .030, "exit_p": 1.044}), round(847.3 / 5.49, 1))
add("reference, cruise installed", engine(11.82, F(2100), .840, .860, .888, **{**CR, "bleed": .040}), round(624.8 / 4.15, 1))
# optimum cycles at the cruise point, by technology level and exchanger effectiveness. 7% total pressure loss, 1/2% inlet loss, customer bleed 10 lb/min
one = lambda v, r: (v, r, 0, 0)
LEVELS = {"1 today's parts": ([6.81, 6.02, 4.99], 2100, .840, .860, .888, one(.0416, .0313), [(141, 4.38), (138, 4.50), (131, 4.74)]),
          "2 better airflow": ([7.70, 6.56, 5.47], 2100, .855, .880, .904, one(.0416, .0313), [(159, 3.89), (155, 3.99), (148, 4.18)]),
          "3 better cooling, hotter": ([9.11, 8.01, 6.44], 2500, .855, .880, .904, one(.055, .040), [(204, 3.03), (201, 3.09), (192, 3.23)]),      # cooling air est
          "5 or uncooled ceramic": ([9.05, 7.58, 5.78], 2500, .855, .885, .904, one(.01, .01), [(225, 2.75), (219, 2.83), (203, 3.06)])}
for lv, (prs, t4, c, g, p, cool, hp) in LEVELS.items():
    for pr, e, (h, wa) in zip(prs, (.7, .8, .9), hp): add(f"level {lv}, {e:.0%}", engine(pr, F(t4), c, g, p, eff=e, air_loss=.02, gas_loss=.05, cool=cool, bleed=10 / 60 / wa, **CR), h)
add("final engine, takeoff", engine(8.93, F(2640), .896, .899, .917, eff=.8, air_loss=.02, gas_loss=.052, burner=.04, cool=one(.01, .01), exit_p=1.03, **TO), round(949 / 3.76, 1))
add("final engine, cruise installed", engine(8.0, F(2500), .894, .899, .919, eff=.8, air_loss=.02, gas_loss=.05, burner=.04, cool=one(.01, .01), bleed=.060, exit_p=1.05, **CR), round(625 / 2.77, 1))
json.dump(dict(pass_mark="fuel per unit of power: average size of error 4% or less, none over 8%. Saving against the reference engine at cruise: within 3 percentage points on average, unseen levels only (3, 5, final)", saved_before_opening=True, points=out), open(HERE / "prediction.json", "w"), indent=1)
for k, v in out.items(): print(f'{k:38s} {v["sfc_lb_hp_h"]:.3f} lb/hp-h   power {v["hp_per_lb_s"]:6.1f} against {v["report_hp_per_lb_s"]}')
