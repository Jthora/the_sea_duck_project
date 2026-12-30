# AP-020: what the water asks of a 15 to 17 tonne Sea Duck

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 22:31 to 22:46 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**A lighter limit on water than on a runway works for the Galápagos trip, if the aircraft lands on an island runway with its cargo.** After unloading it is light enough to leave from water with plenty of thrust. We suggest one addition: make the hull frames strong enough to land on water with the cargo still aboard. That costs about 50 kg of cargo, while a larger hull would cost about 300 kg.

Waves are the weak point. A tank model of a similar aircraft was thrown about hard by short waves only 0.76 m high, so the 1.0 m limit used in [AP-014](../AP-014_cargo-first/README.md) looks too hopeful.

> Use the differences between cases here, not the cargo totals. They come from the first [AP-018](../AP-018_aircraft-generator/README.md) generator, and a [check against real aircraft](../../validation/V-15_generator-vs-real-aircraft/README.md) found that it is too kind in places.

## Three ways to use the islands

The aircraft is AP-018's 17-tonne "package" version, 650 nautical miles (nm) each way without refuelling. "Water limit" is the heaviest it may be on water. Cargo is in kilograms.

| Case | Water limit | Cargo: expected | Strict | Bad day |
|---|---|---|---|---|
| **a.** Runway in, runway out, smallest hull we tried | 12.0 t | 1,875 | 1,463 | 1,362 |
| **b.** Runway in, water out | 13.9 t | 1,553 | 1,129 | 1,024 |
| **c.** Water in with cargo, water out, larger hull | 15.1 t | 1,238 | 805 | 697 |
| **d. Suggested:** b's hull, with frames for landing at 15.1 t | 13.9 t to leave, 15.1 t to land | **1,502** | **1,077** | 972 |
| b's aircraft, if it had to land on water within its limit | 13.9 t | 343 | 114 | 3 |

Case a uses AP-018's weight formula. For b, c and d, the hull's change in weight comes from the water loads below.

**Why d:**
- The runway delivers cargo on days when the water is too rough, and trucks can reach it. Baltra and San Cristóbal have [airports](../AP-016_galapagos-benchmark/README.md).
- Case a carries the most, but it is too heavy to leave from water with fuel for the trip home. It would hardly be a seaplane on this route.
- Case d keeps the choice open. On a calm day it can bring the full cargo to a place with no runway.

**The 13.6 t limit in AP-018 is slightly too low.** It fits the expected trip (leaving at 13.5 t). The bad-day trip leaves at up to 13.95 t. Plan on **14.0 t**.

At 15 tonnes on the runway the pattern is the same: b needs 12.5 t and brings 1,164 kg, and c needs 13.3 t and brings 1,025 kg, both by AP-018's formula.

### What one more tonne of water limit costs

| How the limit is raised | Empty weight | Cargo |
|---|---|---|
| Larger hull, AP-018's formula | +112 kg | -159 kg |
| Larger hull, weight from water loads | +204 kg | -258 kg |
| Same hull, stronger frames for heavier landings only | +39 kg | -42 kg |

## The loads

