# Electrical system, warnings and simulated cockpit

*Last edited 2026-12-29 CST.*

This folder holds a first proposal for how the Sea Duck gets, shares and loses electrical power, and what the cockpit should say when something goes wrong. Open `cockpit_replay.html` in a web browser to watch it. Everything is a proposal for an engineer to review, and none of it may be used in flight.

**The aircraft in the replay is a stand-in.** The flight simulator JSBSim supplies a DHC-6 Twin Otter, which has fixed wheels and no hull. The electrical loads, power-saving rules and warnings are ours. The flying qualities and the ending of each water approach tell you nothing about the Sea Duck.

| File | What it holds |
|---|---|
| `electrical_loads.csv` | 60 electrical users, their watts, and how much of each of 12 phases they run |
| `electrical_sizing.py` | Generator and battery sums; writes `electrical_results.json` |
| `one_line_power.svg`, `system_diagram.svg` | Power diagram and system diagram, drawn by `diagrams.py` |
| `wire_estimates.csv` | First wire sizes, also from `diagrams.py` |
| `hazards.csv` | 26 possible failures, their effect and a proposed protection. None is reviewed yet |
| `warning_logic.py` | Rules for the wheels, ramp, hull and power warnings |
| `cockpit_sim.py`, `cockpit_template.html` | Fly four scenarios and write the replay page |
| `buy_adapt_make.csv` | What to buy, adapt or make, with prices where we found any |
| `test_systems.py` | 20 automatic tests |

## Run it

```bash
source tools/setup/activate.sh
python models/systems/electrical_sizing.py
python models/systems/diagrams.py
python models/systems/cockpit_sim.py
python -m unittest discover -s models/systems
```

The sizing script and 17 of the tests need only Python. The other three tests fly the stand-in and are skipped if JSBSim is missing.

## Change a load

Edit its row in `electrical_loads.csv`, then run the commands above again. A duty of 0.25 means the item runs a quarter of that phase. The `evidence` column says whether the watts were measured, came from a data sheet, were scaled from another aircraft or are our estimate. Most are estimates, so replacing one with a supplier's figure is a useful first contribution.

The results and their limits are explained in the [avionics report](../../docs/research/credibility-think-tank/4-avionics.md).
