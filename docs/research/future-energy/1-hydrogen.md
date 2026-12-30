# Hydrogen for the Sea Duck: what is real, and what could change by 2032

*Research report. Last edited 2026-12-29 14:54 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. Labels: **[measured]** test data; **[claim]** a company or state-media statement; **[model]** calculation; **[target]** a goal; **[judgement]** ours.

## 1. Short answer

**Will hydrogen make hydrocarbon fuel obsolete by 2032? No: under 1% likely [judgement].** A smaller version of the prediction is plausible: hydrogen cargo aircraft working a few fixed routes, about 12% by the end of 2032.

- **Best evidence for it:** in April 2026 China flew a 7.5-tonne uncrewed cargo aircraft, our size, on a megawatt-class hydrogen turboprop. In May 2026 Rolls-Royce reported full takeoff power on hydrogen.
- **Best evidence against it:** storage. A tank, not an engine, is what stops us. Tanks weigh several times as much as the hydrogen inside them, and islands have no supply.
- **What to do:** build the first Sea Duck around certified turboprops. Reserve space, structure and balance margin for a hydrogen version. Prefer **liquid hydrogen burned in a turboprop** as the first cargo option to study, and test it on an uncrewed aircraft.

**Three terms.** A *fuel cell* turns hydrogen and air into electricity, water and heat. *kW/kg* is power per kilogram of machinery; higher is better. *Tank weight fraction* is hydrogen weight divided by the weight of the full tank; at 25%, 100 kg of hydrogen needs 300 kg of tank.

## 2. The prediction, tested both ways

