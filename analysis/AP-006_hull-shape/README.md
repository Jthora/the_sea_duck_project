# AP-006: a hull drawn from the inside out

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

1. **Claim.** A hull 2.1 m wide with a low loading deck at the stern holds the crew, three Euro pallets or six stretchers, and the folded wheels, with at least 300 kg less hull and 0.3 m² less drag area than the concept. **Supported by calculation only.** The drag part rests on a fit used outside its tested range.
2. **Decision.** Which hull goes into the next whole-aircraft study. If this is wrong, the aircraft is redrawn around a saving that is not there.
3. **Requirement.** GOAL-4, AC-5, AC-6, AC-14, problems P1 to P3.
4. **Design.** Stations in [inputs/](inputs/). The project has no commit yet.
5. **Method.** A search changes 11 sizes of a hull until the skin and drag are least and every gap in `place()` is zero or more. It weighs 1 m² of drag area as 500 kg and 1 m² of skin as 11 kg.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Least planing width × forebody length² | 106 | m³ | NACA hull family scaled to our weight, [TN 1686](https://ntrs.nasa.gov/citations/19930082323) Fig. 1, [TN 1570](https://ntrs.nasa.gov/citations/19930082382) | |
   | Least planing width × (bow to sternpost)² | 322 | m³ | same | |
   | Extra hull drag | 0.277 × frontal area / slimness | m² | fitted to TN 1686 Fig. 6, read by eye | 0.29 to 0.31 fits better |
   | Hull parts | PBY-5A list | kg | `data/group-weights.csv` | ±20% |
   | Hull formula, positions of other groups | AP-001 | | [AP-001](../AP-001_empty-weight/README.md) | |
   | Room beside a stretcher aisle, standing room | 1.70, 1.70 | m | estimates; AP-005 also uses 1.70 m | 1.90 tried |
   | Frame depth, floor beams | 0.10, 0.12 | m | estimates, `models/layout` | |
   | Water pressure rule | | | [14 CFR 25.533](https://www.law.cornell.edu/cfr/text/14/25.533) | |

7. **Assumptions.** NACA found equal water drag along its hull family, so `planing_beam_m` in each file is the width of an S-40-shaped hull of equal length² × width. That gives 2.48 to 2.50 m, just off the end of the tank data, so 2.50 m is used. This could be kind to us. Wing-to-roof fairing adds 0.05 m² (estimate).
8. **Verification.** AP-005's separate floating code gives 0.79 m of water and 3.5° tail-down for the best hull, against 0.79 m and 3.0° here. The balance point differs slightly between the two. Four searches from different random starts gave 101 to 102 m² of skin.
9. **Validation.** `--test`. Four NACA hulls: skin area alone predicts +5% drag from the shortest to the slimmest; the tunnel measured -29%. A method written down before reading the middle points predicted -13%. The fitted one gives -27%. PBY-5A plating from the pressure rule came out 18% heavy for the bottom and for the sides. Its weight list had already been seen, so that test was not blind. No second aircraft with a hull weight was found.
10. **Result.** [hulls.txt](results/hulls.txt), [closure_table.txt](results/closure_table.txt), [picture](results/hulls.png).
11. **Sensitivity.** Load width, then the drag method, then where the empty aircraft balances.
12. **Limits.** Not for building or flying. No waves, spray, porpoising, pilot view, wing-to-hull airflow or structure. AP-005's fit check assumes its own cockpit and a ramp in the tail, so it reports false misses here; use the gaps in `hull.py`. Its tip-over miss is real: wheels must stand about 3.1 m apart.

**Run it again**
```bash
source tools/setup/activate.sh
python analysis/AP-006_hull-shape/hull.py                                  # table and picture, 5 s
python analysis/AP-006_hull-shape/hull.py --test                           # real hulls, 1 s
python analysis/AP-006_hull-shape/closure_run.py inputs/stern_deck.json    # whole aircraft, 10 s
python analysis/AP-006_hull-shape/closure_run.py --all                     # every hull, 1 minute
python analysis/AP-006_hull-shape/hull.py --search stern_deck              # draw it again, 1 minute
python analysis/AP-006_hull-shape/closure_run.py --write                   # rebuild inputs/ after a search
```

A hull file is an AP-005 parameter file plus `hull_stations_m`, `hull_step_m` and `hull_skin_centre_m`. Plain AP-005 ignores those keys, so use `closure_run.py`.
