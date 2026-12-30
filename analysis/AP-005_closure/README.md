# AP-005: does one aircraft pass every check at once?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

1. **Claim.** The concept, or a shape near it, carries 1,000 kg over 600 nm at 8,618 kg and also balances, floats, stays stable and takes off from water. **Not supported.**
2. **Decision.** Which shape and mission the project works on next. A wrong answer wastes a redesign, or hides an aircraft that cannot do its job.
3. **Requirement.** GOAL-4, AC-1, AC-4, AC-5, AC-6, AC-14, problem P9.
4. **Design.** [concept.json](inputs/concept.json) and [best_candidate.json](inputs/best_candidate.json). The project has no commit yet.
5. **Method.** One parameter file drives the unchanged code of [AP-001](../AP-001_empty-weight/README.md), [AP-002](../AP-002_hull-and-takeoff/README.md), [AP-003](../AP-003_stability-and-loads/README.md), [the layout](../../models/layout/layout.py) and [the electrical sums](../../models/systems/electrical_sizing.py). New here: floating at an angle, tilted flooding, engine-out climb, and drag changes between shapes.
6. **Inputs.** In the parameter files. Engine weights and powers are from EASA data sheets [IM.E.078](https://www.easa.europa.eu/en/downloads/7669/en) and [IM.E.008](https://www.easa.europa.eu/en/downloads/7787/en), both opened 2026-12-29.

   | New estimate | Value | Unit | Source |
   |---|---|---|---|
   | Drag area per m² of wing or tail | 0.0085 | m²/m² | estimate |
   | Drag area per m² of hull skin | 0.0045 | m²/m² | estimate |
   | Drag area of wing struts | 0.12 | m² | estimate |
   | Extra drag of a new stern | 0.10 | m² | estimate |
   | Hull weight moves back with the long stern | 0.6 | m | estimate |
   | Idle fuel grows with engine power | in proportion | | estimate |

7. **Assumptions.** Calm fresh water, no wind, sea level, 15 °C, metal structure. Doors do not leak. Loose loading ramps are not weighed separately. Hull drag and takeoff behaviour of the new stern are assumed equal to the S-40's, which could be kind or unkind.
8. **Verification.** `--self-check` repeats ten numbers from the other packages. It also floats a plain box with an off-centre load (2.34 degrees, as theory gives) and sums the hull's centre of buoyancy a second way (5.61 m both times).
9. **Validation.** None for floating at an angle. The packages it calls carry their own misses.
10. **Result.** Concept: 18 pass, 14 miss, 5 unknown. Best candidate, with its mission cut to 500 kg over 200 nm: 29 pass, 4 miss, 5 unknown. No design out of 3,456 met the original goal at the best-estimate weight.
11. **Sensitivity.** Empty weight, then hull skin area, then the shape of the rear hull.
12. **Limits.** Not for loading, building or flying. A PASS means only that this sum came out right. The balance positions are good to about 4 points.

**Run it again**
```bash
source tools/setup/activate.sh
python analysis/AP-005_closure/closure.py                             # concept, 15 s, 0.3 GB
python analysis/AP-005_closure/closure.py inputs/best_candidate.json  # candidate, 15 s
python analysis/AP-005_closure/closure.py --self-check                # 5 s
python analysis/AP-005_closure/sweep.py                               # search, about 8 minutes
python analysis/AP-005_closure/chart.py                               # picture
```

To try your own aircraft, copy `inputs/best_candidate.json`, change a value and pass the new file to `closure.py`.

| Result file | What is in it |
|---|---|
| [concept.txt](results/concept.txt), [best_candidate.txt](results/best_candidate.txt) | The full tables, with margins and confidence |
| `concept.json`, `best_candidate.json` | The same for programs, plus group weights and all flooding cases |
| [sweep_performance.csv](results/sweep_performance.csv) | 3,456 designs: weight, cargo, takeoff and climb |
| [sweep_shape.csv](results/sweep_shape.csv) | 216 shapes: balance and floating |
