# Five complete Sea Ducks, each built around its energy system

*Research report. Last edited 2026-12-29 15:39 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. Screening work, not design approval. Files 1-6 in this folder supply most inputs. "R1" to "R7" are the [future-energy](../future-energy/) reports.

**Labels.** [measured], [claim] (company or press), [model] (someone's calculation), [target], [est] (my arithmetic), [N] (search excerpt only). **Unless marked otherwise, every number in this file is [est]** from the small model in section 9.
**Terms.** *Shaft* power is what reaches the propeller. *LH2* is liquid hydrogen. *Vessel fraction* is hydrogen weight ÷ (hydrogen + bare tank). *Complete fraction* also counts valves, mounts and pod. *Chord* is the wing's front-to-back width.

## 1. Short answer

1. **One airframe can plausibly become four of the five.** The key is one strong "energy socket" above the wing. It can take a generator pod, a gas pod or a liquid-hydrogen pod. The fifth needs a bigger pod and new motors.
2. **The certified turboprop still wins on cargo.** At 300 nm it carries about 1,900 kg with today's parts. The hydrogen version carries about 1,210 kg and the battery version cannot go.
3. **Hydrogen for the trip with kerosene reserves is the strongest new-energy concept.** On paper it closes at 300 nm with a tank as good as the Space Shuttle's. What is missing is an engine approved for both fuels, a crash-proof pod and a fuel supply.
4. **The best hybrid is mostly a shaft, not a battery.** Joining the two engines and resting one saves about 12% of trip fuel for 120 kg. Adding a 300 kW boost costs another 250-450 kg of cargo.
5. **Battery hops work only near 50-70 nm with 1,000 kg,** and only with 2032-class packs. The cause is empty weight.
6. **A fuel cell does not beat a hydrogen turbine on range.** With the same tank and a 1.0 kW/kg cell it flies about 14% less far. Its real prize is using about 45% less hydrogen on the same trip, which matters most on an island.
7. **Five extra points of empty weight hurt every concept** more than most energy choices help. Build the weight estimate first.

## 2. Two sets of inputs

**Two project rulings are applied.** [Decisions](../../decisions.md) now says not to use NACA's narrow-hull drag for our wide cargo hull. So I count retracting floats and a longer wing, but **no hull drag saving**. R3's 31% fuel cut is not used. [Decisions](../../decisions.md) also sets a growth target of 7,938 kg; all tables below use the full 8,618 kg, so they have **no growth margin**.

| Input | Today, demonstrated | Good 2032 |
|---|---|---|
| Airframe without propulsion | 4,720 kg (calculator trend plus 30 kg for floats) | 4,548 kg (3 points lighter, then +86 kg for a 27 m wing). **Optimistic** |
| Lift-to-drag at 130 / 160 kt | 13.5 / 11.7 | 15.3 / 12.6 |
| Turboprop pair | 442 kg, 0.58 lb/hp/hr in cruise | 580 kg, 18% less fuel [claim, R3] |
| Battery pack | 176 Wh/kg; boost pack 1.0 kW/kg [claim] | 300 Wh/kg; 2.0 kW/kg |
| Motor with inverter | 3.4 kW/kg [claim, R2] | 5 kW/kg |
| Liquid tank, bare vessel | 26%: the Shuttle's [103 kg tank](https://iopscience.iop.org/article/10.1088/1757-899X/101/1/012086/pdf) holding 42 kg [measured], made 15% heavier for crash loads [est] | 45%; the bold concept uses 55% |
| Gas tank | 5.4% [model, R1] | 10% |
| Fuel-cell system with cooling | 0.6 kW/kg | 1.0 kW/kg; 47% efficient to electricity |

**Reserves everywhere, unless stated:** 10% extra distance, a 100 nm alternate and 45 minutes of holding. All legs fly at 130 kt into a 10 kt headwind.

**Airframe, 4,720 kg, split by judgement:** wing 880, hull 1,150, booms and tail 560, retracting floats 150, landing gear 420, ramp and cargo floor 300, nacelles 200, controls and hydraulics 220, electrics and avionics 360, furnishing, paint and marine gear 380, margin 100. **The total comes from the trend line; the split does not prove it.**

## 3. How the options help and harm each other

| Pair | Effect | Why |
|---|---|---|
| Hydrogen trip + kerosene reserve | **Strong help** | Reserve energy is lighter as kerosene until the complete tank passes 36% (file 1) |
| Wing pod + generator, gas or LH2 | **Strong help** | One set of strong points serves three fuels. Leaks rise away from people |
| Light motor + empty turbine space | **Help** | A motor is much shorter than a turboprop. The freed nacelle holds about 400 kg of battery beside the motor, so cables halve |
| Shaft link + one motor | **Help** | One 300 kW motor on the shaft boosts both propellers. Two separate motors would weigh twice as much and still need cables between them |
| Shaft link + small battery | **Help** | If the working engine quits while the other rests, 300 kW slows the descent to about 400 ft a minute during the restart |
| LH2 cold + motors | **Help, bold concept only** | About 70 kW of cold covers motor and inverter heat (file 2). It cannot cool the fuel cell |
| Fuel cell + hull water + boiled water | **Help** | Takeoff heat goes to the sea and to about 43 kg of fresh water. The radiator is sized for cruise |
| Large slow propellers + any energy | **Help** | 3.3 m instead of 2.6 m adds about 4 kN at the hardest moment, like 300 kW of boost |
| Ramp and rails + energy modules | **Help and harm** | Trades cargo for range trip by trip, but puts batteries near cargo. Needs a sealed, vented bay |
| Low-drag planing-tail hull + rear ramp | **Harm** | The hull ends in a point; a ramp needs width |
| Wing pod + roll stability | **Harm, manageable** | Today's 1,018 kg pod raises the balance point 0.23 m. The floats need about 15% more righting effort |
| Wing pod + crash rules | **Harm** | See section 6: the mounts must hold about 180 kN |
| Boost pack + engine-out climb | **Little help** | A 2% climb from 400 to 1,500 ft takes about 7 minutes. A two-minute, 11 kWh pack is empty long before |
| Booms as floats + our layout | **Weak help** | See below |
| Long wing + docks and booms | **Harm** | 27 m span needs more room and a fresh flutter check |

**Correction to file 1, section 5.** It counts on half-submerged booms for everyday roll stability. Our booms grow from the nacelles, whose undersides sit about 2.05 m above the keel ([dimensions](../sea-duck-dimensions.md), section 3). That is about 1.35 m above the water. The aircraft must lean **about 21 degrees before a boom gets wet,** or 28 degrees once the wing is raised as planned. So booms help against capsize and flooding. **Tip floats still do the daily work.**

## 4. The five concepts side by side

### 4.1 Weights at 8,618 kg with 1,000 kg of cargo (kg)

| | A today | A 2032 | B today | B 2032 | C today | C 2032 | D today | D 2032 | E 2032 |
|---|---|---|---|---|---|---|---|---|---|
| Airframe | 4,720 | 4,548 | 4,720 | 4,548 | 4,720 | 4,548 | 4,720 | 4,548 | 4,548 |
| Engines or motors | 442 | 580 | 530 | 640 | 412 | 280 | 442 | 580 | 280 |
| Propellers, engine and fuel systems | 435 | 435 | 435 | 435 | 250 | 250 | 505 | 505 | 250 |
| Shaft, cables, generator or fuel cell | 0 | 0 | 165 | 150 | 460 | 390 | 0 | 0 | 950 |
| Battery | 0 | 0 | 315 | 160 | 1,167 | 1,612 | 0 | 0 | 350 |
| Pod, tanks, fittings, mounts | 0 | 0 | 0 | 0 | 60 | 60 | 808 | 467 | 598 |
| Kerosene | 1,821 | 1,855 | 1,253 | 1,485 | 349 | 278 | 733 | 1,108 | 0 |
| Hydrogen | 0 | 0 | 0 | 0 | 0 | 0 | 210 | 210 | 442 |
| Crew | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| Cargo | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |
| **Total** | **8,618** | **8,618** | **8,618** | **8,618** | **8,618** | **8,618** | **8,618** | **8,618** | **8,618** |

### 4.2 Range after full reserves (nm)

| Concept | Today, 500 / 1,000 kg | Good 2032, 500 / 1,000 kg | 2032, 1,000 kg, **empty weight 5 points worse** | Same, plus 12% more drag |
|---|---|---|---|---|
| **A. Certified turboprop** | 1,140 / **830** | 1,570 / 1,170 | 835 | 760 |
| **B. Linked twin hybrid** | 945 / **600** | 1,535 / 1,070 | 680 | 605 |
| **C. Island Hopper**, battery trip | 33 / 21 | 92 / **68** | 48 | 41 |
| **D. Cold Pod**, hydrogen trip only | 265 / **265** | 375 / **375** | 375 | 350 |
| D, burning spare kerosene too | 730 / 465 | 1,300 / 950 | 650 | not run |
| **E. Water Maker**, all hydrogen | none / none | 1,855 / **1,145** | 505 | 440 |

C uses the generator reserve with a 100 nm alternate. D's hydrogen range is set by its fixed 210 kg tank, not by cargo. With today's parts and the 5-point penalty, D cannot carry 1,000 kg with that tank.

### 4.3 Most cargo at 8,618 kg (kg)

| | 50 nm | 120 nm | 300 nm | 695 nm | 300 nm, 2032, 5 points and 12% drag worse |
|---|---|---|---|---|---|
| A today / 2032 | 2,344 / 2,477 | 2,219 / 2,381 | **1,900** / 2,138 | 1,225 / 1,614 | 1,658 |
| B today / 2032 | 1,830 / 2,152 | 1,721 / 2,070 | 1,445 / 1,862 | 859 / 1,415 | 1,381 |
| C today / 2032 | none / 1,393 | none / none | none | none | none |
| D today / 2032 (tank sized for each leg) | 1,981 / 2,209 | 1,723 / 2,150 | **1,210 / 1,884** | 108 / 1,405 | 1,433 |
| E 2032 | 1,728 | 1,682 | 1,565 | 1,305 | 1,101 |

These are weight limits; the hold, floor and balance may allow less. E does not close with today's parts, even with 500 kg.

### 4.4 Water takeoff, failure climb and balance

Thrust at 15 m/s with 3.3 m propellers. Water drag at the worst moment is weight ÷ 4 for a good normal hull and weight ÷ 2.9 for NACA's twin-boom hull. I plan on ÷ 3.5.

| Concept | Takeoff shaft power | Thrust margin at ÷4 / ÷3.5 / ÷2.9 | Power left after one failure |
|---|---|---|---|
| A, D | 1,566 kW | 51% / 32% / 10% | 783 kW, one side |
| B | 1,866 kW | 72% / 50% / 25% | 783 kW shared by both sides, plus 300 kW while the pack lasts |
| C, E | 1,400 kW | 39% / 22% / **1%** | C: 700 kW if a propeller fails, about 1,050 kW if one battery string fails |

- **Needed for a 2% climb on one engine:** about 614 kW (today) or 529 kW (2032 wing) at 80 kt. The rule asks Level 4 aircraft for [2% at 400 ft](https://www.law.cornell.edu/cfr/text/14/23.2120). The turboprops pass alone. Boost is not needed for this.
- **No takeoff distance is given.** My simple run model gave 340-540 m, shorter than the 600-1,050 m of real aircraft, so I do not trust it.

| Balance [est, wing placed so the empty aircraft sits at 28% of chord] | Range of positions | Righting needed from floats at 8 degrees |
|---|---|---|
| A | 28-30.5% | up to 9 kN·m |
| B | 28-30% | up to 8.5 |
| C, any mix of packs, pod and cargo | 24.6-28.3% | up to 8.5 |
| D 2032 | 27.8-29.7% | up to 10 |
| E | 27.7-28.9% | up to 9.5 |

All stay inside a normal 18-36% range **because every store sits within 0.6 m of the balance point.** The hull alone is not stable upright, like most flying boats. Floats must supply the righting effort plus margin for wind and waves.

## 5. The concepts

### A. "Workhorse": certified turboprop, clean shape. Near term
- **Layout.** Two turboprops of about 1,050 hp in round cowlings. Six-blade 3.3 m propellers. Kerosene in the wing. Retracting tip floats that become wingtips. Normal stepped hull. Nothing on top of the wing, but the pod points are there.
- **What does two jobs.** The large propellers give both water thrust and the show's look. The round cowlings give space for later coolers or batteries.
- **Takeoff weight for 1,000 kg:** 7,660 kg for 300 nm and 8,370 kg for 695 nm. Only the first is under the 7,938 kg growth target.
- **Failure.** One engine climbs at 2%. The pilot must hold strong yaw, so the fins grow 20-30% as the dimension study asks.
- **Salt water.** Known practice: daily rinse and compressor wash (file 2, section 3). **Supply.** Jet fuel or approved blends of sustainable fuel, anywhere. **Certification.** Ordinary Part 23 with a new hull. In Europe the newest engines are approved for single-engine aircraft only (R3), so older PT6A types stay the fallback.
- **Prove first.** Part-by-part empty weight, then hull water drag. *Kill sign:* the estimate exceeds 68% empty.

### B. "Linked Twin": two engines, one shaft, one boost motor. Hybrid
- **Layout.** A cross-shaft runs through the wing's front edge between the two gearboxes, with a clutch and a weak link at each end. **One** 300 kW motor-generator sits on it at the centre. The battery is in the wing root, on the balance point.
- **What does several jobs.** The shaft keeps both propellers turning after a failure and lets one engine rest (possible at 130 kt, where one engine can give all 528 kW; not at 160). The motor boosts takeoff, starts engines, taxis quietly and backs away from docks.
- **Is it worth it?** Same 1,000 kg of cargo, today's parts:

| | Takeoff weight, 300 nm | Trip fuel, 300 nm | Trip fuel, 695 nm |
|---|---|---|---|
| A, no link | 7,656 kg | 544 kg | 1,194 kg |
| **Shaft link only (+120 kg)** | 7,662 kg | **478 kg (-12%)** | **1,037 kg (-13%)** |
| Full B (+568 kg) | 8,141 kg | 498 kg (-8%) | 1,079 kg (-10%) |

- **So build the shaft first.** The boost pays only if short water runs earn money. I also tested an all-electric link with two motor-generators: 696 kg extra and only 5% less fuel at 300 nm. NASA reports that GE [ground-tested power transfer between motors](https://ntrs.nasa.gov/api/citations/20250008745/downloads/NASA%20EPFD%20Executive%20Summary%20V2.pdf) [measured, ground], so it is real, just heavy for us. A NASA model of a hybrid Dash 8-400 found that today's technology [does not compete with the normal aircraft](https://ntrs.nasa.gov/api/citations/20240014710/downloads/Parallel%20Hybrid%20paper%20for%20SciTech%2025_rev_2.pdf) on fuel per unit of payload [model].
- **Weakest number.** The 12% assumes 15% of full-power fuel is burned just to keep a turbine running. At 5% the saving falls to about 3%; at 25% it rises to about 21%.
- **Failure cases.** A jammed shaft must not stop both propellers. An engine that will not restart ends the flight on one engine, which is allowed for.
- **Salt water.** The shaft tunnel is dry and drained. High-voltage parts sit high in the wing. **Certification.** Hard but familiar: joined shafts flew on the Breguet 941 (file 2, section 8). Resting an engine over water needs special agreement.
- **Prove first.** Real part-load fuel curves from an engine maker. *Kill sign:* one engine at 90% is not at least 8% better than two at 45%.

### C. "Island Hopper": battery trips, generator reserve. Electric
- **Layout.** Two 700 kW motors with doubled windings turn slow 3.3 m propellers. About 400 kg of battery sits behind each motor, in space the turbine left. The rest, about 800 kg, is in three or four modules on rails near the balance point, behind a sealed wall. The turbine generator and its kerosene are in the **wing pod**, so heat, noise and fuel stay outside.
- **What does several jobs.** The ramp loads energy or cargo. The pod carries reserves on bad-weather days and comes off on short clear days. Packs power a clinic between flights.
- **Range with 1,000 kg and a 50 nm alternate:** about 72 nm in 2032 and 24 nm with today's packs. Without the generator pod, in clear daylight with a 30-minute reserve: 59 nm in 2032 and none today.
- **What must be true.** For 50 nm with 1,000 kg the pack must reach **about 217 Wh/kg**, or 291 if empty weight is 5 points worse. For 120 nm it needs about 480. File 3 needs only 245-265 for 120 nm because it assumes a 50% empty airframe. Mine is about 60%.
- **A useful variant.** A lagoon version **without wheels** saves about 300 kg. That turns into battery and adds about 14 nm. It gives up runways and needs a shore cradle.
- **Failure.** A dead string leaves about three-quarters of the power. A dead generator leaves only the battery, so the crew must keep enough charge to land. A battery fire is the worst case: vent overboard, land at once. Water is always close.
- **Salt water.** Every module isolates itself. Plugs stay dead until locked and tested. **Supply.** A 50 nm hop uses about 245 kWh, or a 15-minute charge at 1 MW. A sheltered barge or pier works; mid-ocean does not.
- **Certification.** Hard: motors, packs and a new rule for the generator reserve. **Prove first.** 217 Wh/kg in a *weighed* pack that passes fire tests, and a regulator's written view on the generator. *Kill sign:* either fails by the end of 2028.

### D. "Cold Pod": hydrogen for the trip, kerosene for the reserve. Hydrogen
- **Layout.** Concept A with engines that burn either fuel. A pod above the wing holds **five Shuttle-size tanks of 42 kg each**. Using that size means the measured tank weight applies directly, and one lost vacuum costs a fifth of the fuel, not all of it.
- **What does several jobs.** The pod shell carries its own air loads and adds high buoyancy in a capsize. Exhaust heat warms the fuel and saves about 5%. Kerosene is reserve, backup and delivery-flight fuel.
- **Steps.** (1) **Gas pod** for short hops, using hydrogen made on the island. With today's 5.4% tanks and a 50 nm alternate it carries about 1,030 kg for 60 nm but only 260 kg for 120 nm. With 10% tanks: 1,840 and 1,520 kg. (2) **Liquid pod** for 300 nm.
- **Complete tank fraction:** 21% today (210 kg in a 1,018 kg pod) and 31% in 2032 (677 kg pod). **What happens without a tank breakthrough?** A 2032 airframe with today's Shuttle-class vessel still carries 1,575 kg for 300 nm and 1,145 kg for 524 nm (Salinas to San Cristóbal). **A better airframe and engine are worth as much as a much better tank.** *How fragile today?* With 5 points more empty weight and 12% more drag, today's 1,210 kg at 300 nm falls to about 750.
- **Failure.** Hydrogen system fails: switch to kerosene. Engine fails: as concept A. Vacuum lost: vent upward from one tank. Pod breaks loose in a crash: the worst case, section 6. The flight plan must work if hydrogen is lost at the midpoint.
- **Salt water.** Sealed metal vacuum shells suit salt. Ice forms on cold joints, so keep them in dry gas. **Supply.** A 300 nm trip burns about 166 kg in 2032, or 221 kg with today's parts. That is five to six days of the Denham plant's 35 kg a day (R1), before liquefying. Swap pods, or fill at a ferry pier (file 1, section 6).
- **Certification.** Very hard. No approved engine, tank or fuel system exists. China's megawatt hydrogen turboprop has one reported flight of 16 minutes [claim]; my search found no second.
- **Prove first.** (1) 100 fuel switches on a burner rig. (2) One weighed 42 kg tank after a crash-load test and 100 cold cycles. (3) An uncrewed aircraft. *Kill sign:* the complete pod stays under 18%.

### E. "Water Maker": hydrogen only, fuel cell, 695 nm. Bold
- **The named breakthrough: a leak-tight composite LH2 tank with a 55% vessel fraction, weighed by an outsider.** GTL [says](https://compositesworld.com/news/gtl-validates-lh2-composite-dewar-tanks-for-use-in-aviation) its flight tank holds 19 kg of hydrogen and weighs 15 kg [claim, N]. **A second advance is also needed:** 1.0 kW/kg fuel cells *with* coolers. About 0.6 is today's level.
- **Layout.** Three separate 235 kW fuel-cell strings in the oversized cowlings and wing root, breathing filtered air from high intakes. Two 700 kW motors. A 350 kg power battery for takeoff. A pod of about 11 m³ holds 442 kg of LH2. A 3-5 m² double-skin panel in the hull bottom dumps heat.
- **What does several jobs.** Hydrogen cools the motors on its way to the cells. The cells make about 315 kg of water an hour; catching a tenth gives about 30 litres. The sea and boiled fresh water take the 856 kW of takeoff heat. Cell water refills that tank and feeds the Water Box. At anchor one string can power a camp quietly.
- **How much breakthrough does it need?** Range with 1,000 kg:

| | Bare vessel 26% | 35% | 45% | 55% |
|---|---|---|---|---|
| Fuel cell at 1.0 kW/kg | 495 nm | 705 | 930 | **1,145** |
| Hydrogen turbine, all-hydrogen, same tank | 565 | 810 | 1,080 | 1,335 |

- **Honest reading.** The *turbine* goes further with the same tank, so E is not the range champion. E wins on hydrogen used: about 90 kg against 166 kg for 300 nm, and 200 against 345 for 695 nm. At 1.5 kW/kg E reaches about 1,480 nm.
- **How fragile?** Five points of extra empty weight cut 1,145 nm to 505. The 695 nm leg would then need a 73% vessel, which nobody has claimed for a complete tank. A 0.6 kW/kg cell gives only 450 nm.
- **Failure.** Losing one string leaves about 437 kW, just above the 401 kW needed for level flight at 110 kt. All-hydrogen means a tank failure has no backup fuel, so at least two independent tanks and feeds are essential.
- **Salt water.** The hardest of the five. Salt mist can damage cells in minutes to hours (R1, section 8).
- **Certification.** Hardest of all: a new tank, power source, motors and cooling in one aircraft. It breaks the README's "one big unknown" rule, so every part must first fly on something else.
- **Prove first.** The tank weighing, then 1.0 kW/kg complete at 10,000 ft after salt exposure, then the towed hull cooler. *Kill sign:* no weighed 35% vessel **and** no 0.8 kW/kg system by the end of 2030.

### Chance that the *energy system* is certified by anyone, at our size, by the end of 2032 [judgement]
A: already exists. B: shaft 40%, with boost 30%. C: 25%. D: 10-15%. E: 2-3%. These agree with files 3 and 5 but are not independent of them. A new airframe adds years to all of them.

## 6. What the common airframe should reserve now

**Weight matters here too.** Each 100 kg fitted "just in case" adds about 110 kg to takeoff weight at 695 nm. So reserve *space and geometry* freely, and fit metal sparingly.

| Item | Serves | Size it for | Fit now | Keep on drawings |
|---|---|---|---|---|
| **Wing-top energy socket** | C, D, E | 1,050 kg and 12 m³ | 20 kg: stubs in the main spar | Strong mounts |
| Nacelle front | All | 450 kg unit, 3.3 m propeller, wing raised about 2 ft | 20 kg: one bolt pattern | |
| Empty bay behind each engine | B, C, E | 400 kg, dry, vented, fire-lined | 5 kg: drains and access doors | Lining |
| Round cowling airflow | E | About 310 kW of heat per side in cruise | 0 | Inlet and duct shape |
| Wing front-edge tunnel | B, or cables for C and E | A shaft or two cable runs | 5 kg | |
| Hold rails near the balance point | C | 800 kg in sealed modules | 0: cargo rails do it | Vented wall |
| Flat hull-bottom bay near the step | E, and C's coolers | 3-5 m² | 0 | Replaceable panel |
| Higher landing weight | C | Landing = takeoff weight | 20 kg | |
| Wing-tip joints | All | 22.9 to 27 m span | 0 | Longer tip |
| **Total** | | | **about 70 kg** | |

- **Cost of 70 kg:** about 75 kg more takeoff weight, or about 40 nm less range with 1,000 kg. R3's 120 kg list costs more and reserves too little.
- **Use the printed joints.** The README builds the aircraft in replaceable sections. **A stronger centre wing section can be swapped in later,** so the first aircraft need not carry its weight.
- **Crash load on the pod.** Former US rules, still a good free guide, ask that heavy items able to injure people be held against [18 g forward](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/xml/CFR-2016-title14-vol1-part23.xml) (23.561). For the 1,018 kg pod that is **about 180 kN**. File 1 named a drop test but no number. A 2025 DLR paper adds that the [tank's allowed acceleration can drive the whole crash design](https://elib.dlr.de/221271/1/s13272-025-00933-z.pdf) for airliners. *Solution:* mounts into the main spar, pod slightly behind the cockpit wall, breakaway valves. *Cheap test:* a static pull on one printed mount, then a water-filled drop test.
- **Do not reserve** 2,500 kg of battery space, tanks in the booms, or a hull hydrogen bay.

## 7. Earlier conclusions that change

| Where | Change |
|---|---|
| R3, sections 1 and 8 | Without the hull drag saving, shape cuts energy per mile by about 15-18%, against the 31% fuel cut claimed there. Its pod points (400 kg, 3 m³) should become 1,050 kg and 12 m³ |
| R3, section 2 | "Hybrids earn their place through short takeoff." Add the shaft-only version, which saves fuel with no battery |
| R1, section 6 | Fuel cells and turbines should also be compared on hydrogen *used*, not only cargo. The cell needs about 45% less per trip |
| R2, section 8 and R7, section 6 | "Possible help after an engine failure" is weak for a two-minute pack. The climb needs about 7 minutes |
| File 1, section 5 | Booms do not give everyday roll stability on our layout |
| File 2, section 5 | The cooling plan stands, but cruise heat for E is about 620 kW, not 1,050, because cruise needs less power at 130 kt |
| File 3, sections 3-4 | "One airframe covers all three legs" depends on 50% empty. At about 60%, battery range is near 70 nm |
| Files 4 and 6 | Payloads that use the 31% energy cut, or lift-to-drag 14.2, should be rerun with 15.3 at 130 kt and 12.6 at 160 kt. The hydrogen-kerosene split survives |

**What survives:** turboprops first, new energy on uncrewed aircraft first, tanks above the wing.<br>
**The owner's prediction, tested here.** *For:* D closes on 1980s-class tank weights, so a jump needs engineering and approval, not new physics. *Against:* no concept beats kerosene on cargo at any distance, even with good 2032 parts. Hydrogen would have to win on policy, fuel price or local supply.

## 8. The first tests, cheapest first

1. **Weigh it on paper.** Estimate the airframe part by part, then predict three real aircraft blind. This moves every number here most.
2. **Ask one engine maker** for part-load curves and views on two fuels. Settles B and starts D.
3. **Tow one hull model** with 3.3 m-scale powered propellers, a removable pod weight and floats. Settles water drag, roll and capsize together.
4. **Print and pull one pod mount** to 18 g. Useful to C, D and E.
5. **At a qualified laboratory:** switch fuels 100 times on a burner rig, then weigh one complete 42 kg tank, cold, with every valve.

## 9. The model: formulas and inputs

Scripts (saved copy, standard library only): [calculations/ptt-architect](../calculations/ptt-architect/) files `concepts.py`, `checks.py`, `final.py`, `extra.py`.

- **Drag:** D = q(CD0·S + pod area) + q·S·k·CL². S = 61 m², air density 0.905 (10,000 ft), k = 1/(π·0.8·AR), AR 8.6 or 12. CD0 is set so lift-to-drag is 10.7 at 160 kt and 8,618 kg: 0.0328. Floats remove 8.5% of total drag: 0.0292.
- **Shaft power** = D·V ÷ 0.82. **Pod drag area:** 0.23 m² for 210 kg of LH2, scaled by volume^(2/3); generator pod 0.10 m².
- **Turbine fuel per engine** = b(0.15·626 + 0.85·P), with b set to give 0.353 kg/kWh at 400 kW. 2032: ×0.82. Hydrogen: ×11.94/33.33, and ×0.95 for exhaust-warmed fuel in 2032. Takeoff, climb and taxi: 1% of weight. Burn is stepped along the leg as weight falls. Holding is at 110 kt.
- **Battery trip:** pack × 0.93 (frames) × Wh/kg × 0.72 (0.81 when the pack also holds the reserve) - 34 kWh, divided by shaft energy per nm ÷ 0.92.
- **Hydrogen fittings** = 90 + 60 + 60·√(H2/210) kg; 95% usable. **Dual-fuel system** 70 kg. **Generator** 250 kg + 60 kg pod.
- **Fuel cell to shaft** = 0.47 × 0.93. Coolers are inside the kW/kg figure.
- **Thrust:** T(V + v) = 0.75·P with T = 2·ρ·A·(V + v)·v. Gives 28.0 kN for file 6's 28.2 kN case.
- **Check:** the original shape at 160 kt gives 1,079 kg of cargo for 695 nm. The calculator gives 1,067.

## 10. Not verified, and not found

- **Empty weight.** Everything rests on a trend with a ±4.6 point scatter. Modern amphibians are often 65-75% empty; A is 65%.
- **10.7 at 160 kt may be generous** (file 6, section 3.8). The last column of table 4.2 shows the effect.
- **The 15% idle-fuel share, 120 kg shaft, 250 kg generator, 210 kg fittings, 15% crash allowance and pod drag** are my judgement.
- **Balance and roll** use guessed positions and one simple hull shape. No wind, wave or flooding case was run. Boom height was read from a fan drawing.
- **300 Wh/kg, 1.0 kW/kg and 45-55% vessels** are hopes, not demonstrated aircraft systems. GTL's weight is its own claim. **Good 2032 stacks several hopes at once.** The chance that all arrive together is lower than the chance of any one.
- **Searched and not found:** a certified twin that rests an engine in cruise with power shared between propellers; measured PT6A part-load curves; a 2026 weighed flight LH2 tank; a second AEP100 flight; EcoPulse's pack energy in kWh; a published LH2 cargo amphibian of our size with weights; a crash study for a pod above a small aircraft's wing.
- **Not studied:** cost, noise, volume of each pod against cockpit view, lightning, flutter with a pod, or landing over the hydrogen version's maximum weight.
