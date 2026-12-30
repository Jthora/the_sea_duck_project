# What fits inside, and which drawings are missing

*Research report. Started 2026-12-29 16:33 CST, finished 2026-12-29 16:46 CST. Later corrections are in [decisions](../../decisions.md).*

**Two pilots, a military pallet, a stretcher, engines, wheels and fuel all fit in the present shape. The rear ramp is not good enough yet.** Its seal would sit 0.10 m below calm water, it slopes at 22 degrees, and a wide pallet can carry a load only 0.90 m tall through it. A new stern shape helps with all three.

![Cutaway side view with two pilots, a stretcher, a standing person, a pallet, folded wheels, an engine and the rear ramp in closed and open positions.](../../images/layout.png)

The model only reserves space. It has no latches, seals or folding mechanisms, and nobody qualified has reviewed it.

## Try it

```bash
source tools/setup/activate.sh
python models/layout/layout.py                 # 5 seconds, 0.4 GB of memory
python models/layout/layout.py --span 20.61    # stops and says what no longer fits
python models/layout/layout.py --try all       # compares other stern and wing shapes
```

The first command writes a 3D file for CAD programs, `layout_items.csv` for the weight sheet, and every measurement in `output/layout/layout.json`.

## Main measurements at 22.9 m span

| Item | Result | Comment |
|---|---|---|
| Hold length | 6.47 m | |
| Hold width between wheel pockets | 2.42 m | The 463L pallet is 2.24 m wide |
| Standing room under the wing | 1.90 m | A chosen minimum; it sets the floor height |
| Hold volume | 44.4 m³ | Only 29.7 m³ as a plain usable box |
| Floor and side-door sill above calm water | 0.37 m | |
| Lowest cut for the ramp | 0.10 m **under** water | Target: 0.30 m above |
| Ramp slope on the ground | 22 degrees | It also ends in a 0.23 m step. A thin ramp touching the ground would slope 27 degrees. Target: 15 |
| Propeller tip to calm water | 1.33 m | Airliner rules ask for [18 in (0.46 m)](https://www.law.cornell.edu/cfr/text/14/25.925) |
| Fuel space in the outer wings | 168% of need | Need: 1,730 kg, from the sizing tool |
| Tip-over angle on wheels | 61 degrees | Common design guide: 63 or less. Uses a guessed balance height |

**Volume checks.** The 3D model gives 44.40 m³, thin slices give 44.44 m³, and a hand sum gives 44.1 m³ (Simpson's rule: 6.83, 6.88 and 6.52 m² over 6.47 m). This checks the arithmetic, since all three use the concept shape.

**Engine used for size:** the PT6A-60A, a certified 783 kW (1,050 hp) turboprop. Its [certificate sheet](https://www.easa.europa.eu/en/downloads/7669/en) gives 1,831 mm length, 464 mm diameter and 221 kg. We have not selected an engine.

## Resizing

| Span | Result |
|---|---|
| 20.61 m (0.9 times) | **Does not fit.** The floor is only 0.03 m above water. Wheels, pallet and inner door compete for space. The hold is 0.67 m too short, and the nose wheel just misses |
| 22.9 m | Fits, with the three ramp targets missed |
| 25.19 m (1.1 times) | Fits. The ramp cut is 0.21 m above water, but a thin ramp would slope 37 degrees |

The smallest span that fits is about 22.4 m, 2% below ours. Weight stayed at 8,618 kg in every case.

## Problems, fixes and tests

| Problem | Proposed fix | Test |
|---|---|---|
| The ramp seal is wet. Moving the hinge back lifts it but makes the ramp steeper | A longer stern with a flatter, wider bottom. Always keep the inner door | Flood the ramp space in a calculation, then float a model with the ramp open |
| The ramp is steep and ends in a step | Folding toe plates and a winch. Study separate belly doors around a thin, flat ramp | Pull a loaded trolley up a wooden copy |
| Wide loads must stay under 0.90 m | Keep the stern sides wide to the tail | Slide a full-size cardboard load through a mock-up |
| The hold's middle is 1.36 m ahead of the wing's quarter-chord point | Put heavy cargo at the back; the pallet now sits 0.41 m behind that point | Calculate every loading, full and empty |
| The engine reaches 0.30 m past the wing's leading edge, leaving no spare room at the front spar | Move the engine and propeller forward about 0.3 m | Fit the maker's drawing, then repeat balance and flutter checks |
| Compact wheels need 110 psi tyres. A 60 psi soft-ground tyre does not fit beside this pallet | Use a narrower pallet, or put the wheels in side bulges | Weigh and drag-test both; measure rut depth |
| The concept propeller is 3.32 m across. At this engine's 1,700 rpm its tips would reach 296 m/s before adding flight speed | Start with the 2.69 m size [sold for the King Air 350](https://hartzellprop.com/?p=16647); its tips reach 240 m/s | Recalculate takeoff thrust with the smaller propeller |

### Stern shapes tried

| Shape | Ramp cut above water | Thin-ramp slope | Tallest load on a wide pallet |
|---|---|---|---|
| Concept | -0.10 m | 27° | 0.90 m |
| Stern 1.1 m longer | -0.09 m | 21° | 0.90 m |
| Wider, flatter stern | 0.14 m | 25° | 1.40 m |
| **Both together** | **0.14 m** | **20°** | **1.40 m** |
| Both, wing and roof up 0.2 m | 0.35 m | 29° | 1.40 m |

"Both together" is the best starting point. It still misses the slope and dry-seal targets, and it adds about 9 m³ of hull. Its drag has not been calculated. The concept file was not changed.

We know of no patent blocking a flat ramp with ordinary latches. No new patent search was made.

## Floating after damage

Six watertight walls divide the hull, with frames no more than 0.50 m apart. With any two neighbouring spaces flooded, the deepest level draft is 1.01 m, and the floor stays 0.03 m above it. **This assumes the aircraft stays level.** A flooded nose would tip it down, so requirement AC-6 is still unproven.

## Drawings: 79 kinds of item, 5 finished

[drawing-list.csv](../../../models/layout/drawing-list.csv) shows each one, its status, and who can make it.

| Stage | Needed | Exist | Started | Can be finished digitally |
|---|---|---|---|---|
| Digital aircraft | 23 | 5 | 9 | 22 |
| Scale model | 11 | 0 | 0 | 3 |
| Uncrewed aircraft | 10 | 0 | 0 | 1 |
| Full-size test parts | 13 | 0 | 0 | 1 |
| Crewed prototype | 14 | 0 | 0 | 0 |
| Certified aircraft | 8 | 0 | 1 | 2 |

One line can stand for hundreds of sheets. A drawing set for the 1930s Goose has [1,535 drawings](../reference-library/3-blueprints-and-specs.md).

**Before asking for a serious review,** finish these five: hull lines with a table of offsets, structural arrangement, flooding plan with tilt, loading diagram, and gear folding path. All five can be made digitally.

**On the proposed threshold:** the aircraft closes only when one shape passes every check. The new stern must therefore go back through weight, drag, balance and flooding.

## What we could not check

- The engine maker's installation drawing. Exhaust, mounts and accessories use a 0.70 m square estimate.
- Stretcher size: from a search extract, page not opened.
- Pallet size: from [Wikipedia](https://en.wikipedia.org/wiki/463L_master_pallet), not the standard.
- Tyre sizes come from the [Goodyear data book](https://www.goodyearaviation.com/resources/pdf/Data-Section-2022.pdf). The main tyre has 2% spare rating.
- Body proportions, structure depth, balance height and every target marked "est" in the script are our estimates.
- Leg folding, inner-door movement, pilot view, escape time and loads.
