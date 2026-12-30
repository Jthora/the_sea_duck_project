# One aircraft from six studies

*Research report. Started 2026-12-29 17:52 CST, finished 2026-12-29 18:09 CST. Later corrections are in [decisions](../../decisions.md).*

> **Corrected 2026-12-29 18:26 CST, after the [skeptic's review](8-skeptic.md).** For planning, use the [summary](README.md): today's technology (PROVEN) is about 6,200 kg empty with 2.6 m² of drag area, not 5,897 kg and 2.39 m². It then carries 1,326 kg over 200 nm, 1,114 kg over 300 nm and 490 kg over 600 nm. The calculated tables below keep their original numbers. Text that was wrong is changed and marked *Corrected*.

**Using technology already in certified aircraft, our twin-boom amphibian comes out at about 5,900 kg empty instead of 7,220 kg.** It then carries about 1,650 kg over 200 nautical miles (nm). It misses the original goal, 1,000 kg over 600 nm, by about 150 kg.

These are calculations. The random draws below put the empty weight anywhere from 4,900 to 7,000 kg.

![Side, top and front views of the concept and the new aircraft. The new hull is much narrower and floats closer to level.](old-and-new-shape.png)

To repeat it, run `python analysis/AP-010_light-airframe/integrate.py` after the [setup](../../../tools/setup/README.md). [AP-010](../../../analysis/AP-010_light-airframe/README.md) explains the method and shows where members disagreed.

## Three aircraft

All keep twin engines, twin booms, a high wing, a boat hull and a rear opening, at the same 8,618 kg takeoff limit.

| Weights in kg | Concept | PROVEN: flying today | IMPROVED: by 2032 | RADICAL: breakthrough |
|---|---|---|---|---|
| Hull | 1,424 | 1,228 | 954 | 706 |
| Wing, booms, tail | 1,958 | 1,293 | 1,125 | 887 |
| Wheels | 639 | 639 | 604 | 604 |
| Engines, propellers, cowls | 1,088 | 1,010 | 995 | 977 |
| Cargo floor and doors | 363 | 274 | 245 | 210 |
| Everything else | 1,404 | 1,172 | 1,197 | 1,300 |
| 5% growth | 344 | 281 | 256 | 234 |
| **Empty** | **7,220** | **5,897** | **5,377** | **4,920** |
| **Drag area, m²** | **3.2** | **2.4** | **2.2** | **1.8** |

Drag area is the size of a flat plate with the same drag. Older reports gave the concept 2.1 m², which [member 2](2-drag.md) found too hopeful.

## Cargo by distance

In kg, with fuel for 10% extra distance, 100 nm to another airport and 45 minutes of holding.

| | 100 nm | 200 nm | 300 nm | 400 nm | 600 nm |
|---|---|---|---|---|---|
| Concept | 439 | 197 | none | none | none |
| PROVEN | 1,862 | 1,656 | 1,452 | 1,249 | 848 |
| PROVEN, 500 kg heavier | 1,362 | 1,156 | 952 | 749 | 348 |
| IMPROVED | 2,404 | 2,206 | 2,009 | 1,814 | 1,428 |
| RADICAL | 2,895 | 2,708 | 2,523 | 2,340 | 1,977 |

Nobody has checked that the floor can take more than 1,000 kg.

## Where the weight went

| Change from 7,220 kg | kg | Kind |
|---|---|---|
| Two weight methods averaged: hull (*Corrected: was one line of +65*) | +313 | Corrected estimate |
| Two weight methods averaged: wing, booms and tail. The method behind this was up to 45% too light on real parts | -248 | Corrected estimate, doubtful |
| Slim hull with a rear deck | -520 | Real |
| Longer kneeling legs, loose ramps | +52 | Real |
| Struts, longer span, smaller tail | -80 | Real |
| Smaller propellers, extra battery | -42 | Real |
| Bare hold, simpler hydraulics | -206 | Real |
| Heated hold and approval to fly in ice (*Corrected: was listed as real*) | -131 | Given up. The weight returns if they do |
| Built-in ramp and anchor gear | -76 | Moved to kits |
| Carbon wing, booms, tail, cowls, floats, floor | -438 | Real, least certain |
| Parts that lower drag | +51 | Real |
| **PROVEN, 5,897 kg** | **-1,323** | *Corrected:* -1,181 real, -131 given up, -76 moved, +65 corrected |
| **IMPROVED, 5,377 kg:** carbon upper hull, better flaps, lighter wheels | **-520 more** | Real |
| **RADICAL, 4,920 kg:** thinnest carbon, gust control | **-457 more** | Real |

[Member 5](5-equipment-diet.md) thinks our wheel, propeller, electrical and avionics estimates are 444 kg too heavy. We have not counted that, because those errors may be hiding structure that is too light.

## Does it pass?

| Check | PROVEN | Needed |
|---|---|---|
| Balance, two sets of part positions | 13 to 26% of wing depth. *Corrected: with 500 kg only. 1,000 kg placed 1 m too far forward gives 11.0%, a miss* | 12 to 27% |
| Rear opening above still water | **0.29 m: miss** | 0.30 m |
| Two neighbouring spaces flooded | floats in all 16 cases | all |
| Takeoff from calm water | 752 m, 32 s | leaves the water |
| Least spare thrust on the water | 36%, or **19%** by a stricter rule | 25% |
| Climb on one engine, 15 °C (*Corrected: 2.0% at 2.6 m², and 1.3 to 1.8% at 30 °C*) | 2.3% | 2.0% |
| Main wheels wide enough apart | **miss: needs 3.6 m, no leg drawn** | |
| 1,000 kg over 600 nm | **848 kg: miss** | 1,000 kg |

IMPROVED and RADICAL miss only the wheels. Spray, waves, flutter, fatigue and stalling were not calculated for any of them.

## Chances

From 3,000 random mixes of the uncertain inputs per case:

| Cargo and distance | PROVEN | IMPROVED | RADICAL |
|---|---|---|---|
| (a) 500 kg over 200 nm | 90% | 97% | 99% |
| (b) 1,000 kg over 300 nm | 65% | 85% | 94% |
| (c) 1,000 kg over 600 nm | 36% | 60% | 80% |

IMPROVED and RADICAL assume that their technology arrives. In a smaller set of 300 mixes that also had to climb and leave the water with thrust to spare, PROVEN scored 88, 64 and 37%. At full takeoff weight it climbs well enough in only 68%.

## Smaller jobs need smaller aircraft

Less weight needs less wing, engine and fuel, which saves more weight. With the same hull, PROVEN needs a takeoff weight of 6,590 kg for (a), 7,760 kg for (b) and 8,840 kg for (c). The last is just above the 8,618 kg limit for small-aircraft rules.

## What features cost

Cargo lost over 200 nm:

| Keep | Cost |
|---|---|
| Twin booms and rear opening, instead of one body and a side door | 450 kg |
| Twin booms alone | 90 to 300 kg |
| Wide military pallet | 370 kg, and too little climb |
| Heated hold and icing approval | 130 kg |
| Built-in ramp | 110 kg |

## Should we believe it?

- PROVEN is 68% empty weight. The real Twin Otter on amphibious floats is 69%, without our twin booms. Treat 5,900 kg as a target.
- Our combined structure methods miss real wings, tails and hulls by 22% on average. One small tail came out 37% too light.
- The Cessna SkyCourier has our takeoff weight. Our cargo sum predicted 400 nm with 2,268 kg at 200 knots. A [distributor](https://tadistributors.com/aircraft/cessna-skycourier/) lists 400 nm, without conditions; we read that in a search summary, and I half remembered a similar figure.

## Predicted measurement

Print the new hull at 1:10 (1.33 m long). Add light side floats, because the hull alone rolls over. Load it to 7.41 kg, balanced 0.746 m from the nose.

**In still fresh water it should rest 3.6° tail-down (3.3 to 3.9), with the bare deck edge 24 mm above the water (21 to 27).** Below 15 mm, the rear must be redrawn. This needs only a pool, a level and a ruler.

*Corrected: this said 34 mm (31 to 37), with a limit of 25 mm. Those figures include a 10 mm lip along the deck edge that the instructions never mentioned. Print the hull without the lip.*

## Next

| Problem | Solution | Test |
|---|---|---|
| Wheels too close together | Legs that swing out about 0.8 m past each hull side | Draw and weigh a set; over 640 kg breaks the budget |
| Weights too uncertain | Predict a small twin's itemised weights unseen | Total within 4% of takeoff weight |
| Takeoff sum fails a known flying boat | Tank data for slim hulls | Repeat NACA's 22-second takeoff |
| Thin climb margin | 3.0 m propellers: +22 kg, climb 2.7%. *Corrected: the certified propeller member 5 weighed stops at 2.70 m, so use a hot-day weight limit first* | Maker's thrust figures |

**We suggest promising (a), aiming for (b), and leaving (c) for later.** The rear cover and wheels need a patent lawyer's check. [AP-010](../../../analysis/AP-010_light-airframe/README.md#changes-we-recommend) lists the exact file changes. None has been made.