The rule is 14 CFR 25.521 to 25.537 (start with [25.527](https://www.law.cornell.edu/cfr/text/14/25.527)) with Appendix B. It gives a landing force in **g**, multiples of the aircraft's weight, and pressures on the hull bottom. Local pressure sizes the sheet metal. Average pressure sizes the frames behind it.

| Weight on water | 12.0 t | 13.6 t | 15.1 t | 17.0 t |
|---|---|---|---|---|
| Landing on the step | 2.52 g | 2.74 g | 2.94 g | 3.18 g |
| Total force on the hull | 297 kN | 366 kN | 436 kN | 531 kN |
| Local pressure at the keel, by the step | 149 kPa | 169 kPa | 188 kPa | 211 kPa |
| Average pressure for frames | 57 kPa | 64 kPa | 71 kPa | 80 kPa |
| Takeoff case, for the wing | 0.97 g | 1.06 g | 1.14 g | 1.23 g |
| One wing-tip float | 20 kN | 23 kN | 26 kN | 29 kN |
| Bottom sheet at the step | 1.05 mm | 1.12 mm | 1.18 mm | 1.25 mm |
| Hull metal, same hull made stronger | 1,478 kg | 1,531 kg | 1,601 kg | 1,680 kg |
| Hull metal, hull grown to match | 1,338 kg | 1,531 kg | 1,759 kg | 2,053 kg |

- Below about 15 t the water does not add weight to the wing in our sum. At 17 t it adds about 200 kg.
- The rule uses two weights. Local pressure follows the heaviest **takeoff** from water. Landing force and frame pressure follow the heaviest **landing**. This is why case d is cheap.
- A lighter water limit has a precedent. EASA's [data sheet for the CL-215](https://www.easa.europa.eu/en/downloads/23419/en) lists 19,731 kg for takeoff on land and 17,100 kg on water, with separate land and water landing limits. The text of 25.523 names only one "design landing weight", so our split needs a certification specialist's check.

### Compared with real landings

NACA measured 50 calm-water landings of a [JRS-1](https://ntrs.nasa.gov/citations/20090026524), a 9-tonne twin-engine amphibian. We applied today's rule to it.

| | Rule | Measured |
|---|---|---|
| Landing force | 2.77 g | 1.94 g at most, 1.0 g on average |
| Average pressure across the bottom | 57 kPa (8.2 psi) | up to about 62 kPa (9 psi) |
| Highest pressure on a small spot | 129 kPa (18.7 psi) | 283 kPa (41 psi) |

Calm water used 70% of the landing force and **all** of the frame pressure. The spot reading covers a 25 mm gauge, a much smaller area than a panel. The stall speed is for landing flap, which makes our local figure a little low. NACA also found forces about 60% above theory [once the curved hull edges went under](https://ntrs.nasa.gov/citations/19930082453). Do not add curved edges to control spray without more frame strength.

## Leaving the island from water

![Two graphs. Thrust stays far above water drag from rest to 73 knots at 13.5 tonnes, and spare thrust never falls below about 78 percent.](takeoff.png)

Engines are 2 × 1,566 kW, with a hull sized for 13.9 t. The **propeller factor** compares a real propeller with a perfect one. "Least spare" is the smallest gap between thrust and drag after 12 knots, as a share of drag. Our target is 25%.

| Weight | Day | Factor 0.80: least spare, run | Factor 0.74: least spare, run |
|---|---|---|---|
| 12.0 t | 15 °C | 139%, 215 m, 11 s | 124%, 238 m, 12 s |
| 12.0 t | 30 °C | 119%, 249 m, 12 s | 105%, 278 m, 14 s |
| **13.5 t, after unloading** | 15 °C | 107%, 306 m, 15 s | 94%, 344 m, 16 s |
| **13.5 t, after unloading** | 30 °C | 90%, 366 m, 17 s | **78%, 414 m, 19 s** |
| 15.1 t, hull grown | 15 °C | 77%, 444 m, 20 s | 66%, 509 m, 22 s |
| 15.1 t, hull grown | 30 °C | 63%, 542 m, 23 s | 52%, 631 m, 26 s |
| 17.0 t, hull grown | 15 °C | 49%, 695 m, 28 s | 40%, 830 m, 33 s |
| 17.0 t, hull grown | 30 °C | 38%, 888 m, 34 s | 29%, 1,097 m, 41 s |

These runs are short because the engines are sized to climb on one engine. They end at liftoff, in calm water with no wind.

**Where the tank data runs out.** The numbers rest on the Sikorsky S-40 tank test, with AP-018's 2.93 m width.
- That width is not real. Our hull measures 2.35 m across its lower edges. AP-018 uses the width of a shorter hull with the same length² × width.
- At the real width, our hull is heavier for its size than anything in the S-40 test, even at rest.
- At 15.1 t on the 13.9 t hull, the data ends at 22 knots. At 17 t it cannot start.
- A second hull, the Savoia, gives 95 to 143% spare at 13.5 t on a hot day. The real-width case starts about 10% beyond its heaviest test.

**Test:** predict the Latécoère 521 hull (NACA TN 836) from both hulls, as [V-09](../../validation/V-09_savoia-hull/README.md) proposed.

## Spray and bouncing

**The hull width is acceptable. The propellers sit too low.**

NACA compared [spray on real flying boats](https://ntrs.nasa.gov/citations/19930092500) using weight, hull width and nose length. A lower number means less spray.

| | Spray number | Meaning |
|---|---|---|
| NACA's lines | 0.0525 / 0.0675 / 0.0825 / 0.0975 | very light / satisfactory / heavy, for overload only / excessive |
| Albatross prototype, 10.3 t | 0.066 | satisfactory |
| **Ours at its water limit, any size** | **0.065** | satisfactory |
| Our 13.9 t hull at 15.1 t | 0.071 | just above satisfactory |
| Our 13.9 t hull at 17 t | 0.080 | heavy |

Our long nose, four hull widths, makes up for the narrow hull. The number stays the same because AP-018 grows the hull with the water limit.

| Problem | Solution | Free test |
|---|---|---|
| **Blades close to the spray.** By a [NACA method](https://ntrs.nasa.gov/citations/19930093032), the main sheet passes 0.67 m below the lowest blade tip. The same sum gives 1.1 to 1.2 m for the Albatross, which had light, brief spray in its propellers. At 0.9 to 1.05 m, its spray blew over the wing. We estimated where the Albatross propellers sit | First, thin vertical strips under the front hull edges. NACA found them ["very effective"](https://ntrs.nasa.gov/citations/19930093024) on the XPBB-1, without a rounded corner behind them. Then raise the engines about 0.4 m | Predict the XPBB-1's spray speeds from its drawing, then compare with the report |
| **Slightly too much spray landing at 15.1 t** | A nose 0.23 m longer does the same as a hull 5% wider | Repeat `spray_waves.py` with the drawn hull |
| **Short rear hull.** It carries 48% more load for its length than is [usual](https://ntrs.nasa.gov/citations/19930093018), and more than any of 12 boats listed. Counted by area it is only about 6% over, because ours stays wide and theirs end in a point (our estimate) | Keep the wide stern. Lengthen it if the test fails | Float the drawn hull at 14.0 t, then compare its hump drag with a wide-stern hull |
| **Bouncing (porpoising).** The nose angle with least drag lies outside [NACA's stable range](https://ntrs.nasa.gov/citations/19930093695) for 18 to 23% of the run at 13.5 t | Hold the nose inside the range. It adds only about 4 m. For 5% of the run none of the four tested angles is stable | Predict a second hull's limits from this chart before opening its report |

The limits are for other hulls and balance points. They show that a stable path probably exists, not that ours has one. We do not suggest widening the hull, because AP-018 prices 25% more width at about 600 kg of cargo.

## Waves

NACA landed a [scale model of the Albatross prototype](https://ntrs.nasa.gov/citations/20050019391) in head-on waves. We scaled it up to 13.9 t. The rule gives our hull 2.78 g.

| Wave height | Distance between crests | Time between crests | Usual highest force | Worst landing |
|---|---|---|---|---|
| 0.84 m | 31 m | 4.4 s | 3.2 g | 4.3 g |
| **0.84 m** | **47 m** | **5.5 s** | **4.0 g** | **6.4 g** |
| 0.84 m | 76 m | 7.0 s | 2.0 g | 2.8 g |
| 1.59 m | 50 m | 5.6 s | 5.0 g | 7.5 g |
| 1.59 m | 116 m | 8.6 s | 1.7 g | 2.6 g |

**Length matters as much as height.** The worst waves are about three hull lengths long. We suggest these working limits until we have a better method:
- **0.45 m** when crests arrive every 4 to 7 seconds
- **0.8 m** for longer, gentler waves

These are our estimates, found by reading between calm water and the test. The model met every wave head-on with fixed controls, and a pilot can do better. The Albatross was reported as [best up to 1.2 m](https://en.wikipedia.org/wiki/Grumman_HU-16_Albatross).

We counted three years of modelled waves again, for a 5-hour flight:

| Landing place | Usable days, 1.0 m limit | Usable days, new limits | Longest wait, new limits |
|---|---|---|---|
| Santa Cruz, sheltered north side | 99% | **53%** | 28 days |
| Santa Cruz to Floreana channel | 24% | 2% | 648 days |
| San Cristóbal to Santa Cruz channel | 1% | 0% | no usable day |

With the new limits, 6.5% of flights would also arrive to find the waves too high. **This is the strongest reason to plan the delivery around a runway.**

| Problem | Solution | Free test |
|---|---|---|
| Short waves exceed the rule's landing force | Use the runway on those days. Land along the crests and slow down quickly after touchdown: braking hard [removed the bounces](https://ntrs.nasa.gov/citations/19930083076) in a tank | Predict NACA TN 2508's three models from the Albatross figures, then compare |
| The wave model cannot see small bays | Map one sheltered bay on each island | Compare the model with public buoy records |

## Changes the generator needs

1. Split `water` into two limits: `water_takeoff` for hull size and local pressure, `water_landing` for frames.
2. Check the leaving weight in all three conditions, and report whether the aircraft can also land on water with its cargo.
3. Add hull weight for higher water loads. The formula sees only size and misses about 90 kg per tonne.
4. Use 14.0 t for the 17-tonne package.
5. Add checks for spray number (0.0675 or less), blade height above the spray sheet (1.1 m or more, from the Albatross), and rear hull load.
6. Give the takeoff sum's width its true name, an equivalent width, and stop with a message where tank data ends.

## The package

1. **Claim.** A 17-tonne Sea Duck with a 14.0 t water limit can do the benchmark trip by landing on an island runway and leaving from water, with at least 25% spare thrust. **Supported by calculation only.**
2. **Decision.** The water limits and hull size of the larger aircraft. If this is wrong, the hull is too weak or needlessly heavy.
3. **Requirement.** GOAL-3 and GOAL-4, problems P5, P6 and P9.
4. **Design.** AP-018 PACKAGE at 17,000 kg. Each result file records a fingerprint of the generator version it used.
5. **Method.** The rule's formulas, checked against the official [printed equations](https://www.govinfo.gov/content/pkg/CFR-2024-title14-vol1/pdf/CFR-2024-title14-vol1-sec25-527.pdf) and figures (2024 edition) and the current text (1 December 2026). Hull and wing weights use [AP-008](../AP-008_structure-weight/README.md) version 2, takeoff uses [AP-002](../AP-002_hull-and-takeoff/README.md), and cargo uses AP-018.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Highest lift, landing and takeoff flap | 2.2, 1.9 | | AP-018 | 1.7 to 2.6 |
   | Hull V angle at the step | 20.1 | degrees | AP-006 stations | |
   | Water hull drag against the tank | 1.15 | times | AP-002, estimate | 1.0 to 1.35 |
   | Float size | 0.5 at 8.6 t, grown with weight | m³ | AP-008, estimate | |
   | Published test numbers | [published.json](inputs/published.json) | | NACA reports, graphs read once by eye | about 5% of full scale |

7. **Assumptions.** Above 13.6 t, extra weight on water is cargo, not fuel. Frames are 0.4 m apart and stringers 0.10 m. Regular test waves stand for the wave model's typical height, which is hopeful because real seas hold some higher waves. Waves of equal shape give equal g when height and length grow with the hull.
8. **Verification.** Our takeoff code gives the generator's own answer (101% and 333 m at 13.9 t). AP-018's published 1,619 kg comes out unchanged at 13.6 t.
9. **Validation.** The JRS-1 comparison above. AP-008's hull method was 12% too heavy on the PBY-5A. V-09 found that S-40 data predicts drag near liftoff about twice too high for another hull.
10. **Result.** [loads.json](results/loads.json), [cases.json](results/cases.json), [takeoff.json](results/takeoff.json), [takeoff.csv](results/takeoff.csv), [spray_waves.json](results/spray_waves.json), [weather.json](results/weather.json).
11. **Sensitivity.** Wave limit, whether the hull grows with the landing limit, and stall speed, because loads follow its square.
12. **Limits.** Not for building or flying. No fatigue, crash, corrosion, ditching, wind, swell from two directions, rolling over, or engine failure on the water. Raising the engines and adding strips are not priced.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-020_large-hull-water/loads.py         # 3 s
python analysis/AP-020_large-hull-water/cases.py         # 40 s
python analysis/AP-020_large-hull-water/takeoff.py       # 5 s
python analysis/AP-020_large-hull-water/spray_waves.py   # 3 s
python3 analysis/AP-020_large-hull-water/weather.py      # 10 s, needs internet
```
