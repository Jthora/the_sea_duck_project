# AP-012: can hydrogen tanks also keep the Sea Duck upright and afloat?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 20:02 to 20:14 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

![Front views of six layouts to scale, with hydrogen tanks in orange. They sit above the wing, under the floor, in two side sponsons, in the wing-tip floats, spread through the hull, or split between the wing top and the hull.](../../docs/images/hydrogen-places.png)

**Yes, but the help comes from the shape around the tanks, not from the hydrogen.** Two wide side floats on the hull, called **sponsons**, could hold the tanks and the wheels and replace the wing-tip floats. They make the aircraft much better at surviving damage. They also cost cargo and range, and they put the tanks close to the water.

**Recommendation:** keep the hydrogen above the wing, and get the floating benefits with foam and sealed wing bays. Keep sponsons as the backup, because they may solve a problem that the wing-top pod has not.

## The six places

All six carry 210 kg of liquid hydrogen for the trip, and kerosene for the reserve, at 8,618 kg (19,000 lb). Tank weights are today's. Everything here is an estimate.

| Layout | Cargo | Trip on hydrogen | Lean in a 25-knot side wind | Verdict |
|---|---|---|---|---|
| **HF-01** Above the wing | 650 kg | 220 nm | 1.7° | **First choice.** A leak rises away from people. Raises the balance point by about 0.2 m |
| **HF-02** Under the hold floor | 690 kg | 230 nm | 1.7° | Only 90 to 140 kg of the hydrogen fits. A leak collects under the cabin, behind the hardest-hit part of the hull |
| **HF-03** In two sponsons | 560 kg | 220 nm | 3.6° | **Backup.** Best after damage. Heavier, with more drag |
| **HF-04** In the wing-tip floats | 560 kg | 210 nm | 1.7° | Rejected. Most drag, and about 500 kg near each wing tip makes flutter harder to prevent |
| **HF-05** Many small tanks in the hull | 450 kg | 230 nm | 1.7° | Rejected. Small tanks need more shell for each kilogram of fuel, and they fill the hold |
| **HF-06** Three above, two below | 550 kg | 220 nm | 1.7° | Rejected. Two sets of pipes and vents |

**The same aircraft on kerosene alone** carries 1,000 kg for 350 nm, or 650 kg for 520 nm. No layout wins that back, so floating is a bonus and not a reason to carry hydrogen.

## What sponsons do well, and badly

Each one is 6.6 m long, 1.25 m wide and 1.3 m deep. It holds one tank ahead of the wheel, one behind it, and five sealed cells.

| Question | Wing-tip floats | Sponsons |
|---|---|---|
| Effort pushing the aircraft upright at a 10° lean | **88 kN·m** | 24 kN·m |
| Rear edge above the water, loaded | 0.33 m | **0.63 m** |
| Worst two hull spaces flooded | 18° tail-down | **4°**, or 7° if the tanks fail too and half of each sponson is foam |
| Two neighbouring sponson cells lost, with their tanks | does not apply | leans 2 to 4° |
| One whole side lost | rests on the other float, but can tip the other way | **rolls over,** unless the wing bays are sealed (then 12°) |
| One side's hydrogen used, the other full | does not apply | leans 0.5° |
| Weight | 126 kg | 344 kg, of which about 260 kg is won back from the floats, pod shell and wheel legs |
| Drag area | about 0.04 m² folded | about 0.36 m², against 0.23 m² for the wing-top pod |

- **The tanks do not keep it upright by themselves.** With one sponson open to the sea and both its tanks still sealed, the aircraft still rolls over. The five cells do the work.
- **Sponsons without hydrogen work just as well.** On the kerosene aircraft they cut the trip with 1,000 kg from 350 to 250 nm. Smaller ones cost less but fail: at 0.8 m wide, a 25-knot side wind tips the aircraft over.
- **How high they sit matters.** Raising them by 0.15 m halves their stiffness when loaded.

## Safety findings

