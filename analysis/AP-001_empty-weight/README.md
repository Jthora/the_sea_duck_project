# AP-001: empty weight, balance and payload

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

1. **Claim.** The concept as drawn can carry 1,000 kg over 600 nm at 8,618 kg. **The result does not support this.**
2. **Decision.** Whether to keep the present hull, wing and weight limit. If the estimate is wrong, we either redesign for nothing or build an aircraft that cannot carry its cargo.
3. **Requirement.** GOAL-4, AC-1.
4. **Design.** `models/concept/concept.py` at 22.9 m span. The project has no commits yet, so no commit is given.
5. **Method.** Published group-weight formulas (NASA FLOPS and GASP, one university thesis), each multiplied by one factor fitted to the PBY-5A, Metro II and CV-600. Python 3.9 or newer, standard library only.
6. **Inputs.** Every input and its source is in [inputs/](inputs/). Estimates are marked `est`.
7. **Assumptions.** Metal construction like the calibration aircraft; nothing added or saved for 3D printing. A 5% growth allowance. Several body, propeller and engine sizes for the comparison aircraft are estimates. The direction of the resulting error is unknown.
8. **Verification.** The fitted factors reproduce the comparable groups of the three calibration aircraft within 2.0, 0.4 and 0.9 points of takeoff weight. Boom weight, 398 kg, compares with 315 kg by hand: a 44 kN tail load, 8 m arm, 200 MPa, 1.5 safety factor and half as much again for frames (all estimates).
9. **Validation.** Target: 3 points. **Version 1 failed**: Arava -4.7, Twin Otter -0.6, Seastar -0.6 (first version) and -8.0 (new version). See [blind_test.txt](results/blind_test.txt). Ten aircraft together give a spread of 8.5 points. A cargo flying boat with twin booms is outside the tested range.
10. **Result.** Empty weight 7,220 kg, 80% range 6,230 to 8,230 kg. The mission needs 5,775 kg.
11. **Sensitivity.** Hull width, freight floor and ramp, wing bracing.
12. **Limits.** Not for detailed design, loading instructions or any flight. Balance positions are read from an empty outer shape.

**Run it again:** `python3 sea_duck.py`

| File | What it does |
|---|---|
| `weights_v1.py` | The frozen method. Do not edit |
| `freeze.py` | Checks the fingerprint in [frozen_v1.json](results/frozen_v1.json) |
| `blind_test.py` | Repeats the test on the Arava, Twin Otter and Seastar |
| `weights_v2.py` | One correction made after the test, with both scores |
| `extra_check.py` | Seven more aircraft, not blind |
| `sea_duck.py` | Our aircraft: weight, balance, payload and possible changes. Add `--write` to update [sea_duck.json](results/sea_duck.json) |

Changing `data/group-weights.csv` breaks the fingerprint on purpose. Make a new version and keep the old score.
