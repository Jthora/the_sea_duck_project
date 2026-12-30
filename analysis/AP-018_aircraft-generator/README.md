# AP-018: one generator for a whole family of Sea Ducks

**Class:** A explore &nbsp; **Status:** draft. A second AI agent checked it and [found errors](../../validation/V-15_generator-vs-real-aircraft/README.md)
**Date:** 2026-12-29, about 22:10 to 22:32 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

> **Read this first.** The [check against real aircraft](../../validation/V-15_generator-vs-real-aircraft/README.md) missed its pass mark. The sums are right, but some rules are too kind and others too harsh. Together, the proposed fixes bring 17 tonnes down to about **1,000 to 1,500 kg** of cargo. The true figure could lie anywhere from none to 2,400 kg, mostly because [our weight sums are uncertain](../../validation/V-14_flying-boat-weights/README.md). The tables below are the first version, and they will be replaced once the other checks are in.

**The trip:** 650 nautical miles (nm) from Ecuador to the Galápagos with cargo, unload, and 650 back without refuelling.

**Making the aircraft bigger is necessary, but not enough.** With today's technology, even 17 tonnes brings only about 150 kg of cargo. With a set of near-term improvements, 17 tonnes delivers about 1,600 kg.

This replaces the larger aircraft in [AP-017](../AP-017_what-limits-us/README.md), which looked better than they should. AP-017 kept the small hull, never checked the climb on one engine, and added nothing for the transport rules.

## What each size delivers

Cargo in kilograms, **not counting 200 kg for two pilots**. Every aircraft has engines big enough to climb on one engine on a 30 °C day.

| Takeoff weight | Wingspan | Today's technology | Near-term package | Package and 2032 materials |
|---|---|---|---|---|
| 8.6 t | 23.1 m | None | 50 | 550 |
| 12 t | 27.3 m | None | 880 | 1,570 |
| 15 t | 30.5 m | None | 1,240 | 2,100 |
| **17 t** | **32.5 m** | 150 | **1,620** | 2,600 |
| 20 t | 35.2 m | 480 | 2,190 | 3,340 |

These use the expected conditions: no wind going out, 8 knots against us coming home, 5% extra fuel, a backup airfield 50 nm away and 45 minutes of waiting.

**The near-term package** is four changes: an engine that burns 10% less, a smoother skin, cruise at 6,000 m with oxygen for the crew, and a lighter weight limit on water than on a runway.

### Three missions, three sets of conditions

| | Expected | Strict | Bad day | Meets |
|---|---|---|---|---|
| 15 t, package | 1,240 | 860 | 770 | The minimum of 1,000 kg, in expected conditions only |
| **17 t, package** | **1,620** | **1,200** | **1,090** | **The minimum, in all three** |
| 17 t, package and 2032 materials | 2,600 | 2,180 | 2,080 | The target of 2,000 kg, in all three |
| 20 t, package | 2,190 | 1,700 | 1,580 | The target, in expected conditions only |
| 20 t, package and 2032 materials | 3,340 | 2,860 | 2,740 | The stretch of 3,000 kg, in expected conditions only |

"Strict" means 10% extra fuel, a backup 100 nm away and 10 knots against us both ways. "Bad day" is the same with 17 knots against us coming home, a wind met about one day in ten.

## What each change is worth

Each change is tried alone at 17 tonnes, with the engine and wing chosen again every time.

| Change | Cargo |
|---|---|
| Materials expected around 2032 | +1,030 kg |
| One engine rests in cruise | +1,000 kg |
| One body and a side door, which would not look like a Sea Duck | +770 kg |
| Cruise at 6,000 m with oxygen | +730 kg |
| A lighter limit on water, 80% of the runway limit | +340 kg |
| An engine that burns 10% less | +340 kg |
| Smoother skin | +130 kg |
| Propeller factor 0.85 or 0.74 instead of 0.80 | +200 or -280 kg |
| Hull 25% wider | **-670 kg** |
| Hull as wide as in the cartoon | **-3,300 kg. The trip fails** |

**Hull width is the expensive part of looking like the show.** We suggest keeping the hull at about 2.4 to 2.5 m wide, and getting the look from the nose, the booms, the wing and the rear door.

## The Albatross, by the same rules

| Albatross with turboprops | Load of cargo, expected | Climb on one engine at 30 °C, rule asks 2.4% |
|---|---|---|
| At its military weight of 17.0 t | 2,050 to 2,930 kg | **-1.4 to -0.6%. It cannot climb** |
| At its civil weight of 13.9 t | None to 440 kg | 1.5 to 2.3% |

**The rival's 2.2 tonnes needs its military weight.** The [civil version](../../data/comparable-aircraft.csv) was approved at 13,882 kg on land. **That comparison was unfair.** We gave our aircraft better engines and a higher cruise, and the Albatross neither. With the same help and Grumman's own range figures, a civil Albatross carries [about 750 to 1,460 kg](../../validation/V-15_generator-vs-real-aircraft/README.md), roughly level with ours. The turboprop weights and drag are our estimates.

