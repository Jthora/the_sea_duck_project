# AP-007: drag, part by part

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

1. **Claim.** The concept has 2.1 m² of drag area at 130 knots. **Not supported.** Plan with 3.2 m².
2. **Decision.** Fuel, range, engine-out climb and which fixes to pay for. If our figure is too high, we spend effort on fairings we do not need. If it is too low, the aircraft cannot climb on one engine.
3. **Requirement.** GOAL-4, AC-4.
4. **Design.** AP-005's [concept](../AP-005_closure/inputs/concept.json) and [best candidate](../AP-005_closure/inputs/best_candidate.json), turned into part lists by `shapes.py`. The project has no commit yet.
5. **Method.** Turbulent skin friction for each part at its own Reynolds number (a measure of size times speed), multiplied by textbook shape factors. Step, chines, stern, blunt end, joints, gaps, rivets, cooling and propeller wash are added separately. Standard Python. Span efficiency uses AVL and XFOIL 6.99.
6. **Inputs.** One file per aircraft in [inputs/](inputs/). Every method constant and its source is in the table `K` in [drag.py](drag.py).
7. **Assumptions.** Smooth air, wheels and floats up, no ice, no trim or cargo-door leaks beyond a 3% allowance. Wing-to-hull interference is left out, which errs on the low side. The stern formula is used outside the slimmer bodies it was made for, and the direction of that error is unknown.
8. **Verification.** `freeze.py` shows that neither the method nor the real-aircraft inputs changed after the answers were seen. A second estimate from skin area alone gives 2.9 m² for the concept, against 2.8 for the bare sum.
9. **Validation. The method predicts too little drag**, by 11 to 28% on four aircraft (average 20%). On NACA's hull model it predicts 14 to 17% too much. A twin-boom amphibious cargo aircraft is outside the tested range.
10. **Result.** Concept 3.2 m², best candidate 3.2 m². The checks spread from 2.1 to 3.9 m². Certified-type fixes bring the candidate to about 2.7 m².
11. **Sensitivity.** The correction for the misses, the stern shape, the size of the engine cowls.
12. **Limits.** Not for performance promises, certification or loading. Penalties in kg are estimates.

**Run it again:** `python3 drag.py --test` (one second, no installs)

| Command | What it does |
|---|---|
| `python3 drag.py inputs/twin-otter.json` | Every part of one aircraft |
| `python3 validate.py` | Real aircraft, hull test and the second way |
| `python3 fixes.py` | Fixes in three technology cases, fuel and distance. Add `inputs/concept.json` for the concept |
| `python3 experiment.py` | Force to expect on a 1:12 model |
| `python3 freeze.py` | Checks the fingerprint in [frozen.json](results/frozen.json) |
| `python shapes.py`, `python impact.py`, `python span_efficiency.py` | Need `source tools/setup/activate.sh`. Under 30 seconds each |

To try your own aircraft, copy a file in `inputs/`, change it and pass it to `drag.py`.

Results: [parts](results/parts.txt), [validation](results/validation.txt), [fixes for the candidate](results/fixes_best_candidate.txt), [fixes for the concept](results/fixes_concept.txt), [effect on AP-005's checks](results/impact.txt), [span efficiency](results/span_efficiency.txt), [model test](results/experiment.txt).

[Report](../../docs/research/airframe-think-tank/2-drag.md)
