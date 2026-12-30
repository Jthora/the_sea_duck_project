# Batteries and an aircraft designed around electric power

*Research report. Last edited 2026-12-29 15:19 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. Screening work, not design approval. This file covers what [report 2](../future-energy/2-batteries-and-electric.md) missed or judged too narrowly. Read report 2 first.

**Labels.** [measured]; [claim] = company, press or catalogue; [model]; [target]; [est] = our arithmetic; [N] = seen only in a search excerpt, not opened. **Cell** = one battery unit. **Pack** = finished battery with casing, cooling and fire protection. **L/D** = lift divided by drag; higher is sleeker. **1C** empties a battery in one hour, 10C in six minutes. **nm** = nautical miles.

## Short answer

1. **Report 2 was too harsh on range.** It counted some losses twice. Corrected, its own best airframe goes from 54 to about **95 nm** after a 30-minute reserve, with 1,000 kg and a 260 Wh/kg pack [est]. The ordinary airframe is still poor: about 18 nm.
2. **120 nm with 1,000 kg is an airframe problem more than a battery problem.** It needs about 265 Wh/kg at pack level, *if* the aircraft is 50% empty weight and L/D 16. Nobody has built a flying boat that good at our size.
3. **300 nm all-electric needs about 475-600 Wh/kg packs. 695 nm needs about 1,000-1,250.** No aircraft pack is near the first figure. The second needs a new kind of battery.
4. **The best use of batteries today is an electric aircraft with a small fuel generator.** On paper one airframe covers all three legs with 1,000 kg: 120 nm on battery, 300 nm about 40% electric, 695 nm on fuel with most of the battery left ashore.
5. **Three ideas deserve cheap tests now:** put boost power on its own small propellers, keep the reserve in a separate rarely used pack, and use the parked propellers as wind chargers.
6. **The first Sea Duck should still use turboprops.** Nothing here changes that.

## 1. What report 2 counted twice