| For | Against |
|---|---|
| **A hydrogen turboprop has flown at our scale:** [16 minutes, 36 km, 220 km/h, 300 m altitude](https://en.people.cn/n3/2026/0405/c90000-20443571.html) [claim] | One short, low flight. [No outside verification and no type certificate](https://www.autonocion.com/us/airbus-vs-china-hydrogen-aircraft/) |
| **Turbines adapt well:** a modified Pearl 15 ran a [simulated flight cycle at full takeoff power](https://www.greenairnews.com/?p=8947) [claim] | It used gas from the ground, not liquid from an aircraft tank |
| **Range can be real:** Joby flew [523 miles on a tank of up to 40 kg](https://www.jobyaviation.com/news/joby-demonstrates-potential-regional-journeys-landmark-hydrogen-electric-flight) [claim]. HY4 flew [over three hours](https://cordis.europa.eu/article/id/449245-first-piloted-flight-of-liquid-hydrogen-powered-electric-aircraft) | Both are light aircraft with little payload |
| **Big firms are still investing:** Airbus and MTU plan a [fuel-cell engine company from 2027](https://www.airbus.com/en/newsroom/press-releases/2026-07-airbus-and-mtu-aero-engines-to-create-a-joint-venture-to-develop-a-fully-electric-hydrogen-fuel-cell) | The agreement is non-binding and gives no service date. Airbus [delayed its airliner 5-10 years](https://www.flightglobal.com/air-transport/airbus-pushes-back-zeroe-timeline-and-ditches-a380-fuel-cell-flight-test-plan/161718.article) |
| **Fuel cost might compete:** see section 7 [model] | That price is a 2035 assumption at UK and European airports, not on an island |
| **China could move fast:** it installed [nearly three-quarters of 2025's new electrolyser capacity](https://www.iea.org/reports/global-hydrogen-review-2026/executive-summary) | Its published roadmap says [technology proof by 2028, regional aircraft by 2035](https://www.autonocion.com/us/airbus-vs-china-hydrogen-aircraft/) |
| | **Fuel supply is shrinking against plans:** the 2030 project list fell to [27 million tonnes; the committed or strong-potential part fell from 10 to about 6](https://www.iea.org/reports/global-hydrogen-review-2026/executive-summary). Clean hydrogen is about 1% of today's total |
| | **Regulators plan for later:** the UK roadmap completes its small-aircraft hydrogen conditions [by 2032 and first certification by 2035](https://www.caa.co.uk/publication/download/29371) |

## 3. Today's demonstrated values against 2030-2035 targets

| Item | Demonstrated or best documented today | Maturity | Published target |
|---|---|---|---|
| Fuel-cell system, kW/kg | **0.47** for an existing PowerCell unit, from its maker's data ([DLR](https://elib.dlr.de/221308/1/1-s2.0-S0196890425014608-main.pdf)); state of the art 0.5-0.75, same source | On sale for ground use | [2.0 by 2030](https://elib.dlr.de/221308/1/1-s2.0-S0196890425014608-main.pdf) (EU); [over 1.2](https://cordis.europa.eu/project/id/101101967/reporting) (NEWBORN) |
| Same, aviation designs | [1.4](https://www.adsgroup.org.uk/knowledge/industry-member-news/zeroavia-completes-za600-ltpem-pgs-full-flight-profile-ground-test/) (ZA600) or [1.2](https://zeroavia.com/tech-portfolio/) (ZA200) [claims] | Ground-tested | UK needs [over 2 for regional aircraft](https://assets.publishing.service.gov.uk/media/69b83aa0b84f01b2be53a301/jet-zero-taskforce-hydrogen-task-and-finish-group-report.pdf) |
| Same, including the catch | [300 kW and 200 kg, **excluding the condenser**](https://www.intelligent-energy.com/wp-content/uploads/2025/02/FLIGHT-300.pdf) = 1.5 (Intelligent Energy) [claim] | In development | n/a |
| Stack only, kW/kg | No independently measured aviation figure found. Never use a stack or cell figure as a system figure | Lab to ground | n/a |
| Fuel-cell power at altitude | [300 kW at sea level, 180 kW at 15,000 ft](https://www.intelligent-energy.com/wp-content/uploads/2025/02/FLIGHT-300.pdf): a 40% loss [claim] | Specification | [720 kW at altitude](https://www.flightglobal.com/aerospace/newborn-comes-to-life-as-honeywell-led-fuel-cell-project-powers-ahead/164771.article) from three stacks (NEWBORN) |
| Fuel-cell efficiency | 100 kW from 6.57 kg/h = **46%**; **37%** average with plant equipment ([Denham](https://wa.gov.au/system/files/2024-06/denham_hydrogen_demonstration_project.pdf)) [measured] | Operating on the ground | [50% hydrogen to propeller shaft](https://cordis.europa.eu/project/id/101101967/reporting) |
| Efficiency at full power | [21.1 kg/h new, 25.2 kg/h worn](https://www.intelligent-energy.com/wp-content/uploads/2025/02/FLIGHT-300.pdf) at 300 kW = 43% falling to 36% [claim, our arithmetic] | Specification | n/a |
| Fuel-cell life | [20,000 hours](https://www.aopa.org/news-and-media/all-news/2024/july/25/jekta-and-zeroavia-work-together-on-hydrogen-fueled-seaplane) quoted for ZeroAvia's system [claim]. No in-service flight data found | Unproven in flight | n/a |
| Large hydrogen turboprop | Megawatt class, 16 minutes, uncrewed [claim] | Flown | [Regional use by 2035](https://www.autonocion.com/us/airbus-vs-china-hydrogen-aircraft/) (China) |
| Small hydrogen turbine | 105 kW, liquid hydrogen, [23 hours; performance in line with kerosene](https://www.flightglobal.com/aerospace/partners-praise-beauthyfuel-results-from-liquid-hydrogen-engine-tests/161374.article) [claim] | Ground-tested | n/a |
| Gas tank, 350 bar | [**5.4%**, 17.7 g of hydrogen per litre](https://www.hydrogen.energy.gov/pdfs/13010_onboard_storage_performance_cost.pdf) [model of car tanks] | Certified road tanks exist | n/a |
| Gas tank, 700 bar | [**4.4%**, about 25 g/L](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/19008_onboard_storage_cost_performance_status.pdf) [model of car tanks] | Certified road tanks exist | [6.5%](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/19008_onboard_storage_cost_performance_status.pdf) (US "ultimate") |
| Liquid tank, 57 kg, composite | Estimated **16%**; [the inner tank leaked in a 1 bar air test](https://reports.nlr.nl/bitstreams/e383b1fc-6199-425c-bd72-a4fbf9ff1970/download) | Lab | 25%, same project |
| Liquid tank, 87 kg, metal | [**19.6%** usable, 40.9 g/L](https://www.osti.gov/pages/servlets/purl/1985749) for a truck [model] | Concept | Tank under [twice the fuel's weight](https://green-innovation.nedo.go.jp/en/article/aircraft/), so over 33% (Japan) |
| Liquid tank, airliner scale | No measured value found | Paper | [61-72% including fuel system by 2030](https://www.ati.org.uk/wp-content/uploads/2022/03/FZO-PPN-COM-0027-Cryogenic-Hydrogen-Fuel-System-and-Storage-Roadmap-Report.pdf) (FlyZero) |

**Nothing in this table is certified for a crewed airplane.** The US special conditions for ZeroAvia's motor cover [an electric engine](https://www.federalregister.gov/documents/2026/03/18/2026-05281/special-conditions-zeroavia-inc-model-za601-electric-engines), not hydrogen storage or fuel cells.

**Why small tanks look bad.** Skin, supports and valves do not shrink in step with volume. Airliner tank percentages must not be copied to a Sea Duck.

## 4. Storage choices

| Choice | Good | Bad | For us |
|---|---|---|---|
| Gas, 350-700 bar | Simple, no boiling, road-vehicle parts exist | Only about 5% hydrogen by weight | Test aircraft and very short trips |
| Liquid, -253°C | Lightest and most compact proven choice | Boils off, hard to make and handle | **Best cargo candidate** |
| Cold and compressed | [87 g/L at 240 bar against 70 for liquid](https://newatlas.com/aircraft/cryo-compressed-hydrogen-zeroavia-verne), hydrogen only | No flight or whole-tank weight found | Watch |
| Metal hydride | Compact and low pressure | 2 kg of hydrogen needs [about 360 kg](https://www.cambridge.org/core/product/61F104E7E4C4611ECDEA8F578A56D898/core-reader), about 0.6% | Ground use or catching boil-off |
| Liquid organic carrier | Handles like oil | About [6% hydrogen, 270-350°C to release it](https://en.wikipedia.org/wiki/Liquid_organic_hydrogen_carriers), and the spent liquid stays aboard | Ground delivery at most |
| Ammonia | Easier to ship; [drone, truck and tug demonstrated](https://meche.mit.edu/node/4358) [claim] | Toxic, and needs a reactor to split it. No aircraft of our size found | Not in a crewed hull |

**Boil-off.** The 57 kg aircraft tank project aims for [24 hours without venting, then under 2% a day](https://reports.nlr.nl/bitstreams/e383b1fc-6199-425c-bd72-a4fbf9ff1970/download) [target]. A flying boat stuck by weather for a week needs a safe vent and a plan to lose fuel.

**Materials.** Metal tanks resist leaks. Composites are lighter but [more prone to leaks, and tiny cracks from cold cycling may erase much of the weight saving](https://ntrs.nasa.gov/api/citations/20250007133/downloads/NASA-TM-20250007133.pdf) (NASA).

**Safety.** Hydrogen [ignites more easily than gasoline and burns with a nearly invisible flame, but rises and disperses fast](https://www.energy.gov/cmei/fuels/safe-use-hydrogen). Outdoors that helps. In a closed hull or boom it is dangerous.

## 5. Programmes: real status

| Where | Programme | Status at end of 2026 |
|---|---|---|
| China | AEP100 hydrogen turboprop | Flown once in reports found; cargo and [island logistics named as early uses](https://en.people.cn/n3/2026/0405/c90000-20443571.html) |
| US/UK | ZeroAvia | [About half its staff cut](https://runwaygirlnetwork.com/2026/02/zeroavia-details-headwinds-that-are-slowing-its-certification-timeline/). ZA600 engine [2030 or later](https://www.flightglobal.com/archive/2026/06/zeroavia-stays-positive-amid-strategic-pivot-and-ceo-change-but-timelines-slip-further-right/). [Flight tests paused since 2024](https://www.ainonline.com/aviation-news/futureflight/2026-11-06/zeroavia-maps-path-hydrogen-fuel-cell-production); 200 kW units due to customers in 2027 |
| US | Universal Hydrogen | Flew a Dash 8 in 2023; [closed June 2024](https://www.flightglobal.com/engines/2024/06/us-start-up-universal-hydrogen-runs-out-of-cash-and-folds/) |
| US/Germany | Joby/H2FLY | Flown. [More flights planned 2026-27, market from 2030](https://www.ainonline.com/aviation-news/aerospace/2025-10-28/h2fly-prepares-more-hydrogen-electric-flight-tests) |
| Germany | MTU | [350 kW stack being built, ground tests starting](https://www.mtu.de/newsroom/press/latest-press-releases/press-release-detail/flying-fuel-cell-mtu-aero-engines-achieves-important-milestones/). [Do 228 flight test dropped](https://www.flightglobal.com/air-transport/mtu-modifies-flying-fuel-cell-validation-plan-and-drops-do-228-test-flights/160087.article) |
| France | Beyond Aero BYA-1 | Design review passed. Weight is now [9.6 tonnes, which moves it to large-aircraft rules](https://www.flightglobal.com/business-jets/2026/10/beyond-targets-latest-funding-round-as-bya-1-pre-orders-pass-200-unit-mark/) |
| EU | NEWBORN / fLHYing Tank | NEWBORN [ground tests in 2027, flight about 2028 if funded](https://www.flightglobal.com/aerospace/newborn-comes-to-life-as-honeywell-led-fuel-cell-project-powers-ahead/164771.article). fLHYing [terminated April 2025](https://cordis.europa.eu/project/id/101101946/reporting) for lack of a tank partner |
| UK | Cranfield Islander | [Ended](https://www.adsadvance.co.uk/cranfield-aerospace-ends-project-fresson/); work moved to drones |
| Australia | Stralis | [Taxied 29 July 2026, closed in August](https://www.ch-aviation.com/news/170895-australias-stralis-to-shut-down-after-hydrogen-taxi-test) |
| Australia/New Zealand | AMSL Aero, Fabrum | [Composite tanks filled with liquid hydrogen](https://thedriven.io/2025/10/31/australasian-firms-complete-world-first-liquid-hydrogen-refuelling-for-zero-emission-flight/) at an airport. No flight report found |
| Japan | Kawasaki, national fund | Subsystem tests from fiscal 2026, tank-to-engine about 2029, [product about 2040](https://green-innovation.nedo.go.jp/en/article/aircraft/) |
| Korea | KAERI with ZeroAvia | [Composite liquid tank testing agreed](https://zeroavia.com/zeroavia-signs-deal-to-support-korean-atomic-energy-research-institute-kaeri-in-development-and-testing-of-composite-liquid-hydrogen-storage-systems/); no aircraft found |
| India | BluJ Aerospace | [Ground system built; flight version aimed at 2028](https://www.businesstoday.in/latest/corporate/story/can-india-get-its-first-hydrogen-powered-aircraft-flight-version-by-2028-533383-2026-05-26) [claim] |
| Canada | Unither R44 helicopter | [Piloted airport circuit, April 2026](https://www.aviationpros.com/aircraft-maintenance-technology/aircraft-technology/press-release/55376776/unither-bioelectronique-celebrates-world-first-piloted-hydrogen-electric-helicopter-circuit-flight) |

**The BYA-1 is our clearest warning.** It was [8,618 kg](https://flightglobal.com/beyond-aero-reveals-details-about-fuel-cell-system-for-conceptual-electric-business-jet/162239.article), exactly our Part 23 ceiling, and grew 11%.

**Seaplanes.** Jekta and ZeroAvia announced a [hydrogen flying boat study](https://www.aopa.org/news-and-media/all-news/2024/july/25/jekta-and-zeroavia-work-together-on-hydrogen-fueled-seaplane) in 2024. We found no hydrogen seaplane that has flown.

**Pistons.** We found no current certified or cargo-scale hydrogen piston aircraft engine.

**Certification.** The UK regulator rates fuel cells under 1 MW at [readiness level 3-5 and hydrogen combustion at 2-4](https://www.caa.co.uk/publication/download/29371) out of 9. Our [certification notes](../certification-path.md#6-new-propulsion) explain why a new engine in a new airframe multiplies risk.

## 6. What it does to a Sea Duck

Our calculation uses the [sizing tool](../../../tools/sizing/sea_duck_sizing.py): 7,580 kg takeoff weight, typical case, two people, 10% contingency, 100 nm alternate and 45 minutes of holding. That case carries 1,000 kg for 695 nm on kerosene.

**Assumed:** 0.18 kW installed per kg of aircraft; turboprop 3 kW/kg; motor and electronics 4 kW/kg (5 in the last two rows); 4-7% extra fuel-cell cooling drag; same turbine efficiency on either fuel; one takeoff (two at 695 nm). Added tank drag is **not** included, so hydrogen results are optimistic.

| Payload left, kg [model] | 200 nm | 300 nm | 695 nm | Tank volume at 300 nm |
|---|---|---|---|---|
| Kerosene turboprop | 1,820 | 1,660 | 1,000 | 1.1 m³ |
| Hydrogen turboprop, liquid tank 16% | 840 | 450 | cannot | 8.5 m³ |
| Hydrogen turboprop, liquid tank 25% | 1,460 | **1,210** | 150 | 8.5 m³ |
| Hydrogen turboprop, liquid tank 35% | 1,780 | 1,600 | 840 | 7.5 m³ |
| Fuel cell 0.75 kW/kg, 350 bar gas | cannot | cannot | cannot | 11.7 m³ |
| Fuel cell 1.0 kW/kg, liquid 25% | 670 | 520 | cannot | 5.0 m³ |
| Fuel cell 1.5 kW/kg, liquid 35% | 1,420 | 1,320 | 900 | 4.1 m³ |
| Fuel cell 2.0 kW/kg, liquid 50% (all targets met) | 1,780 | 1,720 | 1,440 | 3.5 m³ |

- **The turbine wins with near-term parts.** It needs only the tank to improve. Fuel cells need the tank and the power system to improve together.
- **If every target were met, fuel cells would beat kerosene here.** That is the real case for watching them.
- **Cross-check:** a UK government taskforce assumes a 4.1-tonne hydrogen Caravan carries [960 kg, but only 108 nm at full payload](https://assets.publishing.service.gov.uk/media/69b83aa0b84f01b2be53a301/jet-zero-taskforce-hydrogen-task-and-finish-group-report.pdf) [model]. That is kinder than our fuel-cell rows. A Caravan has no hull and one engine, and the study assumes future parts.
- **Heat.** At 43% efficiency, a fuel cell sheds about 1.3 kW of heat per kW made. Takeoff here means about 1.8 MW, when the aircraft is slow and cooling air is scarce.

### Numbers ready for the sizing model

All 2032 values are judgement. Fuel-cell efficiency is hydrogen energy to propeller shaft.

| Input | Today | 2032 low | 2032 likely | 2032 high |
|---|---|---|---|---|
| Fuel-cell system with cooling, kW/kg | 0.6 | 0.75 | 1.0 | 1.5 |
| Motor and electronics, kW/kg | 4 | 4 | 4 | 5 |
| Fuel cell to shaft, efficiency | 0.42 | 0.42 | 0.43 | 0.46 |
| Extra cooling drag | 7% | 7% | 6% | 4% |
| Hydrogen turboprop fuel use, lb/hp/hr | 0.21 | 0.21 | 0.21 | 0.20 |
| Liquid tank weight fraction, 100-350 kg | 0.16 | 0.16 | 0.25 | 0.35 |
| Liquid storage, g/L of outside volume | 40 | 40 | 40 | 45 |
| Gas tank weight fraction, 350 bar | 0.054 | 0.054 | 0.08 | 0.10 |
| Gas storage, g/L of outside volume | 18 | 18 | 20 | 20 |
| Fuel-cell power left at 15,000 ft | 60% | 60% | 70% | 85% |

The tool needs three changes: fuel use by energy, tank weight added to fuel, and power-system weight separated from empty weight. Kerosene fuel use of 0.58 lb/hp/hr becomes 0.21 for hydrogen, because hydrogen holds about 2.8 times the energy per kg.

## 7. Fuel supply, especially on islands

- **Price.** The UK taskforce assumes [$5.61/kg gas, $8.07/kg liquid and $1.25/kg jet fuel in 2035](https://assets.publishing.service.gov.uk/media/69b83aa0b84f01b2be53a301/jet-zero-taskforce-hydrogen-task-and-finish-group-report.pdf). Per kWh at the shaft we get about $0.40 for gas in a fuel cell, $0.44 for jet fuel, and $1.02 for liquid hydrogen in a turbine. So the cheap fuel suits the heavy system, and the lighter system burns the costly fuel.
- **Real remote plant.** Denham, a remote coastal town in Western Australia, has [705 kW of dedicated solar and 348 kW of electrolysers, and measured 69.6 kWh per kg](https://wa.gov.au/system/files/2024-06/denham_hydrogen_demonstration_project.pdf), against a [US target of 51 for 2026](https://www.energy.gov/eere/fuelcells/technical-targets-proton-exchange-membrane-electrolysis). Forecast output is 12,931 kg a year, or 35 kg a day, from an A$10.2 million project.
- **What that means.** Our 300 nm hydrogen turboprop trip loads about 340 kg including reserves: roughly **ten days** of Denham's output. A fuel-cell version loads about 200 kg: six days.
- **Liquefying** adds [10-20 kWh/kg in today's industrial plants](https://www.hydrogen.energy.gov/pdfs/19001_hydrogen_liquefaction_costs.pdf); small plants are likely worse. One 200 kg fill a day needs about 17 MWh, or roughly 4 MW of solar panels at 4 useful hours a day [model].
- **Airports.** The UK says it has [no liquid hydrogen production](https://assets.publishing.service.gov.uk/media/69b83aa0b84f01b2be53a301/jet-zero-taskforce-hydrogen-task-and-finish-group-report.pdf). We found no aviation hydrogen supply in the Galápagos.

## 8. Salt water

- Lab tests show that heavy salt mist can damage fuel cells [within minutes in single cells and hours in stacks; rinsing restores only part](https://ecs.confex.com/ecs/242/webprogram/Paper164683.html) [measured, deliberately harsh].
- At Denham, a 100 kW fuel cell failed before handover. [The maker found salt on the stack and blamed the air; site air tests did not support that](https://wa.gov.au/system/files/2024-06/denham_hydrogen_demonstration_project.pdf). Filters were upgraded. The cause remains disputed.
- A flying boat adds spray at full power, when airflow is highest. We found no fuel-cell test with seaplane takeoff spray. This is a gap we could fill cheaply on a ground rig.
- Hydrogen turbines still breathe salt, so they need the washing and coatings of any marine turboprop. Cold surfaces also collect ice and salty water.

## 9. Where the tanks could go

Judgement, using the working [75 ft span shape](../sea-duck-dimensions.md).

| Place | Verdict | Why |
|---|---|---|
| **Pod above the wing centre, between the engines** | **Best first choice** | Leaks rise away from people. Near the balance point, clear of spray, short pipes. A 1.2 m by 4.5 m pod is 5.1 m³. Costs drag and raises the centre of gravity, which hurts stability on water |
| Sealed bay in the hull behind the cargo | Second choice for liquid | Low weight, round shape. Takes cargo space, sits near people and cargo doors, shifts balance. Needs its own sealed, vented wall |
| Tail booms | Small gas tanks only | Two 0.6 m by 4 m tubes total 2.3 m³: about 40 kg as gas, 90 kg as liquid. Thin tanks insulate badly. Adds tail weight and changes flutter; a burst could take the tail |
| Behind the engines in the nacelles | Small buffer only | Short pipes, but heat, fire and rotor debris |
| Under-wing pods | Possible for an uncrewed test | Easy to swap. Exposed to spray, docks and waves |
| Inside the wing | No for main tanks | Flat boxes make poor pressure tanks |
| Wing floats or hull bottom | **Never** | First to be hit, flooded or damaged |

## 10. 3D printing and AI: real effect so far

- **Coolers: useful now.** Conflux's printed cooler for Airbus passed [lab-scale tests](https://3dprintingindustry.com/news/conflux-partners-with-airbus-on-hydrogen-fuel-cell-thermal-management-for-zeroe-hydrogen-aircraft-245006/) [claim]. A German test shows the trade: stretched printed channels cut [pressure loss 10-16% but heat transfer 17-29%](https://elib.dlr.de/220823/1/Design%20Assessment%20and%20Test%20of%20Compact%20Gyroid%20TPMS%20Heat%20Exchanger%20with%20Embedded%20Coolant%20Channels%20for%20LTPEM%20Fuel%20Cell%20Powered%20Regi.pdf) [measured].
- **Tanks: early.** Spain's AIMEN printed a [1.5 m tank in over 100 hours](https://3dprintingindustry.com/news/aimen-develops-first-3d-printed-cryogenic-tank-for-liquid-hydrogen-aircraft-applications-239892/). The report gives no cold test. Printing many layers and joints also creates more possible leak paths.
- **Catalysts: AI helps the search.** KAIST used machine learning to choose a zinc-platinum-cobalt catalyst, then [made it and reported better durability](https://www.eurekalert.org/news-releases/1118061). No aircraft-scale result.
- **What neither shortens much [judgement]:** cold cycling, leak, crash and life tests, or fuel supply. AI can cut the number of designs tested. It cannot replace the test.

## 11. Forecast, 2027 to the end of 2032

All judgement. The three cases do not overlap.

| | Low: 33% | Likely: 55% | High: 12% |
|---|---|---|---|
| **Meaning** | No hydrogen aircraft or hydrogen power system approved anywhere | Limited approvals only: a power unit or uncrewed aircraft. None carries 1,000 kg for 300 nm | A hydrogen airplane certified to carry 1,000 kg for 300 nm |
| **Flying** | Occasional demonstrators | Flights of hours, megawatt scale, mostly uncrewed cargo | Regular cargo on a few fixed routes, probably China first |
| **Fuel** | Trial airports | A few hubs, mostly gas | State-backed liquid supply on those routes |
| **Sea Duck action** | Keep the space reserved, spend little | Fly an uncrewed test aircraft | Start the hydrogen version |

**Narrower odds by the end of 2032:** crewed hydrogen airplane certified anywhere, 10%. Hydrogen aircraft doing our 695 nm leg with 1,000 kg, 3%. Hydrocarbons obsolete, under 1%.

**Signposts**

| By | Proves the owner more right | Proves the owner more wrong |
|---|---|---|
| Dec 2027 | AEP100 flies over one hour on an onboard liquid tank with published data | No second flight reported |
| Dec 2027 | Any 50-350 kg flight tank is weighed at 25% or better **and** passes cold leak tests | Projects still report estimates only |
| Dec 2028 | An independent test shows 1.0 kW/kg with cooling, at altitude, after 1,000 hours | Figures still leave out the cooler |
| Dec 2028 | A regulator publishes final hydrogen tank conditions for a small airplane | UK gap studies due in 2028 slip |
| Dec 2029 | A crewed or large cargo hydrogen aircraft starts formal certification flights | Another two leading programmes close |
| Dec 2030 | Liquid hydrogen sold under contract at two island or regional airports | Committed 2030 supply stays near 6 million tonnes |

If three "right" signposts arrive on time, raise the high case to about 30%. If four fail, cut it below 5%.

## 12. Problems and solutions

| Problem | Solutions to try |
|---|---|
| Tanks too heavy | One large round tank, not several. Thin welded metal inner tank first, printed fittings and supports; composite outer shell later |
| Tanks too big | Limit the hydrogen version to 200-300 nm. Refuel at each end. Keep kerosene for long legs |
| Weight grows past 8,618 kg | Freeze a 7,500 kg target and hold about 1,100 kg in reserve |
| Fuel cell weak at takeoff | Size it for cruise and add a battery for takeoff, or use the turbine |
| Too much heat | Printed coolers in the propeller airflow, sprayed fresh water at takeoff, use of cold hydrogen |
| Salt in the fuel cell | High intakes behind spray rails, spray separator, fine and chemical filters, short battery-powered water run, fresh-water rinse. Test on a salt-spray rig |
| Leaks in closed spaces | No people beside tanks, vented double walls, constant airflow, sensors at high points, automatic shutoff |
| Hard water landing | Tank above the wing on crash-rated mounts, breakaway valves, drop tests with cold fluid |
| Boil-off while moored | High vent clear of doors and engines, small fuel cell to use the gas, ground recovery |
| Nitrogen oxide pollution from burning | [Many tiny injectors](https://green-innovation.nedo.go.jp/en/article/aircraft/), as Kawasaki is testing |
| No island fuel | Swap full tanks by boat. Make gas on site first. Keep a kerosene engine option |
| No certification path | Uncrewed test aircraft, one hydrogen engine beside one normal engine, then crewed. Join regulator trial programmes early |

## 13. Not verified

- The AEP100's tank weight, exact power, fuel used and flight data. Reports of liquid storage are secondary.
- Any independently weighed flight tank or complete aviation fuel-cell system with its cooler.
- ZeroAvia's two different kW/kg figures, and what each includes.
- Turboprop, motor and installed-power weights in section 6: our assumptions, to be replaced with real engine data.
- FAA and several trade sites refused automated access, so the FAA hydrogen roadmap was not opened.
- Several AIN, Aviation Week and Leeham articles were partly behind a paywall.