## Checks at 17 tonnes with the package

| Check | Result |
|---|---|
| Climb on one engine, 30 °C, four cases of [25.121](https://www.ecfr.gov/current/title-14/section-25.121) | Met. It sets the engine size: 1,560 kW each |
| Straight flight with one engine stopped | Met |
| Takeoff from water, 30 °C | Met |
| Floats with any two neighbouring spaces flooded | Met in calm water. The worst pair leaves it leaning 17° nose or tail |
| Propeller 0.46 m above still water | Met |
| Leaves the island below the water limit | Met, with 100 kg to spare |
| **Go-around soon after takeoff, [25.1001](https://www.ecfr.gov/current/title-14/section-25.1001)** | **Missed: 1.95% against 2.1%.** Fit a fuel dump system, or engines slightly larger |
| **Landing on water with the cargo aboard** | **Not possible in this version.** It arrives at 15.1 t and the water limit is 13.6 t. It must land on the island's runway, and can leave from the water |

Meeting a check here is a first look on paper. It is not compliance with a rule.

## Can the weights be trusted?

**Only roughly.** We first wrote that they work better at this size. A [sealed test on other large flying boats](../../validation/V-14_flying-boat-weights/README.md) says otherwise: one of four came within 3% of takeoff weight, and the misses ran from 18% too light to 13% too heavy. At 17 tonnes, anything from 9,600 to 12,400 kg empty is believable. Our 11,218 kg sits a little on the heavy side of the middle. At 12,400 kg, only about 370 kg of cargo is left.

Two things in our sum need work. It counts about 600 kg of savings from carbon parts, although every aircraft behind the formulas was metal. It may also undercount wheels that fold into a hull, by up to about 1,100 kg.

The earlier check was kinder. The same formulas missed the Albatross by -0.3% of takeoff weight and the CL-215 by +0.9%. On small Grumman amphibians they were 10 to 21% too high. That check was not blind, and none of those aircraft has twin booms and a rear door.

An error of 3% of takeoff weight would be about 500 kg at 17 tonnes. **That is a third of the cargo.**

## What we suggest

Make 15 to 17 tonnes the main design and **lead with 17**. Keep the 8.6-tonne aircraft as the reference.

| Problem | Solution | Free test |
|---|---|---|
| The engine is imaginary | Choose a real one with its real weight and fuel burn | Fly the trip with each certified engine |
| The gain from flying at 6,000 m is one formula | Check fuel burn at height, oxygen and wind | Compare with a published engine table |
| The propeller factor is a guess | Predict a published propeller test | Within 5%, before looking at the answer |
| Nothing is drawn at this size | A new 3D model with a real hold, tanks and wheels | Balance through the whole trip |
| Landing on water with cargo | Price a higher water limit | Hull loads by the water-load rules |

All five are being worked on.

## The package

1. **Claim.** With near-term improvements, 17 tonnes can deliver at least 1,000 kg on the benchmark trip in all three conditions. **Supported by calculation only.**
2. **Decision.** Size, wing, hull width and engine class.
3. **Requirement.** GOAL-4.
4. **Design.** AP-006's hull shape, scaled by the cube root of the water weight. The tail keeps its proportions.
5. **Method.** Weights from [AP-001](../AP-001_empty-weight/README.md), drag from [AP-007](../AP-007_drag/README.md), water takeoff from AP-002, and a trip flown in order. [generate.py](generate.py), [levers.py](levers.py), [candidates.py](candidates.py).
6. **Inputs.** Written at the top of each script. "est" marks our estimates.
7. **Assumptions.** Propeller factor 0.80, which [V-13](../../validation/V-13_propeller/README.md) supports in the climb. The 0.76 used for takeoff is too hopeful at low speed. A trial with the measured trend costs about 25 kg of cargo, and the next version will include it. 5% growth. A guessed 340 to 380 kg for the transport rules. Engines above 1,300 kW weigh 0.27 kg per kW.
8. **Verification.** At 8.6 tonnes it gives 6,154 kg empty and 18.7 m long. AP-010 and AP-011 give 6,200 kg and 18.6 m.
9. **Validation.** None for the whole model.
10. **Result.** [candidates.json](results/candidates.json), [levers.json](results/levers.json), [family.json](results/family.json).
11. **Sensitivity.** The table of changes above. A very long wing, 35.7 m, adds about 240 kg, but it is outside the range that the weight formulas were made for.
12. **Limits.** No balance, spray, waves, strength, flutter or icing. Not for building or flying.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-018_aircraft-generator/candidates.py    # 15 s
python analysis/AP-018_aircraft-generator/levers.py        # 45 s
python analysis/AP-018_aircraft-generator/generate.py      # 1 minute, 189 designs
```
