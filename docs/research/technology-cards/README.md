# 566 technology cards: what to try first

*Research report. Started 2026-12-29 16:25 CST, finished 2026-12-29 17:13 CST. Later corrections are in [decisions](../../decisions.md).*

AI agents collected 566 cards about technologies and other people's projects. Together, the fuel-saving ideas might cut trip fuel by **about 7% on a cautious estimate and 28% on an optimistic one**. None has been tested on our shape. **These figures are for the first, wide aircraft on a 600 nm trip.** For the slim aircraft over 300 nm, most of these gadgets weigh more than they save: see [AP-013](../../../analysis/AP-013_card-gains/README.md). The best first steps are a towed hull model and a part-by-part weight study.

The [cards](../../../data/technologies/cards/) hold the sources, rights and suggested tests; the [guide](../../../data/technologies/README.md) explains them.

Evidence grades: **A** in regular use (67 cards), **B** measured independently (83), **C** a developer's figure or single study (368), **D** claimed without adequate measurements (29), **X** contradicted by independent tests (19).

A grade describes the evidence for the benefit, not whether the idea suits this aircraft. Many sources were read only as summaries. Patent sites mostly blocked us, so every patent route needs a patent lawyer's check.

## The 24 best picks

Ranked by judgement against our [problem list](../../problems.md), evidence, rights and cost. Also in [picks.json](../../../data/technologies/picks.json).

| # | Card | Grade | Why |
|---|---|---|---|
| 1 | WAT-046 Printed hull models for the towing tank | B | Cheap towed models let us compare several hull bottoms for drag and spray. |
| 2 | STR-040 TACS wing-box solver | C | Sizes skins part by part, replacing guesses in empty weight, our biggest risk. |
| 3 | PRT-039 Free rulebooks for printed flight parts | A | Free guidance on which printing records to keep from the first part. |
| 4 | WAT-007 Vertical spray strips along the hull edge | B | May keep spray off propellers. Tank tests were mixed. |
| 5 | AVI-023 Wheel warning that senses water or land | C | Wheels-down water landings are a leading seaplane accident. Units are on sale. |
| 6 | STR-023 Bolts that stop a glued joint unzipping | B | Bolts can stop a glued joint peeling, which suits an airframe assembled from sections. |
| 7 | AVI-001 ArduPilot open autopilot | A | Free, widely used autopilot for the uncrewed test aircraft. Water takeoff is ours to write. |
| 8 | PRT-005 A3TB, a printed aircraft built to flutter | C | Shows how a printed model can test flutter calculations. |
| 9 | STR-042 Shared aircraft material data (NCAMP) | A | Shared data could save testing a material from scratch. |
| 10 | ENG-030 Daily fresh-water engine rinse | A | Engine-maker advice in salty air. Draw in fittings and access early. |
| 11 | WAT-030 Martin's double-acting seal for hull doors | C | An expired design for a watertight hull door, close to what our rear ramp needs. |
| 12 | ENG-026 GE Catalyst turboprop | C | Certified, with printed parts. Check its fuel claim against a PT6A. |
| 13 | PRP-013 Raisbeck and Hartzell quiet propellers | C | Certified quiet propellers for similar twins could save years. |
| 14 | WAT-017 Interceptor blades with a stern flap | B | Cut boat drag in tank tests. May help takeoff, but could upset trim. |
| 15 | MIS-039 Seaplane windows that push out | C | About 67% of deaths in 103 fatal water accidents were drownings. Plan exits early. |
| 16 | ENG-031 Resting one engine in cruise | C | May cut cruise fuel with little added weight. Restart and one-sided thrust need proof. |
| 17 | AIR-003 One large vortex fin on each side of the tail | C | Expired patent. Helped bare upswept fuselages, so test with a wing. |
| 18 | MIS-008 SkyCourier roller floor and container bay | A | A land aircraft at our weight limit: a yardstick for hold, floor and balance. |
| 19 | STR-007 Friction stir welding | A | Fewer rivet holes, so fewer places for a metal hull to leak. |
| 20 | ELE-019 Approved lithium aircraft battery (TB44) | A | Approved backup for radios, instruments and pumps. Not for thrust. |
| 21 | PRP-034 AcousticAnalogies.jl and CCBlade.jl | C | Compares propeller noise and power before we print a blade. |
| 22 | PRT-036 Soaking printed plastic in sea water before trusting it | B | A cheap test for every printed plastic part near salt water. |
| 23 | AIE-015 Ax: letting software choose the next experiment | C | Chooses the next most useful test of samples, propellers or hulls. |
| 24 | HYD-034 Liquid hydrogen spilled on water: 75 tests | B | Ignited in 60 of 75 releases. Read before drawing a hydrogen tank. |

## Ten combinations

