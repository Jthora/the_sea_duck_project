# Materials, joints and making: what really comes off?

*Research report. Started 2026-12-29 17:18 CST, finished 2026-12-29 17:29 CST. Later corrections are in [decisions](../../decisions.md).*

**Print the moulds and the fittings. Do not print the skins in metal.** Carbon fibre laid on printed moulds could take about 470 kg off the 7,220 kg estimate with today's methods, but the range runs from 50 to 820 kg. A hull bolted together from 0.4 m printed metal sections would come out about 660 kg *heavier*.

These are calculations, not tests on our parts. Repeat them with:

```bash
python3 data/airframe/make_table.py
```

The [table](../../../data/airframe/materials-and-joints.csv) lists strength, scatter, fatigue, salt water, inspection, repair, cost and qualification for 12 materials.

## What to multiply each weight group by

| Group | Proven | Improved | Radical |
|---|---|---|---|
| Hull | 0.91 (0.84-0.99) | 0.80 (0.71-0.91) | 0.69 (0.59-0.80) |
| Wing | 0.87 (0.77-0.99) | 0.76 (0.66-0.89) | 0.65 (0.54-0.78) |
| Booms | 0.86 (0.75-0.99) | 0.76 (0.65-0.89) | 0.66 (0.55-0.79) |
| Tail | 0.89 (0.79-0.99) | 0.78 (0.68-0.90) | 0.67 (0.57-0.79) |
| Cargo floor, ramp, doors | 0.90 (0.82-0.99) | 0.81 (0.72-0.91) | 0.70 (0.61-0.81) |
| **Whole aircraft, kg saved** | **472 (52-823)** | **950 (430-1,372)** | **1,499 (939-1,933)** |
| Of which fittings, kg | 31 | 124 | 278 |

Brackets hold 80% ranges. Other groups are in the table; engines, propellers, electrics and avionics stay at 1.00. "Fittings" means printed and computer-shaped brackets.

- **Proven:** carbon/epoxy stretched at most 0.4%, bolted main joints.
- **Improved:** 0.5%, fewer bolts, 40% of fittings redesigned.
- **Radical:** 0.6%, very thin layers, glued joints accepted without bolts. The limit is hidden damage: carbon cannot be worked harder until we can find every weak bond and dent.

We claim no drag saving.

## Why strong materials save so little

A part is only as light as its worst limit allows. This compares weight with aluminium, where 1.0 means equal.

| Material | Set by strength | Set by buckling | Thinnest skin |
|---|---|---|---|
| Carbon, aimed fibres | 0.71 | 0.57 | 0.48 |
| Scalmalloy, laser printed | 1.10 | 0.97 | 1.50 |
| Printed titanium | 0.79 | 1.37 | 1.99 |

**Thin skins defeat metal printing.** Much of our hull could be sheet about 0.6 mm thick. One study found that printed aluminium lost over half its strength when 0.5 mm thick rather than 2 mm. Rough printed surfaces also halve fatigue strength. Both findings come from search summaries.

## Joints decide the section size

These changes are for the hull's 129 m² of skin, against riveted sheet with about 118 kg of joints.

| Square sections | Riveted or bolted | Glued and bolted | Friction stir welded |
|---|---|---|---|
| 0.4 m | +411 kg | +135 kg | -76 kg |
| 0.8 m | +147 kg | +9 kg | -97 kg |
| 3.0 m | -47 kg | -84 kg | -112 kg |

Weight always favours bigger sections. Cost has a lowest point, because large prints fail more often. With estimated prices, the cheapest section is 0.6 to 0.8 m for printed aluminium, 1.7 to 2.4 m for sheet, and 2.4 to 2.7 m for carbon on printed moulds.

**Friction stir welding** stirs metal together without melting it. Our weld savings are probably too high. The Eclipse 500 reportedly saved 23 kg over 128 m of weld, which scales to **25 kg** on our hull. Use that figure.

The many-printers plan still works. Small printers make mould tiles, which join on the ground, and the flying skin is laid across them in 2 to 3 m pieces.

## What flying parts show

| Part, carbon against aluminium | Before | After | Promised | Delivered |
|---|---|---|---|---|
| DC-10 rudder | 41 kg | 30 kg | 40% | 26% |
| 737 tailplane | 119 kg | 93 kg | 30% | 22% |

These come from NASA reports of [1978](https://ntrs.nasa.gov/citations/19780019240) and [1984](https://ntrs.nasa.gov/citations/19830003878). Across six parts, about 86% of the promise arrived.

Whole aircraft are less encouraging, according to search summaries. Bombardier aimed the carbon Learjet 85 at the *same* weight as aluminium. Mitsubishi dropped a carbon wing because it saved nothing at that size. The composite Seastar is listed 12% heavier than our metal-based formula predicts. Against that, Sikorsky's S-75 helicopter airframe saved a reported 23%.

Printed parts save large shares of small weights: Airbus door shafts are reported 45% lighter, about 4 kg for a set of 16.

## How the method did

| Check | Ours | Published |
|---|---|---|
| PBY-5A hull rivets | 16 kg | 26 kg |
| L-1011 fin fasteners | 20 kg | 16 kg |
| Eclipse weld saving | 13 kg | 23 kg |
| Six NASA parts, average saving | 22% | 25% |
| S-75 airframe saving | 12% | 23% |

Only the last was fixed before looking it up, though I half remembered that programme's goal, so no check was truly blind. **It missed by half.** We then widened the upper range and left the method alone. Applying NASA's average to hull, wing, booms and tail gives 874 kg instead.

## Penalties

- **Corrosion:** carbon eats bare aluminium in salt water. It needs glass layers and titanium bolts. We added 3% for protection.
- **Inspection and repair:** carbon needs ultrasound and a clean, dry shop.
- **Approval:** a new printed alloy may cost 2 to 10 million USD. Shared public data makes carbon cheaper to approve.
- **Welds:** the seam keeps about 75% of sheet strength (estimate) and needs corrosion protection.

**Aluminium is the serious rival.** Newer alloys and welded seams could save about 190 kg (0 to 300), with easier repair.

## Prediction and cheapest test

Weigh a flat 1 m² sheet of 1.2 mm 2024-T3 aluminium, about 3.3 kg. Cut it into four, rejoin it with straps, and weigh it again. We predict **1.3 kg more when riveted (0.8 to 2.1)** and 0.6 kg when glued and riveted (0.4 to 1.0). A result outside those ranges proves the joint model wrong. Materials should cost under 300 USD (estimate). Then pull 100 mm strips in a laboratory: each joint must hold 60% of the sheet's strength.

## Rejected, and what would change our minds

| Option | Reconsider if |
|---|---|
| Printed metal skins | 0.6 mm walls keep 90% of thick-wall strength |
| Large plastic prints as structure | Layers hold ten times more, and heat resistance improves |
| Glue-only main joints | An inspection can measure bond strength |

## For the integrator

- Multiply a group *after* resizing it. Do not add another material saving.
- Some of the saving may only correct the weight formula.
- Materials alone do not close the 1,300 kg gap in the proven or improved case.

## Not verified

Aluminium strengths are recalled handbook values. Prices, role shares and most design strengths are estimates. Several sources were read only as search summaries, and the table marks them. Two printing patents reported in [decisions](../../decisions.md) remain unread, so people should choose the splits and use a simple pinned cradle. This needs a patent lawyer's check.
