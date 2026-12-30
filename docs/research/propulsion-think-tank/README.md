# Propulsion think tank: what we found and what to do

*Research report. Last edited 2026-12-29 15:54 CST. Later corrections are in [decisions](../../decisions.md).*

Written 2026-12-29 for the project owner. It combines files 1 to 8 in this folder. Screening work, not design approval.

**How to read it.** "File 1" to "File 8" are in this folder. "R1" to "R7" are the [future-energy](../future-energy/) reports. Where the authors disagree, I use the [red team's](8-red-team.md) corrected numbers and say so.
**Labels.** [measured], [claim] (company or press), [model] (someone's calculation), [target], [est] (our arithmetic), [N] (seen only in a search excerpt). **Aircraft figures with no label are [est]** at 8,618 kg (19,000 lb), our upper limit. That leaves no growth margin.
**Terms.** *LH2*: liquid hydrogen. *Complete tank fraction*: hydrogen weight ÷ weight of hydrogen, tank, valves and pod. *Pack*: a finished battery, not a bare cell. *L/D*: lift divided by drag; higher is better. *nm*: nautical mile.

## 1. The answer

1. **We missed that trip fuel and reserve fuel can be different.** Hydrogen or methanol for the trip, kerosene for the reserve, makes 300 nm possible on paper with 1980s-class tanks.
2. **We missed the cheapest saving.** Cruising slowly on one engine could save about 11-15% of trip fuel for no added weight. It needs a test.
3. **We missed methanol.** It carries nearly as much as hydrogen at 300 nm in ordinary tanks, but it needs captured CO2 to be clean.
4. **We were too harsh on small tanks and short hops, and too kind to our own empty weight and drag.**
5. **What changes:** the first hydrogen work targets 60-300 nm, not 695. The boost battery and the fuel-cell Sea Duck are dropped for now.
6. **What does not:** aircraft one uses certified turboprops. New energy flies first without people. Nothing found makes 695 nm likely on hydrogen or batteries by 2032.
7. **The biggest unknown is still empty weight.** Settle it before choosing any energy system.

## 2. The best new ideas, ranked by value to us

| # | Idea | Maturity | Numbers | Main problem | Solution |
|---|---|---|---|---|---|
| 1 | **Rest one engine in cruise, no shaft** (Files 7, 8, my check) | Routine on four-engine patrol aircraft [N]. Not found on a twin like ours | 11-15% less trip fuel at 115-120 kt. About 70 kg more cargo at 300 nm, or 105 nm more range with 1,000 kg | The engine must restart; uneven thrust; one engine cannot hold a heavy aircraft at 130 kt | Fly slower, restart high, keep enough fuel to finish either way. A cross-shaft is the fallback |
| 2 | **Two fuels: new energy for the trip, kerosene for the reserve** (Files 1, 4, 7) | A B-57 jet [switched one engine to hydrogen in flight in 1957](https://www.nasa.gov/?p=551465) [measured]. No approved turboprop does it | Hydrogen at 300 nm: about 1,080 kg cargo with Shuttle-class tanks, against 1,740 kg on kerosene | No engine approved for both fuels | Separate injectors; prove switching on a burner rig |
| 3 | **Cold Pod: LH2 tanks above the wing** (File 7) | Tanks flew on the [Space Shuttle](https://iopscience.iop.org/article/10.1088/1757-899X/101/1/012086/pdf): 103 kg empty for 42 kg [measured]. Not built for an engine or a crash | 21% complete today, 31% hoped for in 2032 | **The pod sits level with the propellers.** A lost blade could hit the tanks above the cabin | Tanks two abreast, at least 1 m behind the blades, two separate feeds |
| 4 | **Methanol for the trip** (Files 1, 8) | Aircraft-derived turbines ran on it on the ground; no aircraft engine test found | 900 kg at 300 nm; 1,660 kg at 120 nm. Fails at 695 nm | Toxic, corrosive, flame hard to see; still emits CO2 | Suitable seals, infrared fire detection, methanol made from captured CO2 |
| 5 | **Gas pod for 60 nm hops** (Files 1, 7, 8) | Gas tanks have flown on small aircraft | With a 50 nm alternate: about 840 kg cargo with today's cylinders, 1,430 kg if the bare cylinders reach 9% | Today's cylinders weigh about 1,630 kg installed, more than our 1,050 kg pod point | Get real cylinder quotes first; under 9%, stop |
| 6 | **Light-load electric hops with a generator reserve** (Files 3, 4, 7, 8) | Large electric demonstrators flew in 2026 [claim]; no US approval of a crewed one by March 2026 | 300-500 kg for about 30 nm on today's 176 Wh/kg pack; about 70-80 nm at 300 Wh/kg | Pack fire; 819 kg of hold batteries in a crash | Packs in the nacelles, never behind people; fly uncrewed first |
| 7 | **Choose better routes** (Files 4, 6) | Usable now | Salinas to San Cristóbal is 524 nm, against our 695 nm stretch | Permission, fuel and road cargo unchecked | Check the airports; keep 695 nm as a stress test |
| 8 | **Large, slow propellers** (Files 3, 6, 7) | Normal practice | Going from 2.6 to 3.3 m adds about 4 kN of push at the hardest point of the water run, like a 300 kW boost | Spray clearance, gearbox speed | Raise the wing about 2 ft; test a powered hull model |
| 9 | **Use the water we sit on for cooling** (File 2) | A 1931 racing seaplane [used its floats as radiators](https://en.wikipedia.org/wiki/Supermarine_S.6B) | Could cut fuel-cell cooling cost from about 11% to 4% of output [model + est] | Salt scale; contact lost as the hull rises | Boil about 40-55 kg of stored fresh water in the climb |
| 10 | **Become the public source of salt-water test data** (File 5) | No seaplane battery-ageing data found | $10,000-20,000 for the first set | Small lab, fire risk | A qualified battery laboratory runs it |

**Two checks I added [est].**
- *Idea 1.* The red team gave 16% for no shaft. One propeller doing all the work is about 5% less efficient, which it did not count. I get **14-15% at 115 kt and 11-14% at 120 kt**. If a modern engine wastes only 15% of full-power fuel at idle, not 24%, the saving is just 5-8%. On cargo and range, no shaft still beats a 150 kg shaft.
- *Idea 4.* File 1's conference paper refused both of us. I opened the maker's [own test report](https://www.netzerotc.com/wp-content/uploads/2023/09/1130-REP-047-R1-SGT-A20-Bio-methanol-demonstration-test-summary-report.pdf) instead. The turbine started, reached full power and shut down on methanol, with small burner changes, up to 80% less nitrogen oxide and a 4% efficiency gain [claim, maker's test]. It is a ground engine and says little about long-term corrosion.

**Dropped or parked**
- **Drop:** the 300 kW boost battery (costs about 450 kg of cargo; bigger propellers do the same job). Also ammonia, borohydride, liquid organic carriers, free-piston generators and structural batteries: toxic, too heavy or too weak for us (Files 1-3). Also a mid-ocean station for the Galápagos, where waves are 1 m or less only 1% of the time [model] (File 4).
- **Watch:** the fuel-cell "Water Maker" (650 nm with 1,000 kg, but 75 nm if empty weight is 5 points worse), solid oxide cells and superconducting motors. We found no weighed complete aircraft system for either of the last two.
- **Use ashore only:** aluminium with water, and aluminium-air batteries. They are emergency energy that ships as pallets.

## 3. Recommended path

**The concepts, red-team inputs, at 130 kt (F at 120 kt).** "Weak" means empty weight 5 points worse.

| Concept | Range with 1,000 kg, today / 2032 | Cargo at 300 nm, today / 2032 | Weak: cargo at 300 nm, today / 2032 | Verdict |
|---|---|---|---|---|
| A. Turboprop | 677 / 797 nm | 1,759 / 1,771 kg | 1,328 / 1,340 kg | **Aircraft one** |
| D. Hydrogen trip, kerosene reserve | 232 / 326 nm on hydrogen | 1,099 / 1,568 kg | 668 / 1,137 kg | **Lead hydrogen version** |
| F. Methanol trip, kerosene reserve | 276 / 321 nm | 900 / 1,070 kg | 470 / 637 kg | **Rival to D; study on paper** |
| B. Full hybrid with boost | 472 / 745 nm | 1,284 / 1,552 kg | 853 / 1,121 kg | Keep only the resting engine |
| C. Battery with generator | 17 / 47 nm | None | None | Light loads or uncrewed |
| E. Fuel cell only | None / 650 nm | Not re-run | Not re-run | Watch list |

"2032" means hoped-for parts: 18% less fuel burned, a 27 m wing and better tanks. It assumes no lighter airframe, because the red team found no evidence for that saving.

**Step 1: aircraft one, "Workhorse".** Two certified turboprops of about 1,050 hp, 3.3 m propellers, a normal stepped hull, retracting floats and a slow cruise of 115-120 kt.
- Use sustainable fuel blends when available. **They are usually limited to 50%** (R3, section 3), so this cuts fossil fuel but does not end it. Full approval of 100% is a European [target] for 2030. Add one-engine cruise later as an approved procedure, if tests support it.

**Step 2: uncrewed test aircraft, about half size.** Change one thing at a time: kerosene to prove the hull, booms and controls; battery hops with a generator reserve; a gas pod as our first hydrogen flight; then one small LH2 tank, only after a qualified laboratory passes it. A fuel-cell string and water cooler can ride on a separate small craft.

**Step 3: choose the 300 nm clean version at the end of 2029.** Pick by evidence, not preference.

| If this is true by then | Build |
|---|---|
| A complete LH2 tank of about 40 kg is weighed, crash-tested and at least 18% complete; a blade-safe pod layout exists; and a base has LH2 | D, Cold Pod |
| No such tank, but clean methanol is on sale and engine parts survive soak tests | F, Methanol |
| A weighed 250 Wh/kg pack contains its own fire, and a customer wants 30-60 nm with 300-500 kg | C, light Island Hopper |
| None of these | Improve A and keep testing |

**What the common airframe should reserve**

| Reserve | Serves | Fit now | Keep on drawings only |
|---|---|---|---|
| One nacelle bolt pattern: 450 kg unit, 3.3 m propeller | All | 20 kg | |
| Dry, vented bay behind each engine, 400 kg | Batteries, generator | 5 kg | Fire lining |
| Tunnel in the wing's front edge | Cables or shaft | 5 kg | |
| Wing-top pod point: 1,050 kg, 12 m³ | D, gas pod | 0 | **All of it, until the blade problem is solved** |
| Landing at full takeoff weight; flat 3-5 m² hull panel near the step; tip joints for 22.9 to 27 m span | C; cooling; all | 0 | Local reinforcement; panel and pipes; longer tips |
| **Total** | | **About 30 kg** | |

File 7 proposed about 70 kg. I removed 40 kg because the red team advises drawings, not metal, for the pod point and landing weight. The printed centre section can be replaced later by a stronger one. Do not reserve tanks in the booms or a hydrogen bay in the hull.

## 4. The owner's prediction for 2027-2032

**Your view:** hydrogen or batteries jump forward suddenly, helped by AI and printing, and hydrocarbons become obsolete.

**The strongest fair case for it**
- **The 300 nm problem needs no new physics.** Tanks from the 1980s are good enough on paper. What is missing is engineering, approval and supply.
- **Slow steps are getting faster.** AI predicted average battery life from the first 50 cycles with [7.2% error](https://arxiv.org/abs/2508.06985) [measured]. Regulators now publish special conditions that others can copy.
- **Hardware is flying.** China flew a megawatt-class hydrogen turboprop in April 2026: [16 minutes](https://www.air-journal.fr/en/2026-04-07-hydrogen-propulsion-a-7-5-tonne-chinese-cargo-aircraft-completes-a-first-of-its-kind-test-flight-5283723.html) [claim, N].
- **Cells keep improving.** Nankai University reports a [cell above 700 Wh/kg](https://en.nankai.edu.cn/2026/0302/c22796a594037/page.htm) [claim]. It is not a pack, and cycle life is not given.

**The strongest case against it**
- **Speed-ups must line up.** In File 5's model, faster ageing tests alone changed nothing. Faster tanks, ageing *and* certification together gave one programme 30% by the end of 2032, against 2% at today's pace. Every duration in it is a guess. **Rare failures, printed-metal approval and island fuel supply** show little speed-up.
- **Kerosene still carries more** in every case we ran, so clean versions must win on policy, fuel price or local supply.
- **Partners matter as much as physics.** Europe's fLHYing project, meant to fly an LH2 tank on a cargo drone, was [terminated in April 2025](https://cordis.europa.eu/project/id/101101946/reporting) because no suitable tank partner was available.

**Odds by the end of 2032.** All are judgement, not calculation. "Any airplane" includes other people's landplanes and uncrewed aircraft.

| Event | Range in our files | My figure |
|---|---|---|
| Any fuel-free airplane certified with 1,000 kg for 300 nm | 12% (R4), 15% (File 5) | **12%** |
| The same as a *flying boat* | Under 2% (File 8) | **1-2%** |
| Hydrogen-trip system (D) approved at our size | 5-8% (File 8), 10-15% (File 7) | **7%** |
| Battery-trip system (C) approved at our size | 15% (File 8), 25% (File 7) | **15%** |
| One-engine cruise approved on a twin of our size | 35% (File 8, no shaft) | **30%** |
| Any fuel-free airplane able to do our 695 nm leg | 3% (R4, File 5) | **2-3%** |
| Hydrocarbons obsolete at our size | Under 1% (all) | **Under 1%** |

**My reading:** the direction is right and the jump is possible, most likely first in uncrewed or short-range aircraft. "Obsolete by 2032" is very unlikely because fleets, fuel supply and approval take longer than discovery.

**Signposts that would make us switch.** Check every June and December.

| # | Event we can check | By | If it happens |
|---|---|---|---|
| 1 | US approval of any electric aircraft engine. I found none today | Dec 2027 | Start serious talks on C |
| 2 | A megawatt hydrogen turboprop flies over one hour on LH2, with tank weight published. I found no second flight | Dec 2027 | Fund D's burner work |
| 3 | An outside laboratory weighs an LH2 tank of about 40 kg or more at 30% complete, leak-tight after cold cycles | Dec 2028 | Move D from study to test aircraft |
| 4 | A regulator publishes final hydrogen-tank conditions for a small airplane | Dec 2028 | Agree a D approval plan |
| 5 | A flown pack is independently weighed at 280 Wh/kg or more and passes a fire-spread test | Dec 2029 | Start C for light loads |
| 6 | LH2 or clean methanol is sold under contract at two bases we would use | Dec 2030 | Choose the 300 nm fuel |

- **Four or more on time:** raise the first row to about 30-35% and start the clean version at once. **One or none of 1-4 by the end of 2028:** cut it to about 5% and spend only on watching.
- **Two gates.** *Build a test aircraft* when an outsider has weighed the complete system and it fits our model. *Change the main product* only when all six conditions in [R4, section 9](../future-energy/4-breakthrough-forecast.md) are met. Rewrite its condition 3: compare against kerosene in the *same airframe* on the leg it will really fly.

## 5. First-year experiments, most information per dollar first

Costs are [est] without quotes. **Nothing below is authorised by this file.** You approve every contact, purchase and test. No one on the project handles hydrogen, cold liquids, pressure tests or battery abuse; qualified laboratories do.

| # | Question | Method | Cost | Pass or fail | Who |
|---|---|---|---|---|---|
| 1 | Is our empty weight real? | Part-by-part estimate; predict the Arava, Twin Otter and Seastar before looking | $0-5,000 | Pass: all within 3 points. Stop and redesign if ours is over 68% empty | Project, then an independent weights engineer |
| 2 | Is there a safe place for the pod? | Draw blade and turbine-disc paths on the 3D layout | $0 | Fail: no layout clears them. D ends | Project, then a safety engineer |
| 3 | How much fuel does an idling engine waste? | Ask one engine maker for fuel curves at 10,000 ft, and its view on two fuels | $0 | Pass: one-engine cruise saves at least 8% | You approve; an engineer asks |
| 4 | What do real gas cylinders weigh? | Two quotes with full weights and approvals | $0 | Fail: bare cylinder under 9% hydrogen | You approve; an engineer asks |
| 5 | Do the energy rankings survive uncertainty? | Add section 6 to the sizing tool; rerun every concept with low, use and high values | $0-3,000 | Pass: matches Files 7 and 8 within 5% on their own inputs | Project |
| 6 | Will a regulator accept split-energy reserves or one-engine cruise? | Short written questions, then an early meeting | $0-5,000 | A written answer. Silence counts as no | Certification adviser |
| 7 | What is the drag of our wide hull? | Flow simulation, first matched to a NACA hull test | $1,000-5,000 of rented computing | Trust only within 10% of the NACA data. Under 1.9 m² of drag area restores much of the range | Project, then an aerodynamicist |
| 8 | Does the hull roll or capsize safely with a high pod or a flooded bay? | Weighted 1:10 model in a pool | $2,000-5,000 | Pass: stays upright with one bay flooded | Project |
| 9 | How does salt-water flying age batteries? | 32-48 cells on a water-takeoff cycle; publish the prediction at cycle 50 | $10,000-20,000 | Pass: prediction within 20% | Qualified battery laboratory |
| 10 | Does methanol attack turboprop fuel parts? | Soak seals, metals and pump parts | $5,000-15,000 | Fail: swelling or corrosion beyond the maker's limits | Materials laboratory |
| 11 | Can the aircraft get off the water? | Towed hull with powered propellers of two sizes | $30,000-80,000 | Pass: at least 25% spare thrust at the worst point, blades clear of heavy spray | Towing-tank facility |
| 12 | Is one-engine cruise real? | One engine shut down in cruise on an existing twin, within its approved limits | $15,000-60,000 | Fail: saves under 8%, or restart takes over 30 seconds | Qualified test pilot and operator only |

- **Items 1-8 cost about $3,000-23,000** and decide most of what follows. Do them before spending on 9-12, which add about $60,000-175,000.
- **Towing-tank price check:** a US Naval Academy form quotes commercial tanks at [$2,500 to over $10,000 a day](https://www.usna.edu/Hydromechanics/NAHL_Experiment_Planning_And_Preparation_Form_2026.pdf). Model building is extra. **Later, with partners:** 100 fuel switches on a burner rig; one complete LH2 tank weighed, cold-cycled and crash-loaded; a pull test on a printed pod mount. In year one, ask only for test plans and quotes.

## 6. Inputs to add to the sizing tool

Keep three things separate that the tool now mixes: trip energy, reserve energy, and power-system weight. Batteries do not get lighter in flight.

| Input | Low | **Use** | High | Basis |
|---|---|---|---|---|
| Empty weight, share of takeoff weight | 0.60 | **0.66** | 0.72 | [ME-1A check](../me-1a/2-design-and-claims.md), section 7 |
| Drag area without lift drag, m² / wing efficiency factor | 1.8 / 0.80 | **2.1 / 0.75** | 2.4 / 0.70 | Files disagree on drag: 1.78, 1.86 and 2.25. Low means least drag |
| Cruise for new energy, kt | 110 | **120** | 130 | Files 7, 8 |
| Alternate distance, nm | 50 | **100** | 260 | 50 only where a real airport is close |
| Turbine idle fuel, share of full-power fuel | 0.15 | **0.24** | 0.25 | One old PT6A-27, sea level [measured, second-hand] |
| One engine off: extra shaft power | 1.08 | **1.10** | 1.15 | 5% trim drag, about 5% propeller loss |
| Cross-shaft, kg | 120 | **150** | 180 | Files 7, 8 |
| LH2 bare tank fraction | 0.16 | **0.26** | 0.45 | Shuttle tank, 15% heavier for crash loads |
| LH2 valves, mounts and pod, kg | 150 | **210** | 300 | For 210 kg of hydrogen; judgement |
| Gas bare cylinder fraction | 0.054 | **0.054** | 0.10 | Use 0.09 only after a real quote |
| LH2 outside volume, g per litre / pod drag area, m² | 35 / 0.15 | **40 / 0.23** | 45 / 0.35 | R1, section 6; pod drag is for 210 kg of LH2. Gas: 18 g per litre |
| Second fuel system, kg (hydrogen or methanol) | 70 | **100** | 200 | Files 4, 7, 8; guess |
| Fuel weight against kerosene: hydrogen / methanol | 0.34 / 2.07 | **0.36 / 2.16** | 0.37 / 2.2 | Energy ratio; low adds exhaust warming or the maker's 4% gain |
| Fuel-cell system with cooling, kW/kg | 0.5 | **0.6** | 1.0 | Complete system; 1.0 is a 2032 hope |
| Fuel cell to shaft, efficiency | 0.40 | **0.43** | 0.47 | High is part load |
| Battery pack, Wh/kg, today / 2032 | 150 / 200 | **176 / 260** | 235 / 350 | Complete packs, none independently weighed; R2, section 6 |
| Usable share of pack | 0.72 | **0.72** | 0.81 | High lets the reserve use part of the margin; needs approval |
| Takeoff and climb allowance, kWh | 24 | **34** | 60 | Files 3, 7 and R2 |
| Motor with inverter, kW/kg / generator set installed, kg | 3 / 250 | **3.4 / 310** | 5 / 400 | File 7; generator is 600 kW class with pod |

Add one switch: **hydrogen lost at midpoint**, always on. It costs about 50 kg at 300 nm and 285-385 kg at 695 nm.
**Report bands, not single numbers.** Always print kerosene in the same airframe beside every new-energy result.

## 7. Corrections needed in earlier files

None of these files has been edited. Line numbers are as of today. "1" to "8" are in this folder.

| File, then line or section | Correction |
|---|---|
| 1, lines 43, 137 | Shuttle tank: crash loads and engine-rate heaters are not included. Delete "Booms do the everyday work": a boom gets wet only at about 21 degrees of lean |
| 2, line 159 | "Only works after the shape work" becomes "works now at about 120 kt [est]" |
| 3, line 12 | "One airframe covers all three legs" needs "only if it is 50% empty; we expect about 65%" |
| 4, lines 44-47 | "1,000 kg to the Galápagos" uses the withdrawn 31% fuel cut. Use about 320 kg over 524 nm, or 80 kg if hydrogen is lost midway |
| 5, lines 13, 145 | State that 15% means *any* airplane. For our flying boat, use 1-2% |
| 6, line 11 | "About 900 kg over 589 nm" also relies on the withdrawn hull saving |
| 7, lines 13, 24, 25, 147, 245, 259 | Idle fuel is 24%, not 15%, on the only data found, so delete "PT6A part-load curves" from the not-found list. Saving with a shaft is about 17% at 120 kt. Remove the 3-point weight saving. L/D at 130 / 160 kt: 11.4 / 9.6 today, 13.2 / 10.6 in 2032 |
| 7, lines 15, 221, 86, 180 | "45% less hydrogen" becomes 34% against a turbine with one engine resting. Concept E: 1,145 nm becomes 650, or 75 at 5 points worse |
| 7, lines 52, 212, 112 | The old 18 g rule covers items in the cabin. Call 180 kN a cautious pod load; add about 145 kN for hold batteries. The 2% climb rule depends on seat count, so decide that first |
| 7, lines 163, 167, 206 | Add the propeller-plane conflict. Size reserves for hydrogen lost midway. Move landing-weight metal to drawings |
| 7, sections 4-5 | Add a methanol row. Today's gas cylinders for 60 nm weigh about 1,630 kg installed and do not fit the 1,050 kg pod point |
| 8, sections 4A, 4B, 5 | No-shaft saving of 16% becomes 11-15% after propeller loss. "Fossil-free with no hardware change" is too strong while blends are usually limited to 50% |
| R1, 6; R3, 1, 5 and 8; R7, 6 | Replace the old 7,580 kg baseline with 8,249 kg and rerun |
| R1, 3 and 6 | LH2 tank today: add the Shuttle's 29% bare tank and HEAVEN's 11% complete system beside the 16% estimate. Add kerosene reserves. Do not size a fuel cell for takeoff *and* charge it full-power efficiency all trip |
| R1, 7 and 9 | "Ten days of Denham's output" includes reserves; fuel burned is about six days. A liquid tank behind the cargo shifts balance about 19% of wing chord, so mark it unworkable |
| R2, 5, 7 and 8 | AI now shortens tests of *average* battery life, but does not prove rare failures will not happen. Takeoff allowance and reserve are partly counted twice. Add light-load hops of 300-500 kg |
| R3, 1, 5 and 8 | Withdraw the 31% and 42% fuel savings ([decisions](../../decisions.md)). Shape helps hydrogen more than kerosene, not "equally". Pod points of 400 kg and 3 m³ are too small. Methanol (section 3): change "poor fit" to "study for legs up to 300 nm" |
| R4, 9 | Compare new energy with kerosene in the same airframe. Add odds for 50-120 nm |
| R7, 6 and 9 | 0.4 kW/kg is what the Velis motor draws, not what a pack can give; use about 1 [claim, flown]. A 400 kg-a-week base also supports about three 120 nm gas hops, *if* light cylinders exist |

## 8. Where we still disagree, and what is not verified

**Open disagreements**
- **Drag.** The architect used 1.78 m², our ME-1A check suggests about 1.86 and the red team 2.25. Between the last two, hydrogen cargo at 300 nm differs by only about 70 kg, but at 524 nm by about 110 kg.
- **Idle fuel.** 24% rests on one 1960s engine at sea level. A modern engine at height could halve the one-engine saving.
- **Hydrogen or methanol at 300 nm.** The cargo gap, about 180 kg today, is smaller than our uncertainty. Supply and approval may decide it.
- **Approval odds.** The architect is about twice as hopeful as the red team. Neither has regulator input.

**Not verified**
- **Every aircraft figure here is a screening estimate.** Two models agree on arithmetic, but they share assumptions, so agreement is not proof. **My own checks** use a simple propeller formula and a guessed 5% trim drag. Restart reliability was not studied.
- **Not found:** an outside weighing of any flight-ready LH2 tank; a methanol aircraft engine test; a turboprop fuel curve at height; a small-aircraft rule for LH2 crash safety; a second flight of China's hydrogen turboprop; a US electric-engine approval. My searches were single and brief.
- **P-3 patrol practice** was read only in search excerpts, with no fuel-saving figure. **GTL's** very light tank is the maker's own claim; no plan here depends on it.
- **Costs** in section 5 are my estimates or File 5's, without quotes. Cost per tonne delivered was not compared for any concept. Do that before the 2029 choice.
- **My scripts are saved, not reviewed:** [calculations/ptt-strategist](../calculations/ptt-strategist/), files `mine.py` to `mine4.py`. Move the method into the sizing tool before relying on it.
