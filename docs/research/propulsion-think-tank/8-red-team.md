# Red team: do the five concepts survive?

*Research report. Last edited 2026-12-29 15:48 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. Screening work, not design approval. I attack [file 7](7-aircraft-concepts.md) and the reports under it. "R1" to "R7" are the [future-energy](../future-energy/) reports.

**Labels.** [measured], [claim] (company or press), [model] (someone's calculation), [target], [est] (my arithmetic), [N] (search excerpt only). **Numbers with no label are [est]** from my own scripts, listed in section 9.
**Terms.** *Drag area*: the size of a flat plate with the same drag, leaving out drag caused by lift. *L/D*: lift divided by drag. *Idle fuel*: fuel burned just to keep a turbine turning. *LH2*: liquid hydrogen.

## 1. Verdicts

1. **The architect's arithmetic is sound. Three inputs are not.** With his inputs, my separate model matches his ranges within about 2% and his cargo within 6%. With inputs I can defend, ranges fall 13-43%.
2. **His drag is too low for our wide hull, and he assumed too little idle fuel.** A maker's data table gives 24% idle fuel, not 15%. He had looked for such a curve and not found one.
3. **That second error helps his best idea.** Resting one engine in cruise saves about **17% of trip fuel at 120 kt**, not 12%.
4. **Methanol vanished without a reason.** File 1 said "test cheaply". File 7 never mentions it. It comes within about 110-180 kg of the hydrogen pod's cargo at 300 nm with today's parts, using ordinary tanks.
5. **Hydrogen for the trip with a kerosene reserve still closes at 300 nm on 1980s-class tanks.** That is the most important survivor for the owner's prediction.

| Concept | Verdict |
|---|---|
| A. Certified turboprop | **Keep as the first aircraft.** Lower its range claims by about 20-30% |
| B. Linked Twin | **Keep the resting engine. Drop the boost pack.** Test cruise on one engine *without* a shaft first |
| C. Island Hopper | **Not a 1,000 kg aircraft.** Keep as a light-load or uncrewed trial |
| D. Cold Pod | **Keep as the lead hydrogen concept, up to about 300 nm.** Move the tanks out of the propeller plane |
| E. Water Maker | **Drop as a design. Keep as a watch list.** Its range is not robust |
| F. Methanol trip (missing) | **Add as a paper study and an engine-maker question** |

## 2. My recalculation

### What I changed, and why

| Input | Architect | Mine | Reason |
|---|---|---|---|
| Drag area, today / 2032 | 1.78 / 1.78 m² | 2.25 / 2.15 m² | His equals 19 sq ft. Our own [ME-1A check](../me-1a/2-design-and-claims.md) estimates 20-22 for the smaller Seastar and 21-24 for the SkyCourier, a landplane. Our hull is 12.6 ft wide with 6.5 ft cowlings |
| Wing efficiency factor | 0.80 | 0.75 | Wide hull, nacelles and booms all disturb the wing |
| L/D at 130 / 160 kt, today | 13.5 / 11.7 | 11.4 / 9.6 | Follows from the two rows above. File 6 reached 9.5 at 160 kt by another route |
| Same, 2032 with 27 m wing | 15.3 / 12.6 | 13.2 / 10.6 | Same |
| Idle fuel share | 15% | **24%** | See below |
| Empty weight, 2032 | 3 points lighter | No saving; +86 kg for the longer wing | No evidence for it. The all-composite Seastar is 75% empty |

**The part-load curve.** A seaplane operator reproduces Pratt & Whitney Canada's [2007 emissions sheet for the PT6A-27](https://www.kk.dk/sites/default/files/agenda/f6e71293-3102-444e-8b99-0ceb4f8446b6/24b332fd-d9b1-44fa-a678-dc28a3f6774e-bilag-14.pdf) [measured by the maker, second-hand copy]:

| Power | Fuel | Fuel per horsepower-hour |
|---|---|---|
| 100% (680 hp) | 185 kg/h | 0.60 lb |
| 85% | 164 kg/h | 0.62 lb |
| 30% | 88 kg/h | **0.95 lb** |
| 7% | 52 kg/h | 2.4 lb |

A straight line through these points gives 23-25% idle fuel. **Limits:** a 1960s engine, at sea level, standing still. A newer, larger engine at 10,000 ft may differ. It is still far better evidence than a guess.

### Results at 8,618 kg takeoff

All at 130 kt, except where marked. "+5 points" means empty weight 5 points worse than my case.

| | Architect | His inputs, my model | **My inputs** | My inputs, +5 points | Who is right? |
|---|---|---|---|---|---|
| A today, range with 1,000 kg | 830 nm | 830 | **677** | 461 | Mine: drag and idle fuel |
| A 2032, same | 1,170 | 1,171 | **797** | 517 | Mine; half the gap is the 3-point hope |
| A cargo, 300 nm, today / 2032 | 1,900 / 2,138 kg | 1,900 / 2,137 | **1,759 / 1,771** | 1,328 / 1,340 | Mine |
| B full, range with 1,000 kg, today / 2032 | 600 / 1,070 | 598 / 1,072 | **472 / 745** | 199 / 397 | Mine |
| C, range with 1,000 kg, today / 2032 | 21 / 68 | 22 / 69 | **17 / 47** | 8 / 30 | Mine |
| C pack needed, 50 nm, 50 nm alternate | 217 Wh/kg | under 251 | **295** | 425 | Mine |
| D hydrogen range, fixed tank, today / 2032 | 265 / 375 | 267 / 375 | **232 / 326** | not run | Mine |
| D cargo, 300 nm, today / 2032 | 1,210 / 1,884 | 1,278 / 1,923 | **1,099 / 1,568** | 668 / 1,137 | Mine. His own step size explains the 6% in column 3 |
| E 2032, range with 1,000 kg | 1,145 nm | 1,146 | **650** | 75 | Mine: 33% from the 3 points, 14% from drag, 43% together |
| Water thrust margin, A / C and E, at ÷3.5 | 32% / 22% | 32% / 22% | same | same | **He is right.** So is the 1% at ÷2.9 |
| One-engine climb at 2% | 614 kW | 614 | **660** | not run | Both pass on 783 kW |
| Pod crash load | 180 kN | 180 | same | same | Arithmetic right; rule reading is not (section 3) |

**A reality check.** De Havilland's sheet for the [Twin Otter on amphibious floats](https://dehavillandfield.com/wp-content/uploads/2022/08/Twin_Otter_FLOAT_Spec_Sheet_web.pdf) lists 1,134 kg over 100 nm and 903 kg over 250 nm [claim]. That is 1.54 kg of fuel per mile, or 0.27 kg per mile per tonne of aircraft. The architect's Sea Duck needs 0.17, or 39% less. Mine needs 0.20, or 28% less. A hull is sleeker than floats, and we fly slower. But **even my figure may be kind to us.**

## 3. Do the sources say what we say they say?

I opened these today unless marked.

| # | Claim | Result | What I found |
|---|---|---|---|
| 1 | Shuttle tank: 103 kg empty, 42 kg of hydrogen | **Confirmed** | [Maker's paper](https://iopscience.iop.org/article/10.1088/1757-899X/101/1/012086/pdf): 103.2 kg, 34 built, ±5 g. It works at about 225 psi and needs heaters to push fuel out. Those heaters were sized for small fuel cells |
| 2 | HEAVEN tank: 11% complete, 23% vessel | **Confirmed** | [Project slides](https://indico.cern.ch/event/1296489/contributions/5881464/attachments/2902099/5090000/JEUNESSE%20-%20Wed-Or8.pdf) also say future tanks "can be higher than 20%". No number for ours |
| 3 | GTL composite tank: 15 kg holding 19 kg | **Partly** | The [article](https://www.compositesworld.com/news/gtl-validates-lh2-composite-dewar-tanks-for-use-in-aviation) opens. The president describes a flight-type tank. The 21-hour test was a smaller one. No outside weighing found |
| 4 | Phantom Eye: 61% tanks | **Partly** | Tank weight, 279.5 kg each, is confirmed. The 1,900 lb of hydrogen rests on one [minor site](https://futuristicnews.com/phantom-eye-by-boeing-drone-on-hydrogen/) |
| 5 | Heavy items need 18 g forward | **Partly** | The [old rule](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/xml/CFR-2016-title14-vol1-part23.xml) gives 18 g for items "within the cabin". Paragraph (e) extends it "up to" that level. For an outside pod, 18 g is cautious, not automatic. **For batteries in the hold it plainly applies** |
| 6 | One engine can burn either fuel | **Confirmed, with limits** | [NASA](https://www.nasa.gov/?p=551465): one of two B-57 jet engines switched in flight in 1957. It was a turbojet and experimental, not a turboprop |
| 7 | China's hydrogen turboprop flew once | **Confirmed as a claim** | [April 2026](https://www.air-journal.fr/en/2026-04-07-hydrogen-propulsion-a-7-5-tonne-chinese-cargo-aircraft-completes-a-first-of-its-kind-test-flight-5283723.html) [N]: 16 minutes, 36 km, 300 m high. No second flight found |
| 8 | A turbine wastes 15% of full fuel at idle | **Wrong for the one engine with data** | About 24%, section 2 |
| 9 | L/D 13.5 at 130 kt today | **Not supported** | No source. It needs less drag than a smaller, narrower seaplane |
| 10 | 2% climb after an engine failure | **Partly** | [23.2120](https://www.law.cornell.edu/cfr/text/14/23.2120) asks 2% of Level 4 (10-19 seats). A slow cargo version with few seats faces 1.5% at 5,000 ft in cruise shape. Decide the seat count first |
| 11 | Boost packs give 1 kW/kg | **Confirmed as a claim** | [Airbus](https://www.airbus.com/en/newsroom/news/2022-03-airbus-high-voltage-battery-technology-prepares-for-ecopulse-flight-test): around 350 kg, up to 350 kW |
| 12 | Resting an engine saves 15% | **Confirmed as a hope** | [Airbus Racer](https://verticalmag.com/news/airbus-installing-eco-mode-in-racer-enhanced-helicopter-demonstrator/): "potentially by up to 15 percent". Not yet measured |
| 13 | Fuel-cell radiator costs 4.3% or 11.3% | **Confirmed** [model] | [Chalmers](https://research.chalmers.se/publication/554837/file/554837_Fulltext.pdf), for an aircraft roughly 2.7 times our weight |
| 14 | Methanol turbines ran well (file 1) | **Could not open** | The paper refused me. One search found methanol *ship* engines but no aircraft engine |

**A check on GTL from basic strength.** The outer shell must resist outside air pressure without buckling. A plain carbon shell of that size needs about 3 mm, or 16-18 kg for the outer shell alone. So a 15 kg *total* needs a sandwich or ribbed shell. That is possible, but it leaves little for dents and crash loads. Buckling weight also grows in step with volume, so **size alone does not improve the shell's share.**

## 4. Each concept: objection, defence, fix

### A. Workhorse
- **Objection.** 65% empty is a trend line. Modern amphibians in our table are 65-75%. At +5 points, range with 1,000 kg falls to 461 nm.
- **Defence.** It is the only concept that still carries 1,300 kg for 300 nm at +5 points. Fuel, engines and rules exist.
- **Best fix.** Fly at 115-120 kt, narrow the planing bottom and shrink the cowlings, as the [dimension study](../sea-duck-dimensions.md) advises. Its fuel can also be fossil-free with **no hardware change**, using approved synthetic blends.
- **Test.** The parts-based weight estimate, predicted blind for three real aircraft. *Kill:* over 68% empty.

### B. Linked Twin
- **Objection.** At 130 kt with my drag, one engine cannot hold the aircraft up while it is heavy. Starting at full weight, the 300 nm saving falls to about 2%. The PT6A has no ready connection for a cross-shaft, so a new gearbox needs approval. If the working engine stops, both are out for a time.
- **Defence.** At 120 kt one engine is enough. With a 180 kg shaft it still matches A's 300 nm cargo and saves 17-20% of fuel. With 150 kg it adds about 120 nm of range today. The pair-with-clutch idea is not exotic: Pratt & Whitney's [PT6T](https://www.rtx.com/en/prattwhitney/products/helicopter-engines/pt6t) joins two PT6s with "a clutch system enabling twin and single engine operation", on one output shaft.
- **Best fix: try no shaft first.** Four-engine P-3 patrol aircraft routinely [shut one engine down on station](https://wikiwand.com/en/P-3_Orion) [N]. One engine off, propeller feathered, 5% more power for the lopsided thrust: **about 16% less fuel at 115 kt for no added weight.** A cross-shaft must beat that. Its remaining value is safety, not fuel.
- **Boost pack: drop.** It costs about 450 kg of today's 300 nm cargo. Larger propellers do the same job.
- **Test.** Ask an engine maker for a curve at 10,000 ft. Then have a qualified test crew fly one engine-off cruise on an existing twin. *Kill:* saving under 8%, or restart takes over 30 seconds.

### C. Island Hopper
- **Objection.** 50 nm with 1,000 kg needs 295 Wh/kg, complete and fire-proof; 425 at +5 points. The architect tested 18 g on the pod but not on the 819 kg of batteries in the hold, behind the crew. That is about **145 kN** into the cargo floor.
- **Defence.** A hop is short and water is always below. From 3,000 ft it can be on the water in about two minutes, which few aircraft on fire can do. Packs are moving: a drone pack is [listed at 364 Wh/kg](https://sionpower.com/2026/06/sion-power-deploys-licerion-strike-battery-with-140-percent-higher-energy-density-in-head-to-head-drone-tests/), 1.3 kg [claim]. China's 5-ton electric aircraft uses [350 Wh/kg-class cells](https://carnewschina.com/2026/12/08/catls-350-wh-kg-condensed-state-battery-powers-worlds-first-5-ton-evtol) [claim].
- **Best fix.** Do not judge it at 1,000 kg. Offer 300-500 kg, daylight, 30-60 nm, or no crew. Put every pack in the nacelles, none behind people. Raise motors to 1,570 kW: about 35 kg of motor and 85 kg of battery lift the ÷2.9 thrust margin from 1% to 10%.
- **Salt and flooding.** Plugs dead until sealed; modules above the flooded waterline. *Test:* one module dunked in full salt and brackish water, then watched for weeks. *Kill:* no weighed 250 Wh/kg pack that contains a fire by the end of 2029.

### D. Cold Pod
- **Objection 1, new: the pod sits in the propeller plane.** The propellers are at 0.26 of span, 5.95 m from the nose. Five 1.16 m tanks in a row need about 7 m with fairings. Centred on the wing, the pod runs from about 4.7 to 11.7 m. A lost blade, thrown ice or a burst turbine disc could reach LH2 above the cabin.
- **Objection 2: the midpoint case.** The architect says the flight must work if hydrogen is lost halfway, but did not size for it. At 300 nm that costs about 50 kg of kerosene. At 695 nm it costs about 285-385 kg.
- **Objection 3: the Shuttle tank is not a drop-in part.** It fed fuel cells. An engine needs about 75-90 kg/h, so I estimate 10-15 kW of heat to push the fuel out. That hardware is not in the 103 kg.
- **Defence.** Its 225 psi pressure can feed a PT6-class burner *without a pump*, and exhaust can supply the heat. Losing one vacuum costs a fifth of the fuel. Cargo is still 1,099 kg today and 668 kg at +5 points.
- **Flooding and roll.** One flooded 2.5 m hull bay removes about 0.85 m of roll stability height. The pod removes 0.23 m. **Flooding matters about four times more than the pod.** Smaller watertight bays and bigger floats fix both.
- **Best fix.** Arrange tanks two abreast, start them at least 1 m behind the propeller plane, and split them into two isolated feeds. Accept more pod drag and a balance shift of about 4% of chord aft. Limit the concept to 300 nm. Combine it with a resting engine: 1,189 kg today at 120 kt with a 150 kg shaft, against 1,078 without.
- **Supply.** With my inputs a trip burns about 250 kg today and 190 kg in 2032, not 221 and 166.
- **Test.** A layout check of blade paths first (one day, free). Then 100 fuel switches on a burner rig, then one weighed tank after cold cycles and a crash-load pull. *Kill:* complete pod under 18%, or no layout clear of the blades.

### E. Water Maker
- **Objection.** Only 650 nm with 1,000 kg on my inputs, and 75 nm at +5 points. With 0.6 kW/kg cells it reaches 27 nm. It needs a new tank, power source, motors and cooler at once. That breaks the README's "one big unknown" rule.
- **Its hydrogen advantage also shrinks.** If a hydrogen turboprop rests one engine at 120 kt, a 300 nm trip needs 155 kg against 102 kg for the cell. That is 34% less, not 45%.
- **Defence.** Fuel cells do not waste fuel at part power. Slow flight favours them, and the hull-water cooling idea is original and cheap to test. If hydrogen stays costly on islands, 34% matters.
- **Best fix.** Take it off the Sea Duck. Put one 100 kW string on an uncrewed craft, with filtered air and the hull cooler. *Test:* 200 hours in salt air. *Kill:* over 5% power loss.

## 5. Rejected too quickly

| Option | Why it deserves another look | Main problem | Fix and cheap test |
|---|---|---|---|
| **Methanol for the trip, kerosene for the reserve** | At 300 nm and 120 kt: about 900 kg today, or 1,075 with a resting engine. D carries 1,078 and 1,189. Liquid at normal temperature; no pod, cold parts or crash tank. Making it needs about 240 kg of hydrogen a trip, close to D's 250, with no liquefier | Needs captured CO2. Toxic, corrosive, pale flame. No aircraft engine found. Fails at 695 nm | Compatible seals and separate injectors. *Test:* soak fuel-system parts, then run a small turbine 50 hours |
| **Cruise on one engine, no shaft** | About 16% less fuel, 0 kg | Restart must be sure; yaw trim | Flight test on an existing twin |
| **Synthetic kerosene in A** | Meets "no fossil fuel" with today's aircraft | Price and supply | Price one year of real trips |
| **Gas pod for 60 nm hops** | File 7 lists it as D's first step. It should be *the* first hydrogen flight: no liquefier, no venting | Heavy cylinders | Two real cylinder quotes with weights |

**Favoured, but drop or shrink:** the 300 kW boost pack; E as an aircraft; hydrogen or batteries for 695 nm; 20 kg of "higher landing weight" metal fitted now for C. Reserve space and geometry instead. The 1,050 kg pod point should stay **on drawings** until the propeller-plane problem is solved.

## 6. The certification odds

These are judgements, mine included.

| Energy system, approved at our size by the end of 2032 | Architect | Mine | Why |
|---|---|---|---|
| B, shaft / no shaft | 40% / not given | 25% / 35% | A new gearbox against a procedure |
| C | 25% | 15% | Pack fire and the generator-as-reserve rule are both unsettled |
| D | 10-15% | 5-8% | One search found only *proposed* hydrogen conditions, none for small aircraft |
| E | 2-3% | 1% | Four new systems at once |

**An internal clash.** File 5 gives 15% to a *whole* fuel-free airplane, certified with 1,000 kg for 300 nm. File 7 gives a mere energy system of that type 2-3%. The harder event cannot be likelier unless other people's landplanes count. **State which it is.** For a flying boat I would say under 2%.

## 7. Required corrections, by file and line

| File, line | Correction |
|---|---|
| 7, line 25 | Mark 13.5 / 11.7 and 15.3 / 12.6 as upper cases. Add 11.4 / 9.6 and 13.2 / 10.6 |
| 7, line 24 | Remove the 3-point saving from "Good 2032" or show it as a separate row |
| 7, lines 147, 245, 259 | Replace 15% idle fuel with 24% and cite the PT6A-27 sheet. Delete "measured PT6A part-load curves" from the not-found list |
| 7, line 13 | Say "about 17% at 120 kt; much less at 130 kt until drag is proven" |
| 7, lines 86 and 180 | E: 1,145 nm becomes 650 (range 75-1,145) |
| 7, lines 15 and 221 | "45% less hydrogen" becomes "34% against a turbine with one engine resting" |
| 7, lines 52 and 212 | 18 g is written for items within the cabin. Call 180 kN a cautious choice. Add 145 kN for C's hold batteries |
| 7, line 112 | The 2% climb depends on seat count |
| 7, line 163 | Add the propeller-plane and turbine-disc conflict |
| 7, line 167 | Size reserves for hydrogen lost at midpoint; reduce 695 nm cargo by about 285-385 kg |
| 7, new row | Add methanol, or say why it was dropped |
| 7, line 206 | Move C's landing-weight metal to "drawings" |
| 2, line 159 | "Only works after the shape work" becomes "works now at about 120 kt [est]" |
| 1, line 43 | Shuttle tank: say that crash loads and engine-rate heaters are not included |
| 1, line 137 | Delete "booms do the everyday work". File 7's 21-degree finding is right |
| 3, line 12 | "One airframe covers all three legs" needs the words "if it is 50% empty; we expect about 65%" |
| 4, lines 44-47 | The "1,000 kg to the Galápagos" case uses the withdrawn 31% cut. With today's parts and a Shuttle-class tank I get about 320 kg over 524 nm, or 80 kg with midpoint cover |
| 5, lines 13 and 145 | Say whether 15% means any airplane or ours |
| 6, line 11 | "About 900 kg over 589 nm" also rests on the withdrawn shape gain (L/D 14.2) |

## 8. What would change my mind

- **On drag:** a flow simulation checked against a NACA hull, or a towed model, showing under 1.9 m² for the wide hull. Then the architect's ranges return.
- **On idle fuel:** a maker's curve at 10,000 ft for a 1,050 hp engine showing under 18%. Then B loses most of its value.
- **On empty weight:** a parts-based estimate that predicts three real aircraft within 3 points and gives us 62% or less.
- **On D:** a weighed 40 kg-class tank, crash-tested, at 30% complete. I would then back it to 500 nm. No blade-safe layout would end it.
- **On C:** a weighed 300 Wh/kg pack that passes a fire-spread test, plus a regulator's written yes on the generator reserve.
- **On E:** 0.8 kW/kg complete, measured at height after salt exposure, *and* an independently weighed 45% tank. Then I would reopen it.
- **On methanol:** corrosion that forces a new engine core, or CO2 costs above liquefied hydrogen. Then drop it.
- **On the owner's prediction:** two of those four energy results by the end of 2029 would make me raise every odd in section 6. The physics allows it at 300 nm. Nothing I found makes it likely at 695 nm.

## 9. Not verified

- **My drag area, 0.75 factor and 5% lopsided-thrust penalty** are estimates. They come from comparison with other aircraft, not a test of our shape.
- **The PT6A-27 table** is an operator's copy. I did not see the maker's original.
- **Fuel at height:** I kept the architect's 626 kW engine limit at 10,000 ft. A stronger engine would let one engine carry 130 kt.
- **Pod position** uses proportions read from a fan drawing. Tank heat, flooding, shell buckling and methanol's hydrogen need are hand estimates.
- **Methanol equipment weight** (100 kg) and equal engine efficiency are guesses.
- **Refused or failed:** the methanol turbine paper and a US study with PT6A-60A fuel flows. P-3 practice and the China flight were read in search excerpts only.
- **Looked for and not found:** a PT6A curve at height; an outside weighing of any flight LH2 tank; a published Part 23 rule for LH2 crash safety; a methanol aircraft engine test.
- **Scripts (saved copy):** [calculations/ptt-redteam](../calculations/ptt-redteam/) files `rt.py`, `rt2.py`, `speeds.py`, `more.py`, `d2.py`.
