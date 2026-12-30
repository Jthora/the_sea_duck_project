# AP-028: the wing, its strut and the folding wheels

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-30, 11:46 to 12:01 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**Keep the planning weight at 11,640 kg. The most likely empty weight goes up by about 200 kg, to 10,770 kg.** That costs about 210 kg of cargo.

**The strut barely pays.** It makes the wing about 5% lighter, or 100 kg, but its drag costs more than that saves. Without it, the kerosene aircraft would carry about 70 kg more, which is too small a gain to be sure of.

## Low, most likely and high

| 35.2 m wing with strut, and wheels | Low | Most likely | High |
|---|---|---|---|
| Wing, strut and joints | 1,350 kg | **1,870 kg** | 2,570 kg |
| Folding wheels, wells, doors and frames | 1,050 kg | **1,230 kg** | 1,950 kg |
| Whole aircraft, empty | 9,880 kg | **10,770 kg** | 13,080 kg |
| Cargo, expected day, kerosene | 2,860 kg | **1,930 kg** | None |

The cargo row also counts the full drag of the drawn strut. [AP-022](../AP-022_generator-2/README.md) had counted 60% of it, and correcting that costs about 70 kg.

- **Wing, low:** all parts in carbon, and our sum as much too heavy as it was for the Do X. **High:** all metal, and 15% too light.
- **Wheels, low:** arms sized from loads. **High:** in proportion to a PBM-5A Mariner, which gained 3,134 kg when it got wheels.

## Why the wing got heavier

[AP-023](../AP-023_part-by-part-weight/README.md) expected 1,670 kg. It placed the fuel far out in the wing, where its weight relieves bending, and used five load cases. [AP-024](../AP-024_long-wing/README.md) placed the tanks where they are drawn, close to the hull, and used 15 cases. We use AP-024's loads with the strut corrected as described below.

## Should the planning weight fall?

No, for two reasons.

**The wheel test does not cover our wheels.** [V-19](../../validation/V-19_wing-and-wheels/README.md) met its marks, but on straight legs that fold into a body. Ours swing out of a wet hull on arms. Its wing test was not strictly blind.

**The wing and wheels are not where the gap is.** The planning weight is now about 870 kg above the most likely one:

| Planning weight minus most likely weight | kg |
|---|---|
| Growth as the design is worked out | +528 |
| "Small parts left out", since counted by name | +472 |
| Wing | +203 |
| Half of the allowance for transport rules | +188 |
| Folding wheels | **-76** |
| Everything else, mostly floor, tail, hull and housings | -450 |

So a perfect wheel test could not lower the planning weight. The most likely weight plus 5% growth is 11,300 kg, and the remaining 340 kg is the only cushion for the wheels, which could weigh 720 kg more than we expect.

## The strut: which sum was wrong?

Both were.

| 35.2 m wing | Metal | 2026 carbon | Half of the carbon saving |
|---|---|---|---|
| AP-024: two struts a side, 0.07 m thick | 2,414 kg | 1,629 kg | 2,022 kg |
| **As drawn: one strut a side, 0.115 m thick, with joints** | **2,233 kg** | **1,515 kg** | **1,874 kg** |
| **No strut** | **2,348 kg** | **1,591 kg** | **1,970 kg** |
| No strut, wing 17% thick instead of 15% | 2,238 kg | 1,527 kg | 1,883 kg |
| Strut moved out to 8.5 m and 0.16 m thick | 2,083 kg | 1,436 kg | 1,759 kg |

**AP-024 weighed the wrong strut.** The wing pushes on the strut when the aircraft is pushed downward, and a thin strut then buckles. AP-024 used 0.07 m, a figure left over from the Catalina, and needed 331 kg of metal to stop that. The drawing shows a strut 0.115 m thick, which needs 122 kg. For the Catalina itself, 0.07 m gives 194 kg of struts and 0.10 m gives 108 kg. The real ones weighed 102 kg.

**The generator's 18% saving is too large.** Our load sums give 5% where the strut is drawn and 11% at the best place we tried. Real aircraft do not show 18% either. The table divides each published wing weight by the generator's basic formula, before any saving for a strut.

| Aircraft | Strut? | Published over formula |
|---|---|---|
| PBY-5A | Yes | 1.14 |
| Do X | Yes | 0.87 |
| CV-600 | No | 1.03 |
| C-130A, C-130E | No | 0.90, 0.91 |

