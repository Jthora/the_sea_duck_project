# AP-024: is the longer wing worth keeping?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 23:05 to 23:30 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**Keep the 35.2 m wing.** It brings 660 to 790 kg more cargo than the 32.5 m wing, even after we count the metal its own loads ask for. It would have to be 820 kg heavier than the short wing to lose that lead, and we find 140 to 250 kg.

The gain comes from climbing. With one engine stopped on a 30 °C day, the long wing can lift 16,840 kg and the short one only 15,830 kg.

**Flutter needs the closest watch.** Flutter is a vibration that takes energy from the air and grows. The long wing passes our screening by 10%, and by nothing if we assume a structure with no damping of its own. The screening leaves out propellers and moving controls.

![Top, front and side views of a white and teal twin-boom flying boat with long wings, and a red figure 1.8 m tall beside it.](../../models/large/three_view.png)

## Cargo with each wing

Kilograms for 650 nautical miles (nm) each way without refuelling, with two GE CT7-9C engines. Both aircraft are built for 17,000 kg.

| Wing weights used | Long: expected / strict / bad day | Short: expected / strict / bad day | Gain, expected |
|---|---|---|---|
| The generator's formula | 1,148 / 696 / 587 | 408 / none / none | 740 |
| Long wing made heavier by our loads, carbon | 1,202 / 750 / 641 | 408 / none / none | 794 |
| The same in metal | 1,071 / 619 / 509 | 408 / none / none | 663 |
| The same in metal, difference half as large again | 925 / 471 / 361 | 408 / none / none | 517 |
| Both whole wings from loads, carbon | 1,665 / 1,216 / 1,108 | 876 / 418 / 304 | 789 |
| Both whole wings from loads, metal | 759 / 305 / 194 | 94 / none / none | 665 |
| Generator's formula, with [spray strips](#spray) | 1,107 / 654 / 545 | 370 / none / none | 737 |

- The short wing does better with the stronger PW119C engine: 657 kg on an expected day. The long wing still wins.
- A wing of 36.6 m carries 1,200 kg by the generator's formula, only 52 kg more. It would be closer to flutter, so we see no reason to go longer.
- Use the gain here, not the totals. [V-14](../../validation/V-14_flying-boat-weights/README.md) shows how uncertain the empty weight is.

## Strength

Each wing was sized for 15 cases. The highest loads expected in service are called **limit loads**, and parts must survive 1.5 times more.

