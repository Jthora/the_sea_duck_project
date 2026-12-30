# AP-019: the larger Sea Duck, drawn at real size

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 22:31 to 22:53 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

![Top, front and side views of a white and teal twin-boom flying boat, with a red figure 1.8 m tall beside it.](../../models/large/three_view.png)

**At 17 tonnes there is room for a real cargo hold, and the aircraft balances at every step of the Galápagos trip.** It also stays afloat with any two neighbouring spaces flooded, once about 130 kg of foam is added under the rear deck. A standard military pallet does not fit, and leaving the island by water is 30 kg over the limit.

The weights come from the [generator](../AP-018_aircraft-generator/README.md), which [missed its check against real aircraft](../../validation/V-15_generator-vs-real-aircraft/README.md). If they change, this must be run again.

## What we changed on the generator's hull

| Change | Why |
|---|---|
| Two pilots sit 2.4 m from the nose, and the nose in front of them is lower | People do not grow with the aircraft. They can sit further forward, which makes the hold 1.9 m longer than simple scaling gives |
| Main wheels fold **under** the hold floor, two in line on each side | Beside the load, they would take about 0.3 m from each side of the hold |
| The step in the hull bottom is 0.25 m further back | The wheel arms need the deep part of the hull just ahead of it |
| The roof stays high as far as the hinge of the rear cover | Otherwise only loads up to 1.5 m tall get out of the back |

## What fits

The hold is **7.7 m long, 1.97 m high and about 32 m³**. It is 1.95 m wide at the front and about 2.1 m at the back.

| Load | Fits? | Detail |
|---|---|---|
| Euro pallets, 1.2 x 0.8 m | **Yes, 10** | Two rows, loads up to 1.5 m tall |
| 3,000 kg of cargo | **Yes, on a short trip** | Fuel limits it. The generator gives 1,620 kg on the benchmark trip, and the foam takes 130 kg of that |
| Small hatchback, Kei pickup truck | **Yes** | The truck has about 1 cm to spare in height |
| Small four-wheel-drive car | **No, by 1 cm** | A hull 2.50 m wide would take it |
| 463L military pallet, 2.24 m wide | **No** | Needs a hull 2.72 m wide, instead of 2.42 m. From the generator's own trials, that costs roughly 280 kg of cargo |

Vehicle sizes are from memory and leave out mirrors, so measure the real vehicle before relying on 1 cm. With a car inside there is only about 0.24 m on each side, so the driver leaves through the back.

**Ways out for the crew:** a roof hatch of 0.91 x 0.51 m behind the pilots, two cockpit side windows and the side door. With any two spaces flooded, the hatch stays at least 2.1 m above the water and the side door's sill at least 0.19 m.

**Rear edge above still water:** 0.33 m when it arrives loaded and 0.39 m when it leaves. With a 1,000 kg pallet standing on the edge it falls to 0.20 m, below our 0.30 m target.

## Does it balance?

**Yes, on paper.** "%" is the balance point along the wing's average chord, measured from its front edge. We placed the equipment in two ways, because nobody has decided where it goes.

| Step | Weight, kg | Balance, equipment forward | Equipment further back |
|---|---|---|---|
| 1. Runway takeoff | 17,000 | 28.3% | 28.3% |
| 2. Arrival with cargo | 15,117 | 27.0% | 27.0% |
| 3. Cargo out, takeoff from water | 13,630 | 26.6% | 30.0% |
| 4. Landing home with reserves | 11,890 | 24.8% | 28.7% |
| **All loadings tried** | | **23.9 to 28.3%** | **23.9 to 31.9%** |

The front limit is 12%. The rear limit for stability is 47%, after allowing for the error found in [V-11](../../validation/V-11_twin-boom-wing-tail/README.md). On the ground, the usual guide keeps the balance point 15° ahead of the wheels, which means 33 to 36% here. **The smallest margin is 2.0%, or 6 cm.** A pallet on the rear edge goes past that guide, but the aircraft only tips onto its tail at 61%.

The cargo has to sit in the right place: its middle is about 9.0 m from the nose with the equipment forward, or 8.0 m with it further back.

**Wheels.** The main wheels are 9.95 m from the nose and 4.3 m apart. The aircraft tips sideways at 60 to 62.8°, against a usual limit of 63°. Each main tyre carries up to 3,600 kg and is rated for 3,946 kg.

## Does it stay afloat with holes in it?

The generator reported a lean of 17° in the worst case. It counted the space under the rear cover as sealed, and that cover is not watertight. **With the cover counted as open, 3 of the generator's 12 pairs find no resting angle within 24°.**

| Layout | Pairs that float | Worst lean | Foam |
|---|---|---|---|
| Generator's 8 spaces | 9 of 12 | More than 24° | None |
| Our 10 spaces | 14 of 16 | More than 24° | None |
| Ours, foam in the last two spaces | 16 of 16 | 12° | 98 kg |
| **Ours, half of three stern spaces filled** | **16 of 16** | **7°** | **130 kg** |
| Ours, 70% filled | 16 of 16 | 5° | 182 kg |

