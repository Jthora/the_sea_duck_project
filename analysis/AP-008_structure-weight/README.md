# AP-008: how much do the wing, booms, tail and hull weigh when sized from loads?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

1. **Claim.** Sizing these four groups from loads gives a lighter aircraft than the formulas in [AP-001](../AP-001_empty-weight/README.md). **Not supported.** In metal the concept's four groups come to 3,582 kg against 3,382 kg. The wing, booms and tail get lighter and the hull gets much heavier.
2. **Decision.** Which parts to redesign, and in which material. A wrong answer spends money on the wrong part.
3. **Requirement.** GOAL-4, problems P1, P4 and P5.
4. **Design.** The two AP-005 shapes, copied into [our_shapes.json](inputs/our_shapes.json) by `get_shapes.py`. No commit yet.
5. **Method.** [sizing.py](sizing.py) cuts each part into slices and gives each slice the thickest answer from strength, buckling, water pressure or the thinnest practical sheet. The total is multiplied by 1.35 for joints, cutouts and fasteners. That factor is the measured ratio of real to calculated structure on eight airliners: [NASA TM-110392](https://ntrs.nasa.gov/citations/19960025262), equations 99 (body, 1.350) and 107 (wing, 1.344).
6. **Inputs.** In [inputs/](inputs/) and at the top of `ours.py`, with sources.

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Pull-up / 50 ft/s gust at 165 kt | 2.93 / 2.93 | g | 14 CFR 23.337, 23.341 (2016 text) | 2.5 to 3.4 |
   | Water landing on the step | 3.5 | g | 14 CFR 25.527 | 2.9 at 25° dead rise |
   | Bottom pressure at the keel, local / average | 188 / 71 | kPa | 14 CFR 25.533 | 139 / 53 at 25° |
   | One-wheel landing | 85 | kN | 14 CFR 23.473, 23.483 | |
   | One side float | 14.7 | kN | 14 CFR 25.535, capped by an assumed 0.5 m³ float | |
   | Tail loads up / sideways | 31.8 / 27.2 | kN | [AP-003](../AP-003_stability-and-loads/README.md) | |
   | Stall speed, landing / takeoff flap | 62 / 67 | kt | lift 2.2 (estimate) / 1.9 (AP-005) | |
   | Thinnest metal sheet, sides / bottom | 0.8 / 1.0 | mm | estimate; PBY-5A used 0.76 / 1.02 | |
   | Metal strengths | in `sizing.py` | MPa | textbook 2024-T3 and 7075-T6, recalled | ±10% |
   | Carbon strain limits, 2026 / 2032 / radical | 0.40 / 0.48 / 0.65 | % | estimates. A NASA programme showed 0.5% with slight damage and aimed for 0.6% (search summary) | |

7. **Assumptions.** Cantilever wing box from 15% to 62% of the chord. Straight-sided loads, no fatigue sums, no printed-metal allowance. Side floats, cargo floor, ramp, wheels and nacelles keep AP-001's weights. Hull bending behind the wing is rough.
8. **Verification.** Wing bending moment: 322 kNm, against 327 by a separate hand sum and 330 in AP-003. The fuel sum repeats AP-001's -445 and 345 kg. One bottom panel in CalculiX (below).
9. **Validation.** The prediction was frozen at 17:25:02 CST in [frozen_prediction.json](results/frozen_prediction.json) before I opened the PBY-5A's wing breakdown and sheet sizes. I had already seen the group totals and part of the hull list, so those are not blind. Both scripts have since gained switches and a table, so their fingerprints in `results/` no longer match, but version 1 still gives the frozen numbers.

   | Real aircraft | Predicted, kg | Actual, kg | Miss |
   |---|---|---|---|
   | PBY-5A wing, structure only | 2,041 | 1,859 | +10% |
   | Metro II wing | 350 | 620 | **-43%** |
   | CV-600 wing | 1,947 | 1,845 | +6% |
   | PBY-5A / Metro II / CV-600 tail | 241 / 93 / 323 | 234 / 169 / 498 | +3 / **-45** / **-35%** |
   | PBY-5A hull structure, version 1 | 1,466 | 1,205 | **+22%** |
   | PBY-5A hull structure, version 2 | 1,349 | 1,205 | +12% |

   Version 2 was made **after** seeing the answers. It allows no lasting bulge in the bottom, and treats the deep floor beams as simple beams. The PBY's single items miss by up to 102% (ribs) and partly cancel. The booms have no real aircraft to compare with.
10. **Result.** See [ours.txt](results/ours.txt). Applying the average miss of each group gives about 3,680 kg for the four groups, with 3,270 to 4,550 kg from the best and worst misses.
11. **Sensitivity.** Width and dead rise of the planing bottom, stall speed, then side-frame bending.
12. **Limits.** Not for building anything. No flutter, fatigue, joint, corrosion or crash calculation.

## The CalculiX check

One 150 x 500 mm bottom panel at 165 kPa.

| Sheet | Bulge by hand | CalculiX | Lasting bulge, CalculiX | I had predicted |
|---|---|---|---|---|
| 1.79 mm (version 2 rule) | 2.9 mm | 2.4 mm | none | under 0.75 mm |
| 1.06 mm (version 1 rule) | 4.1 mm | 3.3 mm | none | about 1.5 mm: **wrong** |

If its edges truly cannot slide, the thinner sheet is enough and version 2 wastes about 90 kg. The PBY-5A used 1.45 mm at about two thirds of our pressure, so the thicker sheet stays until a panel is tested.

**Run it again**
```bash
cd analysis/AP-008_structure-weight
python3 ours.py              # our aircraft and every comparison, 2 s, plain Python
python3 validate.py --v2     # real aircraft; leave out --v2 for the frozen version
source ../../tools/setup/activate.sh && python fe_check.py     # CalculiX, 20 s, 0.35 GB
```
