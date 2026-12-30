# AP-011: the slimmer Sea Duck, drawn with its working parts

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 19:46 to 20:00 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

![The slimmer aircraft seen from behind and below. A shell-shaped cover is raised above a low cargo deck, an orange door closes the hold, and each main wheel stands out from the hull on short metal arms.](../../docs/images/slim-rear.jpg)

**The slimmer aircraft now exists as a [3D model](../../models/slim/slim.py), and on paper it balances in every loading we checked.** That took three changes: the wing 0.10 m further forward, the main wheels about 0.2 m further back under the wing, and a rear edge 0.10 m higher. Weight and drag are unchanged from [AP-010](../AP-010_light-airframe/README.md), and still uncertain.

## Three questions answered

### 1. Does it balance with every known part in place?

Yes, just. We placed the 300 kg of parts that the airframe group had left out, for an empty weight of 6,200 kg, and used both of our lists of part positions.

| | Before | Now | Limit |
|---|---|---|---|
| Balance range, share of the wing's average chord | 16 to 32% | 19 to 33.4% | 12% at the front; tips onto its tail behind 34.5% |
| Rear edge above still water, loaded | 0.25 m | 0.36 m | 0.30 m |
| Folded wheel to the inner door | 0.11 m | 0.03 m | 0 |
| Sideways tip-over angle | not checked | 62.8° | 63° |

The furthest-back case is the empty aircraft with nobody aboard. Flying cases reach 30.3%. The stability limit is 47%, after the [blind test V-11](../../validation/V-11_twin-boom-wing-tail/README.md).

An earlier report said that moving the wing forward makes the balance worse. That is true only if the wheels stay at the same place under the wing. Moving them back solves it.

**The price:** the rear edge stands 1.8 m above the ground. With the aircraft kneeling, the loose ramps must grow from 3.6 to about 4.4 m (estimate).

### 2. Which wheel legs?

The slim hull is 2.1 m wide, but the wheels must stand about 3.6 m apart. We sized three designs in the same way.

| Main wheels and legs | Weight, both sides | Wheels apart | Verdict |
|---|---|---|---|
| **A. Two parallel arms on each side of the hull,** as on the Grumman amphibians | **273 kg** | 3.6 m | **Drawn.** The wheel stays upright as it folds |
| B. Long legs under the tail booms | 509 kg | 7.1 m | Rejected. A leg strong enough would still sway about 0.2 m, and stiffening it adds the weight. The wheel also misses fitting the boom by 2 cm |
| C. Short legs in stub floats on the hull sides | 229 kg | 3.6 m | Worth a study. It would replace the wing-tip floats, but adds about 0.09 m² of drag, and we have no water data |

These sums leave out the nose wheel and small parts. They are lighter than the older formula used in our weights, and sums like these usually come out light. **We claim no saving.**

**Problem found:** the folded wheel needs 6 mm more width than the hull has. **Fix:** a hull 2 cm wider over the wheels, or a narrower tyre. **Test:** draw the wheel bay with its door and check it through the whole swing.

### 3. Would hydrogen tanks help keep it afloat?

**Yes. Any sealed space keeps water out, whatever is inside it.** The hydrogen itself hardly matters. The empty volume does the work, and other ways of getting it are much lighter.

The hull already floats with a large margin, so sealed space matters only after damage.

**With two neighbouring spaces flooded,** all 16 pairs still float at 8,618 kg. The worst pair, under the rear deck, leaves the aircraft 23° tail-down. That is too steep for people inside.

| Sealed volume in those two spaces | Foam to fill it | Rests at |
|---|---|---|
| None | 0 | 23° tail-down |
| **1.8 m³** | **about 54 kg** | **10°** |
| 3.6 m³ | about 107 kg | 7° |

**With the whole hull torn open,** the aircraft must push aside 8.6 m³ of water. Its own materials do about 3.2 m³ of that, which leaves 5.4 m³ to find.

