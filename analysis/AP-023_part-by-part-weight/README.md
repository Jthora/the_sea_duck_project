# AP-023: the 17-tonne Sea Duck, weighed part by part

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 23:05 to 23:17 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**We now expect the drawn 17-tonne aircraft to weigh about 10,400 kg empty, with 9,600 to 12,700 kg believable.** [AP-022](../AP-022_generator-2/README.md) gives 11,346 kg for the same wing. On an expected day the likely weight carries about 1,430 kg to the Galápagos and back, instead of 410 kg. At the heavy end it carries nothing.

The method passed its [blind test](../../validation/V-17_part-weights/README.md) on two C-130s and failed on the F-28 jet, which it made 26% too light. Its water hull and folding wheels have not been tested blind. **Do not lower the planning weight yet.**

## The parts

Kilograms, with the 32.5 m wing that [AP-019](../AP-019_large-aircraft/README.md) drew. Only the "likely" column should be added up. All parts are unlikely to be at their lightest or heaviest together, so the range above is narrower than the sums of the other columns.

| Part | AP-022 | Low | **Likely** | High | Based on |
|---|---|---|---|---|---|
| Wing with struts | 1,890 | 1,281 | **1,529** | 2,311 | Loads |
| Hull shell | 1,799 | 1,740 | **1,911** | 2,309 | Water loads from [AP-020](../AP-020_large-hull-water/README.md) |
| Cargo floor, rear deck, cover, inner door | 430 | 430 | **616** | 905 | Drawn areas, est weight per m² |
| Tail | 456 | 597 | **650** | 808 | Loads, corrected from known aircraft |
| Booms | 460 | 266 | **333** | 460 | Loads and stiffness, never tested |
| Folding wheels, everything | 1,156 | 1,025 | **1,232** | 1,948 | PBY-5A, PBM-5A and loads |
| Wing-tip floats | 248 | 141 | **186** | 248 | PBY-5A |
| Engine housings and mounts | 222 | 237 | **335** | 407 | Three real aircraft |
| Engines and propellers | 1,196 | 1,003 | **1,117** | 1,196 | Data sheet; real aircraft |
| Engine and fuel systems | 330 | 302 | **366** | 486 | Real aircraft |
| Controls, instruments, hydraulics | 363 | 325 | **406** | 507 | Two real turboprops |
| Electrical and avionics | 687 | 514 | **728** | 910 | Two real turboprops |
| Ice protection, seats, trim, anchor, salt protection | 492 | 373 | **526** | 837 | AP-022 and real aircraft |
| Trapped fuel, foam, crew oxygen, smoother skin | 267 | 132 | **267** | 353 | AP-019, AP-021, AP-022 |
| Transport rules, damage, birds | 362 | 0 | **188** | 375 | Est |
| Small parts left out | 472 | 0 | **0** | 0 | Counted above |
| Growth | 516 | 0 | **0** | 703 | Our own later changes |
| **Total** | **11,346** | | **10,390** | | |

Every line is in [span_32.5.json](results/span_32.5.json).

**A check against a real aircraft.** The long-winged Albatross UF-2 weighs 10,444 kg empty at the same takeoff weight ([V-14](../../validation/V-14_flying-boat-weights/README.md)). Our likely figure is almost equal. Ours has lighter engines and some carbon, but also booms and a rear cargo door. This is a comparison of totals, so it does not prove the parts.

## What it does to cargo

Kilograms over 650 nautical miles each way, from AP-022's trip sums with only the empty weight changed.

| Empty weight | 32.5 m wing: expected | Strict | Bad day | 35.2 m wing: expected | Strict | Bad day |
|---|---|---|---|---|---|---|
| Light end | 2,214 | 1,766 | 1,656 | 3,093 | 2,652 | 2,549 |
| **Likely** | **1,426** | **972** | **860** | **2,287** | **1,842** | **1,736** |
| Likely, with wheels as heavy as the PBM-5A's | 666 | 207 | 92 | 1,533 | 1,084 | 976 |
| Likely, with no carbon saving | 1,035 | 579 | 465 | 1,844 | 1,396 | 1,289 |
| AP-022 | 410 | None | None | 1,159 | 707 | 598 |
| Heavy end | None | None | None | None | None | None |

The 35.2 m wing is about 140 kg heavier, for a likely empty weight of 10,532 kg and a range of 9,763 to 12,929 kg. It carries about 860 kg more, because the aircraft can climb on one engine at a higher weight. We did not check that wing for flutter or stiffness.

## Four plain answers

**How much do the folding wheels weigh?** About **1,230 kg**, which is 7% of takeoff weight. That covers everything the wheels need:

