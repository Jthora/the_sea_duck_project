# Solar and energy models

*Last edited 2026-12-29 CST.*

These scripts estimate what solar cells on the aircraft's upper surfaces are worth in flight, in an emergency and on the ground. All results are estimates for comparing ideas. None may be used to plan a flight or approve a part.

## Run everything

```bash
source tools/setup/activate.sh
python models/energy/run_all.py             # under a minute, 350 MB
python models/energy/run_all.py --no-sun    # a few seconds, plain Python
python models/energy/run_all.py --compare   # also repeats the first-round inputs, about 100 seconds
```

`run_all.py` first checks whether [inputs.json](inputs.json) still matches the weight, load and sunlight files it came from. It then runs each script, joins the answers, shows where the scripts disagree, and works out how much weight is left for fuel. It stops if a script fails. The meaning of the results is in the [integration report](../../docs/research/solar-think-tank/7-integration.md).

| Script | Question | Writes |
|---|---|---|
| [sun.py](sun.py) | How much sunlight lands on the real shape? | `sun_results.csv` |
| [electrical_system.py](electrical_system.py) | How do sun, batteries and generators share the work? | `electrical_system_results.json`, `wiring-diagram.svg` |
| [breakthrough.py](breakthrough.py) | What if solar, batteries, engines and airframes all leap forward? Run it separately from `run_all.py` | `breakthrough_results.csv` |
| [range.py](range.py) | What is gained at 90 to 160 knots? | `range_results.csv` |
| [random_draws.py](random_draws.py) | How likely is each range result? Run it separately | Prints only |
| [emergency.py](emergency.py) | What helps after a failure? | `emergency_results.csv` |
| [ground_power.py](ground_power.py) | What can a parked aircraft run? | `ground_results.csv` |

The skin and structure sums sit inside [their report](../../docs/research/solar-think-tank/2-skin-and-structure.md), and `run_all.py` runs them from there.

## Change an input

Edit `inputs.json` and run `run_all.py` again. Each entry has a value, a source and a status. "Low" and "high" are the ends of the range, and each script decides which end is bad for solar. A `before` entry keeps the first-round value for `--compare`.

`empty_mass_kg` has a range under another name, because `range.py` would otherwise pair its worst case with the lightest aircraft. Try the ends with `python3 models/energy/range.py --empty 6230 --out FILE`. At 8,230 kg the aircraft is over its limit before any fuel, so the range results mean nothing there.

## Known faults

The [skeptic's report](../../docs/research/solar-think-tank/8-skeptic.md) lists eight faults with their size. The scripts still contain them, and the [summary](../../docs/research/solar-think-tank/README.md) corrects the main results by hand. Others we know of:

- `range.py` uses the turboprop's fuel use at high power. The weight study estimates about 20% more in cruise, so its turboprop ranges are too long.
- `wiring-diagram.svg` was drawn for 34 m² of panels and says so in its text, which is fixed in the script. `run_all.py` leaves the drawing alone. Its full-size figures are too large for today's 27 m².
- One line in `ground_results.csv` is labelled "22 and 55 m2" but now uses 15.4 and 53.7.
- `range.py` prices every panel at $10 a watt. The high case now means gallium arsenide, which the skin report puts near $84 a watt, so ignore its high-case costs.
- `ground_power.py` credits all sunlight in flight to the generator. The full panel area can make slightly more than the daytime load, so its flight cost is a little too kind to large panels.
- The scripts use four different guesses for panel drag. `run_all.py` shows the effect of each.
- Sunlight figures from NASA POWER are stored inside `sun.py` and `ground_power.py`. They are logged as SRC-005. Check the terms before committing.
