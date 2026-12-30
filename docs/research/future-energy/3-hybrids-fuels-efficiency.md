# Hybrids, other fuels and efficiency: what else could power the Sea Duck?

*Research report. Last edited 2026-12-29 14:53 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. Hydrogen and batteries have their own reports. This one covers everything that competes with them or bridges to them.

**How to read this**
- **Measured:** test data or an official record. **Study:** calculated by independent researchers, not flown. **Claim:** a company says so and we found no independent check.
- **Estimate:** our own arithmetic, mostly from the [sizing calculator](../../../tools/sizing/sea_duck_sizing.py). Good for ranking ideas, not for design.
- **Maturity:** lab, ground, flown, certified. Flown is not certified.
- **Chance:** our judgement that a buyer could get it, approved for an aircraft like ours, between 2027 and 2032.

## Short answer

1. **The best early gains are in the shape, not the power source.** Retracting floats, a low-drag hull and a longer wing could together cut fuel by about 30% (estimate). They help equally with kerosene, hydrogen or batteries.
2. **Our twin-boom layout has a hidden advantage.** In 1949 NACA, NASA's predecessor, tested a flying-boat hull whose two tail booms grow out of the engine nacelles. That is the Sea Duck layout. The hull family had about a third of the drag of a normal flying-boat hull.
3. **It has a price: more drag in the water.** The twin-boom version needs roughly 40% more thrust than a normal hull to get through the hardest part of the takeoff run. A bigger turboprop is the lightest fix today.
4. **New turboprops are the best engine step.** Two arrived in 2025-2026 claiming 18-20% less fuel. In Europe both are approved for single-engine aircraft only, so a twin cannot assume it can use them.
5. **Battery hybrids do not suit our long leg.** 500 kg of batteries replaces about 26 kg of fuel. Hybrids earn their place through short takeoff and quiet operation, not range.
6. **Drop-in fuel is the simplest low-carbon route.** It needs no new aircraft, but it costs more and supply is about 1% of demand.
7. **Reserve space for future power, but keep it light.** Every extra kilogram of empty weight adds about 5.5 kg to takeoff weight on our leg. We propose a budget of about 120 kg.

## 1. The yardstick

The calculator's typical case: 1,000 kg cargo, two crew, today's turboprops, 695 nautical miles (nm) between fuel stops, plus reserves. Lift-to-drag ratio, the basic measure of efficiency, is 10.7.

| Change | Takeoff weight | Fuel loaded | Fuel change |
|---|---|---|---|
| **Baseline** | **7,580 kg** | **1,569 kg** | |
| Retractable floats (8.5% less drag, +30 kg) | 7,174 kg | 1,382 kg | -12% |
| Low-drag hull (7.6% less drag) | 7,077 kg | 1,374 kg | -12% |
| Longer wing (aspect ratio 8.6 to 12, adds 1% of takeoff weight) | 7,400 kg | 1,425 kg | -9% |
| All three shape changes | 6,564 kg | 1,081 kg | -31% |
| New turboprops only (18% less fuel per hp, +140 kg) | 7,137 kg | 1,257 kg | -20% |
| Shape changes and new turboprops | 6,478 kg | 909 kg | -42% |
| Cruise at 130 instead of 160 knots | 6,842 kg | 1,284 kg | -18% |
| Diesels, if enough power existed (+540 kg) | 7,730 kg | 1,087 kg | -31% |
| 500 kg of batteries carried on this leg | 10,287 kg | 2,130 kg | +36% |
| Series hybrid with new turbine (12% electrical loss, +400 kg) | 9,184 kg | 1,795 kg | +14% |

All rows are estimates. The drag changes are explained in section 5. "Aspect ratio" is wing length divided by average width; 8.6 matches the [dimension study](../sea-duck-dimensions.md). The slower-cruise row assumes 12% better lift-to-drag. The battery row credits no battery energy, because the amount is so small.

## 2. Hybrids

**The three kinds**
- **Parallel:** engine and electric motor both turn the same propeller. The motor helps at takeoff and climb.
- **Series:** the engine only makes electricity, and motors turn the propellers. Batteries can add energy.
- **Turbo-electric:** the same as series, with little or no battery.