This is the worst of three weights: 13,600, 15,117 and 17,000 kg. It changes by less than one degree if all the foam sits at the top or bottom of its space. Gas bags might do the same job for about 30 kg ([AP-011](../AP-011_slim-aircraft/README.md)'s estimate per cubic metre).

On its own, the hull would roll over, like most narrow flying boats. The two tip floats hold it upright. The rule asks for 0.22 m³ in each, and we drew 1.1 m³ to leave room for waves and wind, which are not calculated.

## Clearances

| Gap | Value | Guide |
|---|---|---|
| Propeller to still water, 17,000 kg | 1.26 m | 0.46 m |
| Propeller to ground | 2.39 m | 0.18 m |
| Propeller to hull | 1.19 m | 0.03 m |
| Folded main wheel to hull bottom | 0.05 m | above 0 |
| Wheels to floor beams during the swing | 0.03 m | above 0 |
| Raised cover to wing | 0.18 m | above 0 |
| Engine to front wing beam | 0.16 m | 0.15 m, est |

## What does not work yet

| Problem | Proposed solution | Free test |
|---|---|---|
| Takeoff from the island is 30 kg over the 13,600 kg water limit, because of the foam | Use gas bags, or raise the water limit by 1% | Rerun the generator's water takeoff at 13,700 kg |
| It arrives at 15,117 kg, too heavy for the same water limit | Land on the island's runway, or set a separate and higher limit for landing on water | Calculate the water landing load at 15,200 kg |
| The rear edge stands 2.05 m above the ground, so ramps at 15° would be 7.9 m long | Let the main wheels fold part of the way to lower the tail, or load from a truck bed | Add a kneeling position to the wheel arms and measure the edge again |
| The nose wheel carries 14 to 17% of the weight, above the usual 8 to 15% (recalled) | Move the nose wheel forward, folding backward | Run `balance.py` with the new position |
| The wheel arms have pin positions but no strength check | Size them with the loads in AP-011's `legs.py` at 17,000 kg | Compare the result with the 1,077 kg that the generator allows |
| The side door is right behind the propeller | Allow its use only with that engine stopped, or move the door behind the wing strut | Draw the door in both places with a loaded hold |

## Other sizes

The same rules were run at 12, 14, 15 and 20 tonnes ([table](results/sizes.csv)). All of them balance and float.

- **12 t:** a person 1.8 m tall cannot stand up, with 1.74 m of headroom, and no vehicle fits.
- **14 and 15 t:** the engine sits 0.09 to 0.14 m too close to the wing's front beam. Moving it forward would fix that.
- **20 t:** the small four-wheel-drive car fits.

## What the generator should change

1. Count the space under the rear cover as open to the sea, and add 8 kg of foam per tonne of runway weight.
2. Make the cockpit a fixed length, so that the hold grows faster than the hull.
3. Move the step back 0.25 m and keep the roof high to the cover's hinge, then repeat the drag and takeoff sums.
4. Use a real engine. The closest is the PW121: 1,603 kW for takeoff but only 1,454 kW continuously, while the generator assumes 1,564 kW for both.
5. Set separate water limits for takeoff and landing.

## The package

1. **Claim.** A 17,000 kg Sea Duck with the generator's weights has a hold for ten Euro pallets, balances within its limits at every step of the benchmark trip, and floats within 10° of level with any two neighbouring spaces flooded. **Supported by calculation only.**
2. **Decision.** Which hull, wheel and wall layout the next weight, drag and takeoff studies use. If it is wrong, they must be repeated.
3. **Requirement.** AC-5, AC-6, AC-14.
4. **Design.** [large.py](../../models/large/large.py), with the generator's numbers frozen in [generator.json](inputs/generator.json).
5. **Method.** Real-size items placed by search inside the hull. Balance as in AP-011. Floating with AP-010's `closure.py`. Stability with AVL through AP-003's code. Python with build123d 0.15.0.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Empty weight, before foam | 11,218 | kg | AP-018 | uncertain, see [V-14](../../validation/V-14_flying-boat-weights/README.md) |
   | Fuel for the trip | 3,963 | kg | AP-018, expected conditions | up to 4,385 in strict ones |
   | Main tyre 8.50-10, 14 ply | 0.652 x 0.221, 3,946 kg | m | [Goodyear 2022](https://www.goodyearaviation.com/resources/pdf/Data-Section-2022.pdf) | |
   | Engine PW121 | 2.13 x 0.635, 423 kg | m | [EASA IM.E.041](https://www.easa.europa.eu/en/downloads/7725/en) | height 0.79 m, recalled |
   | Frame depth, floor beam depth | 0.10, 0.12 | m | est | |
   | Foam | 30 | kg/m³ | est | 25 to 45 |

7. **Assumptions.** Calm fresh water. Walls and the inner rear door do not leak. Wheel bays are always full of water, which errs on the safe side.
8. **Verification.** The 3D hull's volume agrees with a separate sum within 0.2%. All 76 parts are valid solids. The folded wheels were measured inside the finished hull.
9. **Validation.** None. No real hold, wheel or flooded hull has been compared yet. A free one: put a flying boat with published drawings through the same script.
10. **Result.** [balance.json](results/balance.json), [flooding.json](results/flooding.json), [sizes.csv](results/sizes.csv), [wider_hull.csv](results/wider_hull.csv).
11. **Sensitivity.** Position of the heavy equipment, then empty weight, then the width of the hull.
12. **Limits.** Not for building or flying. No strength, waves, wind, spray, flutter or water handling. The new step position and roof line have not been through the drag or takeoff sums.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-019_large-aircraft/take_inputs.py    # 10 s, only to take newer generator numbers
python models/large/large.py                            # 20 s
python analysis/AP-019_large-aircraft/balance.py        # 10 s
python analysis/AP-019_large-aircraft/flooding.py       # 50 s
python analysis/AP-019_large-aircraft/sizes.py          # 60 s
python models/large/pictures.py                         # 12 s
```

**Patents:** the wheel arms, the rear cover and the foam-filled stern still **need a patent lawyer's check**.