| Item | kg |
|---|---|
| Two arms on each side with shock absorbers | 467 |
| Wheel wells and nose wheel door | 198 |
| Main tyres, wheels and brakes | 187 |
| Nose wheel and leg | 162 |
| Jacks, locks and lines | 114 |
| Stronger hull frames | 63 |
| Main wheel doors | 42 |

Arms sized from loads alone would save about 210 kg. A PBM-5A Mariner gained 3,134 kg when wheels were added. In proportion, ours would weigh 1,950 kg. This is the largest single risk we can name, worth about 760 kg of cargo.

**Is the 600 kg carbon saving believable?** As a calculation, yes. Our load sums give 737 kg for the wing, booms and tail together. As a planning figure, not yet, because no carbon part of ours has been compared with a real one. We count half, about 370 kg. Losing all of it costs about 390 kg of cargo.

**Do "small parts left out" (472 kg) belong in the total?** No. That list was mostly wheel wells, wheel frames, the cover and boom fittings, scaled up from [AP-011](../AP-011_slim-aircraft/README.md). They are now counted by name.

**Does "growth" (526 kg) belong?** Not in the likely weight. It belongs in the high figure, because designs gain weight as they are worked out. If you need one careful number for planning, use likely plus growth, about 10,900 kg.

## Problems, solutions and tests

| Problem | Solution | Free test |
|---|---|---|
| Wheels could be 700 kg heavier than we think | Draw the wheel bay in detail, and size each arm, pin and door from loads | Predict the PBM-5A's added wheel weight from its drawing |
| The wing and booms are much lighter than AP-022's formulas | Keep both figures until a braced wing passes a blind test | Predict a Twin Otter or Shorts wing |
| The rear floor and cover use guessed weights per square metre | Size the cover and floor beams from pallet and wind loads | Compare with a published cargo floor |
| Engine housings look 110 kg too light in AP-022 | Use 0.12 kg per kW of takeoff power | Predict the CN-235's housings, if published |

## The package

1. **Claim.** The drawn 17-tonne aircraft weighs between 9,600 and 12,700 kg empty, most likely near 10,400 kg. **Supported by calculation only.**
2. **Decision.** Whether the 17-tonne design carries useful cargo. If it is wrong, we may draw an aircraft that carries none.
3. **Requirement.** GOAL-4, AC-1 to AC-4.
4. **Design.** AP-019's shape from its frozen `generator.json`.
5. **Method.** [method.py](method.py) holds the tested parts. [weigh17.py](weigh17.py) applies them and adds the rest. Wing, tail, booms and hull use [AP-008](../AP-008_structure-weight/README.md) version 2, unchanged. Arms use AP-011's `legs.py` at 17 tonnes.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Water limits, landing and takeoff | 15,100 and 14,300 | kg | AP-020, AP-022 | |
   | Flight load limit | 2.61 | g | AP-020 | 2.5 to 3 |
   | Load per square metre of tail | 1.9 | kPa | [AP-003](../AP-003_stability-and-loads/README.md) | est |
   | Wheel arm length | 1.28 | m | `legs.py`, wheels 4.3 m apart | 1.2 to 1.6 |
   | Part weights of real aircraft | in [group-weights.csv](../../data/group-weights.csv) | kg | see that file | |
   | Engine power, each | 1,394 | kW | AP-021 | |

7. **Assumptions.** Half of the calculated carbon saving. Half of the transport rules allowance, because the CV-600, which set several constants, was itself an airliner. Systems at 17 tonnes lie on a line between the Metro II and CV-600. The range treats most errors as unrelated, plus a shared error of 5% lighter or 10% heavier. The 10% is the average miss of the three totals in V-17. All of these are judgement.
8. **Verification.** For the PBY-5A, `legs.py` gives an arm of 1.60 m if its wheels stand 5.1 m apart (est). We had estimated 1.6 m when setting the constant. With no weight change, the cargo script returns AP-022's own figures.
9. **Validation.** V-17 covers wing, tail, body and landing gear only. It does not cover booms, floats, the water hull, folding arms, housings or systems.
10. **Result.** 10,390 kg, with 9,645 to 12,709 kg. [span_32.5.json](results/span_32.5.json), [span_35.2.json](results/span_35.2.json).
11. **Sensitivity.** Folding wheels, then the wing, then the hull shell.
12. **Limits.** Not for building or flying. No flutter, fatigue or joint design. The table was made after V-17 was scored, so it is not a blind prediction.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-023_part-by-part-weight/weigh17.py --cargo                # 4 s
python analysis/AP-023_part-by-part-weight/weigh17.py --span 35.2 --cargo    # any span
```
