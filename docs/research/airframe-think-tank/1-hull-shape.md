# Hull shape: a slimmer hull drawn around its cargo

*Research report. Started 2026-12-29 17:18 CST, finished 2026-12-29 17:52 CST. Later corrections are in [decisions](../../decisions.md).*

**Making the hull 2.1 m wide instead of 3.4 m should save about 360 kg and 0.46 m² of drag area.** Both numbers are calculated. The weight saving could be 200 to 460 kg. The drag saving could be as small as 0.06 m², because two ways of estimating it disagree. That closes roughly a quarter of the 1,300 kg gap. The price is the wide military pallet, longer wheel legs and loose loading ramps.

![Side views and widest sections of five hulls. The last has a low rear deck under a sloping cover.](../../../analysis/AP-006_hull-shape/results/hulls.png)

```bash
source tools/setup/activate.sh
python analysis/AP-006_hull-shape/hull.py          # 5 seconds
```

The method, inputs and hull files are in [AP-006](../../../analysis/AP-006_hull-shape/README.md).

## What has to fit

Two pilots and a 4.7 m hold with 1.70 m of standing room, for three Euro pallets with 1.2 m loads or six stretchers beside an aisle. The wheels fold into closed wells in the hull sides, where the hold narrows to 1.30 m. A 1.2 m wide quad bike passes, but a 1.5 m crate does not.

The floor stays above the water. A narrow bottom must also be long, to limit spray and water drag. We scaled the length from NACA hulls whose shortest and slimmest members had about the same water drag.

## Five hulls compared

| Hull | Skin m² | Frontal m² | Volume m³ | Planing width m | Hull kg, two methods | Hull drag area m² |
|---|---|---|---|---|---|---|
| Concept | 127 | 9.4 | 91 | 3.07 | 1,413 / 1,542 | 1.19 |
| AP-005 best | 143 | 9.2 | 102 | 2.61 | 1,428 / 1,622 | 1.10 |
| Slim, ramp in the tail | 117 | 6.3 | 66 | 2.04 | 1,125 / 1,305 | 0.71 |
| Narrow bottom, wider body | 113 | 6.3 | 64 | 1.61 | 1,217 / 1,260 | 0.70 |
| **Low stern deck** | **102** | **5.9** | **56** | **2.01** | **997 / 1,168** | **0.68** |

| Hull | Water depth m | Rest angle, tail down | Rear opening above water m | 15° ramp, kneeling |
|---|---|---|---|---|
| Concept | 0.87 | 9.1° | -0.66 | 3.9 m |
| AP-005 best | 0.87 | 5.6° | 0.30 | 4.4 m |
| Slim, ramp in the tail | 0.87 | 6.3° | 0.29 | 4.9 m |
| Narrow bottom | 0.81 | 2.8° | 0.31 | 3.3 m |
| **Low stern deck** | **0.79** | **3.5°** | **0.31** | **3.6 m** |

This table uses AP-005's floating code. The low stern deck also floats with any two neighbouring spaces flooded.

## The rear opening

A built-in ramp and a long bottom want the same space. The bottom must reach about 12.7 m back, and a ramp in the tail can only start behind it. That adds 15 m² of skin.

**Our proposal: end the cabin at a watertight door, then carry the floor on as a 4.2 m deck.** The closed hull below the deck keeps the tail up. A light cover above it lifts from a hinge behind the wing and lets a 1.3 m tall load through. The lowest edge is 0.31 m above calm water.

On land the deck edge is 1.6 m up, which needs a 6.2 m ramp at 15°. If the main legs lower 0.20 m and the nose leg extends 0.25 m, 3.6 m is enough. We allow 50 kg for longer legs, kneeling and loose ramps (estimate).

No patent search was made for this stern. **Needs a patent lawyer's check.**

## Savings by technology case

Compared with the concept. Each line adds to the one above.

| Case | Hull | Drag area | Penalty |
|---|---|---|---|
| **Proven** (riveted metal, new shape) | -360 kg (-200 to -460), after 50 kg of additions and 5% growth | -0.46 m² (-0.06 to -0.55), after 0.05 m² for a wing fairing | No wide pallet; aisle blocked at the wheels; ramps to handle |
| **Improved** (a cover smooths the step in flight) | +20 kg (estimate) | -0.10 m² more; NACA measured 13 to 16% of hull drag | Moving part in salt water. A recent flying model found no gain |
| **Radical** (no step or shape drag at all) | not known | -0.33 m² at most, including the line above | This is the friction limit for this skin. No flying boat has reached it |

With the proven saving alone on AP-005's best candidate, cargo rises from 500 to about 990 kg over 200 nm, and from none to about 280 kg over 600 nm. If only skin counts for drag, those become 950 and 190 kg.

The saving comes from size, so it should survive errors in the weight method. The hull weights themselves could be 20% off.

## What features cost

| Keep this | Extra hull weight | Extra drag area |
|---|---|---|
| The 2.24 m wide military pallet | 300 to 330 kg | 0.44 m² |
| 1.90 m of standing room | 40 to 55 kg | 0.06 m² |
| The rear opening | About none in skin. Hinges and latches not weighed | About none |

## How the methods did on real hulls

| Test | Predicted | Measured |
|---|---|---|
| Drag change, shortest to slimmest NACA hull, skin area only (AP-005's way) | +5% | -29% |
| Same, our first formula | -13% | -29% |
| Same, one constant then fitted | -27% | -29% |
| PBY-5A bottom plating from the water pressure rule | 179 kg | 151 kg |

The fit covers hulls 6.5 to 9.8 times as long as they are thick. Ours is 4.9 and the concept is 3.7, so we are outside it.

## The test that could prove this wrong

**Prediction:** at 1/10 scale the low stern deck hull has 0.59 times the drag of the concept hull, range 0.50 to 0.70. Skin area alone predicts 0.80. **Above 0.75, our drag claim fails.**

Print both hulls, about 1.3 m long. Pull each one deep under water in a pool at 2.6 m/s with a luggage scale (about 26 N against 44 N), or use a student wind tunnel. Then float the new hull at 8.6 kg in total, balanced 0.73 m from the nose. It should rest 3° tail-down (2 to 5°), with the deck edge 21 mm above the water (10 to 30 mm).

## Rejected, and what would change our minds

| Option | Why | Reconsider if |
|---|---|---|
| Narrow bottom under a wider body | Must be 1.5 m longer, so it is heavier | Tank tests allow a shorter bow |
| Side sponsons instead of tip floats | Same weight, about 0.09 m² of drag | They also carry the wheel legs |
| Folding hydrofoil | 120 to 200 kg of foil saves 30 to 45 kg of hull | Takeoff power runs short |

## Not verified

- Spray, waves, bouncing, pilot view, cover strength, and airflow where the wing meets the roof.
- Water drag of so narrow a hull. It sits at the edge of the S-40 tank data.
- Balance to about 4 points, with the empty aircraft right at AP-005's rear limit.
