# Batteries and electric propulsion: will they replace fuel by 2032?

*Research report. Last edited 2026-12-29 14:55 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. Screening research for newcomers, not design approval.

**Terms.** **Wh/kg** is stored energy per kilogram. A **cell** is one battery unit; a **pack** is the finished battery with cooling, wiring, sensors and fire protection. Only the pack figure matters to an aircraft, and it is always lower. **nm** is nautical miles (1.852 km). **C-rate** is discharge speed: 1C empties a battery in one hour, 3C in 20 minutes. **Claim** means the maker says so, **derived** means we calculated it from published numbers, and **judgement** means our opinion.

## Short answer

1. **The prediction is half right.** Electric flight is becoming real, and 2026 was its best year yet. Fuel will not be obsolete by 2032 for a 4-9 tonne aircraft that must cross oceans.
2. **The weight gap is about 17 to 1.** In our 8,618 kg model, 100 kg of good 2032 battery moves the aircraft about 3.5 nm. The same weight of fuel moves it about 59 nm.
3. **Batteries improve steadily, not suddenly.** Average car packs gained [about 60% in ten years](https://www.iea.org/reports/ultra-fast-charging-batteries), or 4.8% a year. Going from today's 176 Wh/kg aircraft pack to 500 by 2032 needs 19% a year.
4. **An all-electric Sea Duck carrying 1,000 kg has no useful legal range** in our likely 2032 case, unless the airframe is far lighter and sleeker than existing flying boats. Then it could do about 50 nm.
5. **The best electric version uses batteries for the trip and fuel for the reserve.** It could suit 50-120 nm island hops with 500 kg. It is a sibling aircraft, not the first Sea Duck.
6. **What to do now:** fly on certified turboprops, as the README plans. Reserve space, cooling and wiring routes for a later electric boost system, and test it on a separate vehicle.

## 1. The strongest evidence on each side

### For the prediction

- **A 10-tonne battery aircraft has flown with people.** COMAC's 19-seat CE-25A flew [60.4 km in just under 17 minutes](https://electrive.com/2026/11/17/first-manned-flight-chinas-19-seat-electric-aircraft-takes-off) in November 2026. COMAC lists a 400 km range. Its battery is undisclosed, and [required reserves will shorten the range](https://electrek.co/2026/11/15/china-comac-ce-25a-electric-plane-crewed-flight/).
- **An electric craft close to our size and shape has flown from salt water.** Regent's 12-passenger Viceroy, [15,000 lb maximum](https://techradar.com/pro/electric-plane-that-transforms-into-a-boat-just-flew-its-first-human-crewed-flight-viceroy-seaglider-has-a-15-000lbs-mtow-and-will-fly-up-to-180-miles) in production form, made its first crewed flight on [September 2, 2026](https://www.ainonline.com/aviation-news/futureflight/2026-09-02/regent-flies-electric-seaglider-crew-first-time): 30 seconds, 1,956 ft, about 33 ft up. It stays close to the water, so it is not a normal airplane.
- **Better cells are arriving.** CATL says its 350 Wh/kg aviation cell is [ready for mass production](https://cnevpost.com/2026/08/09/catl-aviation-battery-clears-key-safety-test/). It reports that a pack survived two cells being set alight together, with Chinese regulator representatives watching.
- **A light pack already exists in cars.** NIO's semi-solid pack holds 150 kWh in about 575 kg: [261 Wh/kg, from 360 Wh/kg cells](https://motor1.com/news/676145/nio-es6-solid-state-battery-high-range/). It was not built to aircraft fire rules.
- **Real service trials worked.** Beta's CX300 flew [126 flights and 8,748 nm in Norway](https://www.luftfartstilsynet.no/en/about-us/news/news-2026/norway-completes-its-first-electric-aviation-test-project/), including winter.
- **Purpose-built designs do better than conversions.** A TU Delft study of an 82.5-tonne aircraft finds [750 km on a 320 Wh/kg pack](https://repository.tudelft.nl/record/uuid:701c2eee-db80-4ae8-b63a-ea6bf945a6df). This is a paper design, and its reserve comes from fuel.

### Against it

- **Flown aircraft packs are much heavier than headlines suggest.** Beta's certification-intent pack is 45 kWh and [255 kg](https://spectrum.ieee.org/beta-technologies-electric-aircraft): 176 Wh/kg (derived).
- **Solid-state is early.** CATL's chairman puts it at [level four on a scale of nine](https://electrek.co/2026/10/28/catl-pushes-ahead-20-ah-solid-state-ev-batteries-500-wh-kg/). Small-scale output is planned for 2027 and mass production around 2030, for cars first. The IEA says the promised advantages [have not yet been demonstrated in real-world use](https://www.iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries).
- **Certification is slow.** In 2019 Harbour Air expected paying passengers in one or two years. By 2025 it hoped for [around 2027](https://flightglobal.com/engines/harbour-air-waiting-on-magni650-electric-motor-as-ebeaver-programme-progresses/161804.article). Cells first made in 2030 are unlikely to be in a certified aircraft by 2032.
- **A real customer found the limits.** Air New Zealand called the CX300 [too small to be cost-effective](https://www.ch-aviation.com/news/170700-air-new-zealand-says-alia-too-small-to-be-cost-effective). Its chief executive said even a larger electric aircraft would be limited to short sectors.
- **Prices rose in 2026.** The average pack reached [$117/kWh, up 5%](https://about.bnef.com/insights/clean-transport/battery-pack-prices-rise-5-to-117-per-kilowatt-hour-as-storage-demand-and-policy-changes-push-up-costs-bloombergnef/). Aircraft packs cost far more (section 6).
- **The leaders are adding fuel back.** Heart's next airliner flies [125 miles on battery and 745 as a hybrid](https://avweb.com/aviation-news/heart-unveils-es-36-with-jsx-order/).

## 2. Batteries by chemistry

Cell figures only. Pack figures are in section 3. "n/f" means we found no reliable figure.

| Chemistry | Cell Wh/kg | Power, life and charging | Status | Meaning for us |
|---|---|---|---|---|
| Iron phosphate (LFP) | [Up to 205](https://www.iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries) | CATL claims [10-80% in under 4 minutes; over 90% left after 1,000 cycles](https://www.electrive.com/2026/04/22/catl-renews-its-battery-line-up/) | Mass production; packs average $88/kWh | Ground charging buffer; too heavy for main propulsion |
| Nickel lithium-ion | [Up to 265](https://www.iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries) typical; one Tesla 4680 [measured 232.5](https://iopscience.iop.org/article/10.1149/1945-7111/ad14d0/meta) | Good all-round | Mass production | Today's aviation baseline |
| High-energy lithium-ion | Molicel M65A: [325 claimed](https://www.aap.com.au/aapreleases/cision20250624ae14923) | 26 A from 6.5 Ah (4C); over 1,000 cycles claimed | Sold for e-bikes | Best near-term choice |
| Silicon anode | Amprius: [450](https://www.electrive.com/2025/08/08/airbus-subsidiary-aalto-tests-amprius-sicore-cells-in-the-stratosphere/) flown on a solar drone; [500 claimed](https://finviz.com/news/388076/amprius-introduces-sicore500-high-energy-density-cells-for-unmanned-aviation) | 500 version is rated at 1C; cycle life not disclosed | 500 version due Q4 2026, drones first | 1C is too little power for a water takeoff |
| Semi-solid, "condensed" | [350-360](https://www.electrive.com/2026/04/22/catl-renews-its-battery-line-up/) claimed | n/f for cycle life | In cars; aviation version awaiting aircraft approval | Most likely 2030-32 aircraft cell |
| Solid-state, or nearly | QuantumScape: [301 measured by the maker](https://www.quantumscape.com/blog/a-first-look-at-the-qse-5-b-sample/) | Needs [high pressure](https://www.iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries), which adds pack weight | Samples and pilot lines | Watch; do not design around it |
| Lithium-metal | Cuberg: [405](https://www.pv-magazine.com/2024/08/21/northvolt-closes-cubergs-ops-shifts-lithium-metal-battery-rd-to-sweden/). EHang/Inx: [480 claimed](https://carnewschina.com/2026/06/08/solid-state-batteries-power-22-km-cross-strait-evtol-flight-as-china-eyes-commercial-scale-up/), cell or pack not stated | n/f | Cuberg's California site closed in 2024; EHang flew a small air taxi for 48 minutes | Promising; needs independent data |
| Lithium-sulfur | [420 achieved by 2022](https://ntrs.nasa.gov/api/citations/20220005588/downloads/Final%20Paper%20-%20Battery%20Key%20Performance%20Projections%20based%20on%20Historical%20Trends%20and%20Chemistries.pdf) | Lyten claims [3,000 cycles in satellite use](https://dronelife.com/2025/05/09/lyten-lithium-sulfur-drone-batteries-defense/), without giving Wh/kg | Drones, small batches | Good on weight; life and bulk are open questions |
| Sodium-ion | [Up to 175](https://www.iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries) | Keeps about 90% at -40 °C | Scaling up in China; cells about $80/kWh | Ground storage at cold bases |
| Lithium-air | [1,150 in a coin cell, about 460 in a single-layer pouch](https://arpa-e.energy.gov/sites/default/files/2025-08/09%20AM_0900-1015_06%20Timothy%20Lin-Solid%20Energies.pdf) | 210 W/kg, very low power | Lab | After 2035 |
| Sodium-air fuel cell | [Over 1,500 at stack level](https://news.mit.edu/2025/new-fuel-cell-could-enable-electric-aviation-0527); over 1,000 for a system is a projection | Refuelled, not recharged | Single-cell lab prototype | Best long shot; watch the drone test |

**By region.** *China* leads in production and now in large electric aircraft. State plans call for [mass production at 400 Wh/kg and validation at 500](https://iconnect007.com/article/143260/lowaltitude-aviations-untapped-market-expected-to-drive-solidstate-battery-demand-to-302-gwh-by-2035/143257/ein). *Japan:* Toyota targets solid-state cars in [2027-28](https://electrek.co/2026/12/22/toyota-says-all-solid-state-ev-batteries-coming-2027-2028/), with volume around 2030. SoftBank plans a [stratospheric battery test in fiscal 2028](https://www.softbank.jp/en/corp/news/press/sbkk/2025/20251006_01). *Korea:* Samsung SDI [targets 2027](https://electrek.co/2026/10/28/catl-pushes-ahead-20-ah-solid-state-ev-batteries-500-wh-kg/). *US:* strong in silicon, lab chemistry and aircraft makers. *EU, Norway and Switzerland:* strong in certified motors, battery approval and test programmes.

**Cold and heat.** Ordinary lithium-ion cells should not be fast charged below freezing (general practice), so packs need warming first and cooling afterwards. We found no published range loss from the Norwegian winter trials. Until there is data, assume 10-15% less usable energy in the cold (judgement).

**The CATL 500 Wh/kg aircraft claim.** CATL says a 500 Wh/kg system [flew on a 4-tonne aircraft](https://www.electrive.com/2026/04/22/catl-renews-its-battery-line-up/). We found no independent data on its pack weight, flight time or cycle life.

## 3. Demonstrated values against 2030-2035 targets

| Item | Demonstrated by end of 2026 | Maturity (lab, sample, production, flown, certified) | Published target or forecast |
|---|---|---|---|
| Pack, NASA X-57 | 47 kWh in [860 lb](https://ntrs.nasa.gov/api/citations/20180005737/downloads/20180005737.pdf): **120 Wh/kg** (derived) | Ground-tested pack | Not applicable |
| Pack, Pipistrel Velis | [20 or 24.8 kWh in 140 kg](https://en.wikipedia.org/wiki/Pipistrel_Velis_Electro): **143-177 Wh/kg** (derived; source conflicts) | **Certified**, 2020 | Not applicable |
| Pack, Beta CX300 | **176 Wh/kg** (derived) | Flown, not certified | No figure given |
| Pack, Joby air taxi | [235 Wh/kg](https://www.emobility-engineering.com/content/uploads/magazines/EME025/7/) from 288 Wh/kg cells (claim) | Flown, not certified | None found |
| NASA 2022 study, any aircraft | Production cells now 325-350 (claims) | Production cell | [For 2030](https://ntrs.nasa.gov/api/citations/20220005588/downloads/Final%20Paper%20-%20Battery%20Key%20Performance%20Projections%20based%20on%20Historical%20Trends%20and%20Chemistries.pdf): cells 359 cautious, 489 middle, 584 optimistic; packs 251, 391, 525 |
| Solid-state cell | 301 | Sample cell | CATL aims for [500](https://electrek.co/2026/10/28/catl-pushes-ahead-20-ah-solid-state-ev-batteries-500-wh-kg/); volume around 2030 |
| Advanced module | None | Lab cell | US programme aims for [700-1,000 Wh/kg](https://arpa-e.energy.gov/sites/default/files/2026-01/JOULES-1K_Phase%202_project_descriptions_Final.pdf) in 1 kWh drone modules |
| Motor with electronics | 125 kW at [5 kW/kg](https://ainonline.com/aviation-news/air-transport/2025-02-04/easa-certifies-safrans-125-kilowatt-engineus-100-electric) | **Certified**, 2025 | Wright: [10 kW/kg at 2 MW](https://drivesncontrols.com/tests-start-on-2mw-aircraft-motor-that-is-twice-as-powerful/); on test in 2021, no result found |

**Are we ahead of or behind the forecast?** NASA's equations give roughly 322 (cautious) and 429 (middle) Wh/kg for cells in 2026 (derived). Today's best production cells, at 325-350, sit on the **cautious** line. Flown packs, at 176-235, sit at or below NASA's cautious pack line of about 225.

**Yearly gain needed to 2032, from today's 176 Wh/kg flown pack (derived):** 4.8% (the car-pack average) reaches 233. Our likely case of 260 needs 6.7%, our high case of 350 needs 12%, and 500 needs 19%. NASA's own fit for lithium-ion cells is a steady 8-10 Wh/kg each year.

## 4. Fire rules and why packs are heavy

**Thermal runaway** is a cell overheating until it burns and sets off its neighbours. The [EASA method for electric vertical-lift aircraft](https://consultations.caa.co.uk/airworthiness-policy-team/uk-vtol-moc-under-vtol-special-condition/user_uploads/moc-3-to-sc-vtol.pdf) shows what regulators want:
- With cells deliberately triggered, no spread, flames or fragments outside the pack for 8 hours, and gases leaving only through planned vents.
- Then a worse test, with **at least 20% of the cells** burning (15% with agreement), while the aircraft can still fly on and land.
- Tests on aged packs as well as new ones. We read the 2022 consultation text. EASA's 2023 comment document keeps the 20% heading, but we did not open the final issue. For our Part 23 aircraft the FAA would settle the method case by case.

**Weight penalty.** NASA lists cells as [about 60-70% of pack weight, or 84.5% for one car design](https://ntrs.nasa.gov/api/citations/20220005588/downloads/Final%20Paper%20-%20Battery%20Key%20Performance%20Projections%20based%20on%20Historical%20Trends%20and%20Chemistries.pdf). Joby claims 82%. **Use 65-75% for a safe near-term aircraft pack** (judgement).

**Fires have happened.** NASA's first X-57 pack [failed its fire test and had to be redesigned](https://spinoff.nasa.gov/node/11036). Eviation's prototype was badly damaged in a [2020 ground fire](https://www.flightglobal.com/airframers/2020/11/eviation-alice-fire-involved-lithium-ion-batteries-which-ignited-after-hours-of-powerplant-tests/) involving lithium-ion batteries; the official cause was undetermined. Swiss firm H55 finished [regulator-witnessed module tests](https://evtolinsights.com/h55-successfully-completes-all-regulator-required-propulsion-battery-module-certification-tests/) in December 2025; we found no confirmation of final approval.

## 5. Motors, aircraft programmes and salt water

**Motors are not the obstacle.** They already work and are efficient; the energy store is the problem. Two are certified in Europe: the Velis's 57.6 kW motor (2020) and Safran's (2025).

| Motor | Power | Weight | kW/kg | Status |
|---|---|---|---|---|
| Safran ENGINeUS 100 | 125 kW | n/f | 5 | Certified in Europe, 2025 |
| Beta H500A | [About 640 kW](https://spectrum.ieee.org/beta-technologies-electric-aircraft); its [annual report](https://investors.beta.team/financials/annual-reports/content/0001628280-26-015838/bta-20251231.htm) says 573 hp (427 kW) | 75 kg | 5.7-8.5 (claims) | FAA tests under way |
| magniX magni650 | [Up to 700 kW](https://www.emobility-engineering.com/magnix-magni350-650-magnidrive-100/) | 206 kg with inverters and cables | 3.4 | FAA approval not found |

Always ask whether the inverter, cables and cooling are included. High-voltage systems run at [350-800 volts](https://www.gov.uk/government/publications/high-voltage-battery-systems-risk-to-accident-investigation-activities/high-voltage-battery-systems-risk-to-accident-investigation-activities), which is lethal and stays live after a crash.

| Programme | Real status at end of 2026 | Lesson |
|---|---|---|
| Pipistrel Velis (Slovenia) | Certified 2020; [50 minutes plus reserve; 172 kg payload; one shipped in 2025](https://en.wikipedia.org/wiki/Pipistrel_Velis_Electro) | Certifiable, but a small market |
| RX4E (China) | [Certified for commercial use](https://www.flyingmag.com/china-certifies-4-seat-commercial-electric-aircraft/) around the end of 2024; four seats, about 1.5 hours | China moved first |
| Beta CX300 (US) | No FAA certificate found. The motor still carries ["execution risk"](https://www.fool.com/earnings/call-transcripts/2026/08/12/beta-beta-q2-2026-earnings-call-transcript/), and the aircraft is planned [about 12 months after it](https://investors.beta.team/financials/annual-reports/content/0001628280-26-015838/bta-20251231.htm) | The best-funded Western effort is still late |
| Heart (Sweden/US) | Demonstrator flew [27 minutes](https://www.aviationpros.com/aircraft-maintenance-technology/aircraft-technology/news/55400101/the-largest-electric-aircraft-ever-built-just-took-its-first-flight-the-goal-is-commercial-service-in-2031) in August 2026; product redesigned, service target 2031 | Hybrid beat all-electric |
| Eviation Alice (US) | [One 8-minute flight; most staff laid off in February 2025](https://www.flightglobal.com/aerospace/eviation-culls-workforce-in-temporary-pause/161823.article) | Do not promise range that batteries cannot give |
| Harbour Air eBeaver (Canada) | Nearly 100 test flights; [still uncertified](https://aerocorner.com/blog/are-there-electric-passenger-planes/) in November 2026. Goal: 30 minutes plus 30 in reserve | The most relevant seaplane data |
| Noemi (Norway) | Nine-seat electric flying boat; demonstrator due [mid-2027, service 2030](https://aerospaceamerica.aiaa.org/norway-seaplane-startup-prepares-for-propulsion-tests/) | Composite hull chosen to avoid corrosion |
| Electra EL9 (US) | Part 23 application filed; [450 kg over 1,000 nm, 45 m takeoff](https://aerospaceamerica.aiaa.org/electra-files-to-certify-its-hybrid-electric-plane-under-faa-part-23/) (claims) | Closest hybrid short-takeoff example |
| RTX Dash 8 (Canada/US) | [200 kWh battery, 1 MW motor](https://h55.ch/?p=5032); full-power ground test done, flight not confirmed | Up to 30% fuel saving is a target |

**Salt water is a special danger.** It conducts electricity, so it can short a pack and corrode it. About [36 electric cars caught fire after one 2022 hurricane](https://www.sc.edu/uofsc/posts/2024/11/conversation-flooding-fire-threat-ev-lithium-ion-batteries.php), some long after flooding. We found no public immersion test of an aircraft propulsion battery.

**Blown wings are the most useful electric idea for us.** Many small propellers blow air over the wing and flaps, so it lifts at lower speed.
- Electra's demonstrator lifted off in [46-50 m](https://aerospaceamerica.aiaa.org/electra-cites-progress-on-short-landings-and-takeoffs/) from land. MIT flew a model with [lift coefficients above 10](https://dspace.mit.edu/handle/1721.1/123447), several times a normal wing's value.
- A Russian study of an **8,600 kg amphibian**, almost exactly our limit, used ten 180 kW motors fed by one turbine generator. It predicted a [236 m water run](https://www.icas.org/icas_archive/ICAS2020/data/papers/ICAS2020_0451_paper.pdf). It also **rejected a battery**, because repeated short flights left no time to recharge.
- That aircraft was uncrewed, and the figure is a calculation. A crewed aircraft must also stay controllable when blowing is lost at very low speed.

**AI and 3D printing help, but do not remove the limits.**
- *AI:* one group started from [58 data points, searched a million candidates and found four competitive electrolytes](https://www.eurekalert.org/news-releases/1104049). It judged mainly one property, and each experiment still took weeks to months. AI shortens the search. It does not shorten ageing, fire or certification tests by much.
- *Printed batteries:* one test drone gained [50% energy density](https://spectrum.ieee.org/3d-printed-batteries) by filling odd spaces. The gain is mainly in packing, so it does not mean 50% more Wh/kg.
- *Printed motor windings:* they can [fit more metal into the slots](https://eprints.whiterose.ac.uk/id/eprint/248137), though losses need study. Best use for us: cooling channels, ducts and housings.

## 6. Forecast for 2027-2032 (judgement)

This is for a pack that is **certified and in service on an aircraft by the end of 2032**, measured when new.

| Quantity | Low | Likely | High |
|---|---|---|---|
| Pack Wh/kg (range covered) | 200 (up to 220) | 260 (220-310) | 350 (above 310) |
| **Probability** | **30%** | **55%** | **15%** |
| Motor with inverter, kW/kg | 3.4 | 5 | 7 |
| Continuous discharge | 2C | 3C | 4C |
| Full cycles before replacement | 500 | 1,000 | 2,000 |
| Aircraft pack price, $/kWh | 2,000 | 1,200 | 500 |

**Our probabilities for the end of 2032:**
- Certified aircraft pack at 500 Wh/kg or more: under 2%. Fuel obsolete for 4-9 t aircraft on trips over 300 nm: under 1%.
- A 9-to-19-seat battery airplane certified anywhere: 45%. A hybrid system certified on a Part 23 aircraft: 50%.
- Electric aircraft in regular paid service on trips under 100 nm: 65%.

**Price check (derived).** Beta estimated [18-20 replacement sets and about $13 million over 20 years](https://www.sec.gov/Archives/edgar/data/1784570/000095012325008539/filename1.htm), with 2.5% yearly price growth. That is roughly $2,300-2,500 per kWh, about 20 times the average pack price. It also expects most customers to replace batteries [every 12-24 months](https://investors.beta.team/financials/annual-reports/content/0001628280-26-015838/bta-20251231.htm).

**Signposts**

| Date | Would support the prediction | Would count against it |
|---|---|---|
| End of 2027 | FAA approves the H500A motor; CE-25A flies over 200 km with measured reserves | Both slip again |
| End of 2028 | A flown pack is independently weighed at 280 Wh/kg or more | Best verified aircraft pack is still below 220 |
| End of 2029 | Solid-state cells above 400 Wh/kg sold in volume, with 1,000 cycles at 2C | Solid-state remains in premium cars or pilot lines |
| End of 2030 | A regulator accepts a 350 Wh/kg pack for passengers | CE-25A and Heart add fuel or delay |

## 7. Numbers for the sizing model

| Input | Value | Basis |
|---|---|---|
| Pack Wh/kg | 176 today; 200 / 260 / 350 for 2032 | Sections 3 and 6 |
| Usable share of pack | 0.72 = 0.80 depth × 0.90 aged capacity | NASA uses [0.80 depth](https://ntrs.nasa.gov/api/citations/20205005267/downloads/EATS_jcc.pdf); ageing is our allowance |
| Battery to thrust | 0.74 = 0.90 electrical × 0.82 propeller | Propeller value from our tool |
| Takeoff and climb allowance | 60 kWh | 48 kWh to lift 8,618 kg by 1,500 m, plus 12 for the water run |
| Cables and cooling | 0.3 kg per kW | Judgement; the largest unknown |
| Generator set, 750 kW | 250 kg installed; about 0.93 efficient with cables | Scaled from the [Russian study](https://www.icas.org/icas_archive/ICAS2020/data/papers/ICAS2020_0451_paper.pdf), which gives 96% for the generator |
| Battery weight in flight | Constant | Landing weight equals takeoff weight |

**Do not put batteries into the tool's current fuel equation.** Fuel burns off; batteries do not. Use:

`range (nm) = (battery kg × Wh/kg × 0.72 ÷ 1000 − 60) ÷ kWh per nm − reserve`<br>
`kWh per nm = weight (kg) × 9.81 × 1852 ÷ (L/D × 0.74 × 3,600,000)`

## 8. What an electric Sea Duck could do

**Two airframes at 8,618 kg, 140 knots, still air, 200 kg crew:**
- **Trend airframe:** 63% empty weight from our tool, and L/D 11 (lift divided by drag; higher is sleeker). It uses 5.36 kWh per nm.
- **Stretch airframe:** 50% empty weight and L/D 14. It uses 4.21 kWh per nm. No flying boat in our reference list is this light; the best is 54%. Treat it as a goal.

Motors are assumed to weigh the same as the turboprops they replace. The model has not been checked against a measured electric seaplane.

### All-electric, 1,000 kg cargo

*Worked example, likely case, trend airframe:* 8,618 − 5,444 empty − 200 crew − 1,000 cargo = 1,974 kg battery. × 260 = 513 kWh. × 0.72 = 370 usable. − 60 = 310. ÷ 5.36 = **58 nm in total**. The minimum day visual reserve is [30 minutes](https://www.ecfr.gov/current/title-14/section-91.151), or 70 nm at 140 knots. **The legal range is therefore zero.**

| Pack Wh/kg | Trend: total nm | Trend: after 30 min | Stretch (3,109 kg battery): total nm | Stretch: after 30 min |
|---|---|---|---|---|
| 176 (today) | 35 | **None** | 79 | 9 |
| 200 (low) | 42 | **None** | 92 | 22 |
| 260 (likely) | 58 | **None** | 124 | **54** |
| 350 (high) | 82 | 12 | 172 | **102** |

With 500 kg cargo, the likely case gives 5 nm (trend) or 76 nm (stretch). In bad weather the rule is an alternate airport plus [45 minutes](https://www.ecfr.gov/current/title-14/section-91.167). With a 100 nm alternate that is 205 nm of reserve, which none of these cases can carry.

**Pack needed for 1,000 kg on real missions (derived; trend / stretch airframe):**
- 100 nm plus 30 minutes: 683 / 346 Wh/kg. 200 nm plus 30 minutes: 1,060 / 535 Wh/kg.
- Guayaquil-Galápagos stretch, 695 nm, with the tool's reserves and a 10-knot headwind: about 3,950 / 1,975 Wh/kg. This is beyond any battery described here, including the laboratory ones.

### Hybrid A: battery for the trip, fuel for the reserve

A turbine generator (250 kg) and reserve fuel (375 kg trend, 295 kg stretch) cover the full 205 nm bad-weather reserve. The table shows battery-only distance, in nm, with that reserve untouched.

| Pack Wh/kg | Trend, 500 kg | Trend, 1,000 kg | Stretch, 500 kg | Stretch, 1,000 kg |
|---|---|---|---|---|
| 176 (today) | 33 | 21 | 78 | 63 |
| 200 (low) | 38 | 25 | 91 | 73 |
| 260 (likely) | 53 | 36 | **122** | 100 |
| 350 (high) | 76 | 52 | 169 | 139 |

*Example (likely, stretch, 500 kg):* 4,109 − 500 − 295 − 250 = 3,064 kg battery; × 260 × 0.72 = 574 kWh; − 60 = 514; ÷ 4.21 = 122 nm. **This is the electric version worth studying.** For longer trips, take batteries out and add fuel. Removable packs would let one airframe do both jobs. Whether regulators accept a generator as the reserve must be settled early.

### Hybrid B: turboprops plus electric assistance

- **Cruise saving is small.** Add 700 kg of battery and 300 kg of motors and wiring. At 260 Wh/kg it replaces about 42 kg of fuel per flight, but carrying 1,000 kg costs about 0.2 kg of fuel per nm. **Beyond about 210 nm it burns more fuel than it saves** (160 nm low case, 285 nm high).
- **Payload suffers more.** The turboprop trend aircraft carries about 1,970 kg over 300 nm with full reserves. This hybrid carries about 1,000 kg.
- **Short boost makes sense.** About 400 kW for 5 minutes needs 33 kWh. A high-power 60 kWh pack at 150 Wh/kg weighs 400 kg; motors and cables add about 240 kg. That buys a shorter water run and possible help after an engine failure, not range.

### Hybrid C: turbine generator and blown wing, little or no battery

Electrical losses of roughly 12% (derived from the Russian study's component figures) must be repaid by a smaller wing or better cruise. It suits rough, short water and keeps fuel range. It is the best fit for a rescue or firefighting sibling.

## 9. Problems and solutions

| Problem | Solutions to test |
|---|---|
| Reserves use up the whole battery | Fuel-powered reserve; short routes with several landing places; ask the regulator early about reserves based on energy |
| Battery stays heavy at landing, raising hull loads | Design landing weight equal to takeoff weight; sharper hull V; blown flaps for slower touchdown |
| Water takeoff needs about 1,400 kW, or 2.7C from a 513 kWh pack | Choose 3-4C cells, or pair an energy pack with a small power pack; hydrofoil to cut drag |
| Fire spreads between cells | Fire-stopping walls, planned vents to outside, several isolated packs, tests on aged packs |
| Salt water reaches high voltage | Sealed packs above the flooded waterline (then recheck balance and stability), automatic disconnect, insulation monitoring, leak sensors, fresh-water rinse, full immersion test before flight; quarantine wet packs away from people, since fire can come later |
| Remote base has little power, or is very cold or hot | See the charging sums below; ground heating and cooling cart |
| Packs wear out in 1-2 years, and better cells arrive later | Standard pack bay, voltage and connectors, with a second cell approved early; lease packs; charge gently overnight; reuse old packs as ground storage |
| Blowing lost at low speed | Cross-connected power, many independent motors, minimum speed that is safe with one group failed |

**Charging at a remote base (derived).** Refilling 400 kWh in one hour needs about 430 kW, more than one [320 kW Beta charger](https://spectrum.ieee.org/beta-technologies-electric-aircraft). A 65 kW mobile unit would take over 6 hours. One such flight a day needs roughly 120 kW of solar panels at 4.5 good sun-hours, plus a 400-500 kWh ground battery. That is possible at a fixed island base, but unrealistic in the first days of a disaster.

## 10. Recommended steps

1. **Add battery and hybrid modes to the sizing tool** using section 7, then check them against a flown aircraft with known weight and energy use.
2. **Build a small electric scale model** to measure blown-wing water takeoff, spray and motor-failure control.
3. **Run a salt-water pack test** on a 1-5 kWh module at a qualified battery laboratory. Useful public data appear to be missing.
4. **Review once a year** against the signposts. Start an electric sibling when an aircraft pack is independently verified at 280 Wh/kg or more.

## Not verified

- CE-25A battery, pack weight and energy use; CATL's 500 Wh/kg flight; Regent's battery size and full range.
- Whether H55's battery, the magni650 or Diamond's electric trainer gained approval in late 2026.
- Beta's 336 nm flight was a [proof of concept](https://investors.beta.team/financials/annual-reports/content/0001628280-26-015838/bta-20251231.htm); the same report gives about 215 nm for customer missions. Beta's takeoff weight was not found.
- Independent cycle-life data for 450-500 Wh/kg cells, and airport charging costs. Velis battery figures come from Wikipedia and conflict; get the EASA data sheet.