**Why batteries help so little here (estimate).** Cruise takes about 700 kW, or 4.4 kWh for every nautical mile. A 500 kg pack at 200 Wh/kg, using 80% of its charge, flies the aircraft about 17 nm. The same energy comes from about 26 kg of fuel.

| Programme | Type | Status at December 2026 | Fuel saving |
|---|---|---|---|
| [NASA and GE, Saab 340B](https://www.nasa.gov/aeronautics/electrified-aircraft-propulsion/nasa-ge-hybrid-electric-flight/) | Megawatt-class hybrid | Flown in 2026, first hybrid above 30,000 ft | No measured figure published that we found |
| [RTX, Dash 8-100](https://www.flyingmag.com/pratt-whitney-canada-kicks-off-ground-testing-for-hybrid-electric-demonstrator/) | Parallel, 1 MW motor, [200 kWh battery](https://www.rtx.com/news/2026/03/03/rtxs-hybrid-electric-plane-is-one-step-closer-to-the-sky) | Ground test; first flight 2027 | 30% goal |
| [Airbus, Daher and Safran EcoPulse](https://www.airbus.com/en/newsroom/stories/2025-01-ecopulse-results-suggest-a-bright-future-for-hybrid-electric-aviation) | Distributed, six electric propellers, 350 kW battery | Flown: 50 flights, 100 hours, finished 2024 | Less cruise drag confirmed in flight; no percentage given |
| [Ampaire Eco Caravan](https://www.ainonline.com/aviation-news/futureflight/2025-05-13/ampaire-scores-faa-g-1-hybrid-electric-propulsion-system) | Parallel, diesel plus motor | Flown; rule basis agreed 2025; not certified | Up to 70% claim |
| [Electra EL9](https://www.flightglobal.com/aerospace/electra-and-safran-power-ahead-towards-el9-first-flight/166640.article) | Series, 600 kW turbogenerator, eight motors | First flight 2027-28; approval target 2029-30 | Sold on short takeoff |
| [Aura Aero ERA](https://www.air-journal.fr/en/2026-07-28-era-safran-and-aura-aero-are-preparing-for-the-roll-out-of-the-hybrid-electric-regional-aircraft-5282523.html) | Series, two 600 kW turbogenerators | First flight planned 2027 | Not verified |
| [Heart ES-36](https://leehamnews.com/2026/10/07/ceo-anders-forslund-explains-hearts-hybrid-electric-airliner-redesign/) | Series | Battery-only demonstrator flew once, 27 minutes; hybrid not flown; [service 2031](https://www.airdatanews.com/startup-heart-abandons-es-30-for-larger-36-seat-hybrid-electric-aircraft/) | 40% lower operating cost claim |

**What this shows**
- **No hybrid aircraft powertrain here is certified.** Heart's chief executive says no turbogenerator is certified to power an airliner. The first certified stand-alone electric motor, Safran's [125 kW ENGINeUS 100](https://ainonline.com/aviation-news/air-transport/2025-02-04/easa-certifies-safrans-125-kilowatt-engineus-100-electric), took four years.
- **Ampaire's saving is probably mostly its diesel (our reading).** The diesel uses 0.35 lb per horsepower-hour. The Caravan's PT6A-114 is listed at [0.64](https://en.wikipedia.org/wiki/Pratt_%26_Whitney_Canada_PT6). That swap alone would save about 45%.
- **Retreats are real.** Surf Air [cut its hybrid Caravan spending](https://www.ainonline.com/aviation-news/futureflight/2026-10-08/surf-air-mobility-steps-back-hybrid-caravan-plans). NASA's X-57 was [cancelled before flying](https://en.wikipedia.org/wiki/NASA_X-57_Maxwell).
- **Short takeoff is the proven strength.** Electra's two-seat hybrid took off [within 170 ft](https://www.flyingmag.com/modern/electra-achieves-takeoff-landing-with-under-170-feet-of-runway/) (company test). Lower takeoff speed also means less water pounding.

| Option | Could give us | Weight and complexity | Chance | Fit |
|---|---|---|---|---|
| Mild parallel hybrid (100-150 kW per engine) | Takeoff boost, quiet taxi, engine-out help | 200-400 kg; 800-volt wiring near salt water | 25% | Fair |
| Series or turbo-electric with blown wing | Much shorter water run | 400+ kg; about 12% electrical loss; new controls | 15% | Good later |
| Battery-heavy hybrid | Hops under about 50 nm only | 500+ kg | 10% | Poor on our leg |

## 3. Fuels

| Fuel | Energy per kg | Fuel weight for the same energy | Price and supply | Engine approval |
|---|---|---|---|---|
| Kerosene | [43 MJ](https://en.wikipedia.org/wiki/Energy_density) | 1.0 | EUR 640/t, EU 2025 | Certified |
| Bio-based SAF | About the same | 1.0 | [EUR 1,925/t](https://eur-lex.europa.eu/eli/C/2026/2992/oj), EU 2025 | Certified, usually [up to 50% blend](https://www.icao.int/environmental-protection/saf-conversion-processes) |
| E-kerosene | About the same | 1.0 | EUR 8,272/t, a cost estimate, not a market price | Same route as SAF |
| Liquid methane | [47 MJ](https://afdc.energy.gov/fuels/properties) | 0.9 plus a cold tank | [$0.89 per litre of jet equivalent](https://s3.wp.wsu.edu/uploads/sites/2479/2025/10/ASCENT-052_Poster_Final.pdf) (study) | None found for our class |
| Ethanol | About 27 MJ | 1.6 | Cheap and common | Certified in one crop-spraying aircraft family |
| Methanol | 19.7 MJ | 2.2 | Not researched | None found |
| Ammonia | 18.6 MJ | 2.3 plus a pressure tank | Not researched | None found |

- **SAF and e-kerosene.** SAF ("sustainable aviation fuel") is kerosene made from waste oils, plants or alcohol. E-kerosene is made from hydrogen and captured carbon.
  - *Best result:* one PT6 engine in a twin helicopter flew on 100% SAF with [no significant difference](https://www.flightglobal.com/engines/2023/12/leonardo-and-pratt-complete-saf-test-flight-using-aw139/) (manufacturer test).
  - *Approval:* once blended to the standard, it is [accepted as ordinary jet fuel](https://avweb.com/aviation-news/saf-use-approved-in-piper-turboprops/). European regulators describe a target of having [100% fuel standards by 2030](https://www.easa.europa.eu/en/domains/environment/eaer/sustainable-aviation-fuels/what-are-sustainable-aviation-fuels).
  - *Supply:* [2.4 million tonnes in 2026, 0.8% of jet fuel](https://www.iata.org/en/pressroom/2026-releases/12-08-saf-production-grow-below-potential-in-2027/). E-kerosene capacity is only 0.002 million tonnes.
  - *Cost to us:* no weight, no redesign. Filling the baseline tanks would cost about EUR 1,000 with kerosene, 3,000 with bio-SAF and 13,000 with e-kerosene, at those 2025 prices.
  - *Chance:* blends 95%, though not at remote islands; 100% SAF approval 50%; affordable e-kerosene 5%. *Fit:* excellent.
- **Kerosene is no longer reliably cheap.** Jet fuel [nearly doubled during 2026](https://astanatimes.com/2026/12/jet-fuel-nearly-double-in-2026-and-iata-sees-no-quick-return-to-normal/). That raises the value of efficiency and of fuel choice.
- **Ethanol.** It burns in modified piston engines. Embraer's Ipanema has been certified since 2004, with [more than 570 sold](https://www.aviationpros.com/aircraft/press-release/55236841/embraer-celebrates-20-years-since-the-first-ethanol-powered-ipanema-aircraft-was-certified). *For us:* about 60% more fuel weight, so range suffers. Better turned into jet fuel, which [one US plant began doing in 2025](https://www.ainonline.com/aviation-news/aerospace/2025-11-18/lanzajet-starts-saf-production-georgia-plant). *Chance as direct fuel:* 5%. *Fit:* poor.
- **Methane, including bio-methane.** A turbine can burn it, but it must be carried as a very cold liquid. The Tupolev Tu-155 [flew from 1988](https://en.wikipedia.org/wiki/Tupolev_Tu-155), first on liquid hydrogen and later on liquid natural gas, in one of its three engines. *For us:* a bulky insulated tank and leak control, though easier than hydrogen. *Chance:* 5%. *Fit:* fair; it could share the hydrogen mounting points.
- **Methanol and ammonia.** Either can feed an engine or be split into hydrogen for a fuel cell. We found no aircraft flight with either. Ammonia engines are [advancing in ships](https://maritime-executive.com/corporate/successful-type-approval-test-continues-me-lgia-s-seamless-development). Both double the fuel weight, and ammonia is toxic if it leaks in a cabin or harbour. *Maturity for aircraft:* lab. *Chance:* 2% each. *Fit:* poor.

## 4. Engines and propellers

| Engine | Power | Dry weight | Fuel use, lb per hp-hour | Status |
|---|---|---|---|---|
| PT6A-135A | 750 hp | 153 kg | 0.585 | Certified |
| PT6A-60A | 1,050 hp | 221 kg | 0.548 | Certified |
| [TPE331-10](https://en.wikipedia.org/wiki/Garrett_TPE331) | 940 hp | 175 kg | 0.534 | Certified |
| [GE Catalyst](https://en.wikipedia.org/wiki/GE_Catalyst) | 1,300 hp | 290 kg | Under 0.50 | Certified |
| [P&WC PT9A-11](https://www.flightglobal.com/business-general-aviation/2026/12/easa-approves-catalyst-and-pt9a-turboprop-engines/) | 1,060 hp | Not found | [20% less, claim](https://asdnews.com/news/aerospace/2026/10/21/pwc-introduces-certified-pt9-engine) | Certified in Canada and Europe |
| [RED A03 diesel](https://en.wikipedia.org/wiki/RED_A03) | 500-550 hp | [363 kg](https://red-aircraft.de/wp-content/uploads/2026/07/EASA_TCDS_E150_RED_A03_iss3_200722.pdf) | 0.35 | Certified |

PT6 figures are from the [Wikipedia table](https://en.wikipedia.org/wiki/Pratt_%26_Whitney_Canada_PT6). Fuel use is quoted at different power settings, so compare loosely.

- **New turboprops.** Higher pressure and better cooling get more work from each kilogram of fuel. Catalyst uses [printed parts](https://en.wikipedia.org/wiki/GE_Catalyst): 12 replace 855.
  - *Best result:* GE claims [up to 18% better fuel use](https://www.geaerospace.com/news/press-releases/catalyst-turboprop-engine-achieves-faa-certification). No independent check found.
  - *The catch:* the European approvals cover [single-engine aircraft only](https://www.flightglobal.com/business-general-aviation/2026/12/easa-approves-catalyst-and-pt9a-turboprop-engines/). Ask both makers early about twins.
  - *Cost:* about 70 kg more per engine than a PT6A-60A, for Catalyst. *Chance for a twin:* 60%. *Fit:* excellent.
- **Diesels.** Fuel burns under high compression, so less energy leaves as heat. They are certified and use about 40% less fuel per horsepower than small turboprops.
  - *The catch:* they are heavy. Counting radiators, each adds about 270 kg over a PT6A-135A and takes roughly 9-11 hours of cruise to repay its weight in fuel (estimate).
  - *Power:* two give 1,000-1,100 hp. The 4.6-tonne [Seastar](https://en.wikipedia.org/wiki/Dornier_Seastar) uses 1,300 hp. *Chance:* 70%. *Fit:* good for a smaller family member or demonstrator, poor for the first Sea Duck.
- **Recuperated turbines.** A heat exchanger uses exhaust heat to warm air before burning. The 141 hp Turbotech R90 flew at [about the fuel burn of a similar piston engine](https://aopa.org/news-and-media/all-news/2025/april/pilot/french-revolution) (pilot report). Its exchanger weighs about 50 lb. Printing suits these fine passages. *Maturity:* flown, small only. *Could give:* about 20% less fuel (assumed). *Cost:* bulk, leaks, salt fouling. *Chance at 700+ hp:* 7%. *Fit:* good later.
- **Additively manufactured engines.** Printing merges parts and allows complex cooling. It is certified for some engine parts, and Catalyst credits it with 5% less weight and 1% less fuel (claim). *Chance:* already available inside bought engines; 3% for an engine of our own. Do not design one.
- **Better propellers.** More, thinner, swept blades make the same thrust with less waste. Makers report [quicker takeoff and a few knots](https://www.flyingmag.com/aircraft-turboprops-five-blade-hartzell-prop-proves-beneficial-tbm-owners/), not fuel data. Raising efficiency from 82% to 85% would cut fuel 6% (estimate). *Maturity:* certified. *Cost:* little. *Chance:* 90%. *Fit:* excellent, with spray-resistant blade edges.
- **Open rotors.** One large unducted fan moves more air, more gently, than a jet. NASA wind-tunnel work projected [14-40% savings](https://ntrs.nasa.gov/citations/19770054225) at airliner speed against jets. At 160 knots our propeller already gives this benefit. *Maturity:* ground. *Chance for us:* 1%. *Fit:* none.

## 5. Shape: using less energy

### The twin-boom hull
A deep-step "planing-tail" hull has a short, boat-shaped front and a slim tail held clear of the water. It avoids the bulky rear hull that normally drags through the air.

**What NACA measured**
- A standard flying-boat hull had [85% more drag than an airliner-style body](https://www.mdpi.com/2226-4310/13/1/59) (a [1947 test](https://ntrs.nasa.gov/api/citations/19930081949/downloads/19930081949.pdf)).
- The refined planing-tail hull had a drag coefficient of [0.0023, against 0.0066 for the standard hull and 0.0025 for the airliner body](https://ntrs.nasa.gov/api/citations/19930092173/downloads/19930092173.pdf). That best figure is for one central boom. The report expected twin nacelle booms to do as well or better overall, because they shrink the tip floats.
- A [1949 tank test](https://ntrs.nasa.gov/api/citations/19930085938/downloads/19930085938.pdf) used two booms growing from the nacelles. Takeoffs were stable over a wide range, landings were stable, and the booms gave "a substantial amount" of the sideways stability needed. **Smaller wingtip floats, or possibly none, may be enough.**

**What it costs**
- **Water drag.** At the hardest point, drag was 1/2.9 of the weight. NACA quotes [1/4 or better](https://ntrs.nasa.gov/api/citations/19930085871/downloads/19930085871.pdf) for normal hulls. At 7,580 kg that is about 26 kN against 19 kN (estimate).
- **Power.** Two 750 hp engines give about 26 kN at low speed, which leaves no margin. Two 1,050 hp engines give about 32 kN (estimate, 2.6 m propellers).
- **Balance.** NACA warned that so much volume ahead of the centre of gravity could limit the design to special uses. Spray also wetted the booms.
- **Chance:** 65%, since this is our own design work. *Maturity:* tank and wind tunnel. *Fit:* the best of any item here.

### Other shape ideas

| Idea and how it works | Best result | Maturity | Could give us | Cost | Chance | Fit |
|---|---|---|---|---|---|---|
| **Retractable tip floats.** Fold up to become wingtips. The float and strut stop dragging. | [17% less drag](https://www.mdpi.com/2226-4310/13/1/59) on a 1/5-scale model (measured). The authors credit only 8.5% against a good fixed float | Flown, as on the Gweduck ([notes](../reference-aircraft.md)) | 12% less fuel | About 30 kg; jammed or uneven floats | 90% | Excellent |
| **Retractable step fairing.** Slides over the hull step after takeoff. The step then stops shedding air. | 11% less hull drag in tunnel; no gain in the 1/5-scale flight test | Model flown | 1-3% | Seals, sand, salt | 30% | Fair; not needed with the hull above |
| **High aspect ratio or strut-braced wing.** A long, thin wing wastes less energy making lift. A strut carries bending so it can stay light. | [6.8% less fuel](https://www.mdpi.com/2673-4591/133/1/126) on an ATR 72-size aircraft; struts gave little below ratio 16 (study) | Moderate: certified. Extreme: [X-66 shelved](https://ainonline.com/aviation-news/futureflight/2025-05-06/boeing-and-nasa-shelve-x-66-sustainable-flight-demonstrator) | 9% less fuel at ratio 12 | Heavier wing, docking width, flutter with booms | 75% | Good to about 12; a strut also suits a high wing |
| **Load relief.** Fast tabs unload the wingtips in gusts. The wing can be longer without extra structure. | Tamarack: [15-25% less fuel](https://www.flyingmag.com/we-fly-tamaracks-active-winglets/) on a small jet (claim) | Certified on jets | A lighter long wing | Sensors, actuators, proof it fails safely | 40% | Good; second stage |
| **Natural laminar flow.** A very smooth surface keeps air in calm layers. That lowers skin friction. | Otto targets [35% less drag](https://www.flyingmag.com/otto-laminar-flow-testing-low-drag-bizjet/). NASA review: [insects, rain and propeller wash disturb it](https://ntrs.nasa.gov/citations/19880014360) | Flown | 0-5% outboard of the propellers | Mirror-smooth joints; salt and spray | 25% | Poor for printed panels unless finished |
| **Composites.** Fibres run along the loads, so parts weigh less. They do not rust. | Seastar is a certified composite amphibian ([notes](../reference-aircraft.md)) | Certified | Each 1% of empty weight saved cuts takeoff weight about 3.5% (estimate) | Tooling, hidden damage | 90% | Excellent beside printed fittings |
| **Hydrofoils.** Small underwater wings lift the hull early. Waves and hull drag matter less. | NACA seaplane model: [more water drag, bouncy landings](https://ntrs.nasa.gov/api/citations/19930085871/downloads/19930085871.pdf). [2026 thesis](https://odr.chalmers.se/bitstreams/ac60cf36-0f6d-4bd7-a8ef-96d49d8917cf/download): fixed foil gave no shorter takeoff | Flown on REGENT's craft | Rougher water, if actively controlled | 100+ kg, debris strikes | 10% | Poor now |
| **Boundary-layer ingestion.** A rear fan swallows the slow air along the body. Re-energising it takes less power. | [8.2% ± 0.8% less power](https://dspace.mit.edu/entities/publication/39e7719c-0feb-47c7-be8a-a8bd5b4eb3e4) in a NASA tunnel | Ground | 2-5% | Rear fan blocks the ramp; spray | 3% | Poor |
| **Distributed propellers.** Several small propellers blow the wing. It lifts more at low speed. | EcoPulse and Electra flights, section 2 | Flown | Shorter water run | Needs series electric power | 15% | Good later |

**Cheapest gain of all:** fly slower. Best efficiency is near 125 knots (estimate), but headwinds hurt more at low speed.

## 6. Ground effect, sunshine and long shots

- **Wing-in-ground craft.** Flying within a fraction of the wingspan of the water reduces drag.
  - *Best results:* REGENT's electric Viceroy made its [first crewed flight in 2026](https://www.regentcraft.com/news/regent-viceroy-seaglider-worlds-first-human-crewed-seaglider-flight); its 180-mile range is a claim. AirFish Voyager targets [1,000 kg for 300 nm at 100 knots](https://www.flightglobal.com/airframers/st-engineering-aims-for-airfish-service-entry-this-year-with-singapore-ferry-operator/166178.article). DARPA [ended Liberty Lifter](https://www.defensenews.com/air/2025/07/09/darpa-ends-cargo-seaplane-program-eyes-new-uses-for-tech/) after about $98 million.
  - *For us:* at 2 m height it saves about 7% of drag, at 10 m under 1% (estimate, 20 m wing). Ocean waves rule out 2 m.
  - *Maturity:* flown. *Chance as a separate family member:* 35%. *Chance of helping this aircraft:* 2%. *Fit:* a sister craft under maritime rules.
- **Solar assistance.** Cells on the wing make electricity from daylight. Skydweller flew uncrewed for [eight days](https://www.skydweller.aero/?p=1636) in 2026, then ditched when bad weather drained its reserves.
  - *For us:* about 5-6 kW from a 40 m² wing, under 1% of cruise power (estimate). *Maturity:* flown. *Chance:* 60% as a battery trickle charger. *Fit:* useful at a remote mooring, not for propulsion.
- **Beamed power.** A laser on the ground shines on special cells. The record is [800 watts over 8.6 km for 30 seconds](https://www.darpa.mil/news/2025/darpa-program-distance-record-power-beaming), with just over 20% efficiency at shorter range. We need about 870 times that power. *Maturity:* ground. *Chance:* under 1%. *Fit:* none.
- **Compact nuclear.** Reactor heat would replace burning fuel. In the 1950s the NB-36H [carried a 16-tonne reactor and an 11-ton shielded cabin](https://en.wikipedia.org/wiki/Convair_NB-36H) and never used it for thrust. *Maturity:* reactor carried in flight, never propelled a crewed aircraft that we found. *Chance:* effectively 0%. *Fit:* none.
- **Sodium-air fuel cell.** Liquid sodium reacts with air to make electricity, and cartridges are swapped rather than charged. MIT measured [over 1,500 Wh/kg in a lab stack](https://news.mit.edu/2025/new-fuel-cell-could-enable-electric-aviation-0527) and projects over 1,000 for a system. Sodium can ignite when wet, a serious problem on a seaplane. *Maturity:* lab. *Chance:* 2%. *Fit:* watch only.

## 7. The top eight

Ranked by benefit against risk for the first aircraft and its family.

| Rank | Pick | Benefit | Main risk | Next step |
|---|---|---|---|---|
| 1 | Retractable tip floats | 12% less fuel | Jamming | Design to land safely with one stuck |
| 2 | Twin-boom low-drag hull | 12% less fuel, smaller floats | Water drag, balance | Rebuild the 1949 hull in software, match its data, then tow a model |
| 3 | Moderate wing, ratio about 12 | 9% less fuel | Flutter with booms | Compare ratios 9, 12 and 15 |
| 4 | New-generation turboprop | About 20% less fuel | Not approved for twins in Europe | Ask GE and P&WC; keep PT6A as the fallback |
| 5 | SAF-ready fuel system | Lower carbon, more fuel choice | Price, supply | Choose seals proven with 100% SAF |
| 6 | Modern composite propeller | Up to 6% less fuel, less noise | Spray wear | Get maker data at our speed |
| 7 | Diesel for a smaller sibling | About 30% less fuel | Weight, power | Size a 3-4 tonne version |
| 8 | Blown-wing turbo-electric | Much shorter water run | Weight, approval | Follow EL9 flights; test at model scale |

Benefits are estimates and cannot simply be added.

## 8. The energy-flexible airframe

**Principle:** certify and sell a simple turboprop aircraft. Build in only what would be very expensive to add later: space, strong points and clear routes. Do not install wiring, batteries or tanks early.

| Provision | What to build in | Weight |
|---|---|---|
| **Nacelle mounts** | One bolt pattern on each nacelle, strong enough for a 450 kg power unit. That covers PT6A, Catalyst, diesel or electric motor. Firewall in a replaceable section | 20 kg |
| **Boom bays** | One dry, vented, fire-lined bay in each boom behind the nacelle, for up to 150 kg of batteries. Vents point away from cabin and exhaust | 25 kg |
| **Hull bay** | Strong rails near the centre of gravity for up to 300 kg, inside a watertight compartment | 10 kg |
| **Top-of-wing points** | Four strong points above the wing centre for an outside tank pod: hydrogen or methane, up to 400 kg and about 3 m³. Leaks rise away from people | 15 kg |
| **Wiring routes** | Two separated empty channels from booms to nacelles, high in the wing and away from fuel. Sized for 800 volts and 400 amps each, with drains and access panels | 10 kg |
| **Cooling** | A blanked-off air inlet and duct space in each nacelle, for 25-50 kW of heat | 15 kg |
| **Control and data** | Spare panel space, spare network ports, and separate computers for engine and flight control | 5 kg |
| **Structure** | Landing weight equal to takeoff weight, because battery aircraft do not get lighter as they fly | 20 kg |
| **Total** | Plausible range 90-200 kg | **120 kg** |

**What it costs (estimates)**
- Keep the mission: takeoff weight rises from 7,580 to 8,240 kg and fuel by 9%.
- Keep the takeoff weight: cargo falls from 1,000 to 880 kg.
- With the better shape and new engines, the aircraft with provisions weighs about 7,000 kg. **The efficiency work more than pays for the flexibility.**

**What it does not solve**
- **Fuel-cell cooling.** A 600 kW fuel cell may reject about as much heat again. That needs new radiators, not a spare duct.
- **Hydrogen volume.** Replacing 400 kg of kerosene takes about 143 kg of hydrogen, or 2 m³ as a liquid before insulation. That is a short-range aircraft.
- **Approval.** Each new power system is still a major certification project. Good provisions avoid a new airframe, not new tests.

**When to switch.** Swap only when the new system has flown on another aircraft, has an agreed certification basis, carries our mission with measured weights, and has fuel or charging at both ends.

**Order:** turboprop with SAF, then a small starter-generator boost, then blown-wing turbo-electric or a short-range hydrogen or battery version. Test each on an uncrewed demonstrator first.

## 9. Problems and solutions

| Problem | Solutions |
|---|---|
| Low-drag hull has high water drag | Fit 1,050 hp class engines; use blown flaps; try a longer front hull; later add an electric boost |
| An electric boost weighs more than a bigger engine | Going from 750 to 1,050 hp costs only 68 kg per engine. Choose that now; add boost only if it also gives taxi, starting and engine-out help |
| Boom-only stability may not meet today's rules | Test heel angles at model scale; keep small retractable floats as backup |
| New engines not approved for twins | Agree a plan with the maker before design freeze; keep mounts common with PT6A |
| Long wing, booms and heavy nacelles may flutter | Analyse every power option's weight at the start; stiffen booms; ground-shake test |
| 800-volt systems near salt water | Keep them high and sealed; monitor insulation; disconnect automatically on impact or flooding |
| Battery fire in a hull | Put batteries in vented boom bays, not under the cargo floor |
| Provisions grow into dead weight | Fixed 120 kg budget; each item needs an owner and a use |
| SAF missing at remote islands | Carry blended fuel from the hub; design to accept both |
| Company claims prove optimistic | Size with certified numbers only; treat claims as upside |
| Printed surfaces are too rough or porous | Machine or skin the outside; use printing for fittings, ducts and heat exchangers |

## 10. Will hydrocarbons be obsolete by 2032?

For this aircraft, we think not. We found no aircraft that carries 1,000 kg over 695 nm from water without a hydrocarbon or similar liquid fuel. But dearer fuel makes the owner's direction sensible. Efficiency is the best way to get there: with the better shape and slower flight, hydrogen or batteries need to supply far less energy.

**Would change our mind:** a certified hybrid or fuel-cell unit above 500 kW, measured fuel savings from the GE or RTX flights, or battery packs above 500 Wh/kg in aircraft use.

## Not verified

- Independent fuel data for Catalyst, PT9, Ampaire or the GE hybrid. We found none.
- PT9 power: one report lists 1,060 hp, [another 1,700-2,300 hp](https://avweb.com/air-shows-events/pratt-whitney-canada-pt9-turboprop/) for the family.
- US Navy hydrofoil trials on a Grumman Goose. The report (DTIC AD0873851) would not open.
- Whether the 1949 hull results hold at our size. The original was a 65,000 lb aircraft and the gain is scaled from its wing area.
- AirFish entry into service, Ampaire's current certification date, and prices for methanol and ammonia.
- All provision weights and engine-installation weights. They need a real layout.