| Source | Volume | Weight | Share of the need |
|---|---|---|---|
| Liquid-hydrogen tank, 42 kg of fuel | 1.0 m³ | 145 kg with fuel | 18% |
| Gas cylinders, 100 kg of hydrogen at 350 bar | 5.0 m³ | 1,730 kg with fuel (cylinder weight from an earlier estimate) | 92% |
| Foam blocks | 5.4 m³ | about 160 kg | all |
| Gas bags that inflate when wet | 5.4 m³ | about 40 kg | all |
| Sealed dry bays in the wing | up to 15 m³ | a few kg | all, once the hull has sunk to the wing |

**So use the tanks if we carry hydrogen anyway, and never carry hydrogen just to float.** In the wing or above it, tanks help only after the hull has sunk that far. Low in the hull, they would do more, but leaking gas could collect there and a hard landing could damage them.

**What to do now:** seal the space under the rear deck with foam or gas bags, and divide the wing into watertight bays. **Tests:** repeat the flooding sums with a real foam shape, then float a model with those spaces open.

## The package

1. **Claim.** With three small changes, the slimmer aircraft at 6,200 kg empty balances in every loading with 500 and 1,000 kg of cargo, keeps its rear edge at least 0.30 m above calm water, and floats with any two neighbouring spaces flooded. **Supported by calculation only.**
2. **Decision.** Which layout the next weight, takeoff and flutter studies use. If it is wrong, they must be repeated.
3. **Requirement.** AC-5, AC-6, AC-14, problems P3, P7 and P11.
4. **Design.** [slim.py](../../models/slim/slim.py), with the hull from [AP-006](../AP-006_hull-shape/README.md).
5. **Method.** Weights, positions and floating code from AP-010. Wheel legs from loads, as steel tubes. Flooding with each space open to the sea.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Empty weight | 6,200 | kg | [airframe summary](../../docs/research/airframe-think-tank/README.md) | 5,260 to 7,130 |
   | Load factor on landing | 2.5 | | estimate, 0.25 m of stroke at a 10 ft/s sink | 2 to 3 |
   | Side load on one wheel | 0.5 of the aircraft's weight | | former 14 CFR 23.485, [2016 edition](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/xml/CFR-2016-title14-vol1-part23.xml), recalled | |
   | Steel strength | 1,790 | MPa | 4340 steel, recalled | |
   | Fittings and shock absorber | 1.5 times the plain tubes | | estimate | 1.3 to 2 |
   | Average density of the aircraft's materials | 2,300 | kg/m³ | estimate | 2,000 to 2,700 |
   | Foam | 30 | kg/m³ | estimate | 25 to 45 |
   | Hydrogen gas at 350 bar | 24 | kg/m³ | recalled | |

7. **Assumptions.** Calm fresh water. Doors between spaces do not leak. Foam fills an even share of a space, which is kind to us if it has to sit high.
8. **Verification.** The 3D hull's volume agrees with a separate sum within 0.1%. The old layout gives the same 31.8% and 0.25 m as the earlier planner's script. All 55 parts are valid solids.
9. **Validation.** None. No measured wheel leg, flooded hull or part position has been compared yet.
10. **Result.** [legs.json](results/legs.json), [balance.csv](results/balance.csv), [flotation.json](results/flotation.json).
11. **Sensitivity.** Position of the heavy parts, then empty weight, then the width of the hull at the wheels.
12. **Limits.** Not for building or flying. No waves, wind, fatigue, wheel-bay detail or ground handling. The cover's hinge at 10.0 m clears the wing by 0.49 m when open 55°. Its strength is not checked.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-011_slim-aircraft/legs.py            # 1 s
python analysis/AP-011_slim-aircraft/balance.py         # 40 s
python analysis/AP-011_slim-aircraft/flotation.py       # 15 s
python models/slim/slim.py --open 55                    # 15 s, writes output/slim/
blender -b -P models/slim/render.py -- rear picture.png 1300 40
```

**Patents:** arms like A and wheels that fold into the hull are shown on aircraft from the 1930s and 1940s (recalled). The rear cover, deck and legs together still **need a patent lawyer's check**.
