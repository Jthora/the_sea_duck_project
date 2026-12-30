# How much work is it to certify a 17-tonne Sea Duck?

*Research report. 2026-12-29, 22:31 to 22:48 CST. Prepared by an AI agent, not checked by a certification specialist.*

This report lists the work needed to certify a 15 to 17 tonne twin-turboprop cargo amphibian under US transport rules (14 CFR Part 25). It counts hours, aircraft and test pieces. It gives no total price, because we found no public source that would support one.

"Estimate" marks our own judgement. Everything else has a source.

## Short answer

1. **Engineering labour is one of the two dominant items: about 1 to 3 million hours (estimate).** That is 500 to 1,500 person-years, or roughly 80 to 250 people for six years.
2. **Building and testing full-size aircraft is the other.** Plan for two airframes that never fly, about three that do, and 1,500 to 2,500 flight hours (estimate).
3. **AI can cut some of the first item and very little of the second.** It can draft, calculate and cross-check. It cannot be the test aircraft, the material sample or the person who signs.

## What published programmes needed

| Aircraft | Test aircraft in flight | Test flight hours | Other facts |
|---|---|---|---|
| Cessna SkyCourier, 8.6 t, not a Part 25 aircraft | [3](https://media.txtav.com/211907-the-next-big-thing-in-flight-has-arrived-cessna-skycourier-twin-utility-turboprop-earns-faa-type-certification) | more than 2,100 | Prototype plus [five flight and ground test articles](https://media.txtav.com/194218-cessna-skycourier-advances-through-development-prototype-assembly-underway), including fuel system and nose leg rigs. Announced 2017, certified March 2022 |
| Dash 8-400 | [5](https://flightglobal.com/bombardier-remains-bullish-on-70-seat-turboprops/21276.article) | 1,300 planned | A larger version of a certified aircraft |
| C-27J | [3](https://flightglobal.com/spartan-cleared-/40926.article) | about 800, of which [more than 400](https://flightglobal.com/spartan-receives-civil-type-approval/38684.article) for the civil certificate | Developed from the older G.222 |
| C-295 | [2](https://aviationweek.com/casas-c-295-military-transport-has-received-certification-faa-spanish-aviation-authorities) by January 2000 | more than 1,300 | Developed from the CN-235 |
| Dornier 328 | not found | not found | First flight December 1991, [certified October 1993](https://flightglobal.com/joining-the-jet-age/28586.article) |
| Dornier 728 jet | [4, plus 1 production aircraft](https://www.flightglobal.com/dream-baby/41933.article) (plan) | 1,800 (plan) | One static airframe and one fatigue airframe, planned to 200,000 cycles |
| Mitsubishi MRJ jet | 5 (plan) | about 2,500 expected | One static and one fatigue airframe, [planned to 240,000 flights](https://link.springer.com/chapter/10.1007/978-3-030-21503-3_60), three times the design life |
| ATR 42 and 72 | not found | not found | [Design life of 70,000 flights](https://www.flightglobal.com/atr-to-launch-life-extension-plan/54462.article) |
| DHC-515 amphibian | none yet | none yet | First flight reported for late 2027 or early 2028 ([Aviation Week](https://aviationweek.com/business-aviation/aircraft-propulsion/dhc-515-program-hits-major-assembly-milestones)), although it is developed from the CL-415 |

The MRJ figures and the DHC-515 date come from search summaries of the linked pages, because the full texts were closed to us. For the CL-415 and C-212 we found no hours or test-article counts.

The C-27J and C-295 are a warning about reading low numbers as targets. Both started from certified aircraft with known wings and handling. A new flying boat starts with neither.

## The work, item by item

| Item | Quantity | Basis | What AI could reduce | What AI cannot replace |
|---|---|---|---|---|
| **Engineering labour** | 1 to 3 million hours | Estimate, explained below | Drafting, routine calculations, drawing checks, tracing each rule to its evidence, finding contradictions | Engineering judgement, approval by accountable people, and learning from failed tests |
| **Computing** | From laptop runs to large jobs of days or weeks each | Estimate. A small hull case took [11 to 34 minutes on 4 cores](../../compute/README.md) | Setting up, checking and comparing cases | Test results that show the calculation can be trusted |
| **Material samples** | None to thousands, depending on material | See below | Test plans and statistics | Making and breaking real samples |
| **Part tests** | 50 to 200 different tests | Estimate from the [rule list](../../requirements/part-25/design-driving.csv): wheel leg drops, bird strikes, seats, fire, tanks, doors, hull panels, floats, lightning | Predicting results, so fewer tests need repeating | The tests |
| **Full-size static test** | 1 airframe | Published programmes above. [25.307](https://www.ecfr.gov/current/title-14/section-25.307) accepts calculation alone only where experience shows it is reliable | Choosing the worst loads | An airframe loaded to 1.5 times the highest expected load |
| **Full-size fatigue test** | 1 airframe, 40,000 to 60,000 simulated flights with water landings | Estimate: two to three times an assumed life of 20,000 flights. [25.571](https://www.ecfr.gov/current/title-14/section-25.571) needs full-size evidence, and no aircraft may fly more than half the cycles tested | Crack predictions, choosing where to look | Finding the crack nobody predicted. The Dash 8-400 test [found failures](https://ad.easa.europa.eu/blob/CF200419_English.pdf/AD_CF-2004-19_1) in an engine mount bracket and in landing gear parts |
| **Flight-test aircraft** | 3, range 2 to 4 | Estimate from the table above | Test planning | The aircraft and test pilots |
| **Flight-test hours** | 1,500 to 2,500, including a season on water | Estimate from the table above. [21.35](https://www.ecfr.gov/current/title-14/section-21.35) alone needs 150 hours for reliability, or 300 with an engine type that is new to certified aircraft | Same-day data reduction, fewer repeated points | Spray, waves, stalls and engine failures in real conditions |
| **Ground equipment** | Loading frames for two airframes, a systems rig, a drop-test rig, tooling, towing and docking gear | Estimate | Design of the rigs | Building and calibrating them |
| **Reviews** | 351 sections that apply on our reading, in 65 design-driving topics plus routine ones | [Section list](../../requirements/part-25/all-sections.csv) | First check of completeness | Independent review by a qualified person |
| **Authority coordination** | 5 to 9 years | [FAA figure](https://www.faa.gov/aircraft/air_cert/airworthiness_certification) for a new type | Preparing documents, tracking questions | Decisions by the FAA and its designees |
| **Factory quality** | One approved quality system and traceable records for perhaps 5,000 to 20,000 different parts | Estimate | Record checks, spotting drift | Inspection, supplier control and responsibility for each aircraft |

Engines and propellers are not in this table. We assume certified ones are bought. Certifying our own would add another programme.

## Where the labour estimate comes from

RAND published engineering hours up to the first aircraft for eight US military aircraft in a [1987 note](https://archive.org/details/DTIC_ADA200264), Table 10. The C-130 took 3.35 million hours, the C-133 took 3.0 million and the B-66, the lowest of the eight, took 1.6 million.

The first C-130 model weighed [26,836 kg empty](https://www.thisdayinaviation.com/tag/roy-wimmer/), and ours is about 42% of that. Scaling by weight gives about 1.4 million hours. We set the lower end at 1 million for good modern tools and an experienced team. We set the upper end at 3 million because today's rules on fatigue, systems safety, wiring and lightning are stricter than those of the 1950s, and because small aircraft do not need proportionally fewer drawings.

This is a weak basis, and we should treat it as such:

- The data are military and from the 1950s and 1960s.
- RAND itself recommended **none** of its formulas for engineering hours of bombers and transports, because the C-5 alone set the trend.
- The hours cover design as well as certification. We found no public source that separates them.

The same note supports the choice of dominant items. For a run of 25 aircraft, it puts engineering at 21% of airframe programme cost, tooling at 23% and manufacturing labour at 29%. Flight testing is 7%.

**How to improve it:** record the hours spent on each finished topic in the rule list, including checking and rework. After about ten topics, multiply up and compare with this range. **The test:** predict the hours for the next five topics before starting them, then publish the misses.

## Material samples: the choice that changes the most

Strength figures must come from enough tests to be statistically sound ([25.613](https://www.ecfr.gov/current/title-14/section-25.613)).

- **Common aircraft aluminium** already has accepted figures in public handbooks, as the FAA explained in a [2003 rule](https://www.govinfo.gov/content/pkg/FR-2003-08-05/pdf/03-19748.pdf). Our joints and thin panels still need tests, but the metal itself does not start from zero.
- **A new composite or printed material** needs its own programme. The national database NCAMP describes the usual minimum in a 2025 report (NCP-RP-2024-009). For parts with more than one load path, it is 18 samples from 3 batches. For a part whose failure would lose the aircraft, it is 55 samples from 5 batches. That is for each property and each temperature and moisture condition.
- That report covers 45 kinds of test in up to four conditions for one material. We estimate 1,500 to 3,000 samples in total.
- **Printed metal or plastic** also changes with the machine, the settings and the direction of printing, so a result from one shop does not automatically transfer to another ([25.605](https://www.ecfr.gov/current/title-14/section-25.605)).

*Solution:* use riveted aluminium with published figures for the main structure, and printed parts only where a failure is harmless. *Test:* list every main part with its material and data source. Any part without a public source is a cost we have chosen to add.

## What a volunteer project can do now, at no cost

Certification cannot be finished without money, an organisation and real aircraft. The early work can still be done well without them, and it lowers the later risk:

1. Work through the rule list, one topic at a time, with calculations that others can repeat.
2. Predict published tests before looking at the results, and record misses.
3. Draft the certification plan: each rule, how it will be shown, and what evidence exists.
4. Choose materials, engines and propellers that already have approved data.
5. Design the static, fatigue, drop and water tests now, so that the airframe has places to attach loads and sensors.

None of this makes the aircraft approved. It makes a later partner's first million hours better spent.

## What we could not find

- Engineering hours for any modern turboprop transport.
- Static and fatigue test details for the Dash 8, C-27J, C-212, CL-415 and SkyCourier.
- Flight-test hours for the ATR 42, Dornier 328, C-212 and CL-415.
- A public breakdown of certification effort separate from design.
