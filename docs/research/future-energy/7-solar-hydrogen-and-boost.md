# Making hydrogen from water and sunlight, and using it for boost

*Research report. Last edited 2026-12-29 15:01 CST. Later corrections are in [decisions](../../decisions.md).*

Compiled 2026-12-29. Question: can the Sea Duck make its own hydrogen and oxygen while parked, charge batteries, and give extra power in flight?

**Labels.** [measured] = test result. [claim] = company figure. [est] = our calculation or assumption. Every link was opened. Sources that refused access are listed at the end and support nothing here.<br>
**Related reports.** Panels: [5-solar-surfaces.md](5-solar-surfaces.md). Water: [6-water-processing.md](6-water-processing.md). Tanks and hydrogen flight: [1-hydrogen.md](1-hydrogen.md). Batteries: [2-batteries-and-electric.md](2-batteries-and-electric.md).<br>
**Terms.** An *electrolyzer* uses electricity to split water. A *fuel cell* does the reverse. *Round trip* is electricity out divided by electricity in. *Shaft energy* is what reaches the propeller.

## Short answer
1. **Sunlight, not water, is the limit.** At 45 kWh a day we make about 0.8 kg of hydrogen a day. Filling 10 kg takes 13 days; 400 kg takes 1.4 years.
2. **Charging a battery delivers about three times more** than going through hydrogen: roughly 86% round trip against 29% [est].
3. **Splitting water in flight cannot add net power.** About a quarter of the shaft energy comes back. A battery charged before takeoff does the job properly.
4. **Boost does work, and it fits the solar budget.** A 300 kW boost for two minutes needs only about 11 kWh. A fold-out solar array can recharge that in half a day.
5. **Hydrogen making belongs on shore.** One flight a week using 400 kg needs about 4,800 m² of panels as gas, or 6,800 m² as liquid [est].
6. **Best version of the idea:** a solar-charged boost battery on the aircraft, and a solar hydrogen station at the base.

## 1. Electrolyzers
A perfect machine needs 39.4 kWh per kg of hydrogen, and burning or using that hydrogen returns at most 33.3 kWh (the usual "lower heating value"). Real systems need more. In this table the PEM, alkaline and solid oxide figures are US Department of Energy status values for large equipment; small units do worse.

