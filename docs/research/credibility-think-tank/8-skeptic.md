# Can a stranger repeat this, and where does it fail?

*Research report. Started 2026-12-29 17:21 CST, finished 2026-12-29 17:34 CST. Later corrections are in [decisions](../../decisions.md).*

**The numbers repeat. The aircraft still does not work.** I copied the project to an empty folder and ran the main calculations. Every result I compared matched its report, in about 100 seconds of computing. When I changed the weakest assumptions, the main conclusion held, narrowly: no design tried carries 1,000 kg over 600 nautical miles (nm) and also passes takeoff and climb.

**New fault: at rest on calm water, the concept's tail fins touch the surface.**

I am an AI agent playing a doubtful engineer, on the computer where the files were made, with its tools already installed. A person elsewhere still needs to repeat it.

## What ran

| Item | Result | Match |
|---|---|---|
| Calculator, its 7 tests, concept shape | Ran | Yes |
| [AP-001](../../../analysis/AP-001_empty-weight/README.md) weight, on plain Python 3.9 | 7,220 kg empty, -445 kg of cargo at 600 nm | Yes, saved file identical |
| [AP-002](../../../analysis/AP-002_hull-and-takeoff/README.md) takeoff | 3% least spare thrust, 1,778 m | Yes |
| [AP-003](../../../analysis/AP-003_stability-and-loads/README.md) stability, strength, flutter | Unstable point at 62% of wing chord | Yes, only run times differ |
| [V-01](../../../validation/V-01_s40-hull/README.md) and [V-07](../../../validation/V-07_naca-0012/README.md) | Same misses as reported | Yes |
| Layout at two sizes | Fits at 22.9 m, fails at 20.61 m | Yes |
| Avionics sums, diagrams, cockpit, 20 tests | All pass | Yes |
| [AP-005](../../../analysis/AP-005_closure/README.md) closure, both aircraft and self-check | 14 and 4 misses | Yes |
| AP-005 search | 13 of 3,456 designs recalculated | Yes |

**Not run:** the full search, fine wrinkling model, a fresh tool installation, Windows, Linux.

**Where a stranger would get stuck**

- The project has no saved version (no Git commit), so the README's download command cannot deliver the files I tested.
- Stability and closure need the full tool set, for Apple Silicon Macs only.
- No page lists all the commands with their expected answers.

## Are the inputs real?

