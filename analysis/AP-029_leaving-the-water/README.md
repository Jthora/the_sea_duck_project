# AP-029: can the 17-tonne Sea Duck leave the water?

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-30 &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**Very likely yes, by calculation.** At 14,400 kg on a 30 °C day, the kerosene version keeps 57% more thrust than drag at its tightest moment, near 28 knots. We want at least 25%. With the most water drag we think likely it keeps 35%, and with the least 96%. It misses the target only if drag is high and the propellers and engines are weak at the same time. It still takes off then, with 11% to spare.

The answer rests on a much closer relative than before. NACA towed a hull in 1943 with almost our proportions, loaded as heavily as ours. We use its measured drag. No change to our hull is needed.

![Thrust stays well above drag all the way to takeoff. Drag peaks at about 28 kN near 28 knots, where the two propellers give about 44 kN.](takeoff.png)

*Shaded bands show the likely ranges. The lower edge of thrust also assumes engines 5% weak. The step near 16 knots is where one drag method hands over to another.*

## The numbers

"Least spare" is the smallest gap between thrust and total drag after 12 knots, as a share of drag. "Heaviest" is the most the aircraft may weigh and still keep 25%.

| Version | Water drag | Likely thrust: least spare | Run | Heaviest | Weak thrust: least spare | Heaviest |
|---|---|---|---|---|---|---|
| **K1**, kerosene | Low | 96% | 440 m | over 15,150 kg | 61% | over 15,150 kg |
| | **Middle** | **57%** | **530 m** | **over 15,150 kg** | 29% | 14,760 kg |
| | High | 35% | 610 m | 15,300 kg | **11%** | **13,170 kg** |
| **F2**, fuel cells | Low | 74% | 580 m | over 15,150 kg | 46% | over 15,150 kg |
| | **Middle** | **39%** | **740 m** | over 15,150 kg | 17% | 13,720 kg |
| | High | 20% | 930 m | 13,950 kg | 1%, does not take off | 12,120 kg |

At rest, 15,150 kg is as heavy as the tank model went, so we make no claim above it. The 15,300 kg is just past that point.

F2 has less power at takeoff: about 1,063 kW at each propeller, against 1,394 kW. That is our sum from [AP-026](../AP-026_breakthrough-sea-duck/README.md)'s 2,308 kW of fuel cells, less 5% lost on the way and 3% for cooling.

On the benchmark trip the aircraft leaves the island lighter than 14,400 kg:

| Leaving the island from water | Weight | Middle drag, likely thrust | High drag, likely thrust | High drag, weak thrust |
|---|---|---|---|---|
| K1, planning weight | 13,966 kg | 64% | 41% | 16% |
| K1, likely weight | 12,831 kg | 83% | 57% | 29% |
| F2, planning weight | 13,380 kg | 54% | 32% | 11% |
| F2, likely weight | 12,264 kg | 70% | 47% | 23% |

**Effect on cargo: none expected for either version.** The cargo is already ashore when the aircraft leaves. In the worst corner, K1 at planning weight would be about 800 kg too heavy to keep 25%, and F2 about 1,260 kg. It would then use the island's runway, or leave the water with less spare thrust.

## How close is the tested hull?

| | Ours | NACA model 145 | Model 146 | Latécoère 521 |
|---|---|---|---|---|
| Front length, widths | 4.10 | 3.93 | 4.72 | 3.08 |
| Length to the rear step or stern, widths | 6.35 | 6.54 | 7.84 | 4.57 |
| Heaviest load coefficient | 1.075 at 14,400 kg | 1.13 | 1.49 | 0.60 |
| V angle at the step | 20.1° | 20° | 20° | 20° |
| Step depth, share of width | 9.2% | 7.0% | 7.7% | 2.1% |
| Angle between front and rear keels | 6.0° | 6.8° | 6.8° | 2.2° |
| Width at the rear end | 80% of full | narrows towards a point | the same | 68% |

Model 145 differs from ours mainly at the stern. Ours stays wide for the cargo door, so more of it may be wetted. That is one reason for our 15% allowance.