| | Long wing | Short wing |
|---|---|---|
| Pull-up, [14 CFR 25.337](https://www.ecfr.gov/current/title-14/section-25.337) | 2.61 g | 2.61 g |
| Gust at 165 kt, [25.341](https://www.ecfr.gov/current/title-14/section-25.341), tanks full / empty with 3 t of cargo | 2.54 / 2.71 g | 2.50 / 2.68 g |
| Bending where the strut meets the wing: pull-up, tanks full | **475 kNm** | **395 kNm** |
| The same place: gust, tanks full / empty | 463 / 415 kNm | 378 / 333 kNm |
| The same place: a tip float hits the water | 271 kNm | 230 kNm |
| The same place: water landing at 15,100 kg and 2.94 g | about 5 kNm | about 7 kNm |
| Bending at the booms: pull-up, tanks full | 206 kNm | 164 kNm |
| Highest pull in one strut | 600 kN | 556 kN |

Water landings do not size either wing. The heavy engines pull the wing down while its lift holds it up, and at the strut the two almost cancel. The fuel sits close to the hull, so full and empty tanks give similar answers.

### Metal, from the loads

| | Long | Short | Difference |
|---|---|---|---|
| Spars, covers and struts, metal | 1,805 kg | 1,535 kg | **270 kg** |
| Whole wing, metal | 2,414 kg | 2,160 kg | **254 kg** |
| Spars, covers and struts, 2026 carbon | 1,097 kg | 946 kg | **151 kg** |
| Whole wing, 2026 carbon | 1,629 kg | 1,488 kg | **141 kg** |
| The generator's formula (part carbon) | 2,077 kg | 1,890 kg | **187 kg** |
| The generator's formula, turned back into metal | 2,490 kg | 2,266 kg | 224 kg |

The generator's difference is about right. In metal it is 30 kg too small, and in carbon 46 kg too large.

**A surprise: the strut may not pay.** The same sums give a slightly lighter wing without it (2,348 against 2,414 kg in metal), and a higher flutter speed. The generator's formula takes 18% off the wing for having a strut. One of the two is wrong, and this deserves its own study.

## Flutter

[25.629](https://www.ecfr.gov/current/title-14/section-25.629) asks for no flutter up to 1.15 times the dive speed, which is 264.5 kt here. Our dive speed of 230 kt is an assumption from AP-003. [V-04](../../validation/V-04_weighted-wing-flutter/README.md) showed that our tool can read too high, so we first take 15% off. A calculated speed must therefore reach **311 kt**.

Lowest speed, in knots, for tanks full and tanks empty. Speeds are equivalent airspeeds, at the worst of sea level and 6,000 m (also 3,000 m in the first two rows).

| Structure | Long wing | Short wing |
|---|---|---|
| **As sized for strength, carbon** | **343 / 345: passes** | **378 / 352: passes** |
| As sized for strength, metal | 348 / 351 | 392 / 371 |
| Everything 30% softer | 286 / 288: **fails** | 316 / 294: **fails** |
| Everything 40% stiffer | 408 / 411 | 447 / 416 |
| Wing 10% softer in twist | 333 / 320 | 362 / 335 |
| Wing 20% softer in twist | 313 / 290: **fails** | 342 / 314 |
| Wing 50% softer in twist | 201 / 196: **fails** | 228 / 213: **fails** |
| Booms half as stiff | 316 / 317 | 352 / 327 |
| Tail half as stiff | 330 / 333 | 302 / 300: **fails** |
| No strut | 374 / 379 | 426 / 430 |
| Structure with no damping at all | 312 / 316 | **60 / 66: fails** |

- **Twist stiffness of the wing decides.** The long wing can lose about 10 to 15% of it before it fails.
- **Both aircraft have one weakly damped vibration** near 4 Hz. On the short wing it stays close to neutral from low speed upward. Structural damping of 1%, a usual guess, is enough to stop it in our sum. V-04 warned us to look for such cases.
- If more stiffness is needed, making all spars and covers 20% thicker adds about 180 kg in carbon (estimate). The long wing would still win by about 600 kg.

**What the model cannot show.** V-03 and V-04 tested single wings held at the root. Joining the wing to booms, tail and a free aircraft is new and has no test behind it. Also missing are propeller whirl (a wobble of the engine on its mounts), propeller wash, moving controls and balance weights, bending of the hull, soft engine mounts, air forces on the booms and hull, wash from the wing on the tail, compressibility, and any damage case.

## Balance, ground and water

"%" is the balance point along the wing's average chord, from its front edge.

| Check | Long wing | Short wing | Guide |
|---|---|---|---|
| Balance through the trip | 23.8 to 31.1% | 23.0 to 30.0% | |
| All loadings tried | 23.5 to 33.5% | 22.7 to 32.0% | 12% to 53% long, 48% short |
| Smallest margin to the 15° ground guide | 3.3% (0.10 m) | 4.5% (0.15 m) | above 0 |
| Sideways tip-over angle | 62.8° | 62.8° | below 63° |
| Weight on the nose wheel | 14 to 18% | 14 to 19% | 8 to 15%: **missed** |
| Most on one main tyre | 3,543 kg | 3,323 kg | 3,946 kg |
| Pairs of flooded spaces that float | 16 of 16 | 16 of 16 | all |
| Worst lean when flooded | 6.4° | 6.1° | 10° or less |
| Without foam | 14 of 16 | 14 of 16 | |
| Propeller to ground / still water at 14,300 kg / hull | 2.56 / 1.55 / 1.34 m | the same | 0.18 / 0.46 / 0.03 m |
| Rear edge above water, arriving, with a 1,000 kg pallet on it | 0.25 m | 0.27 m | 0.30 m: **missed** |
| Engine to front wing beam | 0.17 m | 0.15 m | 0.15 m, est |
| Tip floats from the centre | 13.7 m | 12.7 m | |
| Float needed / drawn | 0.19 / 1.14 m³ | 0.22 / 1.14 m³ | |

- The foam weighs 136 kg in the generator and 138 kg in the drawing.
- The CT7-9C with its gearbox is 2.44 m long, 0.31 m more than the engine drawn before. We moved the engines and propellers 0.25 m forward to clear the wing beam, and the wheels slightly back.
- A pallet of 1,000 kg on the rear edge moves the balance point to between 38 and 44%. That is past the 15° guide, but the aircraft tips onto its tail only at 64 to 66%.
- The hull is now 2.46 m wide, because the water limit grew to 14,300 kg. The small four-wheel-drive car fits, with 3 cm to spare in height. Ten Euro pallets still fit.
- Moving the tip floats inboard to 12.7 m saves no wing metal. They can stay at 78% of the half span. A smaller float would save weight, but waves and wind must be calculated first.

## Spray

The propellers now need less help than AP-020 found. They are smaller and the hull is larger, so the main spray sheet passes 0.91 m below the blades at 14,300 kg and 0.81 m at 15,100 kg. AP-020 asks for 1.1 m.

| | Spray strips, **chosen** | Engines 0.3 m higher | Engines 0.4 m higher |
|---|---|---|---|
| Weight, est | 21 kg | 40 kg | 54 kg |
| Extra drag, est | 0.014 m² | 0.016 m² | 0.022 m² |
| Pushes the nose down at 25 kt | No | 13 kNm | 18 kNm |
| Balance point | No change | 0.03 m higher | 0.04 m higher |
| Evidence | Tank test | Our spray sum | Our spray sum |

The strips are thin vertical plates, 76 mm deep, under the lower corners of the front hull. In a [tank test of the XPBB-1](https://ntrs.nasa.gov/citations/19930093024), strips of this depth for their hull width turned heavy spray in the propellers into occasional splashes. The test was at a slightly higher load for its size than ours.

Raising the engines has a side effect. Propellers above the balance point push the nose down, and at 25 kt the tail is too slow to hold it. The same report found that a lower nose raises the spray. The wing and booms can stay where they are, and in cruise the extra trim is small (a tail force of about 0.3 kN for 0.3 m).

The strips cost about 40 kg of cargo, and they use up the last 19 kg of the water limit on a bad day: the aircraft then leaves 7 kg too heavy.

**Test:** predict the XPBB-1's spray speeds from its drawing before reading the report's table.

## Problems, solutions and tests

| Problem | Solution | Free test |
|---|---|---|
| Flutter margin rests on wing twist stiffness | Make twist stiffness a requirement: at least 90% of the values in `loads.py`. Place balance weights once controls exist | Predict a published test of a whole model with engines and booms before opening its results |
| Booms, tail and free flight are not validated | Add a validation case for joined structures | As above. NACA and NASA tested several twin-engine models |
| Propeller whirl is missing | Add engine mount stiffness and the propeller's own forces | Repeat a published propeller-whirl test |
| Our sums and the formula disagree about the strut | Study both wings with and without it, with drag | Predict the strut and wing weight of a published strut-braced aircraft |
| The nose wheel carries too much | Move it forward, folding backward (from AP-019) | Run `layout.py` with the new position |
| The water limit is short by 7 kg on a bad day | Raise it by 0.1 t, about 10 kg of hull frames by AP-020's figure | Rerun the generator |

## What the generator should change

1. Keep the wing at an aspect ratio of 12. Its weight difference can stay.
2. Add 21 kg and 0.014 m² for spray strips.
3. Place the propellers 0.25 m further forward for the CT7-9C.
4. Report the flutter margin with each wing, and treat 12 as the longest checked.
5. Raise the 17-tonne water takeoff limit to 14.4 t.
6. Check the 18% saving it gives for the strut.

## The package

1. **Claim.** At 17,000 kg with two CT7-9C engines, a 35.2 m wing carries at least 500 kg more on the benchmark trip than a 32.5 m wing, with its own structure counted. **Supported by calculation only.**
2. **Decision.** Which wing the main design uses. If it is wrong, the hull, tail and balance work is repeated with the other one.
3. **Requirement.** GOAL-4, AC-5, AC-6, AC-10, AC-14.
4. **Design.** [large.py](../../models/large/large.py), with AP-022's numbers frozen in [generator2.json](inputs/generator2.json).
5. **Method.** AP-019's balance and flooding code, AP-020's water loads and spray sum, AP-008's wing sizing and V-04's air forces and flutter search. Gusts are stepped through time for a rigid aircraft that may rise but not pitch. Python with build123d and AVL.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | CT7-9C with gearbox: length, width, height | 2.438, 0.660, 0.737 | m | [EASA IM.E.010 issue 10](https://www.easa.europa.eu/en/downloads/7783/en), section 4 | nominal |
   | CT7-9C dry weight | 365.1 | kg | the same, section 5 | |
   | Cruise limit and dive speeds | 165, 230 | kt | AP-003, AP-008, assumed | |
   | Gust strength at 0 and 4,572 m | 56, 44 | ft/s | 14 CFR 25.341 | half at dive speed |
   | Strip depth against hull width | 0.032 | | NACA ACR L5F07 | 0.064 also worked |
   | Engine and boom group, each side | 1,416 | kg | AP-022, with 5% growth | |
   | Structural damping | 0.01 | | estimate, as in V-04 | 0 to 0.03 |
   | Turning radii of the loaded hull | 1.0 and 3.7 | m | est | |

7. **Assumptions.** The strut is stiff compared with the wing. The wing bends straight through the hull. The wing box runs from 15 to 62% of the chord. Tail skins are 1.6 mm carbon (est). Each engine is fixed rigidly to the wing.
8. **Verification.** The changed sizing function repeats AP-008's own answer. A hand sum of bending at the strut gives 478 kNm against 475. The new flutter model repeats 12 of V-04's runs within 3%, except one at 6%. Halving the wing pieces and counting more vibration shapes changed its speeds by less than 2%. The 3D hull volume agrees with a separate sum within 0.2%, and all 78 parts are valid solids.
9. **Validation.** None as a whole. The parts carry V-03 and V-04 (passed) and AP-008's wing misses of +10%, -43% and +6%. A miss of 43% on the difference would not change the choice.
10. **Result.** [layout.json](results/layout.json), [spray.json](results/spray.json), [loads.json](results/loads.json), [flutter.json](results/flutter.json), [decide.json](results/decide.json).
11. **Sensitivity.** Twist stiffness, structural damping, then the climb rule on one engine. With V-15's kinder climb rule the long wing still leads by 771 kg.
12. **Limits.** Not for building or flying. No fatigue, joints, aileron loads, ground bumps, or gust response of a wing that flexes (20% stronger gusts add 1 to 2% to the wing). The step and roof changes of AP-019 have still not been through the drag and takeoff sums.

**Which model AP-019 used.** AP-019's `balance.py`, `flooding.py` and `sizes.py` still draw the older aircraft and give the same numbers. We repeated the balance and both tables, and every value matched. Its two commands for `models/large/` now draw the new aircraft. Use `large.py --wing ap019` for the old one.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-024_long-wing/take_inputs.py       # 5 s, only to take newer generator numbers
python models/large/large.py                          # 20 s
python analysis/AP-024_long-wing/layout.py            # 50 s
python analysis/AP-024_long-wing/spray.py             # 5 s
python analysis/AP-024_long-wing/loads.py             # 60 s
python analysis/AP-024_long-wing/flutter_whole.py     # 6 min; add --check for the 5 s check only
python analysis/AP-024_long-wing/decide.py            # 10 s
python models/large/pictures.py                       # 12 s
```

**Patents:** plain vertical spray strips were published in 1945. Strips that fold away, the wheel arms and the rear cover **need a patent lawyer's check**.
