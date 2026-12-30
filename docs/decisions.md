# Decisions

What has been settled, what is still open, and what earlier reports got wrong. New entries go at the top of each table. Old ones stay, so that people can see how the project got here.

## Settled

| Date | Decision |
|---|---|
| 2026-12-29 | **The 19,000 lb (8,618 kg) limit is lifted.** The main design is now a Sea Duck of 15 to 17 tonnes, planned under the transport rules, 14 CFR Part 25. The 8.6-tonne aircraft stays as a reference. The final size comes from calculation, not from the show. [One generator](../analysis/AP-018_aircraft-generator/README.md) produces every size |
| 2026-12-29 | **Three missions**, each 650 nm out and 650 back without refuelling, not counting the crew: at least 1,000 kg of cargo, a target of 2,000 kg, and a stretch of 3,000 kg. Every result is shown for expected, strict and bad-day conditions |
| 2026-12-29 | **The benchmark trip:** carry cargo from an airport in mainland Ecuador to the Galápagos, about 1,200 km (650 nm), drop it off and fly back. Ideally the aircraft returns without refuelling. An aircraft that cannot make this trip does not meet the goal. [First check](../analysis/AP-016_galapagos-benchmark/README.md) |
| 2026-12-29 | **Cargo comes first** for the first Sea Duck. Pilots check the waves before takeoff and wait for calm water, so the aircraft carries no extra equipment for rough water. It works in sheltered water, [not in open channels](../analysis/AP-014_cargo-first/README.md) |
| 2026-12-29 | Whoever looks after an NVIDIA computer can now run and develop the simulation work from written instructions, the [handoff guide](https://github.com/Jthora/PhysForge/blob/main/docs/handoff.md). A processor result never counts as a graphics-card result, and first-session reports are private unless someone chooses to share them |
| 2026-12-29 | When a technology has a big drawback, we ask whether the same feature helps somewhere else, then count both sides. First use: [hydrogen tanks as floats](../analysis/AP-012_hydrogen-flotation/README.md) |
| 2026-12-29 | PhysForge may change simulation software, including OpenFOAM itself, not only use it. It runs three programs side by side: faster OpenFOAM on any computer, OpenFOAM on graphics cards, and our own solver. A failed attempt leads to a review of what is missing. [Roadmap](https://github.com/Jthora/PhysForge/blob/main/docs/roadmap.md) |
| 2026-12-29 | General work on faster simulation lives in its own repository, [PhysForge](https://github.com/Jthora/PhysForge), linked here as a submodule. The hull runs keep working without it, on the processor |
| 2026-12-29 | All files stay in plain Git, not Git LFS, because LFS has a storage budget that can block a push. Files over 5 MB are rebuilt from scripts instead |
| 2026-12-29 | **Find the least detail that answers the question.** We must show that an ordinary computer cannot reach it before asking for a larger one. Flow simulations run from [compute](../compute/README.md), in short sessions |
| 2026-12-29 | This is a shared project. Its files state what work needs, not what any one person owns. Private setups stay in files that Git ignores |
| 2026-12-29 | **Required work costs a contributor $0.** Digital work never waits for a physical test. Published NACA and NASA experiments take that place, and the physical build is optional. See the [plan](research/engineering-capability-plan.md) |
| 2026-12-29 | If a physical build becomes affordable, the first is a small radio-controlled seaplane, floated and towed on a lake before it flies. It is sized for a home printer. Full-size parts need an outside shop |
| 2026-12-29 | Wave 1 of the [engineering capability plan](research/engineering-capability-plan.md) starts after the airframe group: a check of all our claims, and a virtual test laboratory (first planned as a physical test rig) |
| 2026-12-29 | A think tank works on making the airframe lighter and slicker |
| 2026-12-29 | We look for unpatented ground and prepare open disclosures there. Nothing is published until the owner approves it and a patent lawyer has checked it |
| 2026-12-29 | When a patent stands in our way, we develop and publish a competitive open alternative. It must be a different design, because an open copy would still infringe |
| 2026-12-29 | Newcomers get a small, easy start. The README is visual and fun, and documents follow the project's writing guide |
| 2026-12-29 | Every research effort is documented, with timestamps |
| 2026-12-29 | Install the first batch of engineering tools and set up this workspace |
| 2026-12-29 | The first Sea Duck broadly matches the show and works practically. It does not need to fly the longest missions, but it must make the benchmark trip above |
| 2026-12-29 | Designs are digitized, resized and refitted into one new aircraft. Parts of real aircraft are not joined together |
| 2026-12-29 | Sections are made by many smaller printers and then assembled |
| 2026-12-29 | Purpose: a real, certifiable Sea Duck, then a family of aircraft. The Galapagos route was first an example mission and is now the benchmark (above) |

## Open: needs the project owner

| Question | Suggested answer | Why it matters |
|---|---|---|
| Do we give up the wide military pallet, the heated hold and flight in ice? | Yes, for the first aircraft | The pallet alone costs about 370 kg of cargo over 200 nm |
| Do we also draw a rival with one body and a side door? | Yes, as a fair comparison | It might carry 450 kg more, but looks less like the Sea Duck |
| Do we adopt three products: the aircraft, the engineering tools, and the workshop and laboratory? | Yes, with the aircraft leading | It changes what we build first. See the [engineering capability plan](research/engineering-capability-plan.md) |
| Who would fly the first Galápagos trips: an aid group carrying its own cargo, or a paid operator? | An aid group carrying its own cargo without charge | Paid flights in Ecuador use airline rules and need approval for this distance. See [operating rules](research/operating-rules.md) |
| Who is the named project lead? | One person, in writing | Funders, reviewers and later the FAA need one |
| Which country and US state? Any students involved? | Record here | Decides which grants are possible |
| What neutral name is used when raising money? | Shortlist three, then check trademarks | Disney owns "Sea Duck" and its look |
| Do we want to patent anything? | Decide before the first public upload | Publishing usually ends the chance of a European patent. It also stops others from patenting the same idea later. See the [ME-1A patent report](research/me-1a/3-patents-certification-market.md) |
| Which licences? | Software Apache-2.0; 3D designs CERN-OHL-W v2; documents and test data CC BY 4.0 | Without a licence nobody may legally reuse the work. **Publishing openly cannot be undone.** See [legal research](research/funding/7-legal-and-open-source.md) |

## Working assumptions

| Topic | Value | Source |
|---|---|---|
| Size | Span 22.9 m (75 ft), length 19.9 m (65 ft), wing area 61 m² | [Dimensions](research/sea-duck-dimensions.md) |
| Weight | 15 to 17 tonnes at takeoff from a runway. From water, plan on 14.4 tonnes for the 17-tonne version, with hull frames strong enough to land at 15.1. The reference aircraft stays at 8,618 kg | [AP-022](../analysis/AP-022_generator-2/README.md), [AP-020](../analysis/AP-020_large-hull-water/README.md) |
| Engine and cruise | Two GE CT7-9C, 1,394 kW each, cruising at 5,400 m with oxygen for the crew. We have not confirmed that this engine is still made, so the mounting should also take a PW120A | [AP-021](../analysis/AP-021_engine-and-altitude/README.md) |
| Power system | Kerosene turboprops first, with space kept above the wing for a later hydrogen pod. Look again when a complete hydrogen tank is weighed at 30% or better, or another trigger is met | [AP-025](../analysis/AP-025_propulsion-crossover/README.md) |
| Wing | 35.2 m span, 103 m², with struts. The wing must keep at least 90% of its calculated twist stiffness, or it could flutter | [AP-024](../analysis/AP-024_long-wing/README.md) |
| Cargo | Goal of 1,000 kg over about 600 nm. **No design meets it yet;** the best trial carries about 500 kg over 200 nm | [Closure check](../analysis/AP-005_closure/README.md) |
| Empty weight | 7,220 kg for the concept. A slimmer redesign might reach 6,200 kg (5,550 to 6,850), not yet drawn | [Airframe summary](research/airframe-think-tank/README.md) |
| Drag area | 3.2 m² for the concept and 2.6 m² for the slimmer redesign. Calculated, not measured | [Drag report](research/airframe-think-tank/2-drag.md) |
| Landing gear | Wheels fold into closed wells in the hull sides. Avoid wheels in side floats or shoes, and wheels that poke through a shell moving with them | [Open alternatives](research/open-alternatives.md). Needs a patent lawyer's check |
| Baseline hull | Conventional stepped hull with a rear body. The planing-tail hull is a rival to test | Correction below |

## Corrections

Older reports keep their original text. Where they disagree with this table, use this table.

| Date | What was said | Correction |
|---|---|---|
| 2026-12-29 | Hydrogen for the trip with a kerosene reserve is the best use of hydrogen | Not on the benchmark trip. With 2032 targets it carries about the same as turboprops on hydrogen alone, and less if tanks improve. Shared fuel cells do better. See [AP-025](../analysis/AP-025_propulsion-crossover/README.md) |
| 2026-12-29 | AP-017: a 15-tonne Sea Duck carries 1,600 to 3,200 kg | **Too hopeful.** It kept the small hull and did not check the climb on one engine. [AP-018](../analysis/AP-018_aircraft-generator/README.md) gives none to 2,100 kg of cargo at 15 tonnes, and 150 to 2,600 kg at 17 |
| 2026-12-29 | An Albatross with turboprops carries 2,200 kg on the benchmark trip | Only at its military weight of 17 tonnes, where it could not climb on one engine on a hot day. At its civil weight, our sums give at most about 440 kg with today's engines at 3,000 m. With the same improvements as our design, it carries [about 750 to 1,460 kg](../validation/V-15_generator-vs-real-aircraft/README.md) |
| 2026-12-29 | AP-018: 17 tonnes carries over 1,000 kg in all three conditions, and clearly beats a civil Albatross | **Neither is shown.** A [check against real aircraft](../validation/V-15_generator-vs-real-aircraft/README.md) missed. The proposed fixes give about 1,000 to 1,500 kg, and the uncertainty runs from none to 2,400 kg. With equal engines and cruise height, the Albatross is about level. 17 tonnes still carries about 350 kg more than 15 |
| 2026-12-29 | AP-018: the 17-tonne aircraft is light enough to leave the island from water | Only on an expected day. With strict or bad-day fuel it is 130 to 240 kg too heavy, and it must land on a runway when it arrives with cargo |
| 2026-12-29 | Waves up to 1.0 m are a cautious limit (AP-014) | **Too hopeful for short waves.** A tank model of the Albatross prototype met up to 6.4 g in waves 0.76 m high, and our rule load is about 2.8 g. [AP-020](../analysis/AP-020_large-hull-water/README.md) suggests 0.45 m for short waves and 0.8 m for long ones. Usable days at sheltered Santa Cruz fall from 99% to 53% |
| 2026-12-29 | Two-engine aircraft may fly up to 180 minutes from an airport on one engine | Only under US on-demand rules. US airlines and paid flights in Ecuador get 60 minutes without special approval, and our route needs about 128 to 150. See [operating rules](research/operating-rules.md) |
| 2026-12-29 | Staying under 6,000 or 7,500 lb of payload decides which operating rules apply | True in the US. In Ecuador, takeoff weight above 5,700 kg puts any paid flight under airline rules, even for the 8,618 kg aircraft. See [operating rules](research/operating-rules.md) |
| 2026-12-29 | Our weight formulas can be trusted more at 13 to 20 tonnes than at 8.6 | **No.** A [sealed test](../validation/V-14_flying-boat-weights/README.md) passed only 1 of 4 large flying boats. The 17-tonne aircraft could weigh 9,600 to 12,400 kg empty. We keep planning with 11,218 kg |
| 2026-12-29 | Fuel use from 0.353 kg/kWh and a 24% keep-turning share (AP-001, 005, 008, 009, 010, 013, 016 and 018) | **Too low for a PT6A.** At 390 kW a real one burns about 20% more at 3,000 m and 14% more at 6,000 m. [AP-021](../analysis/AP-021_engine-and-altitude/README.md) has a model fitted to a real handbook. The cargo figures in those older packages are therefore too high |
| 2026-12-29 | AP-018: 17 tonnes carries about 1,620 kg, and 1,000 to 1,500 kg after V-15 | **About 1,150 kg on an expected day and 590 kg on a bad one,** with a real engine and every correction so far. See [AP-022](../analysis/AP-022_generator-2/README.md). At equal rules, a re-engined Albatross carries 80 to 1,110 kg |
| 2026-12-29 | "Small parts left out" (472 kg) and "growth" (526 kg) belong in the 17-tonne aircraft's weight | Small parts are now [counted by name](../analysis/AP-023_part-by-part-weight/README.md), so that line goes. Growth belongs in the high figure. We count half of the calculated saving from carbon parts until one is compared with a real part. The planning weight stays as it is until the wing and wheels are better tested |
| 2026-12-29 | V-15's kinder climb rule could replace ours | **Not yet.** It beat our rule on the [CN-235](../validation/V-16_cn-235/README.md) but passed only 2 of 8 figures, and we found one-engine figures for just one aircraft. The same test suggests that our fuel and climb sums are too pessimistic. No correction is applied, because most of the fuel error came from our guess of the CN-235's drag |
| 2026-12-29 | Above 19,000 lb we can no longer use our own engine | Wrong. The engine needs its own type certificate, and anyone may apply for one |
| 2026-12-29 | Certifying the larger aircraft costs two to four times as much | That was a guess with no basis. Do not use it. A count of the work is being prepared |
| 2026-12-29 | The slim aircraft loses about 390 kg of cargo on a 30 °C day | **Probably not.** It rests on a guessed propeller factor of 0.74. A NASA method that [passed a blind test](../validation/V-13_propeller/README.md) gives about 0.81 in the climb, with 0.74 at the bottom of its range. At 0.80 or more [the loss disappears](../analysis/AP-014_cargo-first/README.md#one-number-could-change-the-answer) |
| 2026-12-29 | One propeller factor, 0.76, covers the whole takeoff from water | **Too hopeful at low speed.** The factor rises from about 0.56 at 5 m/s to 0.78 at 40 m/s ([V-13](../validation/V-13_propeller/README.md)). In a trial run the 17-tonne aircraft still leaves the water on a hot day with 71% spare thrust instead of 90%, and loses about 25 kg of cargo |
| 2026-12-29 | Wheels and legs have a 460 kg budget | The 6,200 kg aircraft holds about 645 kg for them. Count no saving until a published drop test is predicted well. [Skeptic's report](research/make-or-buy/8-skeptic.md) |
| 2026-12-29 | Technology card AVI-023: leaving out the ultrasound sensor avoids US 9,586,694 | It does not. The main claims need two light or radio wavelengths, so use one. For card AVI-039, Boeing's US 7,967,244 is shown as lapsed in 2023. Both need a patent lawyer's check |
| 2026-12-29 | We must buy approved engines and propellers | Slow aircraft with no more than one passenger [have an exception](research/own-engine.md). It may fit an aircraft with crew and cargo only. Buying remains the plan |
| 2026-12-29 | OpenFOAM v2612 has nothing for ARM computers with a graphics card | Its release notes say nothing, but its source has build settings for large ARM servers with an NVIDIA card. See PhysForge's [source map](https://github.com/Jthora/PhysForge/blob/main/docs/openfoam-source-map.md) |
| 2026-12-29 | `flow.py` time estimates | They used processor time. They now use elapsed time, which is what a person waits for. The difference grows when a graphics card does the work |
| 2026-12-29 | The concept's drag area is 2.1 m² | Plan with 3.2 m². Our method guessed four real aircraft too low, by 20% on average. Energy studies that used 2.1 show ranges about 15% too long for the concept. Solar panels still add almost no range. See the [drag report](research/airframe-think-tank/2-drag.md) |
| 2026-12-29 | Airframe integration report: the redesign weighs 5,897 kg empty | Use 6,200 kg. The first figure left out about 300 kg of parts, such as wheel legs and the rear cover. See the [skeptic's report](research/airframe-think-tank/8-skeptic.md) |
| 2026-12-29 | Airframe reports: wheels 3.1 m apart; struts save 240 kg; the pool model's deck sits 34 mm above water | Wheels need 3.6 m. Struts save between nothing and 220 kg. The deck should sit at 24 mm |
| 2026-12-29 | A hull simulation needs 300 to 1,080 processor-core hours and a rented computer | That is one study at about 20 million cells. A coarse run of ours took 11 minutes on four laptop cores and came within 7% of a tank test, though it had not fully settled. See the [computing check](research/computing-check.md) |
| 2026-12-29 | Sizing calculator: 8,249 kg takeoff weight carries 1,000 kg over a 695 nm leg | Too hopeful. The part-by-part check needs 10,213 kg for 600 nm. Use the calculator for comparing routes only |
| 2026-12-29 | Layout report: the ramp opening is 0.10 m under water | That assumed level floating. The concept floats about 9° tail-down, so it is about 0.66 m under |
| 2026-12-29 | Weight report: a four-change design at 6,240 kg carries 470 kg over 600 nm | It does not fit, does not leave the water and climbs too slowly on one engine |
| 2026-12-29 | Credibility reports on Quest and OpenFlexure | Quest still needed another $20 million. OpenFlexure's page names no approved manufacturer |
| 2026-12-29 | Four patents from other owners need a lawyer's check | Add Divergent's US 12,111,638 (filed 2021) and US 12,280,554 (filed 2020). The first is reported to claim software that chooses where to split a product into printed parts; the second, two robot arms joining parts without a fixture. Until a lawyer has read them, people choose where our sections split, and we join them in a simple cradle with locating pins. We could not open either patent page to confirm this. See cards AIE-008 and PRT-019 |
| 2026-12-29 | On a 30 °C day, fit larger propellers or fly lighter | The PT6A-60A holds full power only up to [25 °C](https://caa.co.uk/Documents/Download/3939/984aa08e-5352-4da9-824b-309ec7cec37d/2935). The PT6A-65B holds 12% more up to 43 °C and weighs 4 kg more. By our sums it wins back about 320 kg of cargo on a hot day. **On hold.** With a propeller factor of 0.80 or more, today's engines carry the most, and [our test](../validation/V-13_propeller/README.md) points to about 0.81. See [AP-013](../analysis/AP-013_card-gains/README.md) and [AP-014](../analysis/AP-014_cargo-first/README.md) |
| 2026-12-29 | Hydrogen tanks could double as floats and replace the wing-tip floats | Only inside large side sponsons, and the sealed cells do the work, not the tanks. That costs about 90 kg of cargo against the wing-top pod. In German tests, 60 of 75 liquid-hydrogen releases on or in water caught fire. **Keep the tanks above the wing.** See [AP-012](../analysis/AP-012_hydrogen-flotation/README.md) |
| 2026-12-29 | Airframe summary: moving the wing forward makes the balance worse, and the empty aircraft tips at 27% of the wing chord | Only if the wheels stay where they are under the wing. With the wheels about 0.2 m further back, the limit becomes 34.5% and every loading we checked balances. See [AP-011](../analysis/AP-011_slim-aircraft/README.md) |
| 2026-12-29 | Earlier flooding check of the slimmer aircraft: worst angle 8° | One pair of spaces under the rear deck leaves it 23° tail-down when flooded. About 1.8 m³ of foam or gas bags there cuts that to 10° |
| 2026-12-29 | Stability report: neutral point at 62% of the wing chord, rear loading limit at 52% | Use 57% and 47%. A blind test put our calculated neutral point about 5% of the chord too far back. The 12 to 27% loading range still fits. See the [air tests](research/virtual-lab/3-air.md) |
| 2026-12-29 | Flutter speeds taken straight from a calculation | Lower them by 15% first. Our blind test came out 8% too high on average |
| 2026-12-29 | Adding 10% to calculated drag covers nacelles, booms and joints | It is far too little. The blind test was 35% low. Keep 3.2 m² for the concept, and treat 2.6 m² for the slimmer aircraft as hopeful |
| 2026-12-29 | Solar integration report: panels cost about 4 km per flight | That assumes the aircraft can carry them as extra weight. At 7,220 kg empty it cannot. If they replace fuel, full panels cut hydrogen range from 294 to 177 km, and turboprop range from 239 to 143 km. See the [solar summary](research/solar-think-tank/README.md) |
| 2026-12-29 | Solar emergency report: sunlight adds 186 m of glide | Panel drag may take away 33 to 269 m. Claim no glide benefit |
| 2026-12-29 | Plan for the solar group: a solar-charged 10 kWh battery could give two minutes of useful thrust at 300 kW, for a powered landing | A battery that size supplies about 45 kW, and turboprops would need added motors. It is worth having for instruments, radios and pumps |
| 2026-12-29 | Older reports: solar covers 34 m² and makes 23 kWh on a tropical day | About 27 m² (15 to 54) and 17 kWh, measured on the 3D shape with shadows |
| 2026-12-29 | ME-1A patent report: retractable gear should avoid Robinson's patent | That is not enough. Two related patents, US 10,214,283 and US 10,730,612, also reach some retractable wheels. See [open alternatives](research/open-alternatives.md) |
| 2026-12-29 | ME-1A patent report: Leader's flat-bottom float patent, US 8,807,478, runs to 2030 | Google Patents shows that it lapsed in 2018 because the fees were not paid. A lawyer should confirm this with the patent office |
| 2026-12-29 | No free station-by-station hull drawings exist | They do. The Albatross and five other hulls are listed in the [blueprint report](research/reference-library/3-blueprints-and-specs.md) |
| 2026-12-29 | Energy reports 1 to 7 and think-tank reports 1 to 8 | Section 7 of the [propulsion summary](research/propulsion-think-tank/README.md) lists corrections line by line. The largest: concept ranges fall 13 to 43%, and an idling engine burns about 24% of full-power fuel, on the one engine we have data for |
| 2026-12-29 | Certification report: older FAA guidance and engine failure on water | AC 23.1419-2D on icing was cancelled in 2020. AC 23-8C page 104 covers engine failure on water for small aircraft. See the [systems library](research/reference-library/5-avionics-propulsion-systems-library.md) |
| 2026-12-29 | Base our hull on NACA's 1949 twin-boom hull, with about a third of the usual air drag | That hull is narrow and ends in a point, so it cannot hold a rear ramp. Scaled to our weight it would be about 4.3 ft wide; ours is 12.6 ft. **Do not use its drag figure for our cargo hull.** The 31% and 42% fuel savings in [future-energy report 3](research/future-energy/3-hybrids-fuels-efficiency.md) depend partly on it and must be recalculated. See [ME-1A design check](research/me-1a/2-design-and-claims.md), section 5 |
| 2026-12-29 | Typical takeoff weight is 7,580 kg | 8,249 kg, after correcting a reference aircraft. Some future-energy and toolchain reports still use the old value |
| 2026-12-29 | 40-60 m² of usable solar area | About 34 m² on the largest version. Later corrected to 27 m², above |