Two more findings from the same NACA family:
- Going from 5.2 to 6.5 widths of total length cut the hump by about 7%, for hulls of the same floor area. Going on to 7.8 gave no more ([ARR 3J23](https://ntrs.nasa.gov/citations/19930093036)). Our 6.35 is already at the good end.
- A [later review](https://ntrs.nasa.gov/citations/19930093020) warns that the nose angle with least drag is usually too low for steady running. Pilots must hold the nose higher.

## If the bad corner turned out to be true

Changing the hull barely helps. A larger propeller does.

| Change, K1 with high drag and weak thrust | Least spare at 14,400 kg | Heaviest with 25% |
|---|---|---|
| As designed, 3.59 m propellers | 11% | 13,170 kg |
| Hull 5% wider | 14% | 13,320 kg |
| Hull 20% wider | 17% | 13,610 kg |
| **3.9 m propellers** | **25%** | **14,380 kg** |

The larger propellers would cost roughly 85 to 130 kg for both (estimate, from weight growing with diameter squared to cubed) and bring the blade tips 0.16 m closer to the hull and water. [AP-018](../AP-018_aircraft-generator/README.md) put 25% more hull width at about 600 kg of cargo. We suggest neither until thrust is better known.

## What could still go wrong

| Problem | What we would do | Test |
|---|---|---|
| **Bouncing (porpoising).** At the least-drag nose angle, about a fifth of the run lies outside NACA's general limits | Hold the nose higher. At a fixed 8 degrees on the model's scale the measured drag still leaves 50% spare, but a third of the run is then outside the limits. A better path changes angle along the run | Predict the bouncing limits of NACA's long hulls ([ARR 4F15](https://ntrs.nasa.gov/citations/19930093044)) before opening them |
| **One engine stops at the start** | Close the throttles: one engine cannot pass the hump at 14,400 kg | Find the speed above which the takeoff can continue |
| **Propeller choice.** Thrust is the larger half of the doubt | Choose real blades | Predict a published propeller of about our loading at low speed |
| **Spray in the propellers** | Strips under the front edges, from [AP-020](../AP-020_large-hull-water/README.md) | AP-020's spray test |
| **Waves, or a rough and dirty hull** | Not covered here. The 25% is kept for them | A rough-water tank report |

## The package

1. **Claim.** At 14,400 kg, 30 °C, sea level and calm water, thrust exceeds drag by at least 25% until takeoff. **Outcome: true for K1 at every drag level with likely thrust. True for F2 at low and middle drag.**
2. **Decision.** Whether the water weight limit, the hull shape and the engine size can stay. If wrong, the aircraft cannot leave the island from water at full departure weight.
3. **Requirement.** GOAL-3, and problem P9.
4. **Design.** The 17-tonne aircraft of [AP-024](../AP-024_long-wing/README.md)'s `inputs/generator2.json`, commit 99359e0.
5. **Method.** Measured drag of model 145 at its best nose angle, scaled by hull width. Below about 30% of takeoff speed the tank has no data, so we use [V-20](../../validation/V-20_latecoere-hull/README.md)'s method. Thrust comes from [V-13](../../validation/V-13_propeller/README.md)'s propeller method, and the run steps up through the speeds.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Hull width across the lower edges | 2.375 | m | `models/large` | |
   | Water drag against the tank | 1.15 | times | AP-002, estimate | 1.0 with friction scaled to full size, to 1.35 |
   | Shaft power, each | 1,394 | kW | maker's rating holds to 35 °C, AP-021 | 5% less |
   | Propellers | 2 of 3.59 m, 5 blades | | AP-022 | V-13's range |
   | Highest lift, takeoff flap | 1.9 | | AP-018, estimate | 1.7 |
   | Drag area in the air | 3.82 K1, 4.12 F2 | m² | AP-022, AP-026 | |
   | Water | 1,000 | kg/m³ | fresh; sea water is about 2.5% kinder | |

7. **Assumptions.** Calm water, no wind. The pilot finds the best nose angle. The high case of 1.35 allows a further 17%: V-20's typical miss is about 12%, and holding the nose 2 degrees too high costs 5 to 16% by our reading of the tank graphs.
8. **Verification.** Work done by the spare thrust equals the energy at takeoff within 0.1%. At the tightest speed the model's 100 lb curve gives the same drag by hand.
9. **Validation.** V-20 for the drag method (12% typical error at the hump) and V-13 for thrust. With V-20's method in place of tank data, the answer is 68% spare instead of 57%. With model 146 it is 67%.
10. **Result.** `results/takeoff.json`, `results/takeoff.csv`.
11. **Sensitivity.** Thrust at 25 to 30 knots, water drag at the hump, and weight. Takeoff flap changes only the length of the run.
12. **Limits.** Not for performance promises. Nothing here covers waves, wind, spray, bouncing, balance, engine failure or water in the wheel wells. No measured takeoff of a real aircraft with this hull was found.

**Run it again:** `source tools/setup/activate.sh && python analysis/AP-029_leaving-the-water/takeoff.py` (40 seconds)