| Cards | What to expect | First test |
|---|---|---|
| **One hull model, many add-ons:** WAT-046, WAT-007, WAT-017, AIE-015 | Tests strips and blades on one hull. They share the water flow, so effects may not add | Tow the hull bare, with each, then with both |
| **A cleaner rear hull:** AIR-003, AIR-020, AIR-039 | Smoother air behind the hull. Gains overlap; wool tufts show what works | Tunnel-test bare, fins, cover, both |
| **Modern engine, one resting:** ENG-026, ENG-031 | Less fuel in slow cruise. Gains overlap: modern engines waste less at low power | Simulate the trip with one and two engines |
| **Quiet propeller workshop:** PRP-034, PRP-040, PRP-033, AIE-015 | Predict, print, measure, repeat. Quiet and efficiency trade against each other | Predict three measured propellers blind |
| **Salt and spray care:** WAT-007, ENG-030, ENG-029, PRP-030 | Less water arrives, coatings slow wear, rinsing removes salt. May add engine life, not range | Coat and rinse samples in salt spray, then weigh them |
| **Section joints with a backup:** STR-022, STR-023, STR-027 | Glue seals, bolts limit peeling, sensors watch nearby metal. One fault must not defeat all three | Salt-soak glued and bolted strips, then peel them |
| **Printed-part proof chain:** PRT-039, STR-042, PRT-036, PRT-037 | Each step catches a different way for a printed part to fail | Take one harmless bracket through all four |
| **Boom flutter ladder:** STR-034, STR-035, PRT-005 | Checks tools on a known wing, then our own booms. Adds confidence, not performance | Match the Pazy wing, then tap-test a boom |
| **Safer water touchdown:** AVI-022, AVI-023, WLD-051 | Height and wheel warnings target different accidents. The bee study shows why cameras need backup | Log readings over a lake, runway and grass |
| **Power after both engines stop:** ELE-020, ELE-019, AVI-033 | The air turbine works in the glide, the battery afterwards. A map shows places within reach | Test the handover on a bench |

## How much fuel could this save?

The comparison is a 600 nautical mile (1,111 km) trip at 120 knots, starting at 8,618 kg, with ordinary turboprops burning an estimated 936 kg. At that speed about 56% of the drag comes from pushing the body through the air and 44% from making lift. Gains multiply only when they act on different losses.

| Loss | Cautious | Optimistic | Ideas behind it |
|---|---|---|---|
| Body drag | 2% less | 8% less | AIR-003, AIR-020, AIR-021 |
| Lift drag | None | 8% less | AIR-011 winglet or a longer tip, not both |
| Takeoff weight | None | 3% less | STR-040, STR-007 |
| Propeller | None | 3% better | PRP-039 or a similar blade |
| Engine | 6% less fuel | 15% less fuel | ENG-026, whose maker claims up to 18% |
| Resting one engine | None | 5% less fuel | ENG-031 |

- **Cautious:** (0.56 × 0.98 + 0.44) × 0.94 = 0.93, or 7% less fuel.
- **Optimistic:** (0.56 × 0.92 + 0.44 × 0.92 × 0.97²) ÷ 1.03 × 0.85 × 0.95 = 0.70, or 30% less. A step-by-step calculation gives 28%, because drag savings do not reduce takeoff and climb fuel.

Every percentage is our estimate. The engine figure is the weakest: without it, the cautious saving is about 1%. Resting an engine counts for only 5% because a modern engine wastes less at low power. Retracting floats are already in our drag figure.

## Contested claims

| Card | Claimed | Measured | Cheapest decisive test |
|---|---|---|---|
| ENG-001 Thunderstorm Generator (D) | About twice the energy output, cleaner exhaust | A reader of posted data found a CO2 peak about 4.5 times lower. Exhaust flow and weighed fuel are missing. We found no controlled test for or against | One generator at fixed load: weigh fuel, measure exhaust, swap blind six times |
| ENG-002 Pantone GEET reactor (X) | Saves fuel, cleans exhaust | A student thesis found about 80% less power and 96% less carbon monoxide | Weigh fuel, measure power and account for all the carbon |
| ENG-003, HYD-032 HHO kits (X) | Saves fuel | About 4% less diesel, but making the gas took more energy than it saved | Power the kit from the generator being tested |
| ENG-004 Fuel-line magnets (X) | Up to 27% better mileage | No effect on two cars in US government tests | Already done |
| HYD-033 Meyer's water fuel cell (X) | A car that runs on water | Court experts found ordinary electrolysis | Meter electricity in and hydrogen out for an hour |
| PRP-001 Toroidal propeller (X) | Much quieter drones | One bought looped propeller was louder in hover at every thrust | Print looped and plain blades, then compare at equal thrust |
| AIR-013 Spiroid wing tips (D) | 10% less cruise fuel | Maker's figure only. Plain tips did better at low altitude in one US study | Fly three tips on one small glider |

## Duplicates

Fifteen pairs cover the same subject, leaving about 551 separate ones: ENG-026/PRT-001, ENG-003/HYD-032, ENG-016/HYD-060, ENG-030/WAT-028, PRP-021/AIR-027, PRP-024/ELE-040, WAT-047/PRT-008, WAT-048/ELE-037, PRT-019/AIE-008, PRT-021/AIE-032, PRT-026/AIE-003, PRT-029/AIE-034, PRT-030/AIE-035, STR-028/AVI-037 and AVI-052/MIS-045.

## What is missing

- **Balance (P7)** has only 10 cards, against 106 for hydrogen and batteries. 
- **Everyday systems:** little on fuel tanks, landing gear or ramp actuators in salt water, and no bird-strike tests.
- **Our shape:** no flutter measurements for a similar twin-boom aircraft or powered spray test of a wide hull.
- **Long service:** few results for printed joints under repeated loads in salt water.
- **Rights:** 244 cards say "unknown".

## Checked afterwards

*Added 2026-12-29 17:16 CST.*

- We tried 912 of the 1,048 source links. One address had moved, and we replaced it. About 120 sites refused or limited the automatic check, so those links still need a person.
- The fuel calculation is saved as [savings.py](../calculations/technology-cards/savings.py) and gives the same 7% and 28%.
- We tried to read two Divergent patents about printed sections (cards AIE-008 and PRT-019). Three patent sites refused, so their claims are unconfirmed.
