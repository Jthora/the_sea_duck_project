# The champion's case: why someone would want this to exist

*Research report. Last edited 2026-12-29 15:01 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. Research only, not legal or investment advice. Nobody was contacted.

**How to read this.** This file argues *for* the project, using only claims that are true today. **Fact** = on a page I opened. **Claim** = someone says it about themselves. **Judgement** = my opinion. **[S1]-[S5]** = taken from another file in this folder and not rechecked. **[T]** = taken from this repository's technical notes.

## 1. The case in one paragraph

Do not sell an aircraft. Sell the missing public knowledge that every new water-based aircraft needs. Basic flying-boat hull research is mostly from the 1930s to 1950s, today's teams keep their results private, and nobody we found has published open data on a twin-boom hull or on salt-soaked joints between printed sections. This project can fill those gaps in small steps, each useful even if no Sea Duck ever flies. The eight pieces below cost roughly $160,000 to $640,000 in total (judgement; excludes metal joint tests and mixes a few euros with dollars), against hundreds of millions for certification. The first few cost thousands. The nearest proof that this can be funded: three founders won a **$75,000 state grant** and tested a **3D-printed seaplane hull** in a historic US towing tank.

## 2. The strongest true reasons

**1. The knowledge is old, scattered and hard to use.**
- A German Aerospace Center researcher calls seaplane design a "lost art": ["The knowledge is lost in the old archives"](https://aerospaceamerica.aiaa.org/institute/are-seaplanes-making-a-comeback-it-may-be-just-beyond-the-horizon/) (his view, July 2025).
- A 2021 review says [much of the work dates from the 1940s](https://doi.org/10.5957/jspd.11180039). A 2019 review of five prediction methods found [none is best for all seaplanes, and some ignore stability](https://doi.org/10.1108/aeat-07-2018-0186). I read both abstracts, not the full papers.
- Good old data is free. NASA lists the 1934 Sikorsky S-40 hull test as [a US government work, public use permitted](https://ntrs.nasa.gov/citations/19930081307). It still has to be turned into modern, checkable files.

**2. There is a specific hole in the public record.** Our notes found [no public test case](../toolchain/3-air-and-water-simulation.md) that combines full hull shape, porpoising (bouncing on the water) and running propellers, and [no published measurements](../sea-duck-builds.md) for any Sea Duck model **[T]**. That means "none found", not "none exists".

**3. Water aircraft are wanted now, and supply is thin.**
- De Havilland Canada's order book for its new amphibious firefighter [has grown to 40](https://www.enca.com/opinion/france-needs-more-canadair-water-bombers-building-them-painfully-slow). The factory can make about 10 a year. The first is due in early 2028.
- After nearly ten years without production, the company had to put more than 50,000 parts back into production, and some suppliers no longer existed (same article). **Judgement:** this is the best argument for complete digital designs and printable parts.
- An EU-funded study found existing seaplanes were [designed 30 to 50 years earlier, with corrosion and spare-part problems causing groundings](https://cordis.europa.eu/project/id/234052/reporting). It ended in 2011.

**4. Some people really are reachable only by water.**
- Tuvalu's outer islands are [accessible only by boat, 6 to 24 hours away](https://ojs.wpro.who.int/ojs/index.php/wpsar/article/view/1080) (WHO journal, 2024).
- After Cyclone Harold in 2020, Vanuatu relief was slowed by [too few vessels, many damaged or washed ashore](https://www.rnz.co.nz/international/pacific-news/415096/vanuatu-cyclone-recovery-hampered-by-boat-availability).
- Mission Aviation Fellowship has [surveyed lakes and rivers in Papua New Guinea](https://mafint.org/news/2024-hope-water-first-stages-planning-float-plane-project) for a float plane.
- **Limit:** this proves an access problem. It does not prove a new aircraft is the best answer. Piece 4 below tests that.

**5. There may be a size gap.** In our set of 31 aircraft variants, no built hull amphibian falls [between about 5.8 and 14 tonnes](../comparable-performance.md) **[T]**. It could be an open market or a warning.

**6. "Many small printers, then assemble" is a question others share.** An aircraft-grade study of joints between printed sections, dry and salt-soaked, would help boats, drones and repair shops too (judgement).

## 3. Who feels the gap most

| Who | What hurts today | What they would use first |
|---|---|---|
| Small seaplane and cargo-drone teams | Each repeats basic hull work in private | Checked hull cases, tank data |
| Hydrodynamics labs and professors | Good facilities, few open modern seaplane cases | A ready student project |
| Mission and island operators | Corrosion, fuel cost, old aircraft types | A fair comparison of options |
| Printer and material makers | Few public tests of large joined parts in salt water | Joint data with their material named |
| Teachers and model builders | Fun models, no measurements | A build-and-measure kit |

**The most urgent user is the small aircraft team, not the aid agency.** They need the data now, and could become the outside users the National Science Foundation (NSF) wants to see (judgement).

## 4. Eight pieces that can be funded separately

Costs are my estimates unless a source is linked. "Useful alone" is the test: if this is the last money ever received, what is left behind?

| # | Piece and deliverable | Cost | Time | Best-matched funders | Useful alone because |
|---|---|---|---|---|---|
| 1 | **Open hull benchmark.** Three old NACA hull tests as clean data and 3D shapes, with simulation results and errors published | $1,000-$5,000 with volunteers; $40,000-$80,000 with a paid engineer | 2-6 months | Self-funded start; AI research credits; Astera (qualified lead only); later NSF open-source grant | Anyone can check a seaplane tool against it |
| 2 | **Twin-boom hull tank test.** Two or three printed hulls, raw drag, trim and bouncing data | $3,000-$6,000 small; $13,000-$45,000 in a professional tank | 3-9 months | Experiment.com; Bambu Lab; state small-business grant; university Space Grant | First open data we know of on this hull type |
| 3 | **Printed joints in salt water.** About 120 samples, five joint types, dry and soaked | $8,000-$15,000 in plastic. Metal: $50,000-$250,000 later | 4-8 months | Material makers; Bambu Lab; Autodesk residency; NSF small-business grant for a new joint or inspection method | Helps any large printed boat or drone |
| 4 | **Need and options study.** Ten or more operator interviews; cost per tonne for boat, Caravan on floats, helicopter, drone and new amphibian | $5,000-$40,000 | 3-6 months | University partner; aid or mission group giving time | Useful even if the answer is "do not build it" |
| 5 | **Shore-tested water unit.** Ten-day dock trial, then one complete kit with lab water tests | €10,000-€40,000 | 4-9 months | Experiment.com for the dock test; Autodesk Foundation or DIV Fund only after real use | Works from a dock or boat, no aircraft needed |
| 6 | **Instrumented flying model,** about 1/7 scale, with correct weight and balance | $25,000-$100,000 | 9-18 months | Bambu Lab; crowdfunding after a smaller model flies; NASA student challenge if it reopens | Open flight and water data, and a test bed for assisted landing |
| 7 | **Resize-and-recheck toolkit.** Change the size; loads, weight, balance and evidence records update | $100,000-$300,000 | 12 months | NSF open-source grant or NSF small-business grant (choose one story) | Useful for drones, boats and other aircraft |
| 8 | **School and club kit.** Printable hull, simple force rig, lesson plan | $1,000-$15,000 | 3-6 months | Awesome Foundation; Space Grant through a college; model clubs | Teaches measurement, not just building |

**Where the numbers come from**

- **1:** our notes estimate [$600-$3,400 of rented computing](../toolchain/3-air-and-water-simulation.md) for a full proof set **[T]**. The rest is labour and an expert reviewer.
- **2:** Memorial University in Canada lists its tank at [$1,000 a day, technician included](https://www.mun.ca/engineering/research/centres-and-facilities/research-centres/oerc/user-policy) (currency not stated; check that it is fast enough). I allow 5-10 days, $3,000-$15,000 for models, and $5,000-$20,000 for fixtures, travel and review.
- **3:** Western Michigan University lists metal tensile tests at [$64 each](https://wmich.edu/construction-research/priceoverview/tensionpricing), with setup extra. 120 x $64 = $7,680. Plastic needs a different test standard, so get a quote.
- **4:** labour and travel. For scale, the EU's multi-partner seaplane study cost [€397,772](https://cordis.europa.eu/project/id/234052/reporting).
- **5:** our notes estimate [€9,000-€12,000 for the dock trial and €20,000-€25,000 for the full kit](../future-energy/6-water-processing.md) **[T]**.
- **6:** Tidal Flight's [$75,000 grant](https://www.airframer.com/news/release/93214) helped pay for scale models, flight tests *and* the tank tests, [Stevens says](https://stevens.edu/news/tidal-flight-tests-first-3d-printed-model-in-davidson-laboratorys-high-speed). They [built and flew a 10-foot printed model in under five months](https://stevens.edu/news/tidal-flight-tests-first-3d-printed-model-in-davidson-laboratorys-high-speed) (claim).
- **7:** one or two engineers for a year. It also fits NSF's limits of $300,000 and $305,000 **[S1]**.
- **8:** parts, printing and a teacher's time.

**Start with 1, 2 (small), 3 and 4.** They answer the hardest questions a funder will ask: is your prediction right, can you build it, and does anyone need it?

## 5. Where the scouts were too pessimistic

| Scout view | My challenge | What I still concede |
|---|---|---|
| Report 1 lists only the $1.25M Air Force award for Tidal Flight. US state programmes were not surveyed beyond Washington | **Biggest miss.** Virginia's innovation agency gave the same start-up [$75,000 in 2024](https://www.airframer.com/news/release/93214), *before* the Air Force award. The tank then tested its [first fully 3D-printed model](https://stevens.edu/news/tidal-flight-tests-first-3d-printed-model-in-davidson-laboratorys-high-speed). Rhode Island offered businesses [up to $75,000 for work with a local university](https://commerceri.com/articles/post/rhode-island-commerce-opens-applications-for-innovation-voucher-grants/), and Illinois has [a voucher programme too](https://dceo.illinois.gov/whyillinois/innovation-vouchers.html) | Needs a company in that state. Rhode Island's last round I found closed July 21, 2026. Our state is not documented |
| NASA's student money: deadline unknown, so wait | NASA's **Space Grant** network also funds university research. Vermont's call is open: [up to $13,000 with no early data needed, or $30,000, due February 12, 2027](https://www.uvm.edu/spacegrant/vtsgc-pilot-and-small-scale-research-awards). A small professor-led hull study could fit | Full-time Vermont faculty only, with matching funds. Other states set their own rules |
| Tank data belongs after a model, at $25,000-$100,000 | A few professional tank days may cost less than a flying model, and give better evidence. Do piece 2 first | Tank speed, setup and rig costs need a real quote |
| A $50,000 request on Experiment.com would be an outlier | The site shows engineering projects [fully funded at $34,400, $63,107, $90,000 and $108,785](https://experiment.com/discover/engineering) | Those teams list universities. Big backers or grant programmes may have paid. Start at $3,000-$6,000 |
| No demand study was found, so the case is weak | True for *cargo* amphibians. But the boat-only islands, shortage of relief vessels, and 40-aircraft order book are real signals. A study of the gap is itself fundable | Firefighting orders do not prove cargo demand |
| MakerPlane shows openness does not attract money | MakerPlane asked for a whole aircraft with little to show. Its open avionics outlived the aircraft **[S4]**. That supports funding pieces | Openness alone is still not a reason to give |
| Report 5 gives Bambu Lab a 5% chance after a year | It is still worth one good attempt after piece 3. It has [no deadline, allows several ideas and does not require its own printer](https://blog.bambulab.com/lets-make-it-fund-program-for-makers-who-want-to-achieve-the-impossible) | Only 2-5 are chosen each quarter |

**Where the scouts are right, and I agree:** no whole-aircraft funder exists today; hydrogen should not lead the pitch; the water unit must stand alone; and nothing should be raised under a Disney name.

**One rival to respect.** The German Aerospace Center already has a seaplane sizing tool, [OpenAD-Seaplane](https://elib.dlr.de/218366). Its paper is not open access, and I found no public release of the code. Our offer should be open test cases that help check tools like theirs, not another sizing tool.

## 6. Four draft pitches (about 150 words each)

Use a neutral name. A named person must rewrite these personally: some funders reject AI-written applications **[S2]**. Fill brackets only with true facts. If a sentence is not true on the day you send it, delete it.

### Public research (a professor, Space Grant or NSF)

> Much of the public research on flying-boat hulls dates from the 1930s to 1950s. New teams designing water-based aircraft must dig it out of scanned reports or repeat it privately. We propose an open benchmark: three historic hull tests rebuilt as modern data and 3D shapes, followed by a new towing-tank test of a short hull designed for twin tail booms. We found no open measurements for that layout.
>
> We will publish our predictions before the test, then all raw results, including errors. The question is simple: which freely available methods predict drag, trim and bouncing well enough to guide a design, and where do they fail?
>
> We are at an early stage. We have research notes and a basic sizing calculator. We have no test data yet, and we seek a university partner to lead the experiment. The result will be useful even if our own aircraft is never built.

### Humanitarian (an operator or aid innovation team)

> Some communities have no runway. Tuvalu's outer islands are reached only by boat, a trip of 6 to 24 hours. After Cyclone Harold, relief in Vanuatu was slowed because many vessels had been damaged. Small floatplanes, boats, helicopters and drones each solve part of this problem.
>
> We want to learn whether a larger amphibious cargo aircraft would solve a part they cannot. We are not asking for money or an endorsement. We are asking for one hour of your experience: typical loads, distances, wave conditions, corrosion, fuel, and cost per flight hour.
>
> We will publish a fair comparison of every option, with your data anonymized if you prefer. If the evidence says a new aircraft is not needed, we will say so. We are an early research project. We have no aircraft, no prototype and no humanitarian partner today. Separately, we would like to test a small solar-powered drinking-water unit on shore.

### Industry (a printer, material or software company)

> Many small printers could make a structure far larger than any one of them, if the joints between sections can be trusted. Joints are where water, load and cracks meet.
>
> We propose a public test series: five ways to join printed sections, about 120 samples, tested dry and after soaking in salt water. We will publish the print files, settings, photos, raw numbers and failures. The best joint will then be used in a printed flying-boat hull model for water testing.
>
> We are asking for [material / machine time / test access]. In return you get clear credit, honest data on your product and a visible demonstration. We will publish poor results too.
>
> We are an early project with design notes and no printed parts to show yet. These would be research samples, not approved aircraft parts. Our long-term goal is an amphibious cargo aircraft, but boat and drone builders could use this data now.

### Community (crowdfunding, clubs and followers)

> People have built wonderful cartoon-style seaplane models. As far as we can find, nobody has published measurements of how a twin-boom flying-boat hull behaves on the water. Does it bounce? How much drag does it make? Which shape works better?
>
> We want to find out, in public. Your support would pay for two printed hulls, a simple force-measuring rig and [number] days of testing. One hull will copy a historic shape with known results, so everyone can see whether our method works. We will share the files, videos and raw numbers, including what goes wrong.
>
> To be clear: you are not buying an aircraft, a seat or a share. We are at the very beginning, with research notes and a calculator. This money pays for one experiment. If it works, you will have helped create open knowledge that students, model builders and aircraft designers can use for free.

## 7. Tempting claims we must not make

- "Aid groups need this aircraft." None has said so to us.
- "Our tools are validated." The sizing calculator is a first pass.
- "It will be cheaper." Nothing in the repository shows that yet.
- "Better hull data will prevent accidents." US pilots' group AOPA counted [406 seaplane accidents from 2008 to 2022, 77 fatal](https://aopa.org/training-and-safety/air-safety-institute/accident-analysis/seaplane-accident-report). But a leading landing error was [touching down on water with the wheels out](https://aopa.org/training-and-safety/air-safety-institute/accident-analysis/seaplane-accident-report/accident-causes), which hull data does not fix.
- "Certified engines make this easy." They remove one risk of many.

## 8. The honest sales order

1. **Weeks 1-4:** named lead, neutral name, open licences, public repository. Publish the piece 1 plan.
2. **Months 2-4:** publish one historic hull comparison and the first 20-30 plastic joint samples.
3. **Months 3-6:** ask one professor and two operators for a conversation. Ask two material makers for supplies. Launch one small Experiment.com project.
4. **Months 6-12:** get a tank quote. If a company is formed, check that state's innovation grants *before* choosing where to register.
5. **After a measured result:** Bambu Lab, then NSF.

**Astera Institute (closes [January 7, 2027](https://astera.org/residency)):** its request for "designs, tools, components, and other public goods" fits pieces 1 and 2 closely, but for small personal aircraft. Apply only if a qualified lead already exists and can commit. Otherwise prepare for the later 2027 round **[S2]**.

## 9. Not verified

- Current rules, dates and amounts for Virginia's company grants. Its [page](https://vipc.org/funding/ccf/) shows $75,000 and $150,000 grants open to January 15, 2027, but those are for Virginia universities and nonprofit research institutes.
- Most other state programmes, and which state or country this project is in.
- Whether Memorial's tank is fast enough, and what the Stevens tank costs.
- How much of Tidal Flight's grant went to tank time. Its performance statements are its own claims.
- Whether an open twin-boom hull data set, or a salt-water study of printed joints, exists outside our searches. **Do a proper literature search before saying "first".**
- The Vanuatu article was read through a summarizing tool. Check the wording before quoting it.
