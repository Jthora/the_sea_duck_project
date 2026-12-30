# A lighter, slicker aircraft: what to do now

*Research report. Started 2026-12-29 18:21 CST, finished 2026-12-29 18:27 CST. Later corrections are in [decisions](../../decisions.md).*

**Redraw the aircraft with a hull 2.1 m wide instead of 3.4 m, strip the hold bare, and promise 500 kg of cargo over 200 nautical miles (nm).** With technology already flying, it should weigh about 6,200 kg empty instead of 7,220 kg. It keeps the twin engines, twin booms, high wing, boat hull and rear opening.

No design passes every check yet. Everything here is calculated, and no person has checked it.

![The concept and the new, much narrower aircraft](old-and-new-shape.png)

## What it weighs and carries

Takeoff weight is 8,618 kg. Fuel covers 10% extra distance, 100 nm to another airport and 45 minutes of holding.

| | Concept | **PROVEN: flying today** | IMPROVED: by 2032 | RADICAL: breakthrough |
|---|---|---|---|---|
| Empty, kg | 7,220 | **6,200** | 5,830 | 5,510 |
| Likely range, kg | 6,230 to 8,230 | 5,550 to 6,850 | 5,180 to 6,480 | 4,860 to 6,160 |
| Drag area, m² | 3.2 | **2.6** | 2.45 | 2.2 |
| Cargo over 200 nm, kg | 197 | **1,326** | 1,712 | 2,065 |
| Cargo over 300 nm, kg | none | **1,114** | 1,506 | 1,867 |
| Cargo over 600 nm, kg | none | **490** | 897 | 1,284 |
| Chance of 500 kg over 200 nm | | **81%** | 84% | 85% |
| Chance of 1,000 kg over 300 nm | | **50%** | 71% | 81% |
| Chance of 1,000 kg over 600 nm | | **13%** | 35% | 60% |

