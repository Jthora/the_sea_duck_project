# T01: Savoia S-55-X hull in the towing tank

**Question:** can a tool predict the water drag and trimming moment of a real stepped flying-boat hull? The S-55-X had two hulls and carried its tail on booms, so it is the closest tested relative of a Sea Duck. One hull was towed alone, at 1/5.25 of full size.

## Use these files

| File | What it gives |
|---|---|
| `inputs/offsets_in.csv`, `offsets_m.csv` | Hull shape at 23 stations. Heights are measured down from the base line |
| `inputs/conditions.csv` | Sizes, step, moment centre, water weight and signs |
| `inputs/runs_fixed_trim.csv` | 259 runs: trim angle (nose-up tilt), load on the water and speed |

Predict `resistance_lb` and `moment_lbft` for each run. For the free-to-pitch run, predict resistance and trim angle at every 2 ft/s from 2 to 48 ft/s, using the load rule in `conditions.csv`.

**Held back:** every run at 3 and 9 degrees of trim (34%), and the whole free-to-pitch run.

**Suggested first tools:** the planing formulas for the fast runs, then OpenFOAM for a few. Suggested pass mark: typical drag error within 10%. This is our own target.

## Source

NACA Technical Note 635, J. M. Allison, February 1938: [NASA record](https://ntrs.nasa.gov/citations/19930081474). NASA marks it public, with public use permitted (checked 2026-12-29).

Shape: PDF pages 13 to 15. Conditions: pages 5 to 7. Results: graphs on pages 16 to 25 and 28. **The summary, pages 6 to 9 and the graphs give away answers.**

Fingerprint of the PDF (SHA-256): `9fcfd62ca172318d70983ad8c005f0d43e0025d71036efeee20c1846ec86cf02`

## How far to trust the numbers

- The 135 offset values match a separate earlier typing in `data/hull-offsets.csv`. The step depth and keel angles worked out from them match the printed ones.
- The results exist only as graphs. We read each symbol by eye and drew the readings back over the page as a check. Estimated reading error: 0.1 ft/s, 0.1 lb of drag and 1 lb ft of moment.
- Speeds read separately from the drag and moment graphs agree within 0.18 ft/s in the practice half, except for run R025.

| Doubtful | Why |
|---|---|
| R025 | The two graphs show speeds 1.1 ft/s apart |
| R074, R075, R141, R188, R199, R228 | No moment symbol could be seen |
| R211 | Moment only, no drag symbol |
| 5 and 7 degrees below 8 ft/s | Crowded moment symbols, perhaps 2 lb ft off |
| 5 degrees, 100 lb, about 14 ft/s | One extra moment symbol without a partner, left out |

The report does not give the water temperature or say whether air drag was removed. Try a range for both. Station "0" is printed twice; the second is the half station.

A match shows that a tool works for one narrow hull in calm water at this size. It says nothing about two hulls side by side, spray height, waves or landing.
