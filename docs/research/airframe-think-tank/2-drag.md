# Drag: how slick can the aircraft be?

*Research report. Started 2026-12-29 17:18 CST, finished 2026-12-29 17:34 CST. Later corrections are in [decisions](../../decisions.md).*

**Plan with 3.2 m² of drag area, not 2.1.** Our checks spread from 2.1 to 3.9 m². At 3.2 m², neither the concept nor AP-005's best candidate climbs well enough on one engine. Known fixes bring the candidate to 2.7 m². Even so, most of the 1,300 kg gap must be closed by weight.

Drag area is the size of a flat plate with the same drag, leaving out drag caused by lift. One dm² is 0.01 m².

To repeat this, run `python3 drag.py --test` in [AP-007](../../../analysis/AP-007_drag/README.md).

## How well does the method predict real aircraft?

I predicted eight aircraft part by part, froze the results at 17:24:47 CST, then looked for the answers. Four had usable ones.

| Aircraft | Predicted | Answer | Miss | Where the answer comes from |
|---|---|---|---|---|
| Twin Otter, boxy cargo | 0.0364 | 0.0450 | **-19%** | [NASA flight test](https://ntrs.nasa.gov/citations/19840005105), table III |
| CL-215, amphibian | 0.0313 | 0.0436 | **-28%** | Worked out from US Army climb tests |
| PBY-5A, flying boat | 0.0237 | 0.0309 | **-23%** | Published, but I had seen it first |
| C-119, twin booms | 0.0250 | 0.0280 | **-11%** | Worked out from a Navy speed table, propeller efficiency assumed |

Figures are drag area over wing area. **The method is too kind every time, by 20% on average.** I may have met some values in training, so the test is not perfectly blind. I found no published figure for the Skyvan, C-130 or C-212.

Single parts did better. On a [NACA hull model](https://ntrs.nasa.gov/citations/20090022391) the method reads 14% high. It gives the C-130's upswept rear 10% of cruise drag; Lockheed engineers report up to 11%.

I did not tune the method. The concept's bare sum is 2.8 m². Scaled by the average miss it is 3.5, and a separate estimate from skin area gives 2.9. I use 3.2, between them.

## Where the drag comes from

Bare sums, before scaling (calculated):

| Source | Concept, m² | Best candidate, m² |
|---|---|---|
| Hull, step and chines (its sharp lower edges) | 0.67 | 0.68 |
| Rear opening: upswept stern and blunt end | **0.54** | 0.40 |
| Wing, and struts on the candidate | 0.42 | 0.53 |
| Tail, booms and their joints | 0.42 | 0.36 |
| Engine cowls, intakes, cooling | 0.24 | 0.24 |
| Propeller wash | 0.12 | 0.17 |
| Rivets, gaps, leaks, aerials | 0.23 | 0.24 |
| Windscreen and stowed floats | 0.17 | 0.17 |
| **Total** | **2.81** | **2.79** |

## What one square decimetre is worth

On 600 nm with full reserves, at 8,618 kg and 130 knots, **each dm² saved is worth 2.7 kg of fuel, or 1.2 nm**. Flying at 115 knots saves about 38 kg but takes longer.

## Fixes for the best candidate

Each row counts only what it adds to the rows above. "Net" is fuel saved less weight added. All added weights are estimates.

| Fix | m² saved | Fuel, kg | Net, kg | Price |
|---|---|---|---|---|
| **PROVEN** | | | | |
| Blunt rear end drawn to an edge | 0.14 | 37 | +12 | More complex door |
| Cowls 1.0 m wide, not 1.5 m | 0.10 | 26 | +26 | Compact spray separator |
| Fillets at tail and strut joints | 0.07 | 20 | +15 | Removed for inspection |
| Sealed gaps and door edges | 0.07 | 18 | +10 | Wear, hidden corrosion |
| Faired windscreen | 0.07 | 18 | +13 | Curved glass |
| Cooling, aerials, one pair of stern fins | 0.07 | 19 | +10 | Cooling test |
| **IMPROVED** | | | | |
| Faired step, rounded bow edges | 0.11 | 30 | +15 | Tank test for bouncing and spray |
| Bonded or filled skin | 0.09 | 23 | +13 | Harder field repair |
| Smooth airflow on 10% of the wing | 0.06 | 17 | +17 | Lost in salt, rain and insects |
| Tunnel-shaped stern fins | 0.04 | 11 | +9 | Some layouts add drag |
| **RADICAL** | | | | |
| Air jets or suction at the stern | 0.17 | 45 | +5 | 10 kW; fails to more drag |
| Smooth airflow on 28% of the wing | 0.16 | 42 | +22 | Must be wiped clean in flight |
| Step that folds away | 0.06 | 17 | -43 | Moving parts under water load |

| Case | Total drag area | Saved, with range | Fuel saved | Weight added |
|---|---|---|---|---|
| PROVEN | 2.7 m² | 0.51 (0.45 to 0.56) | 137 kg | 52 kg |
| IMPROVED | 2.4 m² | 0.82 (0.71 to 0.89) | 218 kg | 79 kg |
| RADICAL | 2.0 m² | 1.21 (1.05 to 1.32) | 322 kg | 199 kg |

Ranges cover the method's miss, not whether each fix works. The concept saves 0.47, 1.07 and 1.39 m². A longer stern alone gives it 0.34.

**The limit:** friction on this much skin, with ordinary turbulent air and nothing else, is about 1.0 m². The [breakthrough study's](../solar-think-tank/breakthroughs.md) 1.2 m² would need less skin too.

## What the show's features cost

| Feature | Drag area | Fuel on 600 nm |
|---|---|---|
| Rear cargo opening | 0.46 m² | 122 kg |
| Hull step and chines | 0.20 m² | 54 kg |
| Twin booms and tail joints | 0.17 m² | 46 kg |
| Fixed floats, instead of folding ones | 0.25 m² | 66 kg |

Wing struts cost 0.10 m², or 28 kg of fuel, and save about 240 kg of structure in AP-001. Keep them.

## Effect on AP-005's checks

| Best candidate | AP-005, 2.35 m² | As drawn, 3.21 m² | PROVEN fixes |
|---|---|---|---|
| Cargo over 200 nm | 501 kg | 388 kg | 403 kg |
| Climb on one engine (needs 2.0%) | 2.4% | **1.3%** | **1.9%** |

In AP-002's sum the concept no longer leaves the water, even with PROVEN fixes. The candidate does.

## Span efficiency

This number says how well the wing turns span into low-drag lift. AVL and XFOIL read 13 to 16% higher than flight results for the Twin Otter (0.76) and CL-215 (0.80). Corrected for that, ours is about 0.81. The assumed 0.75 to 0.80 is reasonable and slightly cautious.

## Predicted measurement

Print the candidate's hull at 1:12 (1.2 m long), with a sand strip near the nose, and test it at 25 m/s in an open fan tunnel.

- As drawn: **4.4 N**, range 3.5 to 5.5.
- Rear end drawn to an edge: 0.3 N less, or 7% (range 4 to 14%).

A force outside the range, or a saving under 4%, proves the prediction wrong.

## Rejected for now

| Option | Why | Reconsider if |
|---|---|---|
| Winglets | Save 13 kg of fuel, weigh about 40 kg | They double as float mounts |
| 2 m more span | Saves 35 kg, weighs about 110 kg | Climb still fails |

## Not verified

- The added weights, float stowage and wash shares are estimates.
- The gap savings come from wartime fighters and the fillet savings from a textbook formula. Either could be half as large.
- NASA's Twin Otter carried test equipment, which may explain part of that miss.
- Several textbook formulas are recalled.
- I found no measurements of smooth airflow in salt spray or of twin-boom tail joints.
- The step and chine shares come from a summary of NACA TN 1307, not the full report.
- Rows of small stern vanes are patented. One large fin per side is an [expired design](../../../data/technologies/cards/aerodynamics.json) (AIR-003). It needs a patent lawyer's check.
