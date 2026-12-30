# Research log

Every research report, with its main answer. The reports were written by AI agents on 29 December 2026 and are background material. Check a source before relying on a number, and look in [decisions](../decisions.md) first, because corrections are recorded there.

New here? Read the two marked "Start here", then follow what interests you.

## The aircraft

| Report | Main answer | Last edited (CST) |
|---|---|---|
| [What the show tells us](sea-duck-canon.md) | A shape, a job and a character. No official size, speed or range was found | 2026-12-29 14:47 |
| [Size and proportions](sea-duck-dimensions.md) | About 22.9 m span fits the most clues; the likely range is 19 to 29 m | 2026-12-29 14:45 |
| [Lessons from model builders](sea-duck-builds.md) | What radio-controlled versions have taught their makers | 2026-12-29 14:46 |
| [What similar aircraft can do](comparable-performance.md) | Performance of 31 real aircraft variants, with sources | 2026-12-29 14:54 |
| [Real aircraft worth studying](reference-aircraft.md) | Where to find manuals, drawings and accident lessons. Part of it is corrected by the blueprint report | 2026-12-29 14:34 |

## Building and proving it

| Report | Main answer | Last edited (CST) |
|---|---|---|
| [Certification path](certification-path.md) | Fly prototypes as experimental, then certify under Part 23 at or below 19,000 lb, using certified engines | 2026-12-29 14:54 |
| [Above 19,000 lb](above-19000-lb.md) | The transport rules ask for far more proof, above all on fatigue, birds and system failures. The show's Sea Duck would weigh about 10.5 to 11 tonnes, so it was always over the line | 2026-12-29 22:08 |
| [Operating rules](operating-rules.md) | Who may fly a 17-tonne Sea Duck, and how far from land. In Ecuador, paid flights would use airline rules and need approval to go more than 60 minutes from an airport | 2026-12-29 22:48 |
| [Certification effort](certification-effort.md) | About 1 to 3 million engineering hours, two airframes that never fly and about three that do. A weak estimate | 2026-12-29 22:48 |
| [Could we design our own open engine?](own-engine.md) | Yes as a long-term project, in six steps. The first test, predicting a real motor, missed. The first aircraft should use bought engines. A crew-and-cargo aircraft may qualify for a simpler engine approval | 2026-12-29 21:32 |
| [Engineering software](engineering-tools.md) | Free tools are good enough to design, size and compare shapes | 2026-12-29 14:53 |
| [Evidence packages](toolchain/1-evidence-packages.md) | What to hand over at each step so that someone else can check it | 2026-12-29 14:48 |
| [Design and manufacturing](toolchain/2-design-and-manufacturing.md) | Keep the design as scripts and release frozen files for building | 2026-12-29 14:47 |
| [Air and water simulation](toolchain/3-air-and-water-simulation.md) | Which simulation answers which question, and the test that checks it | 2026-12-29 14:51 |
| [Do we need a big computer?](computing-check.md) | Not for the work planned now. A coarse ship hull came within 7% of a towing tank in 11 minutes on a laptop. Our flying-boat hull got the drag right and the lift 25% too low | 2026-12-29 19:06 |
| [What can we rely on?](claims-check/README.md) | 81 claims listed and 30 retraced: 19 held and 11 were corrected. The concept is too heavy for its mission, and single figures for the slimmer redesign are not reliable yet | 2026-12-29 19:19 |
| [Which calculations can we trust?](virtual-lab/README.md) | Lift, yes. Climb thrust, for planning. Flutter, only to reject a wing. Takeoff drag, balance and weight, no. Fifteen published tests repeat with one command | 2026-12-30 01:02 |
| [Skeptic's check of the laboratory](virtual-lab/5-skeptic.md) | The records hold: 867 retyped values had no errors. Much of the advice was too generous, and our hull is outside every tested range | 2026-12-30 01:33 |
| [Can we predict when thin metal breaks?](virtual-lab/4-structure.md) | Our beam simulation missed, by up to 68%. NACA's hand formulas did better | 2026-12-30 00:22 |
| [Can we predict lift, drag and flutter?](virtual-lab/3-air.md) | Lift and flutter, yes. Drag and balance, no. The first blind flutter test passed. The drag of our own aircraft is less certain than we thought | 2026-12-29 19:42 |
| [Can we predict water drag before looking?](virtual-lab/2-water.md) | Partly. Two old tank tests were predicted first, and both missed their pass marks. More tests are in progress | 2026-12-29 19:22 |
| [OpenFOAM on graphics cards](https://github.com/Jthora/PhysForge/blob/main/docs/openfoam-source-map.md) (in PhysForge) | Most parts are ready. The water-surface step and the time-step smoothing are missing | 2026-12-29 19:20 |
| [Strength and flutter](toolchain/4-structures-and-flutter.md) | Free tools can do most of the analysis; a printed airframe will also need many physical tests | 2026-12-29 14:57 |
| [Systems and autonomy](toolchain/5-systems-propulsion-autonomy.md) | How requirements, hazards, models and tests join into one record | 2026-12-29 14:51 |

## Source library

| Report | Main answer | Last edited (CST) |
|---|---|---|
| [Existing 3D models](reference-library/1-existing-3d-models.md) | No engineering-grade Sea Duck was found. Useful wings, people, pallets and a tested hull were | 2026-12-29 15:48 |
| [Similar projects and methods](reference-library/2-similar-projects-and-methods.md) | None of 22 projects matches ours. Replica 55, OpenSky and Ju 52 NG are the best to learn from | 2026-12-29 15:41 |
| [Blueprints and exact specifications](reference-library/3-blueprints-and-specs.md) | Real hull lines exist for the Albatross and five other hulls, along with real part-by-part weights | 2026-12-29 16:01 |
| [Airframe and physics reading](reference-library/4-airframe-and-physics-library.md) | 54 documents and a ten-hour starting path | 2026-12-29 15:58 |
| [Avionics, engines and systems reading](reference-library/5-avionics-propulsion-systems-library.md) | 55 documents and a learning order | 2026-12-29 15:53 |

## Can this become real?

| Report | Main answer | Last edited (CST) |
|---|---|---|
| [**Start here:** credibility](credibility-think-tank/README.md) | We score 8 out of 30. The numbers repeat, but no design does the job yet | 2026-12-29 17:39 |
| [Shape and drawings](credibility-think-tank/1-shape-and-drawings.md) | The inside fits; the ramp does not work yet. 64 of 79 drawing types are missing | 2026-12-29 16:46 |
| [Weight and balance](credibility-think-tank/2-weight-and-balance.md) | Too heavy: 7,220 kg empty against about 5,775 kg needed | 2026-12-29 16:44 |
| [Simulation](credibility-think-tank/3-simulation.md) | Computing is quick. Proving that it is right takes 70 to 100 engineer hours | 2026-12-29 16:50 |
| [Avionics](credibility-think-tank/4-avionics.md) | Buy certified displays and radios; make the water and wheel warnings | 2026-12-29 16:50 |
| [What earned trust elsewhere](credibility-think-tank/5-credibility.md) | A track record mattered more than test hardware in 41 projects | 2026-12-29 17:41 |
| [Partners and ownership](credibility-think-tank/6-partners-and-ownership.md) | An open commons, with accountable bodies added when needed | 2026-12-29 17:41 |
| [Joining the results](credibility-think-tank/7-integration.md) | The concept misses 14 checks; the best trial misses 4 | 2026-12-29 17:21 |
| [Finding the flaws](credibility-think-tank/8-skeptic.md) | Everything repeats. The concept's fins touch the water | 2026-12-29 17:34 |

## A lighter, slicker airframe

| Report | Main answer | Last edited (CST) |
|---|---|---|
| [**Start here:** what to do now](airframe-think-tank/README.md) | A hull 2.1 m wide and a bare hold might bring it to 6,200 kg. It could then carry 500 kg over 200 nm, with 81% odds by our own estimate | 2026-12-29 18:27 |
| [Hull shape](airframe-think-tank/1-hull-shape.md) | A slim hull saves about 360 kg and gets the rear opening out of the water | 2026-12-29 17:52 |
| [Drag](airframe-think-tank/2-drag.md) | Plan with 3.2 m², not 2.1. Cutting drag cannot close the weight gap alone | 2026-12-29 17:33 |
| [Structure](airframe-think-tank/3-structure.md) | The hull is the heaviest part. Carbon wings, booms and tail save about 375 kg | 2026-12-29 17:35 |
| [Materials and making](airframe-think-tank/4-materials-and-making.md) | Print the moulds and fittings, not metal skins | 2026-12-29 17:29 |
| [Equipment](airframe-think-tank/5-equipment-diet.md) | What to leave ashore, and what each item weighs | 2026-12-29 17:26 |
| [Other layouts](airframe-think-tank/6-configuration.md) | A single body with a side door carries more | 2026-12-29 17:28 |
| [Joining the results](airframe-think-tank/7-integration.md) | One aircraft from all the savings. Its first weight was about 300 kg too low | 2026-12-29 18:26 |
| [Finding the flaws](airframe-think-tank/8-skeptic.md) | The sums are right, but the inputs were hopeful | 2026-12-29 18:20 |

## Energy and propulsion

| Report | Main answer | Last edited (CST) |
|---|---|---|
| [**Start here:** propulsion think tank](propulsion-think-tank/README.md) | Use certified turboprops first. Hydrogen or methanol for the trip with a kerosene reserve makes 300 nm possible on paper | 2026-12-29 15:54 |
| [Hydrogen](future-energy/1-hydrogen.md) | The complete tank system decides what is possible | 2026-12-29 14:54 |
| [Batteries](future-energy/2-batteries-and-electric.md) | Batteries suit short trips; long ones need far lighter packs | 2026-12-29 14:55 |
| [Hybrids and efficiency](future-energy/3-hybrids-fuels-efficiency.md) | A lighter, smoother aircraft helps every power system. Its 31% and 42% savings are withdrawn | 2026-12-29 14:53 |
| [How fast breakthroughs arrive](future-energy/4-breakthrough-forecast.md) | Certification and fuel supply move more slowly than laboratory results | 2026-12-29 14:50 |
| [**Start here:** solar think tank](solar-think-tank/README.md) | Solar gives kilometres, not hundreds. It is best at keeping batteries full at anchor: fit 1 m² first | 2026-12-29 17:12 |
| [Solar 1: sun and surfaces](solar-think-tank/1-sun-and-surfaces.md) | 27 m² is usable, making about 17 kWh on a tropical day | 2026-12-29 16:52 |
| [Solar 2: skin and structure](solar-think-tank/2-skin-and-structure.md) | Use small removable tiles on the hull roof; rigidly glued cells would crack | 2026-12-29 16:53 |
| [Solar 3: electrical system](solar-think-tank/3-electrical-system.md) | Moored without sun, the batteries go flat in about five days | 2026-12-29 16:49 |
| [Solar 4: range](solar-think-tank/4-range-and-cruise.md) | Today's panels cost slightly more range than they give | 2026-12-29 16:46 |
| [Solar 5: emergencies](solar-think-tank/5-emergencies.md) | Turning stopped propellers edge-on helps far more than solar | 2026-12-29 16:49 |
| [Solar 6: ground power](solar-think-tank/6-ground-power.md) | A parked aircraft can help run a clinic | 2026-12-29 16:49 |
| [Solar 7: joining the results](solar-think-tank/7-integration.md) | Same inputs for every script, and where the members disagree | 2026-12-29 17:01 |
| [Solar 8: finding the flaws](solar-think-tank/8-skeptic.md) | Eight faults, all accepted. Read together with the summary | 2026-12-29 17:07 |
| [If everything leaps forward](solar-think-tank/breakthroughs.md) | A lighter airframe multiplies every other gain. Solar mainly recharges a parked aircraft | 2026-12-29 17:06 |
| [Solar surfaces](future-energy/5-solar-surfaces.md) | Worth having when parked; about 0.5% of cruise power in flight | 2026-12-29 14:56 |
| [Water processing](future-energy/6-water-processing.md) | Making drinking water and hydrogen feed water from the sea | 2026-12-29 14:59 |
| [Hydrogen from sunlight](future-energy/7-solar-hydrogen-and-boost.md) | The aircraft's own panels are far too small to fuel it | 2026-12-29 15:01 |
| [Think tank 1: storage](propulsion-think-tank/1-storage-and-carriers.md) | Hydrogen tanks can work for shorter trips; 695 nm remains too far | 2026-12-29 15:22 |
| [Think tank 2: engines and motors](propulsion-think-tank/2-power-conversion-and-motors.md) | The water under the hull can carry away takeoff heat | 2026-12-29 15:22 |
| [Think tank 3: batteries](propulsion-think-tank/3-batteries-and-electric-architecture.md) | About 95 nm might be possible with a very light, low-drag airframe | 2026-12-29 15:19 |
| [Think tank 4: operations](propulsion-think-tank/4-operations-and-infrastructure.md) | Reserve fuel defeats most hydrogen and battery designs, so carry kerosene for it | 2026-12-29 15:19 |
| [Think tank 5: AI, robots and printing](propulsion-think-tank/5-fourth-industrial-revolution.md) | They speed up research and prototypes much more than proof of safety | 2026-12-29 15:19 |
| [Think tank 6: assumption check](propulsion-think-tank/6-assumption-audit.md) | Empty weight is the weakest number in all our studies | 2026-12-29 15:16 |
| [Think tank 7: five concepts](propulsion-think-tank/7-aircraft-concepts.md) | Five complete aircraft compared. Read together with the next report | 2026-12-29 15:39 |
| [Think tank 8: finding the flaws](propulsion-think-tank/8-red-team.md) | Corrected ranges are 13 to 43% shorter | 2026-12-29 15:48 |

## Money, partners and competitors

| Report | Main answer | Last edited (CST) |
|---|---|---|
| [**Start here:** funding](funding/README.md) | Who might pay, in what order, and what they need to see | 2026-12-29 15:08 |
| [Government and universities](funding/1-government-and-research.md) | Grants and research programmes | 2026-12-29 14:53 |
| [Humanitarian groups and foundations](funding/2-humanitarian-and-foundations.md) | Relief bodies, development banks and foundations | 2026-12-29 14:53 |
| [Industry and investors](funding/3-industry-and-investors.md) | Who might pay and what they would want back | 2026-12-29 14:52 |
| [Community and private backers](funding/4-community-and-private.md) | Open-source, community and private routes | 2026-12-29 14:54 |
| [Why a funder says no](funding/5-skeptical-funder.md) | The strongest objections | 2026-12-29 14:58 |
| [Why a funder says yes](funding/6-champion-pitch.md) | The strongest case | 2026-12-29 15:01 |
| [Law and open source](funding/7-legal-and-open-source.md) | Ownership, licences, export rules and the Disney question | 2026-12-29 15:04 |
| [Mallard ME-1A: company](me-1a/1-company-and-status.md) | A similar aircraft. We found a concept, but no hardware | 2026-12-29 15:18 |
| [Mallard ME-1A: design](me-1a/2-design-and-claims.md) | Its cargo claim looks too high. Its high engines and folding floats are worth studying | 2026-12-29 15:15 |
| [Mallard ME-1A: patents and market](me-1a/3-patents-certification-market.md) | No blocking patent found. Four other patents need a lawyer's check | 2026-12-29 15:42 |

## Technology cards

| Report | Main answer | Last edited (CST) |
|---|---|---|
| [**566 technology cards, PDF**](../technology-cards.pdf) | Ideas and other people's projects, graded by evidence, with a cheap first test for each | 2026-12-29 17:19 |
| [What to try first](technology-cards/README.md) | Best 24 picks and ten combinations. Trip fuel might fall 7% on a cautious estimate and 28% on an optimistic one | 2026-12-29 17:13 |

## Breakthroughs

| Report | Main answer | Last edited (CST) |
|---|---|---|
| **Start here:** [Breakthrough think tank](breakthrough-think-tank/README.md) | 400 cards. Only 45 are true research frontiers. The rest is engineering or known practice | 2026-12-30 01:34 |
| [Twenty unsolved problems](breakthrough-think-tank/frontier.md) | What nobody can do yet, why, how it might be solved, and the test that would decide | 2026-12-30 01:34 |

## Patents and open designs

| Report | Main answer | Last edited (CST) |
|---|---|---|
| [**What can we design ourselves and give away?**](make-or-buy/README.md) | Almost the whole airframe. Buy engines, propellers, wheels, radios and raw materials. Ten best designs to start, in order | 2026-12-29 21:32 |
| [Open alternatives to four patents](open-alternatives.md) | Our shape already differs from three of them, one of which has lapsed. The wheels need the most care | 2026-12-29 16:35 |

## Planned

Plans for two more groups, on [digital credibility and solar power](next-think-tanks.md), were approved on 29 December 2026. The solar group finished at 17:12 CST. The credibility group finished at 17:39 CST.

A group on a [lighter, slicker airframe](airframe-think-tank/README.md) ran from 17:18 to 18:27 CST the same day. The [engineering capability plan](engineering-capability-plan.md) proposes five more groups in three waves, using only free tools. Wave 1 is running.

A third group, looking for unpatented ground and preparing open design disclosures, ran from 16:37 to 18:39 CST on 2026-12-29. Its drafts are not in the public repository, because publishing cannot be undone and needs a maintainer's decision first.

## Calculations

The scripts behind the energy, weight and drag estimates are saved in [calculations](calculations/). They have not been reviewed. When a result matters to the design, rebuild it as an [analysis package](../../analysis/README.md).

## Adding a report

1. Put it in the folder for its topic.
2. Under the title, write when it started, when it finished and the time zone.
3. Label estimates, link sources, and list what could not be checked.
4. Save the scripts next to it or in `calculations/`.
5. Add one line to this page.
6. Record any correction to older work in [decisions](../decisions.md).
