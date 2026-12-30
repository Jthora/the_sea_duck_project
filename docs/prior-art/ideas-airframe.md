# Shorter disclosures: airframe

| | |
|---|---|
| Disclosure number and version | IDEAS-AIRFRAME, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by AI systems |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Flying boats and amphibious aircraft: airframe |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

These 14 ideas are shorter than a full disclosure. Each gives the problem, how the idea works, sizes, variations and a test. Problem numbers such as P3 refer to the [problem list](../problems.md). Some ideas may later get a full disclosure of their own. Every number is an estimate unless a source is given.

## INV-S01: Section joint with a built-in hydraulic ring that proof-loads itself

**Problem.** P8, P4. Every bolted or bonded joint between printed sections needs evidence that it was assembled correctly. A normal proof test needs a large rig and cannot be done at a lake or small workshop.

**How it works.**

Each printed section ends in a ring frame. The two frames are clamped by bolts or wedge keys. A shallow groove runs round one frame face and holds a flat, closed hose or a folded thin-metal ring. A hand pump connected to one port fills it with water, glycol mix or hydraulic oil. Pressure times ring area pushes the frames apart with a known force: F = p x 2 x pi x r x w. For mean radius r = 0.24 m and ring width w = 20 mm the area is 0.030 m2, so 12 MPa gives about 360 kN, the total clamp load of 24 fasteners at 15 kN each (estimate).

The operator pumps in steps and records pressure and the volume pumped in. While the frames stay clamped, the curve is steep. When the push equals the clamp load, the frames begin to part and the curve bends. The bend therefore gives the total clamp load without touching a fastener. Pumping on to the agreed proof load then tests every key, bolt and frame flange in tension. The pressure is released, and a second run must repeat the first within a set tolerance. The curve is stored in the build record. The same test is repeated after a repair, a hard landing or a set number of hours. A lower bend means lost clamp load; a softer first slope means a cracked flange, a loose insert or trapped air, so the line is bled first.

The ring can be split into four or more sectors. Pressurising only the top or bottom sector copies the tension side of bending. The ring lies between the fastener circle and the outer skin or just inside the fastener circle, so prying is known and included in the stress check. Hard stops limit opening to a small gap. The ring stays empty and vented in flight. Shear and compression are not proved by this test and need separate evidence.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Ring width | 8 to 40 | mm | Line load 100 to 250 kN/m at usable pressure, estimate |
| Test pressure | 0.3 to 35 | MPa | Air or bicycle pump for plastic models; hand hydraulic pump for metal |
| Mean ring radius | 0.04 to 1.5 | m | Model rings to hull frames |
| Proof load | 60 to 120 | % of limit load | To be agreed with the certification authority |
| Maximum opening at hard stop | 0.1 to 1.0 | mm | Keeps seals seated, estimate |
| Independent sectors | 1 to 12 | count | Separates bending directions |

**Variations.**

- Flat hose, folded metal ring, elastomer bladder or O-ring-sealed bare groove
- Ring inside, outside or on both sides of the fastener circle
- Separate small jacks under each fastener, fed from one line
- Ring pulled inward to load a tapered or scarfed bond in shear
- Air, water, oil, grease or an expanding wax as the filler
- Dial gauges or strain gauges added to give opening at each sector
- Same ring used to separate a bonded joint for repair
- Permanent ring, or a removable one inserted through a slot

**Why it may be better.** Turns a rig test into a field test with a hand pump, and measures clamp load on all fasteners at once. Estimated added mass is 2.1 kg per boom joint (corrected 2026-12-29; first given as 0.1 to 0.4 kg). It gives each airframe its own measured evidence instead of relying only on process control.

**How to test it.** Digital: contact model of one ring joint, comparing the predicted bend with the sum of fastener loads. Physical: two printed 100 mm plastic rings, eight M4 bolts and a flat hose; 40 mm mean radius and 8 mm width give about 1.2 kN at 0.6 MPa from a bicycle pump. Set known bolt loads, then check that the bend predicts the total within 10%.

**Closest earlier work found.**