With struts the average is 1.00. Without them it is 0.97, counting the two C-130s as one. Aircraft this few and this different in age cannot rule out a real saving, but they give no support for 18%. We left out two smaller, faster aircraft with cabin pressure and no struts, the F-28 (about 1.65) and Metro II (about 1.58). V-17 showed that their wings hold weight which neither of our methods explains. A [Cranfield study](https://dspace.lib.cranfield.ac.uk/handle/1826/19328) reports 12% for a metal wing and 16% for a composite one, counting only the main box of the wing. We read its summary, not the paper.

The generator's wing weight is still usable. It is 2,076 kg, because its formula runs heavy and its strut saving runs light.

### Drag and cargo

| Expected day, kerosene, starting from 10,563 kg empty | Strut drag | Cargo |
|---|---|---|
| Strut as drawn | 0.14 m² | 2,139 kg |
| **No strut** | **0** | **2,209 kg** |
| Strut at 8.5 m, 0.16 m thick | 0.23 m² | 2,148 kg |

The gain of 70 kg runs from 49 kg for an all-metal wing to 93 kg for all carbon. If the drag or the joints are off by a third, it could lie between about -10 and +150 kg. AP-024 also found that the wing without a strut reaches a higher flutter speed, 374 against 343 kt.

**What to do:** treat the strut as optional, and choose by what the hull, the wheels and the hydrogen pod need. If it stays, it needs a thin brace at half its length. Without one it would weigh about 430 kg in metal.

## Problems, solutions and tests

| Problem | Solution | Free test |
|---|---|---|
| Wheel arms rest on one aircraft of 1941 | Draw every pin, arm and jack, and weigh them | Sized from loads, the PBY-5A's arms come out at 417 kg against 457 published. Repeat this on a second amphibian, blind |
| The generator still takes 18% off | Take 5% off and refit its constant to straight-winged aircraft | It should then come closer to the C-130 and Do X wings |
| Nobody has compared the best braced wing with the best plain one | Let the wing's thickness, the strut's place and its size all change, with drag | The braced wing must win by more than 150 kg of cargo to be worth keeping |

## The package

1. **Claim.** At 17,000 kg, removing the drawn strut changes kerosene cargo by less than 200 kg either way. **Supported by calculation only.**
2. **Decision.** Planning weight, and whether the strut stays. If wrong, we carry an unneeded part or lose about 100 kg of wing saving.
3. **Requirement.** GOAL-4.
4. **Design.** [large.py](../../models/large/large.py), 35.2 m wing.
5. **Method.** [weigh.py](weigh.py). AP-008's wing sizing, AP-024's load cases, AP-007's strut drag and AP-022's trip sums, all unchanged. New: the drawn strut size, a strut that stretches, and joints.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Strut chord, thickness | 0.46, 0.115 | m | `large.py` | |
   | Strut length, each side | 5.84 | m | AP-024 layout | |
   | Tie across the hull floor | 21 | kg | pull of 560 kN limit over 2.1 m | |
   | Rib and frame reinforcement | 24 | kg | est | 0 to 70 |
   | Drag of the mid brace | 0.02 | m² | est | 0.01 to 0.04 |
   | Carbon saving counted | half | | AP-023 | none to all |

7. **Assumptions.** The strut is braced at half its length. The wing runs straight through the hull. The same wing shape is used with and without the strut, which favours neither.
8. **Verification.** The first row of the strut table repeats AP-024's 2,414 and 1,629 kg. A hand sum of the drawn strut from its pull gives 122 kg, the same as the script.
9. **Validation.** V-19 and V-17. On slow, straight-winged aircraft this method has been 4 to 12% heavy each time. We have not reduced our wing for that.
10. **Result.** [weigh.json](results/weigh.json).
11. **Sensitivity.** Wheel weight, then how much carbon saving is real, then strut drag.
12. **Limits.** Not for building or flying. No fatigue, joint design or flutter run for the corrected strut. We did not run the hydrogen version. There the drag matters less, so the strut may pay slightly.

**Patents:** the folding wheel arms still **need a patent lawyer's check**. Nothing here changes them.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-028_wing-and-wheels/weigh.py      # about 15 seconds
```