- **Liquid hydrogen on water usually catches fire.** In German tests, [60 of 75 releases onto or into water ignited](https://cris.unibo.it/bitstream/11585/1004618/1/PUBLICATION.pdf), with no known spark. No sudden steam-like explosion was seen without fire. A tank torn open at the waterline must therefore be treated as a fire.
- **A tank that loses its vacuum empties itself.** Scaled from a [British test](https://reference-global.com/article/10.58895/hysafe.46), one 42 kg tank would boil away in about 20 to 60 minutes. The test let gas into the vacuum space. Sea water around the tank could be faster, and we found no test of it.
- **Broken propeller blades.** In one long wing-top row, the first tank starts ahead of the propellers and the row crosses the danger zone. Two short rows, side by side, would start about 0.6 m behind them, roughly 10° outside their plane. The front sponson tank starts 0.76 m behind them, about 14° outside their plane. The usual zone is 5° each side (recalled). **The turbine wheels inside the engines are not cleared for either layout.**

| Problem | Solution to try | Test |
|---|---|---|
| Water hits the sponson, and the tank must not feel it | Hang the tank from the hull frames, with a 0.10 m gap to the sponson skin | Load sum with published landing pressures, then a drop of a water-filled model |
| Gas or fire low beside the hull | Vents from each tank up to the wing's rear edge, a fan and leak sensors in each cell, and a fire wall between tank and cabin | Gas-flow sum for each cell, upright and at 90° |
| Capsize puts a vent under water | Two vents for each tank, one up each side, with valves that shut when wet, and a burst disc that never shuts | Trace every tank and lean angle on the drawing |
| Tyre or brake fire between two tanks | Heat shield around the wheel well, and more than today's 0.16 m between tyre and tank | Published brake-fire heat against the tank wall |
| Salt water, and inspection | Titanium or coated aluminium outer shell, one large bolted panel for each tank, fresh-water rinse | Draw the tank coming out through its panel |

## What we do now

1. **Keep retractable wing-tip floats and the wing-top pod.** Draw the pod with its tanks in two short rows, so that it clears the propeller blades without moving the balance point. **Test:** its extra drag, since it is wider, and the paths of broken turbine wheels.
2. **Add foam under the rear deck and seal the wing bays.** About 54 kg of foam gives [10° instead of 23°](../AP-011_slim-aircraft/README.md) in the worst flooding case there.
3. **Reopen sponsons if** the pod cannot be made safe from broken blades and turbine wheels, or if tank data show that they cost little water drag.

**A useful habit from this study:** when a technology has a big drawback, ask whether the same feature helps somewhere else, then count both sides. Bulky hydrogen tanks do give free sealed volume. It was not worth moving them for.

## Rules and patents

- **Floating:** the hull must displace [80% more water than the aircraft weighs](https://www.ecfr.gov/current/title-14/section-23.2310) and survive likely flooding. That is 15.5 m³ for us, and the slim hull has 56 m³. Hydrogen tanks are not needed for this rule.
- **Older guidance** asks that a hull stay afloat with [any two neighbouring spaces flooded](../../docs/research/certification-path.md). All 16 pairs pass on paper, with either layout, even when the tanks fail.
- **Hydrogen:** we know of no certified liquid-hydrogen aircraft fuel system. It would need special conditions agreed with the authority.
- **Patents.** [US 10,730,612](https://patents.google.com/patent/US10730612B2/en), shown active to 2034, claims main wheels in "water-riding shoes" on both sides of the hull with a deflector ahead of each wheel. **Open route:** an [expired 1987 patent](https://patents.google.com/patent/US4691881A/en) already shows sponsons that replace wing floats and hold the wheels and fuel, with the wheels folding into the upper surface. We would close the well with a flush door and leave out any deflector. **Test:** compare the drag of the closed door with an open wheel well. This **needs a patent lawyer's check**.

## The package

1. **Claim.** Of six places for 210 kg of liquid hydrogen, sponsons give the best survival after damage, and the wing top gives more cargo at the same range. **Supported by calculation only.**
2. **Decision.** Where the hydrogen version keeps its tanks. The kerosene aircraft does not change.
3. **Requirement.** Problems P3, P10 and P11, and staying upright after flooding.
4. **Design.** Slim aircraft of [AP-011](../AP-011_slim-aircraft/README.md) and Concept D of the [propulsion think tank](../../docs/research/propulsion-think-tank/7-aircraft-concepts.md).
5. **Method.** Every body that pushes water aside is cut into blocks, each belonging to one space, so nothing is counted twice. The aircraft is leaned in steps of 2° and finds its own level and nose angle.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Hydrogen; tanks; fittings | 210; 598; 210 | kg | Concept D, today's parts | 467 in total for tanks and fittings in 2032 |
   | Pod shell and mounts, part of the fittings | 90 | kg | estimate | 50 to 130 |
   | Sponson bottom; sides and top | 11.8; 6 | kg/m² | our hull's average; estimate | up to 11.8 everywhere, which adds about 170 kg |
   | Sponson drag area | 0.36 | m² | friction sum with 1.5 for the hard edge and 1.3 for the joint, both estimates | 0.24 to 0.45 |
   | Aircraft drag area | 2.6 | m² | [AP-010](../AP-010_light-airframe/README.md), hopeful | 2.6 to 3.2 |
   | Tank wall and insulation | 0.08 | m | estimate | 0.05 to 0.12 |
   | Side wind | 25 | knots | our choice | |

7. **Assumptions.** Calm fresh water and full doors between spaces. Tank and foam volume is spread evenly in a flooded sponson. The wing is left out unless "sealed wing bays" is stated.
8. **Verification.** With no added bodies, tail angle, water level and roll stiffness agree with AP-010's separate code within 0.01°, 2 mm and 0.01 m.
9. **Validation.** None. The [1941 NACA test](https://ntrs.nasa.gov/citations/19930081590) of a flying boat with sponsons left them off the model, so we still need a published test.
10. **Result.** [compare.json](results/compare.json) and [sweep.json](results/sweep.json).
11. **Sensitivity.** Sponson height above the keel, then width, then sponson weight.
12. **Limits.** No waves, spray, water drag or landing loads. The empty sponson aircraft balances at 35.1%, just behind the wheels' 34.5% limit, so its tanks or wheels would have to move slightly. Not for building or flying.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-012_hydrogen-flotation/compare.py    # 55 s
python analysis/AP-012_hydrogen-flotation/sweep.py      # 30 s
python analysis/AP-012_hydrogen-flotation/picture.py    # 10 s
```