- [US 9,976,928, test flange assemblies](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9976928). Pressurises the inside of a component through a test flange. Seen only as a search extract. Ours loads the fasteners between two structural sections
- [EP 2105609 B1, sensorised joint for wind turbine blade sections](https://data.epo.org/publication-server/rest/v1.2/patents/EP2105609NWB1/document.html). Puts load sensors on the bolts. Ours needs no bolt sensor: a hand pump gives the total clamp load
- [NASA Rogers Commission report, chapter 6: test port between two rocket joint seals](https://www.nasa.gov/history/rogersrep/v1ch6.htm). Pressure between the seals checks for leaks. It was not used to load the structure to a known force

## INV-S02: Finding a leaking joint by comparing air flow at two ends of one line

**Problem.** P3, P8. A printed hull has many joints. A leak must be found before flight, without a sensor and wire at every joint.

**How it works.**

Every hull joint has an outer seal, an inner seal and a small open groove between them. The grooves are joined in a chain. Between each pair of neighbouring grooves, and at each end of the chain, is an identical narrow restrictor: a printed capillary, a drilled jet or a length of fine tube. A pump draws the same small suction at both ends, through one flowmeter at each end, A and B.

With no leak, both flows fall to nearly zero. If zone k of N leaks, air enters there and splits between the two directions in inverse proportion to the number of restrictors on each side. For equal restrictors: k = (N + 1) x qB / (qA + qB), counting from end A. The result does not depend on the size of the leak. The sum of the flows gives its size. In air the driving term for slow viscous flow is pressure squared, and because it is the same at both ends the ratio still holds.

To keep the flow slow and smooth, use 0.2 to 0.5 mm bore, 50 to 300 mm length and 2 to 20 kPa suction. A 0.3 mm bore, 100 mm long, passes about 66 mL/min at 10 kPa with a Reynolds number near 300 (calculated).

Our small simulation of 12 zones, with 3% flowmeter error and 10% variation between restrictors, picked the right zone 98.7% of the time using nominal values and every time in 4,000 trials when each restrictor had been measured once.

Two leaks give one false middle position. The operator therefore closes a valve at the indicated zone and repeats each half. A calibrated pinhole plug fitted at a known zone checks the whole system before each use. Water traps and drains sit at low points; the groove drains overboard in flight. The groove is formed between two separate parts and is open to the pump, so it is not a permanently sealed cavity inside one part.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Zones per chain | 4 to 40 | count | Position error grows with zones |
| Restrictor bore | 0.2 to 0.5 | mm | Keeps flow laminar, calculated |
| Restrictor length | 50 to 300 | mm | Same |
| Suction or pressure | 2 to 20 | kPa | Safe for lip and bead seals |
| Groove section | 3 to 30 | mm2 | At least 50 times easier to flow through than a restrictor |
| Flowmeter error | 1 to 5 | % of reading | Low-cost thermal meters, estimate |

**Variations.**

- Pressure instead of suction, with soap water to confirm
- Unequal restrictors in a coded pattern so that one end is enough at several pressures
- Ring chain with both ends at one panel
- Branched chains for bow, centre and stern
- Water, dye or tracer gas as the fluid
- Bubble counter or floating ball instead of electronic meters
- Same chain covering fuel-bay joints, windows, wheel wells and ramp seal
- Automatic daily check while moored

**Why it may be better.** One panel and two meters cover the whole hull. A handheld pump could test 12 joints in minutes (estimate). It also works on a wooden, metal or composite boat.

**How to test it.** Digital: the resistor-ladder sum above, then add temperature drift and water plugs. Physical: ten syringe-needle restrictors in a plastic tube with T-pieces; open one pinhole at a time and compare two cheap flowmeters or bubble counts.

**Closest earlier work found.**

- [EP 0027720 A2, locating leaks in oil-filled power cables](https://data.epo.org/publication-server/rest/v1.2/patents/EP0027720NWA2/document.pdf). Uses pressure and flow at the two ends of a cable, filed 1980. Same principle; no printed joints, restrictors or numbered zones
- [Murray loop bridge](https://en.wikipedia.org/wiki/Murray_loop_bridge). The electrical version: ratio of resistances locates a cable fault
- [US 12,152,709, sealing and monitoring a bolted flange joint with vacuum](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12152709). Divides one flange with rings so that a faulty bolt can be found. Seen as an extract only
- [US 8,838,399, estimating the location of a leak in a pipeline](https://patentimages.storage.googleapis.com/pdfs/US8838399.pdf). Uses two inlet pressures and friction in a pipeline, solved by computer

## INV-S03: Joint keys that carry load and are pulled out later as test pieces

**Problem.** P8. Printed metal has little history in salt water and fatigue. Test bars made at the start do not live the same life as the aircraft.

**How it works.**

Neighbouring sections meet at inward-facing ring frames. Short dogbone-shaped keys, wider at both ends than in the middle, sit across the frames in open-topped pockets and are drawn tight by a tapered wedge or cam. Each key crosses one joint only. A cover plate traps it.

Every key is printed or machined from the same build and powder lot as the section beside it, using the same direction of loading as the section wall. The middle of the key is a standard tensile or fatigue specimen shape, so no re-machining is needed after removal. Each joint has 10 to 30% more keys than strength requires, spread evenly, and the joint is sized with the permitted number removed.

At set times, for example 6, 12, 24 and 48 months or after a set number of flights, one or two keys are pulled from chosen joints and replaced at once with new ones. The removed keys are photographed, weighed, checked for corrosion and thickness, and broken in a tensile or fatigue machine. Results go into a shared record listing printer, powder lot, joint, sea exposure and loads. If average strength or the lowest value falls below a preset line, inspection intervals shorten for that lot, or the rest are changed.

Positions are chosen so that half the removed keys come from the most heavily loaded places and half from the wettest. A dummy key of identical material that carries no load sits in the same pocket area; the difference between the loaded and unloaded key separates fatigue from corrosion. Keys are isolated from dissimilar metal by a film or sleeve. The wedge angle is self-holding and a locking pin prevents release. Because the keys differ from the section in size and cooling rate, a starting correlation test must compare keys with bars cut from a real section.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Load per key | 5 to 60 | kN | 200 kN/m line load at 100 mm pitch is 20 kN, estimate |
| Key pitch | 40 to 400 | mm | Scales with aircraft size, see INV-S09 |
| Spare keys | 10 to 30 | % | Allows removal with full strength |
| Pull interval | 3 to 60 | months | Starts short, extended by evidence |
| Wedge half-angle | 1 to 7 | degrees | Self-holding range, estimate |
| Keys pulled per visit | 1 to 6 | count per aircraft | Cost balance, estimate |

**Variations.**

- Double-headed key, pin-ended link, threaded stud or shear block
- Plastic, aluminium, titanium, steel or fibre-reinforced keys
- Key made on the same build plate, or cut from a prolongation of the section
- Notched keys that show an early warning
- Removed keys tested by bending in a hand press at a remote base
- Keys with a strain gauge or a breakable indicator
- Same method for deck tie-downs, wheel-well links and ladder rungs
- Unloaded companion key omitted or added

**Why it may be better.** Gives real evidence of ageing from the aircraft itself. A fleet of ten aircraft with four keys a year yields 40 real-exposure results yearly (arithmetic). Damaged joints are repaired by changing keys.

**How to test it.** Digital: joint model with any permitted key missing. Physical: print a plastic ring joint with 12 keys, leave it in salt spray under load, pull one key a week and break it with a luggage scale and lever. Compare with keys stored dry.

**Closest earlier work found.**

- [US 5,816,530, structural life monitoring system](https://patentimages.storage.googleapis.com/pdfs/US5816530.pdf). Attaches a coupon with a prepared crack and measures its growth. Ours are uncracked, are part of the joint, and are removed and broken
- [US 11,143,630, resonance inspection with witness coupons](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11143630). Uses a coupon made with the part to set an inspection limit at manufacture. Ours returns evidence during service
- [US 9,109,979, Z-axis test coupon structure](https://patents.google.com/patent/US9109979). Coupons for establishing material data before use

## INV-S04: Assembly rule that keeps back-up parts from sharing a printer or powder

**Problem.** P8. A fail-safe structure relies on a second load path. If both paths came from one faulty printer or powder lot, both could be weak.

**How it works.**

The stress model already knows which parts back each other up. Software turns this into a list of pairs: if part A fails, part B carries its load. Each part also has a list of possible shared causes: printer, powder or wire lot, build plate, heat-treatment batch, operator shift, slicer version and inspection device.

Before printing, a scheduling program assigns every part to a build so that no pair shares a cause marked 'must differ'. Causes marked 'prefer to differ' add a penalty. This is the graph-colouring problem: parts are dots, back-up pairs are lines, and a printer and lot combination is a colour. A simple method works: take parts with most lines first, list allowed combinations, choose the least-loaded printer, and backtrack if none remains. The assignment and any waiver are signed by a responsible person and kept in the build record.

At assembly, a scanner reads each part and refuses a location if it would break the rule. The same check runs for years afterwards. When a spare is fitted, the program looks at its neighbours in that particular aircraft, not just at the part number. If a printer or lot is later found faulty, a query lists every aircraft and tells whether any pair is affected on both sides. Those are fixed first.

Our trial used 240 parts and 480 back-up pairs. When work was shared evenly but the rule was ignored, 32% of pairs shared a printer or lot with six printers and four lots. The simple method found a complete assignment in 47 of 50 tries for that case, 44 of 50 with four printers and four lots, and only 2 of 50 with three and three. Backtracking or one more lot would cover the rest. The rule reduces shared causes; it does not remove design errors, which are common to all copies.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Printers | 3 to 200 | count | Below four the simple method often failed in our trial |
| Material lots in use | 2 to 12 | count | Same trial |
| Back-up pairs per part | 1 to 8 | count | Ring joints and crossing panels |
| Causes that must differ | 1 to 4 | count | Printer and lot first |
| Penalty weight for preferred differences | 0.1 to 10 | relative | Tuned by failure history |

**Variations.**

- Different printer makers, processes or alloys for the two paths
- Left and right booms treated as a pair
- Rule applied to batteries, bolts, adhesive batches and software
- Random assignment checked afterwards
- Exact solver instead of the simple method
- Risk score from in-process monitoring decides how many differences are needed
- Paper card version with coloured labels for small workshops
- Inspectors separated as well as makers

**Why it may be better.** Costs almost nothing and uses the project's many-small-printers plan as a safety benefit that one large printer cannot offer. It also shrinks a recall to the aircraft that matter first.

**How to test it.** Digital: take the concept's sections, list pairs, and compare random and planned assignment over 1,000 imagined bad lots. Physical: print two-path plastic links on three printers, make one spool deliberately wet, and compare how often both paths fail early.

**Closest earlier work found.**

- [US 9,778,635, one additive job shared by several printers](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9778635). Assigns segments by capability. The extract shows no rule based on structural back-up
- [US 11,919,079, discrete lot powder management](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11919079). Keeps powder lots separate and traceable, but does not decide where parts go
- [Delft thesis: damage tolerant design for additive manufacturing](https://repository.tudelft.nl/record/uuid:52f34a92-8937-4b51-b2e5-8cacfcd24d27). Tests multiple load paths. Does not treat a shared manufacturing cause

## INV-S05: Printed reeds of two thicknesses that let a phone check a part

**Problem.** P8. Small workshops need a cheap check that a printed part has the right stiffness and wall thickness, now and after years of corrosion.

**How it works.**

Each printed section carries a small comb of flat reeds, like a thumb piano, on a stiff inner frame. The reeds have the same length and two or more design thicknesses, for example 2 mm and 4 mm. The user plucks each reed; a phone records the note.

For a clamped reed the first note is f = 0.1615 x (t / L^2) x c, where c = square root of (E / density). A common error d in thickness, from overprinting, surface finish or corrosion, changes both reeds: f1 is proportional to (t1 + d), and f2 to (t2 + d). Therefore, with r = f1 / f2, d = (r x t2 - t1) / (1 - r), and c follows from either note. The two notes separate a geometry error from a material error. Using aluminium values, 2 mm and 4 mm reeds 50 mm long ring near 660 and 1,320 Hz. With 0.1% error in each note, the calculated error is 0.006 mm in thickness and 0.23% in c. Porosity, wrong heat treatment or damp plastic changes c.

The reed root must be much stiffer than the reed. A generous fillet is used, and a correction factor is found once by breaking and measuring a sample. Reeds are printed in the weakest build direction, with a second pair at 90 degrees where space allows. Temperature is recorded because plastic softens with heat.

The first set of notes is stored with the part number. One comb stays protected inside; an identical comb is placed in the bilge or wheel well. As salt thins the exposed reeds, d becomes negative; dirt lowers c instead. The difference between the combs measures corrosion without cutting metal. A reed is snapped off at acceptance to give a fracture check. Reeds are trapped by a guard so that a broken one cannot become loose. They carry no flight load, and their notes are kept away from strong propeller and engine frequencies.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Reed length | 15 to 100 | mm | Notes stay in phone range |
| Reed thickness, thin | 0.8 to 3 | mm | Above normal minimum print thickness |
| Thickness ratio | 1.5 to 3 | ratio | Separates the two unknowns |
| First note | 200 to 6,000 | Hz | Phone microphone range, estimate |
| Note repeatability needed | 0.05 to 0.5 | % | Error calculation above |
| Reeds per comb | 2 to 12 | count | More give an error estimate |

**Variations.**

- Same thickness and different widths using twisting notes
- Three thicknesses to check that the error is truly constant
- Tuning forks, free-free bars or bells instead of reeds
- Contact microphone, accelerometer or magnet and coil
- Reeds plucked by a card pulled past them so that all notes come in order
- Coated and bare reeds side by side to test paint
- Reeds printed on every build plate and then cut off
- Used on resin, concrete, wood and moulded parts

**Why it may be better.** A free phone program could screen every part. It shows whether a build is odd before costly scanning, and it remains as a corrosion gauge. It cannot find a local crack, so it adds to other inspection.

**How to test it.** Digital: finite-element notes for reeds with root fillets. Physical: print five plastic combs at normal settings and five with less infill or lower temperature. Pluck, calculate d and c, then check thickness with calipers and stiffness by bending.

**Closest earlier work found.**

- [Non-destructive analysis of printed materials, with cantilevers printed on the part](https://pmc.ncbi.nlm.nih.gov/articles/PMC8854310/). Measures 3 to 7 mm printed cantilevers with a laser instrument to find stiffness. Ours uses paired thicknesses to separate stiffness from thickness error, a phone, and repeat checks in service
- [US 11,143,630, resonance inspection with witness coupons](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11143630). Compares the part's own resonance with a standard. Ours never rings the part itself
- [US 11,226,312, layer-by-layer vibration testing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11226312). Tests during the build with laboratory equipment

## INV-S06: Random reed lengths that show a printer really ran a particular job

**Problem.** P8. Hundreds of small printers may supply parts. A copied photo or old test report must not be able to stand in for a real build.

**How it works.**

When a workshop is ready to print, the coordinating server creates a new job file. It is the approved part plus a small comb of reeds whose lengths are chosen at random for that job only. For six reeds with 12 possible lengths each there are about three million patterns (12^6). The server keeps the pattern secret and does not state it in the job notes.

After printing, and before the part leaves the plate, the operator plucks the reeds in marked order and sends the recording within a time limit. The server compares the note ratios with the pattern. Ratios cancel most effects of material and temperature, because all reeds share them. Lengths from 30 to 50 mm in steps of about 1.8 mm change the note by roughly 7 to 12% per step, far more than expected scatter. The first reed is a fixed reference.

A correct pattern shows that this file was printed after it was issued. It does not prove quality. For that, two of the reeds follow the two-thickness method in INV-S05, and one is a small break-off bar whose measured breaking load is reported.

The random part of the file sits in the same layers as critical areas of the real part, on a sacrificial tab, so an operator cannot easily print it alone. Several combs at different heights confirm that the entire height was built in one run. The build record stores the job number, printer, powder lot, recording, answer, time and a digital signature. Each entry includes a fingerprint of the previous one, so later changes show.

Wrong answers do not accuse anyone: the part is held and inspected. The pattern can also be read by a camera or calipers if noise prevents recording. The method needs no special printer, seal or chip. A dishonest operator could still inspect the file, model the reeds and synthesise the sounds, so high-risk parts also need the broken bar to be posted and random visits.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Reeds per comb | 4 to 12 | count | Pattern count against space |
| Possible lengths | 6 to 20 | count | Step must exceed print scatter |
| Length step | 2 to 10 | % of length | Note changes about twice as much |
| Reply time | 0.5 to 48 | hours after build end | Limits copying, estimate |
| Combs per build height | 1 to 5 | count | Shows the build was continuous |

**Variations.**

- Random hole positions, engraved marks, weights or colours instead of notes
- Random internal shape read by weighing or X-ray
- Pattern generated from a public random number and the job number
- Pattern hidden inside the lattice of the part
- Reader built into the printer
- Random choice of where a test bar must be cut
- Offline use with sealed envelopes or a USB drive
- Same receipt for moulding, machining, welding or concrete work

**Why it may be better.** Costs a few grams of material and gives remote workshops a way to earn trust. It links the digital record to a physical build.

**How to test it.** Digital: simulate scatter and count wrong matches among a million patterns. Physical: have three volunteers print ten coded combs each on plastic printers, include some deliberate swaps, and see whether recordings identify every build.

**Closest earlier work found.**

- [US 11,123,929, data units for build material identification](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11123929). Exchanges security data between printer and material container. Nothing physical is measured on the finished build
- [US 10,700,872, authenticating an additively manufactured object](https://www.osti.gov/biblio/1651096). Authenticates an object. The extract did not show a new random feature for each job
- [US 11,150,634, distributed ledger manufacturing history](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11150634). Records data. Ours ties the record to a sound that can be produced only after the build
- [Moog VeriPart article](https://www.tctmagazine.com/moogs-connecting-flight-to-distributed-manufacturing/). Shares files and traces transactions between makers and airlines

## INV-S07: Three-puck joints that straighten a printed boom without a jig

**Problem.** P4, P8. Small errors on each section face add up over a six-metre boom. Large alignment jigs are costly and cannot travel.

**How it works.**

Each section face has three flat pads 120 degrees apart. Hard metal discs, called pucks, sit in shallow seats on the pads. They come in a stock range of thicknesses, for example 4.00 to 6.00 mm in steps of 0.05 mm. The sections touch only at the three pucks when first joined. Two pins or a ball and groove fix sideways position and rotation.

Each finished section is placed on a flat table. A dial gauge measures the three pad heights at both ends. A short program then chooses all pucks. It adds the measured tilt of each joint from tip to root, works out where the far end would lie, and picks thicknesses that steer the line back to the wanted axis. It repeats after every joint, so an error in one joint is corrected in the next. A changed thickness dt at one pad tilts the joint by about 2 x dt / (3 x R). At R = 220 mm, 0.05 mm tilts the joint 0.15 milliradian, or 0.15 mm at one metre.

We simulated six one-metre sections with 0.15 mm random pad error (one standard deviation). Without correction the average tip offset was 6.7 mm, and 95% were within 13 mm. With 0.05 mm steps and 0.02 mm measuring error, the average fell to 0.12 mm and 95% were within 0.22 mm. This ignores bending, temperature and seating errors.

After alignment is checked with a taut line or laser, the thin gap between frames is filled with a paste that hardens and carries bearing load. A release film on one side lets the joint open later. Bolts are placed close to the pucks for first tightening, then the rest are tightened after the paste hardens. Pucks remain as permanent reference points. Their sizes and serial numbers go into the record. A replacement section is measured alone, and only the pucks at its two ends change. Boom incidence, twist and fin angle can be adjusted on purpose in the same way after flight tests.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Pads per joint | 3 | count | Three points define a plane; more pads would rock |
| Pad radius | 0.05 to 1.5 | m | Model to hull size |
| Puck step | 0.01 to 0.20 | mm | Simulation used 0.025, 0.05 and 0.10 |
| Nominal gap | 0.3 to 6 | mm | Room for correction and paste |
| Pad height error before correction | 0.05 to 0.5 | mm standard deviation | Machined or printed faces, estimate |
| Joints in chain | 2 to 20 | count | Boom or hull |

**Variations.**

- Tapered, threaded or eccentric pucks for stepless adjustment
- Printed pucks made to the measured thickness
- Metal, ceramic or fibre pucks to control corrosion
- Pucks selected for minimum joint stress as well as straightness
- Sections reordered or swapped before choosing pucks
- Peelable layers instead of a stock range
- Joint closed dry with contact only at pucks and keys
- Method used for masts, pipes, turbine blades and boats

**Why it may be better.** A flat table, dial gauge and box of discs replace a long jig. Alignment is adjustable for life. The estimated puck set costs far less than a six-metre fixture.

**How to test it.** Digital: repeat the simulation with elastic frames. Physical: six printed tube sections with deliberately poor faces; choose washers with the program, then measure the tip against a taut string.

**Closest earlier work found.**

- [EP 2132092 B1, fitting part assemblies](https://data.epo.org/publication-server/rest/v1.2/patents/EP2132092NWB1/document.html). Laser tracking and photogrammetry create a virtual fit, then shim dimensions. Ours chooses stock discs from a simple table for overall straightness
- [EP 2137580 B1, splicing fuselage sections without shims](https://data.epo.org/publication-server/rest/v1.2/patents/EP2137580NWB1/document.html). Makes special splice parts from a virtual assembly
- [Kinematic coupling](https://en.wikipedia.org/wiki/Kinematic_coupling). Known way to locate parts exactly. It does not correct a chain of sections

## INV-S08: Repair lines and drill marks printed into every section

**Problem.** P8. Damage never happens where a standard repair fits. Designing a special patch takes an engineer days and may be impossible in a remote harbour.

**How it works.**

Every section is designed with its future repairs. A grid of slightly thicker strips, called lands, crosses the skin beside frames and stringers. Printed raised lines and numbers mark permitted cuts. Shallow dimples mark every fastener position. The dimples do not go through the skin, and their stress effect is included in the original design.

The lands divide the skin into cells such as B7-C4. For each cell, and for permitted groups of neighbouring cells, the project publishes a ready replacement panel, seal, fastener list, cutting order and support needed while the cell is open. Strength, fatigue and flotation are checked before the first aircraft is delivered. Cuts through frames, keels or two neighbouring protected cells are blocked unless a stronger repair kit is listed.

After damage, the mechanic marks how far cracks, dents and heat damage extend and adds a stated safety margin. A paper chart or phone program finds the smallest permitted group of cells that covers it. The mechanic cuts midway along the surrounding lands with a guided saw, drills at the dimples using a clip-on bush, and removes the damaged piece. Corners are printed with large round openings already outlined, so that a square cut cannot be made.

The new panel is printed locally or taken from stock. It overlaps the lands, usually inside, with a filler on the outside for a smooth skin. Two fastener rows share load. The middle channel between two seal beads connects to the leak test in INV-S02. Small temporary panels may use bolts with captive nuts; permanent panels use the approved fasteners. A replacement panel carries the same marks for later repair. The removed skin is measured for corrosion and may supply test bars.

New damage and repairs are recorded by cell number. The program refuses combinations that were not analysed. The design team later moves lands to the most often damaged areas.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Cell size | 150 to 1,000 | mm | Fits small printers and frames |
| Land width | 25 to 80 | mm | Two fastener rows and edge distance, estimate |
| Extra land thickness | 20 to 120 | % of skin | Balances hole loads, estimate |
| Margin outside damage | 10 to 75 | mm | Depends on material and inspection |
| Fastener pitch | 4 to 8 | diameters | Common sheet-metal practice, to be verified |
| Corner radius | 20 to 100 | mm | Lowers stress at the cutout |

**Variations.**

- Lines printed only inside, outside, or as colour or texture
- Perforated guide or tear strip on non-pressure fairings
- Bonded, welded, bolted, clamped or keyed panels
- Hexagonal or triangular cells
- Lands follow stress paths instead of a square grid
- Whole-ring replacement at section joints for severe damage
- Emergency patch for a ferry flight, with lower stated limits
- Used for boats, tanks, vehicle bodies and turbine blades

**Why it may be better.** Changes a custom repair into choosing a listed part. The extra strips may add about 11.9% to skin mass where fitted (corrected 2026-12-29; first given as 1 to 3%), partly offset because they also stiffen it.

**How to test it.** Digital: remove each permitted cell from one panel model and compare peak stress and buckling. Physical: load a printed plastic panel, damage it at random, repair by the chart, and compare stiffness, leaks and failure load with an unhurt panel.

**Closest earlier work found.**

- [EP 3321189 B1, reconditioning a damaged component with an insert](https://data.epo.org/publication-server/rest/v1.2/patents/EP3321189NWB1/document.html). Scans the damage, judges complexity and designs an insert. Ours decides all cut lines and repair strengths before the part is made
- [US 2010/0161095, repairing composite structures](https://patents.google.com/patent/US20100161095). Calculates a cutout around the damage. Ours moves out to the next printed line
- [US 8,910,361, repairing a badly damaged turbine component](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8910361). Finds an individual cutting line from a scan

## INV-S09: One fixed joint cell for every aircraft size in the family

**Problem.** P1, P8. Resizing an aircraft normally changes every joint, seal and test. Each new size then loses the evidence earned by the last.

**How it works.**

The parameter file separates sizes that scale from sizes that do not. Hull lines, wing, booms and frame positions scale from one factor s. A joint cell never scales: one key or bolt, its pocket, 40 to 100 mm of frame, both seal beads and the leak groove have fixed dimensions, material and tightening. A few cell strengths are permitted, for example 10, 20 and 40 kN.

For similar aircraft with mass proportional to s^3, a bending load is proportional to s^4 and section area to s^2. The load per metre round a joint is therefore proportional to s^2. Fewer or more cells, not larger cells, carry it. Taking 200 kN/m at full size as an estimate and a 20 kN cell gives these pitches: 400 mm at half scale, 178 mm at three-quarters, 100 mm at full size, 64 mm at 1.25 times and 44 mm at 1.5 times. When pitch falls below 2.5 to 4 key widths the program moves to a second row or a stronger cell. When pitch exceeds the seal's limit it adds light cells to hold the seal closed.

The program does this in order: calculate real loads for the new aircraft, choose cell class, count and spacing, place cells near stiffeners, divide the shape to fit printers, check neighbouring-cell effects, and list which old tests still apply. A test counts only if material, process, cell drawing, thickness, spacing, load angle, temperature and salt exposure lie inside the tested range. Everything outside produces a named new test.

The evidence table has two layers. Tests of single cells and short rows are shared by the family. Tests of whole frames, buckling, water impact and flutter belong to each size. Water pressure and wall thickness do not follow the simple scale, so they are always recalculated.

Workshops need one set of drills, gauges, keys, seals and training for all aircraft. A quarter-scale test aircraft can use full-size cells in selected joints, so its flights and repairs add direct experience.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Scale factor | 0.25 to 1.75 | of 22.9 m span | Test aircraft to larger cargo aircraft |
| Cell strength | 5 to 60 | kN | Three classes suggested |
| Cell pitch | 40 to 400 | mm | Calculated example above |
| Cell rows | 1 to 3 | count | Used when pitch is too small |
| Wall thickness beside the cell | 2 to 12 | mm | Local build-up joins fixed cell to changing skin |
| Seal closing load | 1 to 10 | N/mm | Lip or bead seal, estimate |

**Variations.**

- Bolted, keyed, bonded, clamped or welded cell
- Fixed cell for wing attachments, floor beams, doors or hoses
- Scale by load or passenger count instead of span
- Non-equal scaling of length, width and span
- Different alloys with the same outer cell
- Automatic certificate package for each family member
- Cell classes based on printer size
- Family of boats, hydrofoils or cargo drones sharing cells

**Why it may be better.** Joint tests become a shared library. A 10-size family with 12 joint types could need three cell classes instead of 120 separate joint designs (illustrative arithmetic).

**How to test it.** Digital: resize the concept from 0.5 to 1.5 and check that cell stress stays inside one range. Physical: test plastic tubes at three diameters using the same key and different counts. Failure load per key should stay within 10%.

**Closest earlier work found.**

- [US 6,065,720, aircraft made from interchangeable modules](https://patentimages.storage.googleapis.com/pdfs/US6065720.pdf). Exchanges whole modules between variants. Ours changes every outer size but repeats a tested local joint
- [US 12,377,951, systems and methods for modular aircraft](https://patents.google.com/patent/US12377951B2/en). Keeps common body or wing components across a family. Our common item is a small joint cell
- [US 12,162,189, manufacture of a modular aircraft](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12162189). Common and changed components with tooling interfaces

## INV-S10: Hull hung from the wing and booms on six load-measuring links

**Problem.** P5, P7. Water impacts enter the wing and tail, cargo balance is estimated by hand, and changing the hull normally means a new aircraft.

**How it works.**

Wing, engines, booms and tail form one stiff flying frame. The tail is not attached to the hull. The boat hull hangs from the wing centre section on six pin-ended links of fixed length. Six links in a proper arrangement carry every direction of force and turning without locking in stress: for example four near-vertical links at two hull frames, one sideways link and one fore-and-aft link. Heat growth and small printing errors do not strain the wing.

Each pin contains a strain gauge. Calibration gives the matrix A that relates six pin loads t to the hull's three forces and three moments: F = A x t. In steady flight, after removing known acceleration and air loads, the sum gives hull and cargo weight, and the moments give its balance position. Afloat, the hull is held by the water, so the links instead weigh the wing, engines, fuel and tail. The display must state which case applies. During every water landing the links record peak force, direction and duration. These records improve impact design, trigger inspections and show slow loss of stiffness.

Four unloaded catch links sit beside the main links with slotted holes and a 1 to 4 mm gap. If one main link fails, the hull moves slightly and a catch link takes load. A coloured collar shows that it has worked. The frame is sized for each single failure and the small impact when the gap closes. Optional metal crush sleeves in the vertical links shorten only above a chosen load. They are replaced afterwards and must not let the propellers, wing or controls touch the hull.

Controls, fuel, wires and hoses cross at flexible loops or quick connectors. A soft seal closes the gap between wing and hull. The connection stiffness is included in flutter and water-bounce studies. Different hulls with the same six points could make cargo, passenger, land or test versions. Each version still needs its own approval.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Main links | 6 | count | Minimum for a fully held body |
| Catch links | 2 to 6 | count | One can fail safely |
| Limit load per vertical link | 30 to 250 | kN | Several tonnes at impact, estimate |
| Catch gap | 1 to 4 | mm | Avoids normal contact, limits shock, estimate |
| Crush stroke | 0 to 80 | mm | Zero means rigid links |
| Crush start | 70 to 110 | % of limit load | Trade between hull and wing |
| Pin reading error | 0.3 to 2 | % of full load | Common strain-gauge range, estimate |

**Variations.**

- Three V-shaped links, six leaning links or ball joints
- Rubber, spring, fluid or metal crush elements
- Gauges on links, frame lugs or removable bushes
- Eight links with calculated load sharing
- Wing-boom frame above a land fuselage, rescue boat or tanker body
- Quick-release pins used only on the ground
- Links inside sealed hull trunks
- Load records used to teach water-landing technique

**Why it may be better.** Separates tail loads from the ramp opening, records real water loads and allows one wing-tail frame to serve several hulls. The extra frame, links and seals will add mass; it could be 50 to 150 kg on this aircraft (rough estimate), so it must earn its place.

**How to test it.** Digital: beam model comparing fixed attachment and links for water impact, one failed link and flutter. Physical: hang a printed hull model from six kitchen-scale load cells, place weights, and check weight within 2% and balance within 1% of hull length. Then drop it into water.

**Closest earlier work found.**

- [US 8,336,811, aircraft with its fuselage suspended under the wing](https://patentimages.storage.googleapis.com/pdfs/US8336811.pdf). Wing, engines and tail form one unit joined to the fuselage by arms that change length in flight. Ours are fixed links that measure load on a boat hull
- [Fairchild XC-120 Packplane](https://en.wikipedia.org/wiki/Fairchild_XC-120_Packplane). Twin-boom aircraft with a removable cargo pod, first flown 1950
- [US 2,683,005, airplane with detachable cargo compartment](https://patentimages.storage.googleapis.com/pdfs/US2683005.pdf). Detachable pod with a changing wheel arrangement
- [US 2,077,526, resilient connection between floats and seaplane](https://patentimages.storage.googleapis.com/pdfs/US2077526.pdf). Springs between floats and seaplane

## INV-S11: Boom, wing and tail ring that keeps flying shape after one boom is cut

**Problem.** P4. Each boom carries half the tail. A crack, propeller fragment or collision at one boom should not immediately remove the tail.

**How it works.**

The wing, two booms and tailplane form a closed ring when seen from above. Most twin-boom tails join the tailplane so that it carries mainly bending. Here the tailplane is also a closed torsion box, and each corner between boom, fin and tailplane passes bending and twist through two separate load paths. If either boom is fully cut at any one place, the other boom and the tailplane hold the tail.

The design method uses one named case for each possible cut: sections 1 to n in the left boom, then the right. Remove that slice in the model. Apply reduced-speed balancing, gust and control loads. Check strength, tail angle and flutter with both ends of the cut boom free but still having mass.

A hand calculation shows what drives the size. Booms are 7.1 m apart and take a 10 kN central tail load as the example. Before damage each boom carries 5 kN. After one is cut, the other carries 10 kN: twice the bending, plus a twist of 10 x 3.55 = 35.5 kNm. Because air load follows speed squared, flying at 71% of the original speed halves the load and restores the bending in the good boom to its earlier value. The added twist remains, so each boom needs a closed tube or crossed bracing and strong wing-root corners.

Elevator and rudder controls run separately in the two booms. A frangible or slack loop stops a cut cable from jamming the working side. Elevator halves can operate independently. A strain comparison between booms detects sudden loss of load sharing and shows a reduced-speed warning. The pilot handbook would use one simple speed and gentle turns, once proved by test.

The tailplane corner uses front and rear fittings at least 40% of its chord apart, with different material lots (INV-S04). If the added mass is too high, the same analysis can cover only a crack stopped at a joint, rather than a completely cut boom. The choice and residual strength must be reported.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Boom spacing | 4 to 12 | m | 7.1 m from present concept |
| Reduced speed after damage | 50 to 80 | % of design speed | 71% restores bending load in the example |
| Tailplane twist stiffness | 0.5 to 5 | times boom twist stiffness | Range to study |
| Fitting separation | 40 to 75 | % of tail chord | Two load paths, estimate |
| Damage length | 0.05 to 1.5 | m | Single joint to complete section |
| Residual load target | 50 to 100 | % of limit load | To be agreed with the authority |

**Variations.**

- High, middle or low tailplane
- Two tailplanes, checked first against US 12,643,655
- Cable, strut or tension strap as emergency second path
- Inverted-V tail with a closed top
- Booms joined by a cross-tube ahead of the ramp opening
- Four small booms instead of two
- Different left and right frequencies to avoid shared vibration
- Rule applied to electric cargo drones and hydrofoil frames

**Why it may be better.** Uses the second boom as a true back-up. It also gives a clear test case that reviewers can understand. The mass cost is unknown and must be reported with the benefit.

**How to test it.** Digital: 20-beam model with every section removed in turn, then a flutter check. Physical: flexible printed wing-boom-tail model; cut each boom in turn, load the tail, measure angle and residual strength, then test at low speed in a wind tunnel.

**Closest earlier work found.**

- [US 2,367,538, twin-boom cargo aircraft](https://patentimages.storage.googleapis.com/pdfs/US2367538.pdf). Filed 1940. Claim 1 covers a rear cargo door with booms from the wing carrying the tail. We saw no cut-boom design case in its claims
- [US 9,162,748, twin T-tail](https://patents.google.com/patent/US9162748B2/en). Joins two fuselage-mounted fins with a tailplane to share load
- [Army helicopter tail-boom damage study](https://apps.dtic.mil/sti/tr/pdf/ADA056430.pdf). Considers damage tolerance of a single boom

## INV-S12: Slide-in boom stiffeners chosen after the first vibration test

**Problem.** P4. Predictions of boom vibration can be wrong. Finding that after the boom is built may force an expensive redesign.

**How it works.**

Printed boom sections include access hatches and mounting ledges for slide-in cassettes. A cassette fits only within one section and bolts to the ring frame at each end. It does not pass through section joints. Load crosses the joint through the normal keys. This keeps every part small and makes later changes possible.

There are three cassette families. A pair at the top and bottom raises vertical bending stiffness. A pair at the sides raises sideways bending. A closed tube or cross-braced frame raises twist. An empty dummy cassette adds a similar mass without much stiffness, so tests can separate the two effects.

For a boom radius of 0.25 m with a 2 mm aluminium wall, vertical bending stiffness EI is about 6.9 MN m2. Two carbon strips (E of 130 GPa) of 100 mm2 at 0.24 m from the centre add about 1.5 MN m2, or 22%, if fully attached. Without counting added mass or flexible joints, the bending note rises by about 10%. Real gain will be smaller, so the model includes frame bolts and section joints.

The process is: predict modes; build with medium cassettes; vibrate the aircraft; correct the model using measured notes; test every permitted cassette set in software; choose the lightest set that keeps required gaps between bending, twist, control and propeller frequencies and meets the flutter margin; fit it; and measure again. A label shows the approved set. A coded pin prevents an unapproved combination.

Left and right sets may intentionally differ by a small amount to stop both booms responding strongly at one frequency. This can also make handling worse or join new motions, so it is accepted only if the whole-aircraft flutter model improves for fuel, cargo and one-engine cases.

Cassettes are removed for corrosion checks. Their screws have captive locks. A missing or loose cassette is included as a failure case, and the basic boom without cassettes must still be strong enough for a stated reduced speed.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Added bending stiffness | 5 to 50 | % of bare boom | About 2 to 22% ideal frequency rise |
| Added twist stiffness | 5 to 100 | % of bare boom | Closed tube or bracing |
| Cassette length | 0.4 to 1.8 | m | One section, no joint crossed |
| Strip area | 25 to 250 | mm2 each | 22% for two 100 mm2 carbon strips in the example |
| Cassette sets | 3 to 12 | count | Enough choice for test tuning |
| Left-right difference | 0 to 15 | % stiffness | Only if whole-aircraft analysis improves |

**Variations.**

- Carbon, glass, aluminium, wood or printed lattice cassettes
- Rubber layer or friction contact to add damping
- Outside rails under a fairing
- Cassettes at tail corners or fin roots
- Water-filled test cassette for quick mass changes
- Clamping force adjusted instead of changing the strip
- Removable after flight data supports a lighter set
- Same system in wings, masts, bridges and turbine towers

**Why it may be better.** A model error becomes a parts change. The family can use one printed boom shell with different approved cassette sets. Two 100 mm2 carbon strips weigh about 1.9 kg over six metres before fittings (calculated at 1,600 kg/m3).

**How to test it.** Digital: beam model with joint flexibility, then flutter runs for all sets. Physical: a printed one-metre boom with slide-in strips, a tail weight and phone accelerometer. Predict bending and twist notes before measuring them.

**Closest earlier work found.**

- [Variable stiffness attachments for a vertical tail](https://apps.dtic.mil/sti/pdfs/ADA464617.pdf). Changes attachment stiffness on a test model. Ours changes bending in two directions and twist inside a finished boom
- [NASA passive wing and store flutter suppression](https://ntrs.nasa.gov/citations/19800000219). Separates a heavy store from the wing using a suspension
- [US 5,890,675, added asymmetric mass for vibration](https://patentimages.storage.googleapis.com/pdfs/US5890675.pdf). Issued 1999. Adds a fixed weight in the wing that vibrates most. Ours mainly changes boom stiffness and may differ left to right

## INV-S13: Two propellers used in and out of step to check boom vibration

**Problem.** P4. Loose tail joints, trapped water or damage may change vibration, but a full vibration test needs shakers and specialists.

**How it works.**

A twin-boom aircraft has motions in which both booms move together and motions in which they move opposite ways. Its two propellers can excite both kinds in turn.

The aircraft is tied down on wheels, or moored at a chosen weight. Accelerometers sit at both tail corners, both boom middles, wing and hull. Before the test, a small approved balance weight may be added at the same radius on each propeller. The force is m x r x w^2. For example 50 g at 0.25 m and 20 turns per second gives about 200 N (calculated). Normal remaining imbalance may be enough with sensitive sensors.

The engines run through a permitted speed range, avoiding forbidden speeds. At each step the propeller controller holds the weights in step, then opposite, or lets one turn slightly faster so that their relationship passes slowly through a full circle. For equal but opposite rotation this gives neat combined and opposite forces. If both rotate the same way, their sideways and vertical parts have different symmetry. The program therefore fits the known left and right force directions and does not assume that 180 degrees is purely opposite motion.

At every step it records sensor motion at once-per-turn and blade-passing frequencies, propeller angle, speed, fuel, cargo and air temperature. It calculates response divided by calculated force, finds natural frequencies and damping, and compares them with the approved baseline for the same weight and support. A 5% note change near one boom but not the other requests inspection.

Electric or hybrid motors can add small torque changes from 2 to 30 Hz with left and right commands equal or opposite. The added torque is limited, stops if response exceeds a threshold, and is disabled in flight unless separately approved. Turboprop aircraft use speed and phase because fuel flow cannot usually make a clean fast torque signal.

The result never clears an aircraft by itself. It helps to find loose keys, bearing play, ice, water or a wrong stiffener. A full ground vibration test sets the first baseline.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Propeller speed | 800 to 1,800 | rpm | 13 to 30 Hz once per turn |
| Speed difference | 0.5 to 12 | rpm | 5 to 120 seconds per phase circle |
| Added torque | 0.2 to 3 | % of rated torque | Small measurable signal, estimate |
| Torque test range | 2 to 30 | Hz | Expected main airframe range, estimate |
| Trial weight | 0 to 100 | g per propeller | Only within approved propeller limits |
| Change that requests inspection | 2 to 10 | % frequency | Set after repeat tests |

**Variations.**

- One propeller stopped while the other sweeps
- Opposite elevator or rudder pulses
- Blade-angle pulses
- More than two motors with patterns for wing and tail
- Microphones, cameras or strain gauges
- Automatic check during normal engine warm-up
- Comparison across a fleet after correcting for fuel
- Used on hydrofoils, wind turbines and catamarans

**Why it may be better.** Uses equipment already on board and can repeat a check in minutes (estimate). The left-right comparison is well suited to twin booms.

**How to test it.** Digital: two-boom beam model with rotating forces and a softened joint. Physical: two small motors on a flexible printed twin-boom frame; add equal tape weights, compare in-step and opposite cases, then loosen one screw and see whether the method identifies the side.

**Closest earlier work found.**

- [Modal parameter extraction via propeller-driven vibration testing, 2026](https://arxiv.org/abs/2601.08123). One motor and propeller excite one wing spar. Ours controls the relationship between left and right propellers to separate twin-boom motions
- [NASA XV-15 ground vibration test](https://ntrs.nasa.gov/citations/19940031465). External shakers excite symmetric and opposite motions; the shaker phasing was seen in an extract
- [US 10,577,116, damping flexible modes in drones](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10577116). Uses motor speed or torque to reduce flexible motion. Ours is a brief maintenance measurement, with no active damping
- [US 12,467,513, damping in hybrid-electric propulsion](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12467513). Controls propulsion vibration. Ours checks the airframe

## INV-S14: Removable service bridge at the dry side of each section joint

**Problem.** P3, P8. Continuous cables and pipes prevent section changes. Connectors hidden in joints may leak, corrode or be hard to inspect.

**How it works.**

Printed channels carry wires and low-pressure pipes inside each section, but stop at a flat service plate 30 to 100 mm from the joint. They never cross the structural split. A small bridge box is placed over both service plates from inside the dry hull or boom. Removing its four captive screws disconnects all services, so a section can be replaced without pulling a cable through the aircraft.

The box has loose-floating connectors, guide pins and a different key shape at each location. Its housing takes alignment loads, not the contacts. Normal section movement of up to 1.5 mm is absorbed by a wire loop, flexible printed cable or short bellows. Electrical circuits enter one side and pipes the other, separated by a wall and an outward drain. Fuel, hydrogen, oxygen and high-pressure hydraulics are excluded; they need their own approved routes.

Each service plate has an inner and outer seal around the entire connector group. The space between them joins the leak-test chain from INV-S02. Each pipe also has two seals with a small vent between them. Water or air loss is therefore detected before it reaches the electrical side. A clear witness cup shows which pipe leaked.

Important circuits use two bridge boxes at separate positions round the joint, for example upper left and lower right. Their cables follow different sections of the channel. One lost box must not remove both control paths. Shielding and lightning bonds continue through separate short metal straps, not through signal pins.

Before a new section is installed, a hand tester plugs into its two service plates and checks wire identity, resistance, insulation, pipe pressure and the part number. After assembly, removing the bridge and fitting a loop-back cap tests each half separately. The same box pattern is used in every aircraft size, with more boxes rather than larger ones.

Printed channels have smooth bends, a pull-in cable option, drain slope and blocked ends. Permanent embedded wire is avoided where it cannot be replaced.

**Sizes and settings.**

| Quantity | Range | Unit | Basis |
|---|---|---|---|
| Distance from joint | 30 to 200 | mm | Space for bending and tools |
| Allowed movement | 0.3 to 3 | mm | Joint and heat movement, estimate |
| Boxes per joint | 1 to 6 | count | At least two for back-up circuits |
| Electrical circuits per box | 4 to 60 | count | Low and medium power |
| Pipe pressure | 0 to 1 | MPa | Water, air and drains; high pressure excluded |
| Seal test pressure | 2 to 20 | kPa | Same as INV-S02 |

**Variations.**

- Straight, curved, circular or hinged bridge
- Spring contacts, plugs, optical fibre or short wireless link
- Separate boxes for power, data and fluid
- Bridge outside under a waterproof cover
- Printed box sacrificed after severe damage
- Status light, tag or mechanical flag
- Quick-turn lock instead of screws
- Used at doors, folding wings, boat sections and field hospitals

**Why it may be better.** Makes section replacement and fault finding practical. It costs extra connector mass and contact points, but limits each fault to a short segment.

**How to test it.** Digital: assembly clearance, wire bend and one-box-lost check. Physical: two printed sections with a bridge containing eight wires, an air tube and a water tube. Flex by 1.5 mm for 10,000 cycles, spray with salt water, then test insulation and leaks.

**Closest earlier work found.**

- [EP 3501994 B1, printed structure on a primary element](https://data.epo.org/publication-server/rest/v1.2/patents/EP3501994NWB1/document.html). Embeds electric leads or hydraulic lines in structure printed directly on a spar or keel. Ours crosses a removable joint
- [US 11,034,443, modular aircraft assembly](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11034443). Joins aircraft modules. The extract did not describe this double-sealed bridge
- [EP 4737329 A2, printed wing segments](https://data.epo.org/publication-server/rest/v1.2/patents/EP4737329NWA2/document.html). Uses channels and rods for structure. No removable service bridge was found in its independent claim

## Notice

These ideas were drafted by AI systems and no person has checked them yet. This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
