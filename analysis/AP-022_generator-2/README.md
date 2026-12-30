# AP-022: the aircraft generator, version 2

**Class:** A explore &nbsp; **Status:** draft, not checked by a person or a second agent
**Date:** 2026-12-29, 22:52 to 22:58 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**With every correction so far, a 17-tonne Sea Duck carries about 1,150 kg from Ecuador to the Galápagos and returns without refuelling.** That is on an expected day. On a bad day it carries about 590 kg. Our weight sums are so uncertain that the true figure could be anywhere from nothing to 2,850 kg.

[Version 1](../AP-018_aircraft-generator/README.md) said about 1,620 kg. Six checks then found errors in it, and this version fixes the ones we have good evidence for. Version 1 stays unchanged, so that those checks can be repeated.

> **Update, 23:35.** Three later checks looked at this design. The [longer wing holds up](../AP-024_long-wing/README.md), a [part-by-part weight](../AP-023_part-by-part-weight/README.md) comes out about 1,100 kg lighter, and the [CN-235 test](../../validation/V-16_cn-235/README.md) suggests that our fuel and climb sums are too pessimistic. The next table adds the first two, with spray strips. The rest of this page is the version those checks used.

| 17 tonnes, 35.2 m wing | Empty weight | Expected day | Strict | Bad day |
|---|---|---|---|---|
| Light end | 9,790 kg | 3,020 kg | 2,580 kg | 2,470 kg |
| Most likely, part by part | 10,560 kg | 2,210 kg | 1,760 kg | 1,660 kg |
| Most likely, plus 5% for growth | 11,090 kg | 1,650 kg | 1,210 kg | 1,100 kg |
| **Planning weight. We keep it until the wing and the folding wheels pass a blind test** | **11,640 kg** | **1,080 kg** | **620 kg** | **510 kg** |
| Heavy end | 12,960 kg | None | None | None |

Only the planning row uses AP-022's own weights. [latest.py](latest.py) repeats the table.

## What each size carries

Cargo in kilograms for 650 nautical miles (nm) each way, not counting 200 kg for two pilots. Each size uses the best of ten certified engines and the better of two wing shapes, and cruises at 5,400 m.

| Takeoff weight | Engine | Wingspan | Expected day | Strict reserves | Bad day | Missed checks |
|---|---|---|---|---|---|---|
| 12 t | GE CT7-9C3 | 27.3 m | None | None | None | Too heavy to leave from water |
| 14 t | GE CT7-9C3 | 29.5 m | 480 | 70 | None | Too heavy to leave from water |
| 15 t | GE CT7-9C | 30.5 m | 750 | 310 | 210 | Too heavy to leave from water |
| 16 t | GE CT7-9C | 34.1 m | 950 | 520 | 410 | Too heavy to leave from water, and to land on it with cargo |
| **17 t** | **GE CT7-9C** | **35.2 m** | **1,150** | **700** | **590** | One: climb after an early go-around |
| 18 t | PW119C | 33.4 m | 1,030 | 480 | 350 | Too heavy to leave from water |
| 20 t | PW123AF | 35.2 m | 1,590 | 1,020 | 880 | One: climb after an early go-around |

- **17 tonnes is still the best starting point.** It is the smallest size that meets the 1,000 kg goal on an expected day. The CT7-9C is close to its limit there: on a 30 °C day it lifts 16,840 kg, not the full 17,000.
- **The 2,000 kg goal needs better materials.** With the materials we expect by 2032, 17 tonnes carries 2,150 kg on an expected day.
- **The water misses can be fixed.** They are 150 to 490 kg from 14 to 18 tonnes, and a stronger, slightly larger hull costs some cargo. At 17 tonnes we already raised the limit to 14.3 tonnes for this reason.

