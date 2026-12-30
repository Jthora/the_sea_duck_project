# V-16: does our generator predict the CN-235?

**Status:** draft, not checked by a person. **Date:** 2026-12-29, 23:05 to 23:18 CST. **Prepared by:** AI agent (see [ai-use.md](ai-use.md))

The CN-235 is a twin-engine cargo aircraft of 15 to 16.5 tonnes. Its engines are the GE CT7-9C or its close relative, the CT7-9C3. We chose the CT7-9C for our 17-tonne design, so this is the closest real aircraft we have found for testing our sums.

**Result: missed.** [Version 2 of the generator](../../analysis/AP-022_generator-2/README.md) makes the CN-235 look worse than it is. It burns about 30% too much fuel, flies 18 to 37% too short at normal loads, and climbs far too slowly on one engine. We added the Saab 340B and Dash 8-300 as extra tests, and their errors are smaller and mixed.

**Nothing in the generator should change yet.** The cargo figure for 17 tonnes stays at 1,148 kg on an expected day, 696 kg with strict reserves and 587 kg on a bad day. The CN-235 suggests that our fuel and climb sums make those figures too low rather than too high, but one aircraft is not enough to raise them. It says nothing about empty weight, which matters most.

## Scores

| Figure | Pass mark | Passed | Average error |
|---|---|---|---|
| Range | Within 10% | 1 of 11 | 19% too short |
| Cruise fuel per hour, CN-235 | Within 10% | 0 of 4 | 30% too high |
| Trip fuel, Saab 340B | Within 10% | 1 of 2 | 15% too high |
| Climb on two engines | Within 10% | 3 of 5 | 19% too fast |
| Slope on one engine, present rule | Within 0.6 points | 0 of 4 | 2.5 points too low |
| Slope on one engine, kinder rule | Within 0.6 points | 0 of 4 | 2.0 points too low |
| Height limit on one engine, present rule | Within 600 m | 1 of 4 | 930 m too low |
| Height limit on one engine, kinder rule | Within 600 m | 2 of 4 | 230 m too low |

Every row is in [results.json](results.json). The pass marks were fixed first, in [pass-mark.md](pass-mark.md).

### Range and fuel

| Aircraft and load | Predicted | Published | Error |
|---|---|---|---|
| CN-235-300 at 16.5 t, 3,000 kg | 1,479 nm | 2,200 nm | -33% |
| CN-235-300 at 16.5 t, 4,500 kg | 791 nm | 1,260 nm | -37% |
| CN-235-300 at 15.8 t, 3,218 kg, long-range speed at 20,000 ft | 1,280 nm | 1,632 nm | -22% |
| CN-235-300 at 15.8 t, 4,640 kg, long-range speed at 20,000 ft | 604 nm | 763 nm | -21% |
| Saab 340B, 3,400 kg | 462 nm | 400 nm | +15% |
| **Dash 8-300, 5,000 kg** | **898 nm** | **924 nm** | **-3%, pass** |
| CN-235-300 fuel, long-range speed at 20,000 ft | 440 kg/h | 331 kg/h | +33% |
| CN-235-300 fuel, top cruise speed at 20,000 ft | 605 kg/h | 457 kg/h | +32% |

The makers do not state their reserves. We assumed 45 minutes, as the pass marks say. Without any reserve the CN-235 still comes out 5 to 28% short in these four rows. If the airliners also carry fuel for another 100 nm, the Saab becomes 18% too short and the Dash 8 17%.

The fuel per hour is our own calculation. The maker's table gives range and time for two loads at the same takeoff weight. The lighter load leaves room for 1,422 kg more fuel, so dividing that by the extra hours gives the fuel rate, whatever the reserves are.

### Climb on one engine

| CN-235-300, 100 ft/min left at the height limit | Present rule | Kinder rule | Published |
|---|---|---|---|
| 15.8 t, sea level, standard day | 178 ft/min | 232 ft/min | 500 ft/min |
| 14.2 t, sea level, standard day | 331 ft/min | 382 ft/min | 680 ft/min |
| 15.8 t, 5,000 ft, 25 °C above standard | -24 ft/min | 37 ft/min | 260 ft/min |
| 14.2 t, 5,000 ft, 25 °C above standard | 138 ft/min | 196 ft/min | 400 ft/min |
| Height limit, 15.8 t, standard day | 1,900 m | 3,150 m | 3,505 m |
| Height limit, 14.2 t, standard day | 4,650 m | 5,150 m | 4,481 m |
| Height limit, 15.8 t, 20 °C above standard | 1,050 m | 1,600 m | 2,256 m |
| Height limit, 14.2 t, 20 °C above standard | 2,350 m | 2,850 m | 3,414 m |