| Input | Source opened | Finding |
|---|---|---|
| Engine: 221 kg, 783 kW | [EASA data sheet](https://www.easa.europa.eu/en/downloads/7669/en) | Correct |
| Twin Otter 3,363 kg, Arava 3,999 kg | Wikipedia, [here](https://en.wikipedia.org/wiki/De_Havilland_Canada_DHC-6_Twin_Otter) and [here](https://en.wikipedia.org/wiki/IAI_Arava) | Copied correctly; weak source |
| S-40: 34,000 lb, 40 s takeoff | [NACA TN 512](https://ntrs.nasa.gov/citations/19930081307) | Correct |
| Tank table | 106 of 321 readings compared with the scanned page | No typing errors found |
| 2% climb on one engine | [14 CFR 23.2120](https://www.law.cornell.edu/cfr/text/14/23.2120) | Correct for Level 4, the level we chose |

Not checked: drag area, propeller efficiency and the PBY-5A weights.

## The three weakest assumptions

### 1. Empty weight

The method has missed real aircraft by up to 21 percentage points of takeoff weight. It puts our concept at 84% empty. The makers of the turboprop Mallard, a real twin-engine amphibian, [claim 5,700 lb of useful load at 14,000 lb](https://mallardaircraft.com/), which implies about 59%.

| If the concept's empty weight were | Cargo over 200 nm | Cargo over 600 nm |
|---|---|---|
| 65% of takeoff weight | 1,963 kg | 1,174 kg |
| 67% | 1,791 kg | 1,001 kg |
| 75% | 1,101 kg | 312 kg |
| 84%, our estimate | 345 kg | -445 kg |

On four real amphibians the method averaged 8 points too heavy. I took 8 points off all 3,456 designs. Twelve then carry the full load, but **none of those also passes takeoff and climb**. The best design that passes both needs 8.5 points. (Quick estimate: each kilogram saved becomes cargo.)

### 2. Takeoff drag, thrust and hull angle

| Change | Concept, least spare thrust | Best candidate |
|---|---|---|
| As reported | 3% | 31% |
| Propeller efficiency 62% / 78% | does not lift off / 13% | 19% / 43% |
| Hull drag 1.35 times the S-40 | does not lift off | 18% |
| All three bad guesses together | does not lift off | 7% |
| Hull held at 7° throughout | does not lift off | 15% |

The third bad guess is less wing lift. The model assumes the pilot always holds the best angle. Nobody has checked that the elevator can. At a fixed 5° the concept's result does not change; the candidate has no tank data there. **The concept's takeoff could go either way. The candidate leaves the water in every case shown, but often misses the 25% target.**

### 3. Mission rules

I removed the headwind, alternate airport and 10% allowance, and cut holding to 30 minutes. The concept improves from -445 to -25 kg over 600 nm, and the candidate from -300 to 126 kg. **Softer rules do not rescue the mission.** The candidate's 200 nm cargo rises from 501 to 809 kg.

## The new fault: wet fins

My separate floating calculation agrees with AP-005: about 9° tail-down, ramp cut 0.65 m under water. Each fin's lower rear corner sits at the surface: between 0.10 m under and 0.23 m above in AP-005's code, depending on loading. Waves and debris would hit it.

The best candidate clears the water by about 1.2 m, thanks to its longer rear hull and higher tail. **Test:** add fin clearance to AP-005, then float a weighted model.

## Claims checked at the source

I opened eleven sources behind the [credibility](5-credibility.md) and [partner](6-partners-and-ownership.md) reports.

- **Nine hold:** SpaceShipOne, Raptor, OpenSky, Moller, Seastar's options, Swift, Arrow Air, the 24-hour reporting rule and the PT9 engine.
- **One goes too far:** the partner report says each OpenFlexure manufacturer "is approved for its own product". The [page](https://openflexure.org/about/medical-devices) names none as approved.
- **One omits bad news:** [Quest](https://avweb.com/leadnews/with-a-mission/) still needed another $20 million.

## Faults, worst first

| # | Fault | Fix | Test |
|---|---|---|---|
| 1 | No design does the stated mission. The candidate passes by 1 kg, on a mission cut to fit it | Owner fixes a mission before the next redesign | Closes at the heavy end of the weight range |
| 2 | Nobody is responsible, and no person has checked anything | Name a lead and pay one engineer for a short review | Signed list of errors |
| 3 | The weight method decides everything and can miss by 21 points | Calculate hull, wing and wheels from parts | PBY-5A hull within 10% |
| 4 | No saved version or licence | First commit, version tag, licence | A stranger repeats it |
| 5 | The front page is behind the results. The README gives the 1,000 kg goal without saying it fails. The calculator gives 8,249 kg for 1,000 kg over a 695 nm leg, while AP-005 gives 10,213 kg for 600 nm | State the result, and add a warning to the calculator | A newcomer can say whether it closes |
| 6 | Tail-down, wet ramp and wet fins | Longer rear hull, higher fins | Weighted 1:10 model |
| 7 | Takeoff rests on one 1930s hull and perfect piloting | Second NACA hull, elevator check | At least 25% spare with the angle 2° off |
| 8 | Hard to repeat elsewhere | One command that runs all and compares answers | Works on Linux |

## What deserves credit

- Misses are published, including a failed weight test whose method was frozen first.
- The team rejected Wikipedia's 2,900 kg Seastar figure and said why.
- One parameter file drives every check. It exposed faults that separate studies missed.

## What would earn a week of my time

1. A named person with one question, such as "is this hull weight believable?"
2. A tagged, licensed version that I can rerun in an hour.
3. A fixed mission, met with 5% of takeoff weight to spare (my judgement).
4. A hull weight built from real plates and frames.
5. A written prediction for a floating model, made before the test.

Today I would give it an afternoon.
