# AP-002: takeoff from water

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI agent &nbsp; **Checked by:** nobody yet

1. **Claim.** At 8,618 kg, two 1,050 hp turboprops pass the hump with at least 25% spare thrust, and keep 25% until liftoff.
   **Outcome: true at the hump, false near liftoff.**
2. **Decision.** Engine power, propeller size, wing angle and hull shape. If this is wrong, the aircraft may never leave the water.
3. **Requirement.** GOAL-3, and problem P9 in the [problem list](../../docs/problems.md).
4. **Design.** [Concept model](../../models/concept/concept.py) as of 2026-12-29, not committed.
5. **Method.** Measured drag of the Sikorsky S-40 hull ([V-01 data](../../validation/V-01_s40-hull/README.md)) scaled to our hull width and weight. Our hull carries a similar load for its width, inside the tested range. At each speed the script takes the tested trim with least drag, then steps forward in time. Thrust comes from momentum theory.
6. **Inputs.**

   | Input | Value | Unit | Source | Range tried |
   |---|---|---|---|---|
   | Weight | 8,618 | kg | requirement AC-1 | 7,938 |
   | Planing width | 3.07 | m | concept model | 2.6 |
   | Power | 2 × 1,050 | hp | working assumption | 750 to 1,200 |
   | Propeller | 3.32 | m | concept model | 2.69 and 3.0 |
   | Power reaching the air as ideal work | 70 | % | estimate | 62 to 78 |
   | Hull drag compared with the S-40 | 1.15 | times | estimate | 1.0 to 1.35 |
   | Highest lift coefficient, takeoff flap | 1.9 | | estimate | 1.7 to 2.1 |
   | Lift at 5° nose-up on the water | 1.26 | | AVL, AP-003 | 1.05 to 1.45 |
   | Drag area in air | 2.1 | m² | [decisions](../../docs/decisions.md) | 1.78 to 2.25 |

7. **Assumptions.** Calm fresh water, no wind, sea level, 15 °C. The pilot can hold the best trim, which is hopeful. No allowance is made for smoother flow at full size, which is cautious.
8. **Verification.** The same code repeats NACA's sum for the S-40: 38.0 s and 2,578 ft, against 38 s and 2,600 ft. Peak drag is 6,142 lb against about 6,050 lb read from the graph.
9. **Validation.** The real S-40 averaged 40 s, so the method is 5% quick. NACA warned that errors may have cancelled. That is one aircraft, with a rear hull different from ours.
10. **Result.** Below.
11. **Sensitivity.** Drag near liftoff, wing lift while on the water, and propeller size.
12. **Limits.** No waves, wind, spray, porpoising (bouncing), tip floats, engine choice or climb to 50 ft. Not for performance promises.

**Run it again:** `source tools/setup/activate.sh && python analysis/AP-002_hull-and-takeoff/takeoff.py` (9 seconds, 0.34 GB)

## Result

![Graph of thrust and drag against speed. There is a wide gap at 25 knots and almost none at 70 knots.](takeoff.png)

| | Base case |
|---|---|
| Hump | 26 kt, 16.6 kN of drag, 31.6 kN of thrust: **91% spare** |
| Tightest point | about 70 kt: **3% spare** |
| Liftoff | 74 kt after 59 s and 1,780 m |

In 300 random mixes of the uncertain inputs, 63 never took off. Of the rest, the middle 80% needed 590 to 1,530 m and 24 to 52 s. All had 25% spare at the hump, and only 14% of the 300 kept it to liftoff.

| Change from the base case | Tightest spare | Water run |
|---|---|---|
| 7,938 kg | 13% | 716 m |
| Wing set 4° higher | 18% | 870 m |
| 2.6 m planing width | 10% | 791 m |
| Friction scaled to full size | 21% | 713 m |
| Wing 2° higher, friction scaled, 1,200 hp, better flap | 49% | 404 m |
| 2.69 m propellers | 0% | does not take off |
| 2.69 m propellers, wing 4° higher, 7,938 kg | 22% | 724 m |
| 50 m² wing | 0% | does not take off |
| 750 hp engines | 0% | does not take off |
| Hot day on a lake at 1,500 m | 0% | does not take off |
| One engine stopped from the start | none at the hump | does not take off |

Scaling friction to full size makes the S-40 answer worse (31 s against the real 40 s), so the base case leaves it out.

**What each method can cover.** The formulas are usable from about 16 to 32 kt. Above that, V-01 shows they fail. Tank data covers the whole run, from about 9 kt up; below that we assume drag grows with speed squared.

**Fixes to test, in order:** set the wing at a higher angle, make the planing surface narrower, use a hull whose rear stays drier, then add power. The test is this script with a second NACA hull, followed by a tank model.