The two-engine climb passes at sea level (1,477 against 1,450 ft/min) but is 40 to 51% too fast at 5,000 ft on a hot day. The sea-level pass may be luck. In the maker's table, losing an engine costs 950 ft/min, which equals about 750 kW of useful push. By our sums one engine gives about 1,050 kW (est), so the maker probably used a lower power setting for the two-engine figures.

## Which climb rule won?

When an engine stops, its propeller is turned edge-on, and the pilot holds the aircraft straight with rudder and a slight lean. Both add drag. The present rule charges a lot for this. The kinder one, from [V-15](../V-15_generator-vs-real-aircraft/README.md), charges much less for the propeller and a little more for the rudder.

**The kinder rule won, but it may not replace the present one yet.** It had the smaller error in both slope and height limit. The pass marks also asked it to pass half of the one-engine figures, and it passed 2 of 8. They asked for two aircraft, and we found one-engine figures for only one.

Changing the rule would not be enough to match the CN-235. Even with drag lowered to fit the published fuel, the kinder rule gives 351 ft/min at sea level against 500. Part of the gap may be power: with the engine's emergency rating of 1,394 kW it gives 422. The published table does not state its power setting.

## Where the fuel error comes from

We worked this out after seeing the answers, so it is an explanation and not a test ([after.py](after.py)).

- **We gave the CN-235 too much drag.** We used 2.25 m², halfway between adding up its parts (2.48) and working back from its top speed (2.01). If our fuel formula is right, the published fuel fits 1.5 to 1.7 m².
- **We assumed too much cruise power at height.** Our engine gives 1,153 kW at 15,000 ft. The published figure for the sister CT7-9D is about 1,010 kW (est, after removing jet push). With that, the top speed gives 1.76 m² of drag.
- **The fuel formula itself looks sound.** At 15,000 ft it is within 1% of the published CT7-9D figure. With 1.76 m² of drag, it could still be up to about 8% high at gentle cruise power.
- **The propeller table stops at 150 knots.** Above that the generator keeps the 150-knot efficiency, which is 3 to 4 points too low at 170 to 190 knots by the method in [V-13](../V-13_propeller/README.md).

The parts sum used our own guesses for the CN-235's body, tail and engine housings, so its miss does not prove that the Sea Duck's drag is too high. [AP-007](../../analysis/AP-007_drag/README.md) found the same method too low on four other aircraft.

## What it could do to the 17-tonne cargo

Cargo in kilograms, computed with `generate2.py` unchanged and its inputs switched from outside.

| If this is true | Expected day | Strict | Bad day |
|---|---|---|---|
| **As designed** | **1,148** | **696** | **587** |
| Engine gives 12% less cruise power at height | 1,148 | 696 | 587 |
| Propeller table carried past 150 knots | 1,165 | 715 | 606 |
| Kinder climb rule | 1,303 | 850 | 741 |
| Fuel use 5% lower | 1,340 | 911 | 807 |
| Drag 10% lower | 1,493 | 1,062 | 959 |
| Drag 20% lower | 1,676 | 1,266 | 1,168 |

Our pass marks allow a fuel or drag correction when three figures from two aircraft point the same way, and they do. We still advise against applying one to the Sea Duck now. The error lies mainly in how we estimated the CN-235's drag, and the Sea Duck's hull has its own drag estimate.

## Problems, solutions and tests

| Problem | Solution | Free test |
|---|---|---|
| The one-engine climb is too pessimistic, and only one aircraft shows it | Find a second aircraft with a published one-engine table and its power setting | Seal a prediction with both rules. The kinder rule must pass half of the figures and be no more than 0.3 points or 300 m too hopeful |
| Our parts sum gave the CN-235 too much drag | Measure its body, tail and housings from a published three-view drawing | Predict the drag again without the 1.15 allowance and with it. Compare with 1.5 to 1.8 m² |
| Cruise power at height is too high for the CT7 | Fit the engine's power at height to the published CT7-9D figure | Predict the Saab 340B's published trip times at 20,000 ft within 5% |
| The propeller table ends at 150 knots | Extend it to 230 knots with V-13's method | Agreement within 1 point with the present table at 150 knots |

