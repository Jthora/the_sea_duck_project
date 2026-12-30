# Engines, fuel cells, motors and heat: what the first reports missed

*Research report. Last edited 2026-12-29 15:22 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. This file covers the machines that turn fuel into propeller power, and what to do with their heat. "R1" to "R7" are the [future-energy](../future-energy/) reports. Files 3, 4 and 6 are in this folder.

**Labels.** [measured], [claim] (company or press), [model] (someone's calculation), [target], [est] (my arithmetic), [N] (seen only in a search excerpt).
**Terms.** *kW/kg* is power per kilogram; higher is better. *Efficiency* is useful power out divided by fuel energy in. *PEM* is the car-type fuel cell, about 80°C. *Solid oxide* is a ceramic fuel cell, 600-900°C. *LH2* is liquid hydrogen.

## 1. Short answer

1. **A flying boat has a cooling advantage nobody used.** Its hottest moment, takeoff, happens while the hull is in water. Use the water, then boil off a little stored fresh water in the climb. The radiator can then be sized for cruise. A new study puts the prize at 7% of fuel-cell output in cruise [model].
2. **R1's fuel-cell cooling drag (4-7%) is only right if we do that.** A radiator sized for a hot-day takeoff costs about 11% in cruise and 15% at takeoff [model].
3. **Liquid hydrogen's cold is worth using, but only in the right place.** It can absorb all the motor and wiring heat. It covers only about 7% of fuel-cell heat. Best use in a turbine: warm the hydrogen with exhaust, for about 5% less fuel [est].
4. **Solid oxide needs about 1 kW/kg as a complete add-on system before it pays on 695 nm, and over 2 at 300 nm [est].** The best documented aircraft design is 0.3 [model]. Watch it; do not design around it.
5. **Two engines joined together beat one big generator for the first aircraft.** Joined engines keep both propellers turning after a failure. They may also let one engine rest in cruise.
6. **Superconducting motors are real but early.** They matter most for a later blown-wing hydrogen version, where they could remove most of the electrical loss.

## 2. The bar every new machine must clear

A better converter saves fuel but adds weight. So the test is simple: **does it save more fuel than it weighs?**

Baseline: 0.58 lb of fuel per horsepower-hour is 23.7% efficiency, from fuel to propeller shaft [est].

**Case A: an add-on unit.** The turboprops stay for takeoff. The unit supplies part of cruise through a motor (0.25 kg per kW). It is 55% efficient, then 93% through the motor. Each kWh saves (1/0.237 - 1/0.51) / 11.94 = 0.19 kg of kerosene.

| Leg | Hours carried, with reserves | Kerosene saved per kW | Complete-system kW/kg needed to break even [est] |
|---|---|---|---|
| 120 nm | 2.3 | 0.43 kg | 5.4 |
| 300 nm | 3.6 | 0.68 kg | **2.3** |
| 695 nm | 6.5 | 1.23 kg | **1.0** |

**Case B: it replaces the turboprops.** It is sized for cruise (850 kW), with a 2 kW/kg battery for takeoff. Break-even rises to 3.2 kW/kg at 300 nm and 1.4 at 695 nm on kerosene [est].

**Lessons**
- **Efficient but heavy machines belong on long legs.** On island hops they lose, however efficient they are.
- **A fuel cell added to turboprops saves no useful weight with a 25% LH2 tank.** With a 35% tank it needs 2.3 kW/kg at 695 nm [est]. A 2026 study of a 30-seat aircraft agrees in direction: 14% less kerosene, but [685 kg more empty weight](https://www.mdpi.com/2226-4310/13/8/724), even with 2.5 kW/kg cells assumed for 2035 [model].
- **Tank break-even is 36%.** Below that, reserve fuel weighs less as kerosene. Above it, hydrogen wins on weight too [est]. File 4 shows the payload effect of kerosene reserves.

## 3. The machines compared

"System" means everything needed except the fuel tank.

| Machine | System kW/kg | Cruise efficiency to propeller shaft | Heat and drag | Life | Salt | Maturity |
|---|---|---|---|---|---|---|
| **Turboprop** (PT6A class) | About 3 installed [est, R1] | 24% [est] | Heat leaves in exhaust | Thousands of hours | Known: [daily rinse, weekly desalination wash](https://www.rtx.com/prattwhitney/blogs/airtime/2019/04/24/4-maintenance-best-practices-for-preventing-salt-air-corrosion) at Harbour Air | Certified |
| **Turbine with exhaust heat exchanger** (recuperated) | About 1.9: [50-60% heavier engine](https://ntrs.nasa.gov/api/citations/19770011211/downloads/19770011211.pdf) [model] | About 30%: [22% less fuel](https://ntrs.nasa.gov/api/citations/19770011211/downloads/19770011211.pdf) [model] | Bulky; small drag | Heat cycling is the worry | Fine passages foul; no seaplane data found | 104 kW flown; 5,500 hp ground-tested |
| **Hydrogen turboprop, exhaust-warmed fuel** | About 2.5 [est] | About 25% [est] | Ice risk on cold parts | Unknown | As a turboprop | Megawatt class flown once [claim, R1] |
| **Diesel generator** | [350 kg dry for 327 kW](https://www.airframer.com/news/release/red-aircraft-and-helix-create-ultra-light-series-hybrid-generator-for-aviation): 0.93, before radiators [claim] | About 33% [est] | Small radiator | Engine core certified | Moderate | Generator in development |
| **Free-piston generator** | [22 tons per 250 kW unit](https://www.mainspringenergy.com/product): about 0.01 [claim, ground unit] | 46% electrical [claim] | Radiator | Long, stationary | Unknown | On sale for ground use |
| **Rotary engine** | Up to [1.5 hp/lb](https://www.sbir.gov/success/sbir-success-story-liquidpiston), 2.5 kW/kg bare engine [claim] | No independent figure found | Radiator | Short; seals wear | Unknown | Small units tested |
| **Low-temperature PEM** | 0.5-0.75 today; [modelled at 0.74](https://elib.dlr.de/221308/1/1-s2.0-S0196890425014608-main.pdf) without pipes, valves or frame | 42% [est] | Worst: big radiator at 80°C | 8,000+ h is [H2FLY's overhaul goal](https://backend.ainonline.com/sites/default/files/article_export/rtf/H2Fly_Chases_Hydrogen_Propulsion_Power_Density_Boost-08-09-2026.rtf) [target] | Poor (R1, section 8) | Small aircraft flown |
| **High-temperature PEM** | No measured system value found. [2.5 kW/kg was cell level](https://zeroavia.com/htpem-fuel-cell-testing/), 2023 [claim] | 40-45% [est] | About 2.8 times easier to cool [est] | Weak: see section 5 | No test found | 20 kW module tested |
| **Solid oxide plus turbine** | [0.30](https://ntrs.nasa.gov/api/citations/20190033418/downloads/20190033418.pdf) at 120 kW [model] | 51-58% [est from model] | Heat leaves in exhaust | Slow start; cracks | [Salt air peeled the electrode](https://eld.bl.uk/catalog/100176590043_0x000001) in long tests [measured] | Lab and models |

## 4. Solid oxide fuel cells with a turbine

**How it works.** The hot ceramic cell makes most of the electricity. Its exhaust then drives a turbine. It can run on hydrogen or, with a fuel processor, on kerosene-type fuel.

**Why it is tempting.** It uses today's fuel network, needs no large radiator and is twice as efficient as our turboprop.

- **Best aircraft design found:** NASA's FUELEAP. 120 kW, 397 kg with battery, [302 W/kg and 62% efficiency](https://ntrs.nasa.gov/api/citations/20190033418/downloads/20190033418.pdf) on diesel. The lower-risk version gave 281 W/kg and 55% [model]. Scaled to our 850 kW, that is about 2,800 kg. It cannot fit.
- **3D printing matters here more than anywhere else.** Denmark's DTU printed a one-piece ceramic cell with [over 1 W per gram](https://ideas.repec.org/a/nat/natene/v10y2025i8d10.1038_s41560-025-01811-y.html) and no metal plates or seals [measured, lab]. Metal is [over 75% of a normal system's weight](https://www.eurekalert.org/news-releases/1098626) [claim]. A 2026 paper reports a finned tube at [1.2 W per gram](https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2026.04.010) [N].
- **Do not over-read that.** 1 W per gram is the *cell*. If the rest of the system weighs twice as much as the cell, the result is about 0.33 kW/kg [est]. We need cells near 3 W per gram, or almost no surrounding equipment.
- **Europe is studying our size.** [FlyECO](https://www.dlr.de/en/el/research-and-transfer/projects/current-projects/flyeco) covers a 1 MW hydrogen turbine and solid oxide system for small regional aircraft. It ends this month. Its demonstrator is part hardware, part simulation, at readiness level 3 of 9.
- **A US project** claims [over 3.2 kW/kg and a 30-minute start](https://www.osti.gov/biblio/2570570). The wording reads as a projection, not a test.

**Main problem:** weight, then slow heating and cracking. **Solution:** a small unit inside a normal turbine's hot section, kept warm between flights, with the turbine doing takeoff alone. **Cheap test:** give a printed cell our flight profile: 50 heat cycles, vibration and salt mist. Stop if it loses over 5% power.

**Verdict: watch.** Raise it when a complete system above 50 kW is weighed at 0.8 kW/kg or better.

## 5. Fuel-cell heat: use the water we sit on

**The size of it.** A cruise-sized cell gives 860 kW of electricity at 45% efficiency. It sheds 860/0.45 - 860 = **1,050 kW of heat** [est]. The battery covers the extra takeoff power.

**What a radiator costs.** A Chalmers study of an ATR 72-size aircraft gives the [clearest numbers found](https://research.chalmers.se/publication/554837/file/554837_Fulltext.pdf) [model]:

| Radiator designed for | Share of fuel-cell output used in cruise | At takeoff |
|---|---|---|
| Cruise only | **4.3%** | cannot cope |
| Hot-day takeoff too | **11.3%** | 15.2% |

A German DLR paper is gloomier: cooling is [20-25% of total drag](https://elib.dlr.de/224520/1/engproc-133-00145.pdf) in typical concepts [model]. Both agree on the cause: takeoff.

**The flying-boat answer: three heat sinks in turn [est]**

| Phase | Heat goes to | Size |
|---|---|---|
| Water run, about 30 s | A double-skin panel in the hull bottom near the step | 1,050 kW / (200-325 kW per m²) = **3-5 m²** in firm contact at 20 m/s |
| Climb, about 90 s | Boiling stored fresh water at [about 0.67 kWh per kg](https://elib.dlr.de/224520/1/engproc-133-00145.pdf) [model] | 26 kWh / 0.67 = **about 40 kg of water** |
| Cruise | A small ducted radiator, plus LH2 cold | Sized for the easy case |

- **Panel arithmetic.** Water side about 25 kW/m² per degree (standard flat-plate formula), 2 mm aluminium skin, coolant side 5-10. Overall 4-6.5, times a 50-degree difference.
- **File 6 estimates 12-25 m²** and warns that contact is lost as the hull rises. Its case is about 2 MW, against 1.05 here. Contact area is the real unknown, so carry enough water (about 55 kg) to cover the whole two minutes alone. The hull panel is then a bonus, not a safety item.
- **The water is free.** In cruise the cell uses about 57 kg/h of hydrogen and makes 8.9 times that, 510 kg/h, of water. Most leaves as vapour. Catching 10% for one hour refills the tank.
- **What it buys:** 7 points of fuel-cell output in cruise. At takeoff, 15% of 860 kW is about 130 kW that no longer fights the radiator.
- **There is a precedent.** The 1931 Supermarine S.6B racing seaplane used its [floats as extra radiators](https://en.wikipedia.org/wiki/Supermarine_S.6B) with an engine of about 2,300 hp. Flown, though only for short races.

**Problems and fixes.** Salt scale and dents: fresh-water rinse, thick outer skin, several separate circuits so one leak is survivable. Hot panel on a beach or trailer: automatic shut-off. Missed approach soon after takeoff: water for two climbs. An 80°C cell cannot boil water at normal pressure: a small pump must lower the pressure, as the DLR paper describes.
**Cheap test:** a 0.25 m² heated panel under a towed hull model or fast boat. Measure kW per m² against speed. Kill the hull panel if it averages under 100 kW/m²; keep the boiling water.
**Verdict: pursue now.** It also helps battery and motor cooling, whatever the fuel.

**High-temperature PEM.** At 160°C on a 35°C day, the cooling difference is 125 degrees against 45 for normal PEM. That is 2.8 times easier [est]. Its weakness is life. One study measured [14 microvolts per hour at steady 160°C, but up to 76 with heat cycling](https://vbn.aau.dk/ws/files/761483921/1-s2.0-S0378775324013636-main.pdf) [measured, cells]. At 76, a 0.65 V cell loses 10% in about 860 hours [est]. Island hopping means many heat cycles. **Hull cooling weakens the case for it**, because it removes normal PEM's worst moment. **Verdict: watch.** Test: 500 short-flight cycles on one stack, with salt mist.

## 6. Liquid hydrogen's cold: a real but small budget

Cold available at 800 kW cruise, from [NIST property data](https://webbook.nist.gov/chemistry/fluid/) at 5 bar [est]:

| Hydrogen warmed to | Hydrogen turbine, 101 kg/h | Fuel cell, 57 kg/h | Useful for |
|---|---|---|---|
| 40 K | 18 kW | 10 kW | Superconducting parts |
| 80 K | 31 kW | 17 kW | Very cold ordinary windings |
| 300 K (room temperature) | **125 kW** | **71 kW** | Motors, inverters, batteries |
| 600 K (needs exhaust heat) | **248 kW** | 141 kW | Saving fuel |

| Use | Does it work? | Verdict |
|---|---|---|
| Motors, inverters and cables | **Yes, completely.** At 93% efficiency they shed about 60 kW, less than 71. This can remove the second radiator | **Pursue with any LH2 version** |
| Fuel-cell stack | No. 71 of 1,050 kW is 7% | Small help |
| Warming hydrogen with exhaust | **Yes.** Heat to 600 K returns 7% of fuel energy at best. A PW127 model found [recuperation the best option, and 14% better than heating the fuel electrically](https://www.mdpi.com/2673-4141/7/2/74). Against kerosene I read its tables as 5-9% | **Pursue on any hydrogen turbine** |
| Cooling between compressor stages | [About 3%](https://www.mdpi.com/2673-4141/7/2/74) [model] | Not worth the parts |
| Chilling intake air | **No, for us.** Tropical air gives up more heat condensing its moisture than cooling. It would then ice up with salty water | Drop |

**Main problem:** ice, and air turning liquid on parts below about 90 K. **Solution:** recirculate warm hydrogen so the exchanger enters at about [117 K](https://www.mdpi.com/2673-4141/7/2/74) [model], and use a helium or nitrogen loop so hydrogen never enters the motor. **Cheap test:** a liquid-nitrogen-cooled printed exchanger in warm, wet, salty air for two hours. Watch the pressure loss.

## 7. Superconducting and very cold motors

| Machine | What was shown | Status |
|---|---|---|
| Japan, national project | [400 kW class; 250 kW confirmed as a generator at 2,500 rpm](https://indico.cern.ch/event/1431974/contributions/6396783) [measured] | Lab. A 1-2 MW unit is planned |
| US, CHEETA / Hinetics | [30-50 kW, then 2,400 rpm and 400 N-m](https://ece.illinois.edu/news/cheeta-tests-fully-cryogenic-powertrain-motor), 2026. The 25 kW/kg quoted is a design figure | Ground |
| UK, Strathclyde | [100 kW at 20 K](https://www.strath.ac.uk/whystrathclyde/news/2026/cryoengine/), June 2026 [claim] | Lab |
| Airbus and Toshiba | [Agreement of 7 December 2026](https://www.ainonline.com/aviation-news/aerospace/2026-12-10/airbus-and-toshiba-extend-superconducting-propulsion-work) to build a 2 MW full-scale prototype | Not built |
| UK, GKN / HPDrive | Very cold ordinary metal, 1 MW aim, 99% efficiency claimed [N] | No test result found |

**What it would do for us [est].** Conventional motors for 1,485 kW weigh about 300 kg at 5 kW/kg. At 10 kW/kg *including cooling*, we save about 150 kg. The larger gain is loss. R2 puts turbine-electric losses at 12%. A cold chain at 3% returns 9 points and makes the blown wing nearly free in cruise.

**Does the cold suffice?** The hydrogen turbine offers 18 kW below 40 K, which is 2.2% of 800 kW. So all losses in the coldest parts must stay under 2.2%. That is possible with 99% machines, but tight.

**Main problem:** loss of cooling means loss of thrust, and cooling down takes hours. **Solution:** two separate cold loops, ordinary backup windings, and enough stored cold to land. **Cheap test:** buy no superconductor. Run a normal motor and inverter on liquid nitrogen in a university lab and measure loss and cold-soak damage. **Verdict: watch,** and copy whoever publishes a complete-system weight first.

## 8. Two engines, one big generator, or two joined engines

US rules ask about any [likely failure](https://www.law.cornell.edu/cfr/text/14/23.2410) that could prevent continued safe flight. Multi-engine aircraft must also [climb after losing one engine](https://www.law.cornell.edu/cfr/text/14/23.2120).

At 8,249 kg and 100 knots, level flight needs about 555 kW [est: lift-to-drag 10, propeller 75%].

| Layout | Weight [est] | After one failure | Cruise |
|---|---|---|---|
| **Two separate turboprops** (1,050 hp each) | 442 kg | 783 kW, all on one side. Strong yaw | Both run part-loaded |
| **One turbine generator, two motors** | 290 + 190 ([Russian study](https://www.icas.org/icas_archive/ICAS2020/data/papers/ICAS2020_0451_paper.pdf) figures) + 300 motors + 150-450 cables and cooling = 930-1,230 kg | Turbine fails: nothing left but battery. Ten minutes needs 92 kWh, about **580 kg** | About 12% electrical loss |
| **Two small turbine generators, two buses** | 900-1,300 kg | Half power, evenly to both propellers | Can rest one unit |
| **Two turboprops joined by a shaft and clutches** | 442 + about 100 = **about 540 kg** | 783 kW, **evenly to both propellers** | **Can rest one engine** |

**Joined shafts have flown.** The French Breguet 941 linked [four engines and four propellers](https://en.wikipedia.org/wiki/Br%C3%A9guet_941); four served from 1967 to 1974.

**Resting one engine.** Turbines waste fuel at part load. Safran and Airbus want one engine of the Racer helicopter to idle in cruise, for [up to 15% less fuel](https://verticalmag.com/news/airbus-installing-eco-mode-in-racer-enhanced-helicopter-demonstrator/), with full power back in under seven seconds [claim]. Installation began in October 2026; flights are due in 2027.

With 15% saved, 2% shaft loss and 120 kg added, our 695 nm aircraft goes from 8,315 to 7,895 kg takeoff and burns 16% less fuel. At 300 nm fuel drops 10% but takeoff weight rises about 145 kg [est].

**The catch:** one 783 kW engine cannot give 765 kW at altitude. With R3's better shape, cruise needs about 500 kW and it can. **So this only works after the shape work.** The helicopter saving is also unproven for our engines.

**Main problem:** a jammed shaft or gearbox could stop both propellers. **Solution:** a clutch and a deliberate weak link at each end, with each engine still driving its own propeller directly. **Cheap test:** ask an engine maker for part-load fuel curves. If one engine at 90% is not at least 8% better than two at 45%, drop the resting idea and keep the safety case.
**Verdict: test cheaply.** One big generator suits an uncrewed aircraft first.

## 9. Smaller generators and dual fuel

- **Recuperated turbines were judged "flown, small only" (R3).** That missed Allison's 5,500 hp turboprop, tested by 1964 with [36% less fuel at the cruise point](https://saemobilus.sae.org/content/640429/) than engines of its day [measured, ground]. A small Allison unit [flew a helicopter in 1967](https://en.wikipedia.org/wiki/Allison_T63). The idea lost on weight and cost, not physics. Printing attacks exactly those. Our result: 24% less fuel at 695 nm, 18% at 300 nm, where the aircraft is about 175 kg heavier [est]. A new high-pressure turboprop gives a similar gain with less risk, so this suits a **printed generator of 100-300 kW**. *Test:* a printed exchanger in the exhaust of a used small turbine, with salt washing. **Test cheaply.**
- **Dual-fuel turbines flew in 1957.** NASA's predecessor took off on jet fuel, [switched one B-57 engine to hydrogen](https://www.nasa.gov/?p=551465), and [ran it about 11 minutes](https://ntrs.nasa.gov/citations/19680068699) [measured]. So an engine that burns either is not a new idea. *Problem:* flame-out or flashback while switching. *Solution:* separate injectors and one engine switched at a time. *Test:* 100 switches on a combustor rig. **Pursue now**, through an engine maker.
- **Diesels plus takeoff boost: I tested the obvious rescue and it fails.** Two diesels with a battery filling the takeoff gap give 7,165 kg at 300 nm with the better shape, against 5,060 kg for turboprops, and save only 8% of fuel [est]. **Drop for this aircraft;** keep for a smaller sibling, as R3 says.
- **Hydrogen piston engines have flown.** China's four-seat aircraft used an [80 kW engine, over 43% peak efficiency claimed](https://govt.chinadaily.com.cn/s/202402/02/WS65d5ecc7498ed2d7b7ea7fb8/china-develops-four-seat-hydrogen-combustion-aircraft.html). R1 found none at cargo scale; that stands. Good for a cheap test vehicle, too heavy for us.
- **Free-piston generators: drop.** Efficient, but the product found is about 100 times too heavy.
- **Water injected into a turbine: drop for cruise.** A hydrogen turbine would need a condenser to recover its water. For takeoff boost see R7, section 6.
- **Drinking water from fuel cells:** plausible at about 50 kg an hour. It needs filtering, minerals and testing; see R6.

## 10. Where one plus one makes more than two

| Pairing | Energy or heat balance [est] | Why it beats the parts |
|---|---|---|
| **A. Hydrogen turboprop + exhaust-warmed fuel + kerosene reserve** | 800 kW shaft needs 3,375 kW of hydrogen. Exhaust returns up to 248 kW for free. Realistic gain 5% | Less fuel means a smaller tank. At 300 nm with a 16% tank: 405 kg cargo all-hydrogen, **906 kg** with both. Almost all of that gain is from the reserve |
| **B. Cruise-sized PEM + takeoff battery + hull panel + boiled product water + LH2-cooled motors** | Heat 1,050 kW. Takeoff: water. Cruise: 71 kW to hydrogen, the rest to a small radiator | Each part removes another's worst moment. Cooling cost falls from 11% to about 4%. Still needs 1.5 kW/kg and a 35% tank to carry about 1,250 kg for 300 nm |
| **C. Better shape + joined engines + small boost battery** | Cruise falls to about 500 kW, inside one engine's reach. 11 kWh at 300 kW covers a seven-second restart many times over | The boost battery becomes the safety net that makes resting an engine acceptable |
| **D. Hydrogen turbine generator + cold motors + blown wing** | Electrical loss near 100 kW goes into the hydrogen (limit 125 kW) and returns to the engine as warm fuel, about 3% | The hydrogen cools the machines, and the losses are partly reused. For a later aircraft |
| **E. Solid oxide unit + turbine** | 51% against 24% to the shaft | Pays only on long legs, once near 1 kW/kg |

None of these creates energy. Each reuses heat, cold or water that was being thrown away.

## 11. What earlier files should change

1. **R1, sections 6 (assumptions and inputs):** cooling drag of 4-7% should read "4% if takeoff heat goes elsewhere, about 11% if the radiator must handle a hot takeoff". On R1's 1.0 kW/kg, 300 nm case, going from 6% to 25% extra drag costs about 145 kg of cargo.
2. **R1, section 12:** "sprayed fresh water" and "use of cold hydrogen" are listed without sizes. Use about 55 kg of water, and 71 kW of cold.
3. **R3, section 4:** add the 1964 Allison test to the recuperated-turbine entry.
4. **R3, section 8:** the nacelle cooling space is sized for 25-50 kW, far below a fuel cell's 1,050 kW. Also reserve a flat, double-skin bay in the hull bottom near the step.
5. **R2, section 5:** "motors are not the obstacle" is right for weight, but not for a 12% electrical loss. Add very cold motors.

## 12. Next steps, cheapest first

1. Add efficiency, kW/kg and cooling drag for each machine to the sizing model.
2. Ask engine makers for part-load curves and their view of joined twins and dual fuel.
3. Tow a heated hull panel. This is the test nobody else will do for us.
4. Run a cold exchanger in salty, humid air.
5. Check yearly for a *weighed, complete* solid oxide, high-temperature PEM or cold-motor system.

## Looked for and not found

- Any weighed solid oxide or high-temperature PEM **aircraft system**; only cells, targets and models.
- A solid oxide aircraft flight anywhere, or Chinese, Korean or Japanese flight hardware of that type.
- Airbus Cryoprop or GKN cold-motor test results.
- The Racer's measured fuel saving, or results from Pratt & Whitney Canada's hydrogen turboprop project.
- How Electra's single-generator EL9 handles a turbine failure.
- Hull-cooled fuel cells on any seaplane; recuperator life in sea spray; salt tests of high-temperature PEM.

## Not verified

- **All [est] figures.** They use the project calculator's method with engines counted separately (6% of takeoff weight). My copy gives 8,315 kg where the calculator gives 8,249.
- Hull-panel heat flow, wetted area and the 30-second water run. All need tests.
- Shaft, clutch and cable weights: judgement.
- The 5-9% turbine gain against kerosene is my reading of the PW127 tables. That study excludes exchanger weight and was not checked against tests.
- The 1.2 W per gram Chinese-journal result and GKN's 99% were seen only in excerpts. NASA's regenerator report dates from the 1970s.
- Safran, GKN trade-press and several US defense pages refused access.