| Item in report 2 | The problem | Fix | Effect on its "stretch" case |
|---|---|---|---|
| 60 kWh takeoff and climb allowance (sections 7-8) | 48 kWh of it is height energy. The glide down gives nearly all of it back as distance | Charge about 24 kWh: 12 for the water run, 12 for imperfect descents | 54 to 63 nm |
| Reserve flown at 140 knots | European-style rules use [30 minutes at holding speed](https://regulatorylibrary.caa.co.uk/965-2012/Content/Document%20Structure/07%20NCO/3%20AMC/AMC1%20NCO%20OP%20125%20b%20Fuel%20energy.htm) for day visual flight. At 110 knots that is 55 nm, not 70 | Use the rule of the country. **US rules say normal cruise speed: subtract about 10 nm from our visual-reserve results** | 63 to 78 nm |
| 20% of charge never used, *plus* a full reserve | The 20% protects battery life. A reserve is almost never flown, so it can use part of it | Count half of that 20% toward the reserve | 78 to **95 nm** |

**The third fix has support and a warning.** A NASA model finds low charge is [feasible for contingency use, including the end of the reserve](https://ntrs.nasa.gov/citations/20240007599) [model]. It also finds the truly unusable share is set by the power needed to abandon a landing and climb away. That share ranged from **5% to 44%** depending on assumptions. An old, cold pack could erase this gain. *Cheap test:* discharge aged cells on our flight profile, then demand climb power at 10% charge.

**Formula used** (still air, no routing allowance):<br>
`range = (pack kg x Wh/kg x 0.81 / 1000 - 24) / kWh per nm - 55`, where 0.81 = 0.90 aged x (0.80 + 0.10).<br>
Energy use follows report 2: 5.3 kWh/nm at L/D 11, 4.2 at 14, 3.7 at 16, all at 8,618 kg.

## 2. Is a born-electric flying boat realistic?

**Why the shape changes.** A battery aircraft is mostly battery, so the wing grows while the hull stays sized for 1,000 kg of cargo. A TU Delft and Elysian paper shows this [raises L/D and lowers the empty share](https://pure.tudelft.nl/ws/portalfiles/portal/173364124/wolleswinkel_et_al_2024_a_new_perspective_on_battery_electric_aviation_part_i_reassessment_of_achievable_range.pdf) with no new technology [model]. In its example, raising energy from 15% to 45% of weight lifts L/D from 17.7 to 20.5. It says small aircraft gain less.

**Lift-to-drag.** We fitted a simple drag curve to the calculator (L/D 10.7 at 160 knots, 61 m² wing). Then we applied report 3's drag cuts for floats and hull, and stretched the wing to 27-29 m [est].

| Shape | 110 kt | 130 kt | 140 kt | 160 kt |
|---|---|---|---|---|
| Today's shape | 13.7 | 13.2 | 12.6 | 11.0 |
| Low-drag hull, retracting floats, aspect ratio 12-14 | 18-19 | 17-18 | 16-17 | 14 |

We use **16** at about 130 knots. This is optimistic: it assumes every drag cut in report 3 works together. Slower flight does much of the work.

**Empty weight.** Report 2 (section 8) said no flying boat in our list is lighter than 54% empty. A wider search finds some:

| Flying boat | Empty / maximum weight | Share |
|---|---|---|
| [Dornier Do J Wal](https://en.wikipedia.org/wiki/Dornier_Do_J), 1920s, close to our size | 3,630 / 7,000 kg | **52%** |
| [Sikorsky S-42](https://en.wikipedia.org/wiki/Sikorsky_S-42), 1934 | 8,965 / 17,237 kg | **52%** |
| [Martin JRM Mars](https://en.wikipedia.org/wiki/Martin_JRM_Mars), 75 tonnes | 75,573 / 165,000 lb | 46% |

So 50% is not fantasy. But the first two had no wheels, modern avionics or modern crash rules. **50% is a stretch goal; 46% is a research goal.** *Cheap test:* a part-by-part weight estimate, done twice as the README asks, with today's and expected printed properties.

## 3. All-electric range, reworked

**Range in nm after a 30-minute visual reserve, 1,000 kg cargo, 200 kg crew [est].** Brackets show 500 kg cargo.

| Airframe (battery at 1,000 kg cargo) | 176 (flown today) | 260 (likely 2032) | 350 (high 2032) | 450 |
|---|---|---|---|---|
| Trend: 63% empty, L/D 11 (1,970 kg) | 0 (6) | 18 (38) | 45 (72) | 75 (109) |
| Report 2 stretch: 50%, 14 (3,110 kg) | 45 (62) | 95 (120) | 149 (183) | 209 (253) |
| **Born-electric: 50%, 16** (3,110 kg) | 59 (79) | **117 (145)** | 178 (217) | 247 (297) |
| Research goal: 46%, 16 (3,450 kg) | 73 (92) | 136 (165) | 205 (244) | 281 (331) |

A steady 10-knot headwind costs about 8%. Bad-weather flying needs an alternate and 45 minutes, which batteries still cannot carry; see section 4.

**What must be true: pack Wh/kg needed for 1,000 kg [est]**

| Leg | Trend airframe | 50% empty, L/D 14 | 50%, L/D 16 | 46%, L/D 16 | Verdict |
|---|---|---|---|---|---|
| **120 nm**, visual reserve | 600 | 300 | **265** | 240 | Battery close; airframe unproven |
| 120 nm, fuel generator for bad-weather reserve | 660 | 280 | **245** | 215 | Same |
| **300 nm**, visual reserve | 1,200 | 600 | **530** | 475 | Needs the next battery generation |
| 300 nm, fuel generator reserve | 1,610 | 685 | 590 | 525 | Same |
| **695 nm**, visual reserve | 2,525 | 1,260 | 1,105 | 995 | Needs metal-air class storage |

**Our odds [judgement].** A certified aircraft pack of 265 Wh/kg by 2032: about 45%, in line with report 2. A certified, clean-sheet flying boat using it by 2032: under 5%, because the airframe takes longer than the battery. An aircraft pack of 500 Wh/kg or more in service: under 2% by 2032, perhaps 25% by 2037.

**For the owner's view:** in 2026 a [5.7-tonne battery aircraft](https://carnewschina.com/2026/12/08/catls-350-wh-kg-condensed-state-battery-powers-worlds-first-5-ton-evtol) completed its transition flight, and crewed aircraft flew on solid-state cells. **Against it:** the US regulator had [certified no crewed electric aircraft by March 2026](https://files.gao.gov/reports/GAO-26-107816/index.html).

## 4. The generator hybrid closes all three legs

**Setup.** Motors turn all propellers. A battery feeds them. One 600 kW-class turbine generator (250 kg allowed) and 218 kg of fuel cover report 2's full 205 nm bad-weather reserve. For longer legs, swap battery for fuel and run the generator in cruise, where the aircraft needs about 480 kW.

**Born-electric airframe, 260 Wh/kg pack, 1,000 kg cargo [est]:**

| Leg | Battery aboard | Trip fuel | Share flown on battery |
|---|---|---|---|
| 120 nm | 2,640 kg | 0 | 100% (limit 128 nm) |
| 300 nm | 2,450 kg | 195 kg | About 40% |
| 695 nm | 2,000 kg | 635 kg | About 14% |

- **On 695 nm the battery saves nothing.** A lighter turboprop version of the same airframe would burn about the same. Leave most packs ashore and take cargo.
- **Break-even distance, with motors counted [est]:** about 210 nm today (matching report 2), 310 nm at L/D 16, and 540 nm with a 450 Wh/kg pack. Better shape helps hybrids as much as better batteries do.
- **Hardware:** Electra and Safran have a [600 kW unit for the EL9](https://www.flightglobal.com/aerospace/electra-and-safran-power-ahead-towards-el9-first-flight/166640.article) (link from report 3). A bench run in July 2026 is reported [N]. None is certified.
- **Main problem:** will a regulator accept the generator as the reserve? *Solution:* prove in-flight starts and keep enough charge to land if it fails. *Test:* a paper safety case and an early regulator meeting.

## 5. Split the battery by job

A single pack must be light, powerful, long-lived and safe. Three smaller jobs are easier.

### Boost: 300 kW for two minutes (11 kWh)

| Pack | Power per kg of pack | Weight for 300 kW [est] | Maturity |
|---|---|---|---|
| Pipistrel Velis (report 7) | 0.41 kW/kg | 770 kg | **Certified** |
| [Rolls-Royce Spirit of Innovation](https://www.batterydesign.net/spirit-of-innovation/) | 0.84-0.9: 400 kW from 450-475 kg | 355 kg | Flown 2021 [N for 400 kW] |
| [Airbus EcoPulse](https://www.airbus.com/en/newsroom/news/2022-03-airbus-high-voltage-battery-technology-prepares-for-ecopulse-flight-test) | 1.0: 350 kW, about 350 kg, 800 V [claim] | 315 kg | Flown to 2024 |
| [UK target for this exact job](https://www.ati.org.uk/wp-content/uploads/2026/09/ATI_INSIGHT_Battery_Requirements_SEP26.pdf): over 5C for 1-2 min, 10-50 kWh, over 300 Wh/kg | Over 1.5 [target] | 210 kg | Service 2035 |
| New [Amprius SA88 cell](https://amprius.com/documents/Amprius_Product_Catalog.pdf), 10C, 365 Wh/kg | 3.4 per cell [claim]; about 2.0 per pack [est] | 160 kg | Cell on sale; no aircraft pack found |
| [2026 Formula 1 pack](https://www.batterydesign.net/formula-1-battery-rules/) | About 10: 350 kW, 35 kg | Not usable | Race only |

- **This answers report 7's open question.** Flown packs give about 1 kW/kg, so plan 315-355 kg today. The 150 kg end needs a new pack. Motors and cables add about 150 kg.
- **The race pack shows chemistry is not the limit.** Fire containment and life are. SA88 is rated for only 200 full cycles.
- **A trip battery already has the power.** At 4C, any pack above 75 kWh gives 300 kW. A separate boost pack makes sense only on a turboprop aircraft.
- *Test:* a 1 kWh module at 10C for two minutes, five times, hot, then a fire-spread test at a qualified laboratory.

### Reserve: a separate pack that is almost never used

Trip packs are derated for daily wear. A reserve pack is not worn, so it can use the lightest short-lived cells. A 30-minute reserve at 110 knots needs about 200 kWh (405 kW) [est].

| Reserve source | Weight [est] | Comment |
|---|---|---|
| Part of a 260 Wh/kg trip pack | 1,080 kg | Report 2's method |
| **Low-cycle silicon cells** at [445 Wh/kg](https://amprius.com/documents/Amprius_Product_Catalog.pdf) [claim, at a slow 10-hour rate], 315 as a pack | **750 kg** (more at 1C) | 1C limit: must share the load with the trip pack's last charge. Rated 200-300 cycles, which hardly matters here |
| Single-use lithium-fluoride cells on sale, about 350 Wh/kg at 2C [N] | 870 kg | No gain with today's product |
| Lithium-fluoride module at [700 Wh/kg](https://arpa-e.energy.gov/sites/default/files/2026-01/JOULES-1K_Phase%202_project_descriptions_Final.pdf) [target] | 305 kg | Phase 1 validated over 1,000 Wh/kg per cell. A 1 kWh module is now funded |
| Turbine generator and fuel | **315 kg** | Lightest today, and lasts longer if more fuel is added |

**Lesson:** report 2 rejected 1C silicon cells as too weak for a water takeoff. That is right for the trip pack and wrong for the reserve. *Problem:* a pack nobody uses may hide a fault. *Solution:* a short load check before each flight and fixed replacement dates. *Test:* store cells full for a year and measure the loss.

## 6. Chemistries, briefly

| Type | Evidence at end of 2026 | Verdict |
|---|---|---|
| Semi-solid | 350 Wh/kg cells in the 5.7 t Matrix. Pack figure undisclosed | **Baseline for 2030** |
| Lithium-metal, solid-state | [410 Wh/kg cells](https://newatlas.com/aircraft/helios-horizon-first-crewed-solid-state-flight-aviation/) flown with a pilot, June 2026 [claim]. Factorial claims [450 per cell](https://dronexl.co/2026/11/18/factorial-faero-drone-battery-platform-anode-free/) | Watch; ask for pack weights |
| Lithium-sulfur | A 382 Wh pack flew a drone for almost two hours in 2026 [N]. No pack Wh/kg or life published | Watch as a reserve pack |
| Aluminium-air | NASA tests ran at [1-5 mA/cm²](https://ntrs.nasa.gov/api/citations/20240015103/downloads/Al-air%20Battery%20for%20SUSAN_SciTech%20Paper_AIAA_2025A.pdf) and called high-rate use a challenge [measured, lab]. One prototype gave [66 Wh/kg](https://eprints.soton.ac.uk/465912/) [N]. Both aluminium projects in the US [1,000 Wh/kg programme](https://arpa-e.energy.gov/sites/default/files/2025-04/ARPA-E%20Project%20Descriptions_PROPEL-1K_R25.1.pdf) are absent from its phase 2 list | **Test as shore or camp power only** |
| Zinc-air, iron-air | No flown pack found. About 400 Wh/kg per zinc cell at low power [N] | Drop for flight |
| Lithium-air | [1,000 Wh/kg prototype](https://aviationweek.com/aerospace/advanced-air-mobility/air-energys-lithium-air-battery-could-enable-bigger-electric) [claim]; cell or pack not stated. A 1 kWh module is funded | **Watch closely.** The only battery class that reaches 695 nm |
| Structural battery | [73 Wh/kg, 78 W/kg, 100 GPa](https://research.chalmers.se/en/publication/555315) [measured, lab]. 300 kg of panels would add about 22 kWh, or 5 nm, at 23 kW | Drop for propulsion; good for sensors |

**The practical version of a structural battery is the pack box.** Casings are 25-35% of pack weight, or 800-1,100 kg here. If the box also acts as wing or nacelle structure, saving a quarter gives 200-275 kg [est], about 10-15 nm. Vaeridion is building [battery modules into its wing](https://aviationweek.com/aerospace/advanced-air-mobility/vaeridion-sees-integrated-battery-wingbox-key-electric-airliner), with first flight due in 2027. Printing suits these shapes. *Problem:* damaged structure then means a damaged battery. *Solution:* let the box share load but never be the only path. *Test:* one printed wing-box bay, loaded and then burned.

## 7. Where the battery goes, and swapping it

| Place | For | Against | Use |
|---|---|---|---|
| **Nacelles and front of booms** | High, dry, vented, eases wing bending, away from people | Harder to reach from a dock | **Fixed or semi-fixed trip pack** |
| **Hold, on rails, through the ramp** | Uses cargo gear; trade cargo for range trip by trip | Fire near people and cargo; balance | **Swap modules**, behind a sealed, vented bulkhead |
| **Low in the hull as keel** | Lowers balance point about 0.9 m for 3,000 kg [est] | Slamming, flooding, hard to inspect | **Not recommended** |

**Why not ballast?** At 8 degrees of heel that 0.9 m gives about 11 kN·m, the same as roughly 110 kg of float lift 10 m out [est]. That trims a float; it does not replace it. *Test:* move weights in a scale hull and measure heel.

**Swapping.** Eight modules of about 390 kg fit a small loader. Allow 10% extra for frames and connectors, which cuts 117 nm to about 100 nm [est]. MD Aircraft plans [interchangeable batteries](https://www.ainonline.com/aviation-news/futureflight/2026-10-12/flyone-provisionally-signs-10-upcoming-mda1-eviators) on its nine-seat MDA1, and China's RX1E-A is listed with battery swap [N]. We found no certified cargo aircraft doing it.
- **What it buys us:** fast turnarounds, slow gentle charging ashore, new chemistries without a new aircraft, and power for a clinic or camp. A 3-tonne pack holds about 800 kWh.
- **Main problem:** salt on high-voltage connectors. *Solution:* each module isolates itself, and the plug is dead until locked and tested. *Test:* 500 wet, salty connect cycles on one plug pair.

## 8. Propellers built for water

**The big finding: propeller area beats boost power.** At the hardest point of the water run, report 3's low-drag hull needs thrust of about weight / 2.9, or 29 kN at 8,618 kg. We used simple momentum theory with 75% efficiency at about 20 knots [est].

| Layout | Disc area | Shaft power for 29 kN |
|---|---|---|
| Two 2.6 m propellers | 10.6 m² | 1,510 kW |
| Six 2.0 m | 18.8 m² | 1,190 kW |
| Eight 1.8 m | 20.4 m² | 1,155 kW |

**So put the 300 kW boost on its own propellers.** With 1,365 kW on the main pair, thrust at 20 knots changes as follows [est]:
- Boost through the same two propellers: **+15%**.
- Boost through four small 1.5 m propellers on the outer wing: **+30%**, plus extra lift from the blown wing.

This keeps the twin-engine look, since the small propellers fold flat in cruise. It leaves certified engines untouched. It also gives thrust that survives an engine failure. A larger turboprop still weighs less for the same push, so this must win on short water runs and safety. *Problem:* spray and lost lift if blowing stops. *Test:* a 1:8 powered model in a towing tank, with and without the small propellers.

**Smaller main propellers also clear the water.** The [dimension study](../sea-duck-dimensions.md) found only 12-15 inches of clearance against an 18-inch guide. Going from 2.6 to 1.8 m adds 16 inches [est]. This needs an all-electric or generator layout.

**Turning the propellers on the water**
- **Useful:** instant start, reverse, steering by unequal thrust, and no idling engine at the dock. Lock them electrically and mechanically before people approach.
- **Landing recovery is tiny:** all the motion energy at 60 knots is about 1 kWh [est].
- **New idea: parked propellers as wind turbines.** Two 2.6 m propellers in a steady 15-knot wind give about 6-15 kWh a day; eight 1.8 m give 12-29 [est, 10-25% capture]. At 10 knots, about 2-9. Report 7's fitted panels give about 5. We found patents but no measurements. *Problems:* noise, blade strikes, poor blade shape in reverse flow, sheltered moorings. *Solutions:* reverse pitch, low speed, guarded zone. *Test:* spin a spare electric propeller on a truck and log power.

## 9. Salt water, high voltage and charging afloat

- **Batteries can live in seawater.** Kraken sells packs [cast in silicone with no outer housing](https://www.krakenrobotics.com/wp-content/uploads/2024/09/KRS-GRP-COM-BRO-010-SeaPower-Rev-1.0.pdf), about 145 Wh/kg, for deep-sea robots [claim, N]. Aircraft fire rules are different, but the sealing method is worth borrowing. Report 2 missed this.
- **Short dips may be the dangerous ones.** Reported tests found that brief or brackish exposure can leave energy inside that ignites later [N]. *Solution:* split each 800 V string into blocks under 60 V when the aircraft is off or wet, with drains, leak sensors and a quarantine plan. *Test:* one 1-5 kWh module in full salt, brackish and fresh water, watched for weeks. No aircraft pack test was found.
- **Megawatt charging at a mooring already works for ships.** Charge Offshore connected in [waves up to 1 m within about 3 minutes](https://www.offshore-mag.com/vessels/article/55362422/charge-offshore-what-offshore-trials-reveal-about-charging-electric-ctvs-and-sovs). Its 2 MW unit ran at full power for four hours in a workshop [claim]. The sea trial used a smaller battery.
- **Contactless plugs suit salt.** Norway's SINTEF tested [50 kW with no exposed contacts](https://www.sintef.no/en/latest-news/2026/a-new-plug-and-play-solution-enables-offshore-charging-for-electric-ships-at-sea/) [measured]; 5 MW is planned.
- **A floating base exists.** AutoFlight showed a [floating platform with solar, storage and charging](https://english.shanghai.gov.cn/en-Strength-Scitechcenter/20251125/f53e1ed954a24bd5959463269d3da21e.html) in November 2025 [claim].

**What this changes for a flying boat.** A 120 nm hop uses about 465 kWh. At 2 MW that is roughly 15-20 minutes, at about 2.5C [est]. A moored barge with a 5 MWh container covers about ten hops. **Island chains then become a string of 50-120 nm flights, not one 300 nm flight.** This works in lagoons and harbours. It does not make the open Pacific leg safe, because ocean swell is not a planned stop.

## 10. Problems, solutions, tests

| Problem | Solution | Cheapest decisive test |
|---|---|---|
| 50% empty weight unproven | Boxes as structure, smaller hold, no spare fuel system | Part-by-part weight estimate |
| L/D 16 unproven | Low-drag hull, retracting floats, 27-29 m wing, 130 knots | Flow simulation checked against NACA data, then a glide test |
| Weak power at low charge | Size by abandoned-landing power; share load with reserve pack | Aged-cell profile test |
| Battery wears out in 1-2 years | Swap and lease; reuse ashore | Cost model with real quotes |

## 11. What earlier files should change

1. **Report 2, sections 7-8:** replace the 60 kWh allowance with about 24, and stop adding a full reserve on top of the full 20% margin. Show results for both US and European reserve rules.
2. **Report 2, section 8:** "no flying boat is this light" should add the Do J and S-42 at 52%.
3. **Report 2, section 2:** note that 1C silicon cells may suit a reserve pack.
4. **Report 7, section 6:** use about 1 kW/kg [flown] for boost packs, and compare boost on separate propellers.
5. **Report 3, section 8:** the 150 kg boom bays and 300 kg hull bay suit boost only. An electric sibling needs 2,500-3,500 kg of battery space, so treat it as a new wing and hold, not a refit.

## 12. Next steps

1. Add these corrected battery and generator modes to the sizing tool, then check them against a flown electric aircraft.
2. Build one powered hull model for section 8, and run the salt and 10C module tests at one laboratory.
3. **Start a born-electric sibling only when** a flown pack is independently weighed at 280 Wh/kg or more *and* our weight estimate stays below 52% empty.

## Not verified

- **Refused or failed to open:** maker data sheet for the single-use lithium-fluoride cell; a 2026 paper on 600 Wh/kg fluoride cells; vehicle seawater test report; Safran's generator page; full articles on Vaeridion, MDA1 and Air Energy. Weights and L/D for those aircraft are unknown to us.
- **Not found:** certified boost pack above 0.41 kW/kg; seawater test of any aircraft propulsion pack; study of a small blown-wing flying boat with crew; swap time for any aircraft; measured output of a parked propeller; any US rule change on battery reserves.
- **Reported but unconfirmed:** the Matrix is said to need [over 1,500 kW](https://www.electrive.com/2026/08/10/catl-tests-350-wh-kg-battery-for-evtols/) from its battery in vertical takeoff [N]. If so, high-power large packs are further along than our table shows.
- **Weakest numbers here:** L/D 16, 50% empty weight, 10% usable margin at low charge, 250 kg generator and the propeller thrust model. Historic weights come from Wikipedia and need checking in original sources.
