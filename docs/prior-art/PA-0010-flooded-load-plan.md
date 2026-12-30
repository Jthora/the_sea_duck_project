# Cargo load plan that places buoyant packing so that a flooded aircraft still floats

| | |
|---|---|
| Disclosure number and version | PA-0010, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| Technical field | Cargo aircraft, flying boats, load planning, flotation |
| Classification codes, to be confirmed | B64C 35/00, B64D 9/00, B63B 43/00, B65D 81/00 |
| Search words | load plan, weight and balance, damaged stability, permeability, floodable volume, foam block, dunnage, packing, buoyancy, inner door |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

## 1. Summary

A loading program for a floating aircraft checks every load plan twice: once for flight, and once for floating after damage. Each cargo item carries a number for how much water it lets in. If a flooded case fails, the program says where to strap closed-cell foam blocks, which also stop cargo from sliding. The result is a one-page picture for the loaders and a list for the crew.

## 2. The problem

Ordinary aircraft load plans check weight and balance. Moving cargo a metre can decide whether the hull stays afloat after a leak, yet the plan does not show it. In our sum, one full-weight plan has no resting position at all once the stern floods.

## 3. What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| [Ship loading computers](https://herbert-abs.com/cargomax-for-naval-combatants) | Stability after damage for each loading | Places removable buoyant packing, together with flight balance |
| Air bags and foam in aircraft bodies, from about 1930 | Extra flotation | Fixed or stowed equipment, not chosen for each load |
| [US rule 23.2310](https://www.ecfr.gov/current/title-14/section-23.2310) | Seaplanes need 80% spare buoyancy and must stay afloat after flooding | A rule, not a loading method |

## 4. Drawings

![Two side views of an aircraft with its stern flooded, first without and then with foam blocks](PA-0010-fig1.svg)

![Section through the stern with foam blocks on both sides, and one block with straps](PA-0010-fig2.svg)

| Number | Part | Material | Job |
|---|---|---|---|
| 12 | Watertight wall and inner door | | Separates hold and stern |
| 14 | Cargo | | |
| 16 | Stern compartment | | Assumed flooded in this case |
| 18 | Foam blocks | Closed-cell foam, 25 to 60 kg/m³ | Buoyancy and packing |
| 20 | Rear edge of the hold floor | | Its height above water is the pass mark |
| 22 | Straps and floor rings | Polyester, corrosion-resistant metal | Hold blocks down against buoyancy |
| 24 | Clear passage | | Escape and loading |
| 26 | Block code | | Matches the loading picture |
| 28 | Wipe-clean skin | Coated fabric or thick plastic film | Keeps out fuel, salt and wear |

## 5. How it is built and how it works

**Floodable share.** Each item has a number from 0 to 1: the part of its outside volume that water can fill. To measure it, weigh the item, sink it for ten minutes, lift it out and weigh it again before it drains. The share is the added weight ÷ (water density × outside volume). An open metal frame is near 0.95. A full sealed water can is near zero, but it adds almost no net lift, because it weighs about as much as the water it displaces. Unknown items count as 1.0.

**Blocks.** Foam is cut into blocks of 20 to 120 litres, sealed in a skin and marked with a size letter and number. Hand slots pass right through and drain. Every block is strapped to rings at the floor or frames. Each strap set is sized for the full upward pull, about 995 kg for each cubic metre of 30 kg/m³ foam, and separately for landing loads. Blocks stand 20 to 50 mm clear of the lowest point so that bilge water reaches the pump.

**The sum.** The program holds the hull as a table of cross-sections, with the walls marked.

1. Place the cargo and check weight and flight balance.
2. For each damage case, remove the buoyancy of the flooded space. Add back the closed part of any cargo there, (1 − floodable share) × outside volume, and the foam.
3. Find the sinking, pitch and roll at which weight and buoyancy balance.
4. Measure the height above water of the inner-door edge, each exit and each vent, and the resistance to rolling over.
5. Compare with the pass marks. If a case fails, try moving cargo within the flight limits.
6. If it still fails, add blocks one at a time. Try each free place, keep the one that raises the worst edge most, and reject any place that blocks the passage, an exit or a drain.
7. Repeat from step 1, because blocks have weight. Remove cargo if the weight limit is passed.

**Cases.** The hold and the bottom beneath it; every single compartment; every neighbouring pair; the stern with its door open; and each wing float lost. Hold blocks cannot replace a lost float. In that case the program lists what to move toward the remaining float and says plainly if the result fails.

**Output.** One picture shows cargo, block codes, strap rings, the passage and the worst water line. A second list gives the order for throwing cargo overboard, worked out by the same sum. A loader scans or ticks every block before the door closes.

**What could go wrong.** Loose blocks could trap people, so an unstrapped block fails the check. Damaged foam soaks up water, so blocks are weighed yearly and rejected after a 5% gain. Foam used in an aircraft also needs to meet fire rules.

## 6. Sizes and settings

| Quantity | Unit | From | To | Preferred | Example | Basis |
|---|---|---|---|---|---|---|
| Foam density | kg/m³ | 15 | 120 | 25 to 60 | 30 | Common foam range, estimate |
| Block volume | litres | 10 | 300 | 20 to 120 | 118 | One-person handling, estimate |
| Total foam | m³ | 0.1 | 6 | 0.5 to 3 | 2.0 | Calculated below |
| Floodable share | fraction | 0 | 1 | measured | by item | Definition |
| Least height of inner-door edge | mm | 50 | 600 | 150 to 300 | 150 | Estimate |
| Passage width | m | 0.4 | 1.2 | 0.5 to 0.8 | 0.62 | Estimate |
| Spare buoyancy, whole aircraft | % | 80 | 700 | above 80 | see below | US rule |

## 7. Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Block | Inflatable bag | Count only the volume left after one bag fails |
| Block | Empty sealed water cans returning from a delivery | Caps checked; 20-litre cans netted in groups |
| Block | Hollow blow-moulded or printed plastic box | Inner walls limit loss after a puncture |
| Block | Lattice print with a sealed skin | Made at the island base; dunk test before use |
| Block | Seat cushion or stretcher base that also floats | It stays strapped until released by hand |
| Position | Below the deck, along the sides or against the roof | Low and outboard for roll; roof for an inverted case |
| Position | Fixed in the stern for every flight | The plan then chooses only cargo positions |
| Program | Printed card for ten standard loads | Uses the worst floodable share |
| Program | Search that orders all cargo and blocks together | Same pass marks |
| Program | Live version using water sensors | After damage, it shows what to move first |
| Restraint | Net, tray, tongue-and-groove edges or locking pins | Each is checked for upward pull |
| Vehicle | Ferry, landing craft or floating clinic | New hull table |

**Combinations that suit each other.** Blocks at both sides of the stern give buoyancy where it is missing and leave a passage for stretchers. Returning empty cans need no storage because they arrive as cargo.

## 8. Worked examples

The hull is 13.35 m long and 2.08 m wide. Weight is 8,618 kg in every case. The wall between hold and stern is 8.95 m from the nose, and the hold floor is 1.35 m above the keel. The stern behind the wall holds 14.6 m³ and is treated as one flooded space. Water is calm and salt.

**Example 1 [calculated]. Stern flooded.**

| Plan | Cargo and its centre | Foam in the stern | Tail-down angle | Hold floor edge |
|---|---|---|---|---|
| A | 1,000 kg, 7.0 m from the nose | none | no resting position found | fails |
| B | 1,000 kg, 6.0 m | none | 18.5° | 0.38 m under water |
| C | 940 kg, 7.0 m | 2.0 m³, 60 kg | 7.7° | 0.17 m above water |
| D | 940 kg, 6.0 m | 2.0 m³, 60 kg | 7.1° | 0.19 m above water |

Plans C and D pass a 150 mm mark in still water. They cost 60 kg of cargo. The foam forms two strips, each 3.4 m long, 0.49 m wide and 0.60 m high: 2 × 3.4 × 0.49 × 0.60 = 2.0 m³. Seventeen blocks of 118 litres make 2.0 m³. Moving 1,000 kg forward by 1 m shifts the balance point 1,000 ÷ 8,618 = 0.116 m, about 4% of a 2.66 m wing chord, so the flight check is run again. In plan D the open rear sill is still 0.26 m under water, so the inner door is what keeps the hold dry.

**Example 2 [calculated]. Hold and bottom flooded, stern dry.** Water settles 0.16 to 0.24 m below the hold floor. Cargo above the floor stays dry, so foam there changes nothing. The program therefore leaves the hold free.

**Example 3 [not yet tried]. A wall across the stern.** The sum with the stern divided 11.2 m from the nose, and either half flooded, leaves the hold floor 0.33 m above water with no foam. A permanent wall may be better than blocks where the ramp layout allows one.

## 9. Test results

No tests have been done. The first would compare the program with a hand sum for a flooded box, then flood a loaded 1:10 hull.

## 10. Summary statements

1. A method of loading an aircraft that can float may comprise recording a floodable share for cargo items, calculating a floating position with at least one compartment flooded, and choosing positions for removable buoyant blocks until a chosen edge stays above water.
2. In statement 1, the blocks may also restrain the cargo and be strapped against their own buoyancy.
3. In statement 1 or 2, the method may recalculate flight weight and balance after each block is added.
4. In any earlier statement, block positions that obstruct a passage, exit or drain may be rejected.
5. In any earlier statement, blocks may lie on both sides of a stern compartment behind a watertight inner door.
6. A loading picture may show cargo, coded blocks, strap points and the calculated water line after flooding.

## 11. Use of AI

AI tools searched, calculated, drew and drafted this text. A person has not yet checked it.

## 12. Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