"Strict" and "bad day" are defined in [AP-018](../AP-018_aircraft-generator/README.md#three-missions-three-sets-of-conditions).

## What each correction cost

At 15 tonnes, on an expected day. The first row is [AP-021](../AP-021_engine-and-altitude/README.md)'s result with a real engine.

| Step | Cargo left | Asked for by |
|---|---|---|
| Real engine and real fuel use, at 5,400 m | 1,286 kg | AP-021 |
| Tested propeller data | 1,311 kg | [V-13](../../validation/V-13_propeller/README.md) |
| Ice protection, trapped fuel, stronger hull frames, foam in the stern | 894 kg | [V-15](../../validation/V-15_generator-vs-real-aircraft/README.md), [AP-020](../AP-020_large-hull-water/README.md), [AP-019](../AP-019_large-aircraft/README.md) |
| Engine housings that grow with power | 853 kg | V-15 |
| No cruise too close to the stall | 843 kg | V-15 |
| A higher water limit | 745 kg | AP-020 |

## What could still move it

At 17 tonnes, on an expected day. "As designed" is 1,148 kg.

| If this is true | Cargo |
|---|---|
| Empty weight at the light end of [V-14](../../validation/V-14_flying-boat-weights/README.md) | 2,850 kg |
| Empty weight at V-14's most likely value | 1,560 kg |
| **Empty weight at V-14's heavy end** | **None** |
| Drag 15% higher | 410 kg |
| Drag 10% lower | 1,490 kg |
| The kinder climb rule that V-15 proposed | 1,300 kg |
| Hull 25% wider | 370 kg |
| 2032 materials | 2,150 kg |

**Weight decides whether this aircraft works.** No other question comes close.

We left out the kinder climb rule because it was fitted after its author had seen the answers. It must first predict an aircraft it has not met. On the [CN-235](../../validation/V-16_cn-235/README.md) it beat our rule, but still missed.

## The Albatross, by the same rules

This time both aircraft get the same engine, propeller, cruise height and trip sum.

| Albatross at its civil weight, 13,882 kg | Expected day | Strict | Bad day |
|---|---|---|---|
| Light conversion, least drag | 1,110 | 740 | 660 |
| Light conversion, middle drag | 890 | 490 | 390 |
| Heavy conversion, middle drag | 570 | 170 | 70 |
| Heavy conversion, most drag | 80 | None | None |

Our 17-tonne design matches the best of these cases, but weighs 3 tonnes more at takeoff. In return it has a rear cargo door and a hold for [ten Euro pallets](../AP-019_large-aircraft/README.md). On cargo weight alone, we cannot claim to beat a re-engined Albatross yet.

## Problems, solutions and tests

| Problem | Solution | Free test |
|---|---|---|
| Our weight sums decide everything and are not good enough | Weigh the drawn 3D parts one by one, starting with the folding wheels, wing and hull | Predict the Catalina's published part weights before looking |
| The climb and fuel rules missed on real aircraft | Use this version's engine and propeller | The [CN-235 test](../../validation/V-16_cn-235/README.md) is done, and missed. Next, predict a second aircraft that has a published one-engine table |
| The climb after an early go-around is 1.93%, and [25.1001](https://www.ecfr.gov/current/title-14/section-25.1001) needs 2.1% | A fuel dump system, or about 300 kg less at takeoff (estimate) | Repeat the sum with either choice |
| At full weight on one engine, the aircraft holds only about 1,000 m | Plan to drift down and stay over the sea | Step through a failure at every point of the route |
| The CT7-9C may no longer be made | A mounting that also takes the PW120A. It carries about 720 kg | Ask the maker, once a maintainer approves |

## The package

1. **Claim.** A 17-tonne Sea Duck with two CT7-9C engines carries at least 1,000 kg on the benchmark trip in expected conditions. **Supported by calculation only, and the weight range includes failure.**
2. **Decision.** Size, engine and wing of the main design. If it is wrong, we draw and check the wrong aircraft.
3. **Requirement.** GOAL-4, AC-1 to AC-4.
4. **Design.** AP-018's hull and tail, scaled. 165 kg of weight per square metre of wing. Wing length against width of 10.25 or 12.
5. **Method.** [generate2.py](generate2.py) loads AP-018 and AP-021 and replaces only the parts listed at its top.
6. **Inputs.** Those of AP-018 and AP-021, the propeller tables of V-13, and the water limits of AP-020. New: 94 kg for hull frames and 136 kg for foam at 17 tonnes. Engine housings grow with power to the 0.7 (estimate).
7. **Assumptions.** The 80% propeller efficiency in the climb to cruise height. No stern or step changes from AP-019 yet.
8. **Verification.** With the changes switched off, it repeats AP-021's 854, 1,286 and 752 kg exactly.
9. **Validation.** None as a whole. Its parts carry the results of V-13 (passed), V-14 and V-15 (both missed). As a whole it [missed on the CN-235](../../validation/V-16_cn-235/README.md): range came out 19% too short on average over three aircraft, so its cargo figures may be too low.
10. **Result.** [family.json](results/family.json).
11. **Sensitivity.** The table above.
12. **Limits.** Not for building or flying. [AP-024](../AP-024_long-wing/README.md) screened the 35.2 m wing for strength, flutter, balance and flooding.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-022_generator-2/generate2.py --check     # 4 s
python analysis/AP-022_generator-2/generate2.py             # 25 s
python analysis/AP-022_generator-2/latest.py                # 5 s, the update at the top
```