## How blind was it?

The prediction was sealed at 23:13:16, and the published performance was opened after that ([seal.txt](seal.txt)). `score.py` refuses to run if a sealed file changes. The seal was not published first, so it is weaker proof than a public one.

- **The AI remembered some answers** before sealing: two-engine climb and range for all three aircraft, but no firm one-engine figure. They are written in the sealed [inputs](inputs/aircraft.json). For the CN-235 its memory of 1,780 ft/min differs from the 1,450 we scored against.
- **One leak:** the CN-235's takeoff and landing distances slipped past the filter. They are not scored.
- **A maker's report marked as proprietary was opened by mistake.** A US government site hosts it, and we saw its filtered input lines before reading the notice. We deleted it and used none of its figures. The propeller size of 3.35 m comes from another site, although the CN-235-300 has a newer propeller that may be larger. We repeated the sea-level climb and the height limits on one engine with 3.6 m (est), and no pass or miss changed.
- **EASA's website answered with a bot check,** so we used the UK regulator's copy of its noise sheet instead.
- **We departed from the pass marks once.** They say to use the nearest sealed case. The best source gives weights and temperatures between our cases, so we ran the sealed code at the stated conditions. The nearest sealed height limit gives the same verdict: 2,050 m and 3,300 m against 3,505.
- **Saab loads and the full CN-235 load** lie just past the sealed table, so we extended the last straight line.
- **Wrong time in a sealed file:** `aircraft.json` says the inputs were collected until 23:20. They were finished before the seal at 23:13.

## Run it again

```bash
source tools/setup/activate.sh
python validation/V-16_cn-235/predict.py     # about 20 s; do not add --write
python validation/V-16_cn-235/score.py       # under a minute
python validation/V-16_cn-235/after.py       # under a minute
```

[peek.py](peek.py) is the filter that hid the answers.

## Sources

| Source | Used for |
|---|---|
| [CN-235-300 answers to the US smokejumper board](https://fs-prod-nwcg.s3.us-gov-west-1.amazonaws.com/s3fs-public/2023-06/sases-cn-235-300-responses.pdf), EADS CASA, published by the US National Wildfire Coordinating Group. No restriction notice. SHA-256 `833603cfe663e22ba0685ca489114264571fdb2cd9012ac97868cf5968c2d72d` | Climb, height limits, range at 15.8 t |
| [Airbus Military CN235 page](https://web.archive.org/web/20140416210616/http://www.airbusmilitary.com/Aircraft/CN235/CN235Spec.aspx), archived 2014 | Weights, fuel, top speed, range at 16.5 t |
| [EASA noise sheet A.186](https://caa.co.uk/Documents/Download/3934/ca692457-336e-4190-840e-cd26cf498935/2652), UK CAA copy, 2007. SHA-256 `468b870442f5d754e045e1f10837b15d3efed12707595ee2d2955c8411364149` | Weight, engine and propeller type of each version |
| [Saab 340B sheet](https://web.archive.org/web/20211227180209/https://www.saabaircraftleasing.com/prod/datasheets/340b_jar.pdf), archived. SHA-256 `cf9cada7866af349a92b85b6226da5dc7c4e2a4c5fdeb80771f0306dba87e63c` | Weights, speed, range, trip fuel |
| [Bombardier Q300 sheet](https://web.archive.org/web/20161005085657/https://www2.bombardier.com/Used_Aircraft/pdf/Q300_EN.pdf), 2006, archived. SHA-256 `b47ba5ee50d2c4eda3be1955bed26b5f127897d20267a24af27fc79b3ae1bcfd` | Weights, speed, range |
| [Airforce Technology](https://www.airforce-technology.com/projects/cn235/), [FAS](https://man.fas.org/dod-101/sys/ac/row/cn-235.htm) | CN-235 propeller size; cross-check of weights |
| Wikipedia: [CN-235](https://en.wikipedia.org/wiki/CASA/IPTN_CN-235), [Saab 340](https://en.wikipedia.org/wiki/Saab_340), [Dash 8](https://en.wikipedia.org/wiki/De_Havilland_Canada_Dash_8) | Wing sizes, empty weight, Saab two-engine climb |
