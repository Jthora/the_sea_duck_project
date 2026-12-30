# AI, robots and printers: how much do they really speed up a hydrogen or electric Sea Duck?

*Research report. Last edited 2026-12-29 15:19 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. This goes deeper than [report 4](../future-energy/4-breakthrough-forecast.md), which used historical base rates. It asks a different question: at each step, what has been *measured* to go faster?

**Labels:** [measured] test data or official dates · [claim] company or press · [model] calculation · [target] a goal · [est] our estimate, arithmetic shown · [N] seen only in a search excerpt. Reports 1-7 are in [future-energy](../future-energy/).

**Terms.** *Cell* = one battery unit; *pack* = the finished battery. *LH2* = liquid hydrogen. *Tank fraction* = hydrogen weight ÷ (hydrogen + full tank system). *CT* = 3D X-ray. *Self-driving lab* = robots run experiments and software picks the next one.

## Short answer

1. **The slowdown has moved, and part of what report 4 called slow is now getting faster.** Screening catalysts, predicting *average* battery life and turning a design into a flying prototype have sped up 10 to 50 times in published cases.
2. **Three steps have not sped up much:** proving that rare failures will not happen, qualifying printed metal, and building fuel supply. NASA and the FAA wrote in March 2026 that [no end-to-end simulation exists that can be trusted](https://ntrs.nasa.gov/citations/20260001729) to qualify printed parts.
3. **The owner's prediction improves slightly on our evidence.** We put a certified fuel-free airplane carrying 1,000 kg for 300 nm by the end of 2032 at **about 15%** (report 4: 12%). Hydrocarbons obsolete by then stays under 1%.
4. **The earlier reports missed several 2026 results.** The largest is a lithium-metal pouch *cell* above 700 Wh/kg. It came from human-designed chemistry, with no AI mentioned.
5. **This project should make public test data, not new materials.** Three cheap experiments (coolers, cold leak tests, seaplane battery ageing) fill gaps we could not find anyone else filling.

## 1. What the earlier reports missed

| New evidence | Label | Why it matters | Changes |
|---|---|---|---|
| "Discovery Learning" predicted average cycle life of 73-84 Ah pouch cells to [7.2% error from the first 50 cycles](https://arxiv.org/abs/2508.06985). Testing 123 cells fell from 1,333 days to 33. Now in [*Nature*](https://www.eurekalert.org/news-releases/1115301) | [measured] error; [model] time saved | Report 2 §5 says AI "does not shorten ageing" tests by much. For average life, it now can | Reports 2, 4 |
| Nankai University: lithium-metal pouch *cells* [above 700 Wh/kg, about 400 at -50 °C](https://en.nankai.edu.cn/2026/0302/c22796a594037/page.htm), *Nature*, February 2026 | [claim] from the authors' release; cycle life not given | Report 2 §2 lists 480 as its top lithium-metal figure | Report 2 |
| Sion Power flew a [1.30 kg drone *pack* at 364 Wh/kg](https://sionpower.com/2026/06/sion-power-deploys-licerion-strike-battery-with-140-percent-higher-energy-density-in-head-to-head-drone-tests/); 60 minutes against 33 | [claim]; no cycle life | Report 2 §3 tops out at 235 for flown packs. This one has no known crewed-aircraft fire containment | Report 2 |
| Three carbon composites for aircraft hydrogen tanks survived [100 liquid-nitrogen cycles with minimal effect](https://ntrs.nasa.gov/citations/20260006789) (NASA, August 2026) | [measured] strength, not leakage | Report 1 §4 warns that tiny cracks may erase the weight saving. The new data are better than feared, for coupons | Report 1 |
| A small US firm says its flight LH2 tank weighs [15 kg and holds 19 kg](https://hydrogen-central.com/liquid-hydrogen-gtl-announces-pioneering-validation-of-lh2-composite-dewar-tanks-for-aviation-applications/): 56% | [claim], projected. Only a smaller tank was tested, for 21 hours | Report 1's best case is 35%. If true, this changes the answer | Report 1 |
| A German gyroid cooler (a wavy, foam-like shape) carried [4.86 kW/kg against 1.59](https://elib.dlr.de/220827/1/engproc-133-00078.pdf) for a standard one, using about twice the air-pumping power | [measured], 20 cm core | Reports 1 and 4 cite only a companion paper on stretched versions | Reports 1, 4 |
| A [3.5 m, 300 kg hydrogen-fuelled aircraft with a printed airframe](https://www.janes.com/defence-intelligence-insights/defence-news/defence/special-report-hypersonix-steps-up-development-after-dart-ae-validates-core-technologies) flew past Mach 5 in February 2026 | [claim]. Engine performance [was not disclosed](https://aviationweek.com/defense/aircraft-propulsion/australian-scramjet-powered-vehicle-makes-first-hypersonic-test-flight) | A small Australian firm printed a hot hydrogen vehicle and flew it. One flight, minutes long | Report 4 |

## 2. Bottleneck by bottleneck

| Step | Before → after, best evidence | What still takes real time |
|---|---|---|
| **Find a material** | Korean robots tested catalysts in [17 hours, not 32 days](https://www.eurekalert.org/news-releases/1116342), with 32% less scatter [measured by the makers]. Lila's lab screened [2,942 oxides, about 240 a week](https://arxiv.org/abs/2609.30133) [measured, preprint] | Lila tested at 10 mA/cm², roughly 100 times gentler than a working electrolyser [est, typical 1-2 A/cm²]. The best sample then needed a real 1,000-hour test |
| **Design a part** | An AI model redesigned a stent with 1,650 dimensions in [15 simulations and cut strain 32%](https://arxiv.org/abs/2611.26003); an industrial optimiser managed about 10% [model, preprint] | Nothing was built. A simulation can be wrong in the same way twice |
| **First hardware** | [71 days](https://armyrecognition.com/news/aerospace-news/2026/us-tests-venom-autonomous-strike-aircraft-after-71-day-development-cycle) from concept to a flight-ready printed drone; [10 weeks](https://aerospaceamerica.aiaa.org/u-k-startup-eyes-faster-design-production-process-for-turbojet-drone-engines/) from design to a fired turbojet; [under 3 weeks](https://www.voxelmatters.com/leap-71-hot-fires-two-orbital-class-methalox-engines/) from specification to rocket ignition [claims] | These are uncrewed or short-lived. The rocket firm's second engine managed one burn because of start-up trouble |
| **Average ageing** | Batteries: 98% less test time (above). Fuel cells: [up to 30 times faster](https://arxiv.org/abs/2504.18835) on 39 usable small cells [model on real data] | Rare failures, abuse, salt and vibration. An average cannot show a one-in-a-million fire |
| **Make it in quantity** | Safran turbine frame: [18 months to 3 weeks](https://3dprintingindustry.com/news/amaa-2026-safran-scales-additive-manufacturing-across-flight-critical-engine-parts-252495/) [claim]. Fuel-cell coating line: [100 samples in 17 hours](https://www.t.u-tokyo.ac.jp/en/press/pr2025-06-12-002) on 1 cm squares [measured] | Yield. Cells and membranes are thin-film factories, not printer jobs |
| **Inspect it** | Cameras watching each layer found flaws, but the size caught 90% of the time with 95% confidence was [0.66 mm](https://info.ornl.gov/sites/publications/Files/Pub207008.pdf) [measured, 2024]. Two Phase3D trials matched CT [81% and 83% of the time](https://3dprintingindustry.com/?p=253577) [claim] | Smaller pores near the surface start fatigue cracks. Removing them adds [300-400 MPa](https://www.nist.gov/node/1926816) of long-life strength in printed titanium [measured] |
| **Qualify it** | Best blind predictions of internal strain improved from [about 100% error in places (2018) to under 10% (2022)](https://ntrs.nasa.gov/citations/20260001729) [measured] | Material data still cost [over $1 million and 18 months](https://ntrs.nasa.gov/citations/20260001729). The same report sees models mainly *guiding* tests in the next 1-5 years |
| **Certify it** | US electric-motor rules: application to final took [35 months for BETA](https://www.govinfo.gov/content/pkg/FR-2024-12-17/html/2024-29490.htm), then [22 for ZeroAvia](https://www.govinfo.gov/content/pkg/FR-2026-03-18/html/2026-05281.htm). Draft to final fell from 285 days to 69 [measured from dates] | Final rules are the start of proof, not the end. We found no US certificate for either motor yet |
| **Fuel or power on site** | Solar-fitting robots: [up to 24 panels per person per hour, about double](https://www.solarpowerworldonline.com/2026/03/robots-install-100-mw-of-solar-panels-on-1-gw-aes-project/) the usual rate [claim] | Liquefiers, permits, ports and money. We found no AI speed-up here |
| **Cost** | Falls when identical units are made in volume | Aircraft volumes are tiny. Borrow parts from cars, drones and ships |

**Pattern:** speed-ups are largest where a test is cheap, repeatable and allowed to fail. That is the same rule report 4 §6 found in older cases, but the boundary has moved. Average ageing has crossed it. Rare-event safety has not.

**Two warnings about the evidence.** Most speed-ups come from the people who built the tool. And speeding one step does not speed the whole chain.

### Which speed-up matters most? A simple timeline model [est]

We simulated one hydrogen turboprop cargo programme starting in January 2027, 200,000 times. **Every duration is our guess**, given as shortest / likely / longest years. Ageing starts halfway through tank work, certification at 60%. We assume a 35% chance that funding survives.

| Case | Tank and fuel system | Ageing | Certification | Median finish | Done by end of 2032 |
|---|---|---|---|---|---|
| Today's pace | 2 / 3 / 5 | 1.5 / 2.5 / 4 | 3.5 / 5 / 8 | 7.4 years | 2% |
| Only ageing faster | same | 0.8 / 1.5 / 3 | same | 7.4 years | 2% |
| Only tank faster | 0.8 / 1.5 / 3 | same | same | 6.5 years | 11% |
| Only certification faster | same | same | 2.5 / 3.8 / 6 | 6.1 years | 17% |
| **All three faster** | 0.8 / 1.5 / 3 | 0.8 / 1.5 / 3 | 2.5 / 3.8 / 6 | **5.1 years** | **30%** |

- **Speed-ups multiply only when they line up.** Faster ageing alone buys nothing, because certification is still running.
- **All three together are what the owner is really predicting.** That world is possible. It needs funding and regulators as much as clever machines.
- The model covers one programme. More programmes raise the odds that one succeeds, but they share the same tank and rule problems.

## 3. Areas where a step change could come first

**Hydrogen tanks: the most valuable lever.** Report 1 §7 loads about 340 kg of hydrogen for 300 nm. At a 25% tank fraction the empty tank weighs 1,020 kg. At 50% it weighs 340 kg. That returns **680 kg of payload** [est: 340 ÷ 0.25 − 340, less 340 ÷ 0.50 − 340].
- *Evidence:* an older study printed carbon-fibre PEEK (a tough plastic) and found [no through-thickness crack network after 50 cycles to -196 °C](https://dpi-proceedings.com/index.php/asc37/article/view/36416), though strength fell [measured, 2022 abstract].
- *Problem:* German and Japanese researchers show that [pulling a sample in one direction misses the crack networks](https://elib.dlr.de/223257/1/1-s2.0-S1359836826002015-main.pdf) that leak. Many coupon tests may flatter the material [measured].
- *Solution:* stretch samples in two directions while cold, then measure leakage. *Test:* section 5, project B.

**Coolers: useful now, but scored wrongly.** Take 1,000 kW of waste heat, about right for 800 kW of shaft power. Scaling the German results in a straight line [est]:

| | Weight | Air-pumping power |
|---|---|---|
| Gyroid, 20 mm | 206 kg | 200 kW |
| Standard louvred fins | 629 kg | 90 kW |

The gyroid saves 423 kg but needs 110 kW more. At 82% propeller efficiency that is 134 kW, or about 134 kg of extra fuel cell at 1 kW/kg. It also needs roughly 34 kg more hydrogen, or 134 kg with its 25% tank. **Net gain: about 155 kg, not 423** [est]. AI should therefore optimise *aircraft* weight and drag, not kW per kg of cooler.

**Batteries: chemistry jumped, evidence did not.** At a 70% cell-to-pack share, a 700 Wh/kg cell would make a 490 Wh/kg pack [est]. Using report 2 §7's equation with 1,000 kg of cargo and 30 minutes in reserve:

| Pack, Wh/kg | Ordinary airframe | Stretch airframe |
|---|---|---|
| 260 (report 2's likely 2032) | none | 54 nm |
| 350 | 12 nm | 102 nm |
| 490 (if the 700 cell becomes real) | 49 nm | **176 nm** |

So one lab result, *if* it survives cycling, fire tests and scale-up, covers the 50-120 nm island hops. It does not touch 695 nm. We found no published cycle count, which is the first thing to ask for.

**Motor windings and turbine parts: helpful, not decisive.** Printed copper with built-in cooling is [built and tested](https://trid.trb.org/View/2686047) [N]. We found no independent kW/kg for a complete printed-winding aircraft motor. Motors are already good enough (report 2 §5).

**Virtual testing accepted by regulators.** The accepted phrase is ["analysis supported by test evidence"](https://ntrs.nasa.gov/citations/20260009343). We searched the text of the FAA's June 2026 [airliner rule proposal](https://public-inspection.federalregister.gov/2026-12922.pdf) for "artificial intelligence" and "machine learning" and found neither. A blog claim that it bans AI-made evidence is not supported by that text.

**Distributed printing: our own core assumption is unproven.** In a NIST study, differences [between six organisations were significantly greater](https://pmc.ncbi.nlm.nih.gov/articles/PMC5324079) than differences within one build plate [measured, 2016, N]. NASA and the FAA say requalifying a changed machine [can take several months](https://ntrs.nasa.gov/citations/20260001729). *Solution:* frozen recipe, witness samples in every build, one shared database. *Test:* project D.

## 4. When small teams beat big ones

| Team | What it did | What it shows |
|---|---|---|
| Pipistrel, Slovenia | First type-certified electric airplane, [June 2020, in under three years](https://www.easa.europa.eu/en/newsroom-and-events/news/easa-certifies-electric-aircraft-first-type-certification-fully-electric-plane-world-wide), with a "relatively small team" [N] | A small firm *can* finish certification, by adapting an existing airframe |
| AeroDelft, about 60 students | Ran a [liquid-hydrogen fuel-cell drivetrain](https://ioplus.nl/en/posts/student-team-achieves-liquid-hydrogen-flight-breakthrough) on the ground, May 2025 | A borrowed test site and industrial partners replace a big budget. It has not flown on hydrogen as far as we found |
| A father and son, South Africa | [657.6 km/h printed drone](https://www.elektormagazine.com/news/worlds-fastest-drone-guinness?view=print), a Guinness record, December 2025 [N] | Many cheap rebuilds beat a perfect plan |
| Two Toronto students | [Robot chemistry rig for under $500](https://www.mie.utoronto.ca/?p=34931), files free online | Self-driving labs are no longer only for the rich |
| BRINE, Arizona | [230 electrolyte mixes in under 20 hours](https://pubs.rsc.org/en/content/articlelanding/2026/dd/d5dd00353a) on open-source hardware [N] | Same |

**Where small teams lose:** report 4 §5 lists the failures. Small teams win *first demonstrations*. They usually run out of money between demonstration and certificate. Our plan should finish cheap, publishable steps that keep their value if funding stops.

## 5. What this project could do in the next 12 months

Rules: no hydrogen handling in year one. A qualified lab does cryogenic, pressure and battery-abuse work. A person, not AI, reads any ASTM test method. Every prediction is time-stamped and published **before** the test. All budgets are [est]; quotes are needed.

| Project | New knowledge | Method | Cost | Time |
|---|---|---|---|---|
| **A. Cooler contest, scored for the whole aircraft** | First public data we know of on a printed aircraft cooler in **salt spray** | Reproduce the German test in simulation. Let AI agents propose shapes. Print 4 small cores, buy 1 standard core. Measure heat, pressure loss, then repeat after salt and rinse | $8,000-15,000 | 5-7 months |
| **B. Cold leak library** | Leakage of printed metal and printed plastic composite, before and after cold cycling, **stretched two ways** | 30-40 coupons, 100 liquid-nitrogen cycles, helium leak check. Rental is about [$700-750 a week](https://lacotech.com/laco-product/rental-titantest-helium-leak-detector/) [N] | $12,000-25,000 | 6-9 months |
| **C. Seaplane battery ageing** | Life under a **water-takeoff power profile** with salty, humid storage. We found no such dataset | 32-48 cells of 3 types at about [$10-12 each](https://www.18650batterystore.com/products/molicel-21700-p50b-5000mah-50a-battery) [N]. Predict life at cycle 50, publish, then run to the end. At 2 hours a cycle, 500 cycles take 42 days | $10,000-20,000, mostly 20-30 A test channels and fire-safe housing | 5-8 months |
| **D. Same file, five printers** | Do different print shops make the same metal? This tests our factory assumption | One frozen aluminium file to 5 suppliers. CT, tensile and fatigue tests, blind-labelled | $15,000-30,000 | 6-8 months |
| **E. Free practice first** | Is our AI workflow any good? | Predict NIST's [printed-titanium fatigue data](https://www.nist.gov/node/1926816) without looking at the answers. Compare with a standard method | Under $2,000 of computing | 1-2 months |
| **F. Living evidence map** | Shows which claim, test and rule each number rests on | Agents track the signposts, convert every claim to system level, and flag conflicts. Add battery and hydrogen modes to the sizing tool | Under $3,000 | Start now |

**Recommended order:** F and E now, then A, B and C. That is about **$35,000-65,000**. Do D once a real part is chosen. If only one is affordable, choose **C**: cells are cheap, the result helps every electric seaplane, and it tests the biggest AI claim in this report on a harsher job.

**What would stop each project**
- **A:** after one salt-and-rinse cycle, printed cores lose over 20% more airflow than the standard core. Then use wider channels or a washable pre-filter.
- **B:** leakage rises more than tenfold after cycling. Then use a thin metal liner and print only fittings and supports.
- **C:** early prediction misses by over 20%. Then AI ageing forecasts cannot shorten our tests without seaplane data in the training set.
- **D:** shop-to-shop scatter exceeds 10% in strength. Then qualify one recipe on one machine type before spreading production.
- **E:** we do no better than a textbook method. Then use AI for planning and checking only.

**Do not attempt:** discovering a new battery material, building a stack, or printing a hydrogen tank for flight. Others spend hundreds of millions on these, and a small lab adds little.

## 6. Honest probabilities

All are our judgement, cumulative to the end of each year. Some overlap.

| Event | 2028 | 2030 | 2032 |
|---|---|---|---|
| AI-found material in a battery, fuel cell or electrolyser on sale, independently confirmed | 20% | 50% | 75% |
| Independently weighed pack at 300 Wh/kg or more flown on a crewed-size aircraft | 15% | 45% | 70% |
| 50-350 kg LH2 flight tank weighed at 35% or more **and** leak-tight after 100 fills | 12% | 35% | 55% |
| Fatigue-critical printed airframe part approved for civil use | 20% | 50% | 75% |
| Regulator lets in-build monitoring replace CT for a structural part | 3% | 15% | 35% |
| Any authority approves an uncrewed fuel-free aircraft carrying 1,000 kg, any distance | 4% | 15% | 30% |
| Fuel-free seaplane or amphibian certified for 50-120 nm with 500 kg and legal reserves | under 1% | 4% | 15% |
| **Fuel-free airplane certified with 1,000 kg for 300 nm** | under 1% | 4% | **15%** |
| Same for our 695 nm leg | under 1% | 1% | 3% |
| Hydrocarbons obsolete for aircraft of our size | under 1% | under 1% | under 1% |

**Why only three points above report 4?** Ageing prediction, certification templates and tank claims all improved. But one flight of 16 minutes is still the best megawatt hydrogen evidence; we found no second flight.

### If the owner is right, we would see this, in roughly this order

| # | First sign | By |
|---|---|---|
| 1 | FAA certifies an electric engine. It called ZeroAvia's ["imminent"](https://www.govinfo.gov/content/pkg/FR-2026-03-18/html/2026-05281.htm) in March 2026; we found no certificate | Mid-2027 |
| 2 | China's hydrogen turboprop flies over an hour, with tank weight published | Dec 2027 |
| 3 | An outside lab cycles a 500+ Wh/kg pouch cell 500 times at a useful power | Mid-2028 |
| 4 | An outside lab weighs an LH2 tank at 45% or more and it passes cold leak tests | Dec 2028 |
| 5 | A regulator accepts early-life prediction for part of a battery or fuel-cell ageing test | Dec 2028 |
| 6 | An uncrewed cargo aircraft of 1 tonne payload enters paid service without fuel | Dec 2029 |

**Four of the six on time:** raise the 300 nm row to 35-40% and start the hydrogen or battery version at once. **One or none by the end of 2028:** cut it to about 5%.

**What the project should do either way:** keep the certified turboprop first, as the README says. Build the evidence habit now. If the jump comes, the winner will be whoever already has trusted test data and a swappable powerplant, not whoever predicted it.

## 7. Combinations worth exploring

1. **Swappable packs plus early-life prediction.** A pack that leaves the aircraft after each flight can be tested on the ground, given its own life score and retired early. That partly answers the rare-failure problem.
2. **Printed composite tank coupons plus layer-by-layer cameras.** Compare each recorded flaw with where the coupon later leaks. We found no public dataset that does this.
3. **AI-shaped cooler plus cold hydrogen plus rinse water.** Design them as one unit, scored on aircraft weight.
4. **A small fleet of uncrewed seaplanes.** Ten aircraft flying 200 hours each give 2,000 hours, the number in report 4's switching rule. It counts only for the small system. Water landings make failure cheaper, so learning is faster. US rules for routine long-range drones [cleared White House review in the week of 22 December](https://avweb.com/aviation-news/part-108-clears-white-house-review/) but were not yet published.

## Looked for and not found

- A battery, fuel cell or tank on sale that contains an independently confirmed AI-discovered material.
- A flight part whose CT inspection was dropped in favour of AI monitoring.
- A cold leak test of a printed metal hydrogen tank, or a weighed flight LH2 tank in our size.
- Salt-spray results for a printed aircraft cooler, or battery ageing under a seaplane takeoff profile.
- A second flight of China's AEP100, or final results from NIST's fatigue prediction contest.

## Not verified

- **Nature papers** (Discovery Learning, Nankai) were not opened. We read the first as a preprint and the second through the university release. Nankai's cell size, cycle life and test conditions are unknown to us.
- **Tank claim (GTL):** one company release from 2024. A [NASA article](https://spinoff.nasa.gov/node/11419) repeats a 60-70% figure, but we found no independent weighing.
- **Printed airframe and engine timelines** are company claims. Venom's makers released no flight data. The gyroid paper's straight-line scaling to 1,000 kW is ours and ignores ducts, fans and altitude.
- **Fuel-cell ageing** result is a preprint; some of its individual predictions had errors above 20%.
- **Safran** figures are production time, not qualification time.
- **Timeline model** durations, project costs and all probabilities are our own estimates.
- Items marked [N], including rental, cell and drone-rule details, need a direct check before use.