Drag area is the size of a flat plate with the same drag. IMPROVED and RADICAL assume that their technology arrives and delivers 70% of its promise (estimate). The chances are the [skeptic's](8-skeptic.md) judgement and leave out funding and approval.

Even at 6,850 kg empty, PROVEN carries 676 kg over 200 nm. On a 30 °C day it must take off 120 to 410 kg lighter to climb on one engine. It then carries 728 to 998 kg over 300 nm, short of the target.

```bash
cd analysis/AP-010_light-airframe/skeptic
python3 -c "import recheck as r; print([round(r.cargo(6200, 2.6, nm)) for nm in (200, 300, 600)])"
```

## Changes to make now, best value first

Effort is our estimate, from 1 (a decision) to 5 (a new material needing approval). Each row is what we would lose by undoing that change alone, so the rows do not add up. All are already inside the 6,200 kg. Range is for 1,000 kg of cargo, now about 355 nm.

| Change | Cargo gained, 200 nm | Range gained | Effort | kg per point |
|---|---|---|---|---|
| Slim hull with a low rear deck | 580 kg | 265 nm | 3 | 193 |
| Bare hold | 174 kg | 83 nm | 1 | 174 |
| Heat only the cockpit, no approval to fly in ice | 131 kg | 62 nm | 1 | 131 |
| Carbon wing, booms, tail and floor (least certain) | 438 kg | 207 nm | 5 | 88 |
| 2.69 m five-blade propellers | 66 kg | 32 nm | 1 | 66 |
| Struts, 25 m span, smaller tail | 80 kg | 38 nm | 2 | 40 |
| Anchor gear as a kit | 26 kg | 12 nm | 1 | 26 |
| Seals, fillets, slim cowls | none | 10 nm | 2 | 0 |

Do the last one anyway: it lifts one-engine climb from 1.5% to the required 2.0%.

## What the show-like shape costs

| Feature | Cargo lost over 200 nm |
|---|---|
| Hull as wide as the concept's | 580 kg |
| Twin booms and rear opening, against one body with a side door | 450 kg |
| Rear opening alone | 150 kg |
| Twin booms alone | 90 to 300 kg |
| Wide military pallet | 370 kg |

Keep the booms and opening until experiment 1 is done, and draw the single body as a full rival.

## Stop pursuing, for the first aircraft

- 1,000 kg over 600 nm. That needs 5,690 kg empty.
- Printed metal skins (about 660 kg heavier), carbon hull bottoms, the military pallet and the built-in ramp.
- Winglets, hydrofoils, box wings, electric fans, air jets and smaller engines.

The member reports say what would reopen each one.

## Answering the skeptic

| Fault | Answer |
|---|---|
| Hot-day climb | **Accepted.** Use a weight limit. The suggested 3.0 m propellers reach only 1.6% if heat takes 5% of the power, and the certified one we weighed stops at 2.70 m |
| 300 kg of missing parts, 10% growth, 2.6 m² of drag, middle values | **Accepted.** All are in the table above |
| "+65 kg" hid two large errors; ice savings were "given up" | **Fixed** in [report 7](7-integration.md) |
| Balance with 1,000 kg | **Problem accepted, cure rejected.** See below |
| Pool test wrong by 10 mm | **Fixed.** Member 1's separate figure, 21 mm at 8.6 kg, agrees with the corrected 18 mm |
| Loading afloat | **Accepted.** Limit the deck edge to 500 kg |
| Spray, bouncing, flutter, hot takeoff, cost | **Accepted and still open** |

**A new problem came out of this.** Most of the missing parts sit at the back. Placing them moves the empty balance point to 25.6% of wing depth by one list of part positions and 31.8% by the other. The limit is 27%. At 8,400 kg the rear opening also drops to 0.23 to 0.26 m above water, against 0.30 m wanted.

The skeptic's cure, moving the wing 5 cm forward, makes this worse. Moving it about 0.3 m back helps the balance but sinks the rear further, to about 0.2 m. **So draw and place those parts first, then raise the deck about 0.1 m (estimate) and slide the wing.** Until then, mark the floor so that 1,000 kg sits no more than 0.8 m ahead of its best place.

## Next decisions for the owner

1. **Mission:** promise 500 kg over 200 nm, aim for 1,000 kg over 300 nm, and leave 600 nm for a later aircraft?
2. **Give up** the military pallet, heated hold and flight in ice?
3. **Size:** stay at 8,618 kg, or shrink? The promise alone needs about 7,170 kg.
4. **Draw the single-body rival** alongside?

## First five physical experiments

These are optional, and no digital work waits for them. Costs and times are estimates. Experiments 2, 3 and 5 share one printed 1:10 hull, 1.33 m long, whose bottom unbolts so that others can be fitted. Experiment 4 calibrates its pressure and strain sensors.

| # | Experiment | Prediction, written 2026-12-29 | Equipment | Cost, time | Change course if |
|---|---|---|---|---|---|
| 1 | Mark out both cargo doors and load three pallets and long boxes | Boxes 0.6 m wide and 3.6 m long pass the 1.8 m side door | Tape, timber, cardboard | $0 to 50, 1 day | They pass and no real cargo is longer: the rear opening loses its case |
| 2 | Float the hull with side floats, 7.41 kg, balanced 0.746 m from the nose. Then lighten it to 6.30 kg, balanced at 0.751 m, and put weight on the deck 1.265 m from the nose | 3.6° tail-down (3.3 to 3.9); bare deck 24 mm above water (21 to 27). With 0.5 kg on the deck: 17 mm (15 to 20). With 1.0 kg: 7 mm (4 to 9) | Printed hull, scale, level, ruler, pool | $100 to 200, 2 to 3 weeks | Outside the range: our floating sums are wrong. Under 15 mm in the first test: redraw the rear |
| 3 | Tow it at 4.1 m/s, then fit a bottom 20% wider. Film the spray | 17 N (15 to 20); the wider bottom drags 5% less (0 to 10%) | Load cell, logger, tilt sensor, winch or boat | $80 to 250, 3 to 5 weeks | Over 22 N: spare takeoff thrust falls to about 12%. Spray in the propeller circles: redraw the bow |
| 4 | Press water at 1.65 bar on a clamped 150 x 500 mm sheet of 1.8 mm 2024-T3 aluminium | Bulges 2.4 mm (2.2 to 3.2), springs back within 0.1 mm | Steel tray, dial gauge, sensors, shield | $150 to 400, 2 to 3 weeks | A lasting bulge over 0.5 mm: a heavier bottom |
| 5 | Pull the flooded slim and concept hulls deep under water at 2.6 m/s | Slim hull has 0.59 times the drag (0.50 to 0.70), about 26 N against 44 N | Second printed hull, line, luggage scale, deep pool | $60 to 150, 2 weeks | Above 0.75: our hull drag saving fails |

A model cannot show that the full aircraft is safe. Small hulls have extra skin friction, so experiment 3 may read about 1 N high (estimate).

The balance, pool and towing figures were rerun with AP-010's code. Those short scripts still need saving in the project.

## Exact edits we recommend

None has been made.

| File | Edit |
|---|---|
| `models/concept/concept.py` | Keep the wide hull as an option, for pictures and experiment 5. Add the slim hull with the values in [AP-010](../../../analysis/AP-010_light-airframe/README.md#changes-we-recommend): `SPAN = 25.0`, `STEP_X = 0.3206`, `BOOM_Y = 0.1420`, `PROP_D = 0.1076`, `BLADES = 5` and the rest. Label `WING_X = 0.3058` and the deck height provisional. Make nacelles, booms and fins follow the wing. Draw struts, wheel legs 3.6 m apart, the rear door and its cover |
| `requirements/1-project-goals.sdoc` | GOAL-4: "shall carry 500 kg over 200 nm with full reserves, even at the heavy end of its weight estimate. The target is 1,000 kg over 300 nm." Basis: the owner's decision and its date |
| `requirements/2-aircraft-requirements.sdoc` | AC-1: plan with 10% growth. AC-4: also at 30 °C, by a weight limit if needed. AC-14: replace the reason with "Water may enter through the rear opening." Add AC-15, load is three Euro pallets; AC-16, rear opening 0.30 m above still water at full weight; AC-17, main wheels 3.6 m apart or proof against tipping; AC-18, 500 kg at most on the deck edge afloat; AC-19, marked load positions |
| `docs/decisions.md` | Open: replace the mission row with the four decisions above. Working assumptions: empty weight 6,200 kg; drag area 3.2 m² for the concept and 2.6 m² for the new shape; cargo as in the table above. Corrections: concept drag 2.1 to 3.2 m²; struts save between nothing and 220 kg, not a firm 240; wheels need 3.6 m, not 3.1; PROVEN is 6,200 kg, not 5,897; the pool-test deck is 24 mm, not 34 |
| `docs/problems.md` | P1: 6,200 kg now; 6,310 is enough for 300 nm and 5,690 for 600 nm. P2: slim hull drawn; tow it. P3: about 4° and 0.23 to 0.26 m above water; raise the deck. P7: add the missing rear parts. P9: least spare thrust is 18 to 35%, and 13% at 30 °C. Add P11, wheels too close together: legs that swing out; draw and weigh them |
| `docs/plan.md` | Step 2: reopen for the slim hull. Step 3: predict a small twin's itemised weights unseen, within 4% of takeoff weight. Step 4: add tank data for narrow hulls. Step 5: draw legs, door and cover. Step 6: repeat balance and floating with those parts. Step 7: flutter with carbon booms |

The new rear end and the wheel legs need a patent lawyer's check.