| Type | System kWh/kg | Life | For us |
|---|---|---|---|
| PEM (solid acid membrane) | [55 (2022 status)](https://www.energy.gov/eere/fuelcells/technical-targets-proton-exchange-membrane-electrolysis) | 40,000 h stack | Best small choice. Handles changing sunlight; needs very pure water |
| Liquid alkaline | [55](https://www.energy.gov/eere/fuelcells/technical-targets-liquid-alkaline-electrolysis) | 60,000 h stack | Shore only: free liquid caustic does not suit a rocking hull |
| AEM (solid alkaline membrane) | [53.4, when new](https://enapter.com/wp-content/uploads/2025/05/Enapter_Datasheet_EL41_EN.pdf) [claim] | No life figure found | Lightest small product found |
| Solid oxide (hot steam) | [47 total, 38 of it electricity](https://www.energy.gov/eere/fuelcells/technical-targets-high-temperature-electrolysis) | 20,000 h stack | Wants steady running and waste heat. Poor match for day-only sun |
| Direct seawater | No dependable system value | One lab electrode ran [4,500 h](https://ira.lib.polyu.edu.hk/bitstream/10397/113904/1/d5ee01093d.pdf) at low current [measured] | Research only |
| Photoelectrochemical (panel splits water itself) | No opened source | No opened source | Research only |

| Small product [claim] | Output | Weight | kg per kW | kWh/kg |
|---|---|---|---|---|
| [Enapter EL 4.1](https://enapter.com/wp-content/uploads/2025/05/Enapter_Datasheet_EL41_EN.pdf) (AEM, 35 bar) | 1.08 kg/day | 42 kg | 17.5 | 53 |
| [Nel H2](https://nelhydrogen.com/wp-content/uploads/2020/03/H-Series-Spec-Sheet-PD-0600-0062_Rev_L.pdf) (PEM, 15-30 bar) | 4.3 kg/day | 682 kg | about 47 | 81 |
| [Nel C30](https://nelhydrogen.com/wp-content/uploads/2020/03/C-Series-Spec-Sheet-PD-0600-0068_Rev_L.pdf) (PEM, 30 bar) | 65 kg/day | 3,076 kg | about 17 | 65.5 |

**Part load.** Nel's units turn down from 100% to 0% net output. The older [Enapter EL 4.0](https://handbook.enapter.com/electrolyser/el40/downloads/ELE40-MAN-000EN-REV07.pdf) is set between 60% and 100%, so weak sun needs several small units or a buffer battery.<br>
**Stopping every night causes wear.** PEM cells left idle at open circuit [lost performance over 718 cycles](https://www.doi.org/10.1149/2.0421908JES), with resistance rising about 1.6 times. Holding a small voltage avoided it [measured]. A solar-pattern test aged cells at [40-88 microvolts per hour](https://pmc.ncbi.nlm.nih.gov/articles/PMC10972082/), against 23-50 at constant load [measured, accelerated].<br>
**Motion is a surprise blocker.** Nel's sheets call for a site **level within 1 degree**. Enapter's EL 4.0 manual allows at most a 10 degree slope, on **static ground free of vibration**. A flying boat offers neither. It can be engineered: the Space Station's oxygen generator has made [14,598 kg of oxygen](https://ntrs.nasa.gov/api/citations/20250005808/downloads/ICES_2025_345%20AOGA%20Status%205%2022%2025.pdf). That is custom equipment, not a catalog item.<br>
**Chlorine and corrosion.** Splitting raw seawater can release chlorine or bleach instead of oxygen. Above pH 7.5 there is a [window of up to about 490 mV](https://ira.lib.polyu.edu.hk/bitstream/10397/113904/1/d5ee01093d.pdf) in which oxygen forms first, but high output pushes past it. Magnesium and calcium also coat the electrodes. Purify first: report 6 puts that at about 0.1 kWh per kg of hydrogen, so skipping it saves almost nothing.

## 2. Drying, compressing and storing
**Drying.** Enapter's gas leaves with up to 1,000 parts per million of water at 35 bar. A dryer is needed before high-pressure tanks, metal hydrides or liquefaction. Allow 1-1.5 kWh/kg for drying and controls [est].

| Step | Theory, kWh/kg | Real, kWh/kg |
|---|---|---|
| To 350 bar | [1.05](https://www.hydrogen.energy.gov/pdfs/9013_energy_requirements_for_hydrogen_gas_compression.pdf) from 20 bar | 2-4 at demonstration stations, same source [measured] |
| To 700 bar | 1.35, same source | Station average 3.1, range 1.7-6.4 (mixed pressures) [measured] |
| Electrochemical compressor | n/a | [2.0 at 350 bar, 4.4 at 875 bar](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/progress19/ins_in005_hamdan_2019.pdf), fed at 100 bar [measured, lab] |
| Metal hydride compressor | 6-7 as heat | [About 10 as heat](https://www.hydrogen.energy.gov/pdfs/review18/pd138_johnson_2018_o.pdf); sensible only with free waste heat |
| Liquefying, industrial | [3.3-3.9](https://www.hydrogen.energy.gov/pdfs/9013_energy_requirements_for_hydrogen_gas_compression.pdf) | 10-13, same source; [10-20](https://www.hydrogen.energy.gov/pdfs/19001_hydrogen_liquefaction_costs.pdf) in a later one |
| Liquefying, 2-4 kg a day | n/a | **About 80-155** [est], from a cooler giving [100 W at 20 K for 12.7 kW](https://bluefors.com/wp-content/uploads/2025/07/AL630-CPA1114-Cryocooler-Specification-Sheet.pdf) |

- **Liquefying on board is ruled out.** At small scale it can cost more energy than making the hydrogen, and that cooler and its compressor weigh 235 kg.
- **Tanks.** A bare 350 bar cylinder holds [14.5 kg in 176 kg](https://luxfercylinders.com/wp-content/uploads/2023/06/Luxfer-G-Stor-Go-H2-Spec-Sheet-2023.pdf) [claim]. A complete system is about [5.4% hydrogen by weight](https://www.hydrogen.energy.gov/pdfs/13010_onboard_storage_performance_cost.pdf) [model].
- **Metal hydrides** store gas at low pressure and avoid a compressor. But 250 kg of hydrogen needs [over 30 tonnes](https://www.h2-international.com/companies/metal-hydride-storage-complete-system-hydrogen-putting-pedal-metal) of equipment. Good ashore, hopeless in the air.

## 3. What we can make per day
**Base case:** 58 kWh/kg in the tank at 350 bar: 53.4 electrolyzer, about 3 compressor, about 1.5 drying and controls [est]. **Poor case:** 85 kWh/kg, using the small PEM unit above. Days assume the same sun every day.

| Electricity per day | Hydrogen | Oxygen | Pure water | Days to 10 kg | Days to 50 kg | Days to 400 kg |
|---|---|---|---|---|---|---|
| 10 kWh | 0.17 kg (poor: 0.12) | 1.4 kg | 1.7 L | 58 (85) | 290 (425) | 2,320 (3,400) |
| 45 kWh | 0.78 kg (0.53) | 6.2 kg | 8 L | 13 (19) | 64 (94) | 516 (756) |
| 200 kWh | 3.4 kg (2.4) | 27 kg | 34 L | 3 (4) | 14 (21) | 116 (170) |

**Kit weight.** Using 45 kWh in about six sunny hours needs a 7.5 kW electrolyzer: about 130 kg. With compressor, dryer, water unit and ventilation, allow about 300 kg [est]. Report 3 finds each extra kilogram of empty weight adds about 5.5 kg to takeoff weight on our leg, so this kit would add roughly 1.6 tonnes. That day's hydrogen gives about 13 kWh of electricity, the same as 4-5 liters of diesel in a small generator [est].

### Round trip compared with a battery
| Route | Calculation [est] | Returned | From 45 kWh |
|---|---|---|---|
| Battery | 95% charger x 95% battery x 95% inverter | 86% | 39 kWh |
| Hydrogen, base | 33.3 x 50% fuel cell / 58 | 29% | 13 kWh |
| Hydrogen, poor case | 33.3 x 50% / 85 | 20% | 9 kWh |

Hydrogen wins only when energy must be stored for weeks, or when battery weight rules out the flight.

## 4. Real systems that did this
| System | Result |
|---|---|
| NASA Glenn closed-loop hydrogen-oxygen unit | [50.4% best cycle; no better than 37%](https://ntrs.nasa.gov/api/citations/20060008706/downloads/20060008706.pdf) in a five-day run [measured] |
| Helios solar aircraft unit | Took [16 kW for 5.5 h, gave up to 4.6 kW for about 5 h](https://spacenews.com/?p=34963). That is at most 26% (derived). This was a ground test; the unit was not yet light enough to fly |
| JAXA airship unit, 1 kW | [30% over 50 cycles](https://jaxa.repo.nii.ac.jp/record/2612/files/63939000.pdf). Flight-type model: about 230 Wh/kg equivalent, against a 450 goal [measured on the ground] |
| Boeing 737 with IHI unit, 2012 | [Flew](https://www.aviationwire.jp/archives/9905): made power before takeoff and in climb, then recharged in cruise **from the aircraft's own supply**. No efficiency found |
| Reversible cell stack (one stack does both jobs) | [43% peak over 66 cycles](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/review24/fc331_ayers_2024_o.pdf) [measured]. NASA called this type [not advanced enough for flight](https://ntrs.nasa.gov/api/citations/20210014627/downloads/TM-20210014627.pdf); two separate stacks suit us better |
| *Race for Water* boat | [About 200 kg stored at 350 bar, to give about 2,600 kWh](https://www.raceforwater.org/en/hydrogen-and-its-fuel-cell/), or 13 kWh/kg [claim] |

***Energy Observer* is our closest precedent.** From its crew's [2024 briefing](https://www.energy.gov/node/4841280):
- It had 202 m² of panels, more than five times what fits on us, and stored 62 kg at 350 bar.
- The crew **did not make hydrogen under way**. There was too little spare power and too much motion for the compressor. They ran it at anchor or in harbor.
- A [2019 report](https://www.engadget.com/2019-10-08-energy-observer-solar-hydrogen-power-boat.html) gives the reason: the electrolyzer took 25 kW of a 28 kW solar peak.
- The compressor was the biggest problem; its metal membranes "broke down a lot" at first. Tank valves outside corroded. The electrolyzer worked well.
- The captain's advice: **"produce hydrogen on land."**

## 5. Can making hydrogen in flight add power?
**No.** Energy taken from the propeller shaft is spent before any returns. Starting with 100 units of shaft energy [est]:

| Step | Left |
|---|---|
| Generator (93%) | 93 |
| Electrolyzer, drying and storage (33.3 / 58) | about 52 |
| Fuel cell (50%), then motor (93%) | **about 24** |
| Or burned in the turbine (24%) | **about 12** |

Better parts shrink the loss but never remove it. Even with perfect parts, the best result is 100 back from 100, with extra weight on board. Splitting water takes at least as much energy as rejoining it gives back.

**"HHO" or "Brown's gas" claims.** These say a small onboard electrolyzer saves more fuel than it costs.
- A 2026 study of a diesel vehicle found the gas took [more energy to make than the fuel it saved](https://czasopisma.uwm.edu.pl/index.php/ts/article/download/12677/9122/57592) [measured].
- NASA found that adding hydrogen let a gasoline engine run leaner, but its [minimum energy use did not change](https://ntrs.nasa.gov/citations/19770016170) [measured].
- HHO is also a ready-mixed explosive gas. **We will not carry, make or test it.**
- **What physics allows:** storing energy that was made earlier, or that would be wasted. Solar power in cruise should go straight to aircraft systems. Report 5 puts it at about 0.5% of cruise power.

## 6. Boost systems that do work
**Test case [est].** A 7,580 kg aircraft (our calculator's typical case) with about 1,365 kW installed. Boost adds 300 kW, or 22%, for two minutes. That covers the water run, liftoff and first climb. It takes 10 kWh at the shaft and about 10.8 kWh of electricity.

| Option | Energy store | Added weight [est] | Limit | Verdict |
|---|---|---|---|---|
| **Larger certified turboprop** | Normal fuel | About 80-110 kg for 300 kW | None in normal use | **First choice for aircraft one** |
| **Turbine + motor + battery** | 11 kWh | Battery 150-300 kg at 1-2 kW/kg, plus motor and electronics 60-100 kg | Minutes; heat and recharge time | **Best electric choice** |
| Water-methanol injection | Tank of fluid | 50-150 kg with fluid | About 5 minutes; corrosive fluid | Works only if the engine is approved for it |
| Supercapacitors | [4.0 Wh/kg](https://www.skeletontech.com/hubfs/01-DS-2026-03-10-SKELMOD-51V188F-SM-1B.pdf?hsLang=en) [claim] | 900 kg for 30 s; 3,600 kg for 2 min | Seconds | Smoothing only |
| Fuel cell on air | 0.65 kg hydrogen | About 790 kg at [0.38 kW/kg](https://global.honda/en/hydrogen/download/images/Honda_FCmodule_flyer_Gen2_en.pdf) [claim], plus tank and motor | Tank size | Too heavy for boost alone |
| Fuel cell on stored oxygen | 0.65 kg hydrogen + 5.1 kg oxygen | Perhaps half the air version, plus two tank systems | Tank size; oxygen fire risk | Research only |

- **Battery power matters more than battery energy.** The certified Velis Electro draws [57.6 kW from two 70 kg packs](https://en.wikipedia.org/wiki/Pipistrel_Velis_Electro), about 0.4 kW/kg. At that rate we would need 730 kg. The 1-2 kW/kg above needs a purpose-built high-power pack that we have not verified for aircraft.
- **Closest program.** RTX plans a Dash 8 with a [1 MW motor helping in takeoff and climb](https://rtx.com/news/news-center/2026/07/21/rtxs-pratt-whitney-canada-advances-hybrid-electric-technology-development). First flight is expected in 2027. Its 30% fuel saving is a target.
- **Water injection has a long record.** Pilots recall a [five-minute limit on the Dart turboprop and about 450 extra horsepower on a 1,950 hp piston engine](https://www.pprune.org/tech-log/51554-water-meth-injection.html) (recollection, not certified data).
- **Pure oxygen helps a fuel cell,** but [storing it adds cost, weight and size](https://patents.google.com/patent/US12418036B2/en) (patent text). Each kilogram of hydrogen needs about 8 kg of oxygen.
- **Oxygen in a turbine: no.** It raises flame temperature and would take a certified engine outside its approval.
- **The key comparison:** recharging one boost takes about 13 kWh through a battery, or about 38 kWh through hydrogen [est].
- **Certification.** Under our [certification path, section 6](../certification-path.md), engines need their own approval, and ZeroAvia's extra rules for an electric engine alone took 22 months. Boost belongs on a demonstrator. The aircraft must also be safe if boost fails at any point in the takeoff.

## 7. Energy from propellers and moving water
| Source | Yield [est] | Verdict |
|---|---|---|
| Windmilling propellers from 3,000 m | The aircraft holds 62 kWh of height energy. At the [10-20% recovery](https://arxiv.org/pdf/2103.07909) one study expects, that is 6-12 kWh | About 0.2% of a 4,500 kWh trip. Useful only when a steep descent is needed anyway |
| Water current at 1 knot, 1 m² turbine | 24 W, or 0.6 kWh/day | No |
| 2 knots | 195 W, or 4.7 kWh/day; about 490 N of pull | Marginal: keeps batteries topped up |
| 3 knots | 660 W, or 16 kWh/day; about 1,100 N of pull | Useful, but a rough place to moor |

- A normal propeller [does not harvest efficiently and adds a lot of drag](https://repository.tudelft.nl/record/uuid:86a8077f-3ffd-41de-8c9a-cdc19934f6cc). Drag can help a steep descent, but height is otherwise best spent on distance.
- A sailing-boat unit gives [100 W at 5 knots and weighs 6.3 kg](https://wattandsea.com/en/?p=3638) [claim]. A small one for anchorages is worth testing. The mooring must carry the added pull.

## 8. Hydrogen and oxygen safety in a closed hull
**Why the mix is so dangerous.** NASA's [Glenn manual](https://www.nasa.gov/wp-content/uploads/2025/01/chapter-06.pdf) gives these values:

| | Hydrogen in air | Hydrogen in oxygen |
|---|---|---|
| Will burn | 4-75% | 4-95% |
| Can explode | 18-59% | 15-90% |
| Spark needed | 0.02 mJ | **0.007 mJ** |

A confined mix can detonate from a small ignition source. As a guide, one Enapter unit makes 0.045 kg an hour. If that all leaked, it could bring a sealed 13 m³ compartment to the 4% limit in one hour [est]. A leaking tank would be far faster.

**Rules for any design [our proposal, using those sources]**
1. No electrolyzer, compressor or hydrogen tank in a hull space that people or cargo share. Part 23 already requires fuel storage to be [isolated from personnel compartments](https://www.law.cornell.edu/cfr/text/14/23.2430).
2. Keep hydrogen equipment high and in open air, as *Energy Observer* did where it could. Interlock forced ventilation: no airflow, no power.
3. Alarm at 1% hydrogen, which is 25% of the lower burning limit. Shut down and isolate automatically. *Energy Observer* stops at 40% of the limit.
4. Watch for hydrogen **inside the oxygen line**. The Space Station replaces its cell stack above 1%. Its older sensors drift low and last only 201 days, so use two different types.
5. Keep oxygen and hydrogen vents well apart, away from intakes, exhausts and people. NASA's manual asks for 50 ft between hydrogen vents and air intakes. That is hard on an aircraft and easy ashore.
6. Use only qualified, clean oxygen parts: no oil, grease or ordinary plastics.
7. Hydrogen flames are nearly invisible, so fit flame detectors as well as gas sensors.

### What to do with the oxygen
- **Vent it safely: the default.** The amounts are small and have little value to us. **Fuel-cell boost:** research only. **Turbine enrichment:** no. **Workshop gas at a base:** possible with proper cylinders and testing.
- **Medical oxygen: not from our own kit.** The US standard requires [at least 99.0% oxygen](https://www.drugfuture.com/Pharmacopoeia/USP35/data/v35300/usp35nf30s0_m59550.html), plus carbon dioxide and carbon monoxide tests for gas not made by air liquefaction (2012 edition; check the current one). The easier "93 percent" grade is [defined as made from air by molecular sieve](https://www.drugfuture.com/Pharmacopoeia/USP35/data/v35300/usp35nf30s0_m59560.html), so ours does not qualify. US charter rules also cover equipment for the [storage, generation or dispensing of medical oxygen](https://www.law.cornell.edu/cfr/text/14/135.91). For aid flights, carry approved oxygen concentrators. They run on solar electricity and involve no hydrogen.

## 9. The scale where it becomes useful
A good tropical site gives about 0.85 kWh per m² of panel per day for portable or floating panels [est].

| Setup | Panel area | Energy per day | Hydrogen per week | Good for |
|---|---|---|---|---|
| Panels fitted to aircraft | 8 m² | about 5 kWh | not worth making | Batteries, radios, pumps |
| Fold-out array | 40 m² | 34 kWh | 4 kg | **Batteries:** two boosts a day, camp power |
| Floating raft | 250 m² | 210 kWh | 26 kg | Fuel-cell camp power, ground tests, drones |
| Shore pilot station | about 600 m² | 500 kWh | 50 kg | Learning, and a small demonstrator |
| **Shore base** | **4,800-6,800 m²** | **4-6 MWh** | **400 kg** | **One hydrogen flight a week** |

**Floating rafts** suffer from waves, salt, birds, theft and drifting lines, and the electrolyzer should stay ashore. A 1 MW unit on a barge did perform ["as high as on land"](https://hydrogeneurope.eu/europes-first-offshore-h2-pilot-saw-electrolyser-performance-as-high-as-on-land/) [claim], but that is a ship-sized platform.<br>
**Supply ship.** It moves the problem and does not remove it: the ship needs the same energy. It suits *delivering* hydrogen, or serving bases without land. A 400 kg gas load needs about 5.3 tonnes of bare cylinders.

### Sizing a base for one flight a week [est]
**How much per flight?** The calculator's typical 695 nm stretch burns about 1,590 kg of jet fuel, reserves included, for about 4,500 kWh at the shaft. A 50% fuel cell with a 93% motor needs at least 290 kg of hydrogen for that. Heavier tanks push it up, so we use 400 kg.

| Item | Gas at 350 bar | Liquid |
|---|---|---|
| Make per day | 57 kg | 66 kg (15% boil-off and transfer loss) |
| Energy per kg | 70 kWh (65.5 + compressor + drying) | 88 kWh (liquefier taken as 20) |
| Electricity per day | 4,000 kWh | 5,750 kWh |
| Solar at 4 kWh per kW per day | 1,000 kW | 1,440 kW |
| Panel area / land | 4,800 m² / about 1.0 ha | 6,800 m² / about 1.5 ha |
| Electrolyzer, day and night | One C30-size unit, 160 kW, plus about 2.6 MWh of battery | One C30-size unit at its limit, plus about 4 MWh of battery |
| Electrolyzer, sun only | Four C30-size units | Four to five, with the liquefier still running all night |
| Pure water / raw seawater | 570 L / up to about 6,000 L per day | 660 L / up to about 7,000 L per day |
| Oxygen to vent | About 450 kg per day | About 520 kg per day |
| Weight on the aircraft | **5.3-7.4 tonnes of tank: impossible** | Possible only with a light liquid tank (report 1) |

- **So a 400 kg flight needs liquid hydrogen,** and we have no verified energy figure for a liquefier this small.
- **For comparison,** the same flight uses about 2,000 liters of jet fuel. A battery flight would need only about 5.8 MWh a week, but the battery would weigh about 25 tonnes at 200 Wh/kg.
- Add at least 30% to the solar field for cloudy weeks, or keep two weeks of storage.

## 10. The best version of the idea
**On the aircraft: a "solar boost" system**
1. A small set of fitted panels, plus a fold-out shore or floating array.
2. A certified-type boost battery of about 11 kWh usable, kept outside the cabin. It is charged by sun, shore power or the engine generators in cruise.
3. An electric motor helping each turboprop for up to two minutes on the water run. On the ground, the battery runs pumps, lights, the watermaker and an oxygen concentrator.
4. About 13 kWh recharges one full boost: one to three days with 5-10 kWh, or under half a day with a 40 m² array.

**At the base: a "Duck Pond" station**
1. Panels, purified water, an electrolyzer on level ground, open-air storage and trained staff.
2. Start at 50 kg a week to run ground equipment and a test aircraft. Expand only when a hydrogen aircraft has a proven liquid tank.

### Verdict per use
| Use | Verdict |
|---|---|
| Solar trickle-charging of batteries | **Yes, now** |
| Solar-charged battery boost for takeoff | **Yes, on a demonstrator first** |
| Making hydrogen aboard while parked | **No** for fuel; possible as a small experiment ashore |
| Making hydrogen aboard in flight for power | **Never adds net power** |
| Stored hydrogen and oxygen boost; direct seawater electrolysis | Research only |
| Liquefying aboard; our own medical oxygen | **No** |
| Windmilling propellers; water-current turbine at anchor | Small bonus; test as battery chargers |
| Shore hydrogen station | **Yes, as the long-term path** |

## 11. Problems and solutions
| Problem | Solution |
|---|---|
| Too little sun on the aircraft | Carry fold-out panels; put large arrays at bases |
| Hydrogen route loses 70-80% | Use batteries for daily energy; hydrogen only for long storage or long range |
| Electrolyzers need level, still ground | Keep them ashore; ask makers for a marine-rated unit |
| Compressor breaks from motion | Make gas at 30-35 bar into hydride or low-pressure tanks ashore; try electrochemical compression |
| Salt, chlorine and scale | Purify first, monitor water quality, stop automatically if it drifts |
| Nightly stops wear cells | Hold a small protective voltage, or run steadily from a buffer battery |
| Gas could collect in the hull | Mount outside and high, interlock airflow, isolate automatically |
| Battery too weak for boost | Buy for power, not energy; precool; limit boost to 60-120 seconds |
| Boost fails during takeoff | Set takeoff limits so the run can be stopped or continued without it |
| Small liquefiers waste energy; remote staff lack training | Share one liquefier among several bases; use certified packaged units with a service contract |

## 12. A safe bench demonstration (concept only)
**Purpose:** show, with measured numbers, how much of the same solar energy returns through a battery and through hydrogen.
- **Place and people:** a university or commercial hydrogen laboratory, run by its qualified safety lead under its own approvals. Not a home, garage, hangar or boat.
- **Equipment:** complete, certified commercial units only: small electrolyzer, maker-approved low-pressure storage, packaged fuel cell, packaged battery. No home-built cells, modified pressure parts or mixed gas. The lab's own system vents the oxygen.
- **Method:** a programmable supply replays our 10 kWh sunlight day, scaled down. Meters record energy in, hydrogen made, water used and energy out.
- **Boost and motion:** the battery alone drives a motor on a stand through a two-minute takeoff profile. The electrolyzer maker does any motion test.
- **Expected result [est]:** battery about 86%, hydrogen 20-30%. Treat a hydrogen result above 40% as a metering error until checked. If it passes, a licensed firm designs a 50 kg-per-week shore pilot.

## 13. Not verified
- **Refused or failed to open, so not used:** *Energy Observer*'s own results pages, including a reported total of 1.3 tonnes of hydrogen made; the EU review of direct seawater electrolysis; US trade regulator documents on HHO devices; outdoor results for panels that split water directly; approved water-injection ratings for current turboprops; papers measuring fuel-cell gain on oxygen.
- **No figure found:** energy use of a 20-70 kg per day liquefier; aircraft approval of any electrolyzer; efficiency of the Boeing-IHI flight.
- **Our weakest estimates:** boost battery weight, the 300 kg onboard kit weight, water-injection weight, the 20 kWh/kg liquefier, and the 300 kW boost need. Hull tests must set that last number.
