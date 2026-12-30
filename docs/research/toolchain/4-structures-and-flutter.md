# Toolchain 4: strength, fatigue and flutter evidence

*Research report. Last edited 2026-12-29 14:57 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. Builds on [engineering-tools.md](../engineering-tools.md) (tool list, versions, Mac fit), [certification-path.md](../certification-path.md) (rules, printed parts) and [reference-aircraft.md](../reference-aircraft.md) section 5 (past failures).

**How to read this.** Linked sources were opened, unless marked **[S]**, meaning seen in search results only. **Estimate** marks our judgement. **†** marks general knowledge. Pass levels are suggested targets, not FAA limits. "Former 23.xxx" means the [2016 Part 23](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/xml/CFR-2016-title14-vol1-part23.xml): no longer the rule, still a good free guide.
## Short answer
1. **Free tools can produce most of the analysis. They cannot produce the evidence alone.** Former 23.307 and current [25.307](https://www.ecfr.gov/current/title-14/section-25.307) allow analysis only for structure like that for which experience shows the method is reliable. A printed, joined airframe has almost no such experience, so plan to test at every level.
2. **Recommended chain:** rule-based loads script and DLR Loads Kernel → MYSTRAN for the whole airframe → CalculiX for details → hand calculation of every critical part → AFGROW for cracks → SDPM + PyPK for early flutter → ground vibration test → an independent flutter specialist with commercial tools → flight flutter test.
3. **Hire a structures engineer and a flutter specialist before detailed design.** In the US the natural reviewer is a Designated Engineering Representative (DER), who may approve structural data within FAA-set limits ([14 CFR 183.29](https://www.ecfr.gov/current/title-14/section-183.29)).
4. **The simple flutter shortcut is closed to us.** Former 23.629(d) excluded wings carrying large masses such as engines or floats, and unconventional tails. We need full analysis and flight tests.
5. **Test pieces, not software, will probably dominate the cost** (estimate). Each printer needs its own qualification pieces.
## 1. The chain at a glance
| Step | Goes in | Comes out | Who must accept it |
|---|---|---|---|
| 1. Loads | Weights, shape, speeds, rules | Loads report: every case, the worst ones marked | Loads engineer or DER |
| 2. Global model | Loads, master shape, stiffness | Internal forces, deflections, vibration modes | Stress lead |
| 3. Detail checks | Internal forces, material values | Margin of safety for each part and joint | Stress lead, then DER |
| 4. Material values | Printed test pieces | Statistical strength values tied to a locked process | Materials DER and FAA |
| 5. Fatigue and cracks | Usage, stresses, crack data | Life limits and inspection intervals | Fatigue specialist |
| 6. Flutter | Modes, mass, air forces | Damping-versus-speed plots | Flutter specialist |
| 7. Tests | Conformed test articles | Measurement against prediction | FAA or delegate witness |

**Margin of safety** = (allowable load ÷ required load) − 1. It must be zero or more. "Limit" load is the most expected in service. "Ultimate" is normally 1.5 times limit.

**One standard to buy early: ASTM F3601-23**, *Structural Finite Element Model Verification and Validation*. The FAA's [November 2026 notice](https://www.federalregister.gov/documents/2026/11/18/2026-23525/accepted-means-of-compliance-airworthiness-standards-normal-category-airplanes) lists it under structural strength (23.2235). It reportedly covers airplanes up to 19,000 lb and leaves proof of the solver itself to others **[S]**. So keep a separate solver test file. The same notice lists F3498 (simplified fatigue spectra), F3651 (safe life and inspection intervals) and F3720 (damage tolerance) under 23.2240. We have not read these paid texts. A person must read them: [file 5](5-systems-propulsion-autonomy.md) reports that ASTM's store prohibits using AI on its standards.
## 2. Loads
### 2.1 What to calculate
| Case | Free starting rule | Tool | Acceptance check |
|---|---|---|---|
| Manoeuvre and gust | F3116 (paid); former 23.333-23.341 (free) | Python script; AVL for lift distribution; then [Loads Kernel](https://github.com/DLR-AE/LoadsKernel) | Forces and moments balance within 0.1%; script and Loads Kernel within 5% at 1 g |
| Water landing | F3331 (paid); former 23.521-23.537; current [25.527](https://www.ecfr.gov/current/title-14/section-25.527), [25.533](https://www.ecfr.gov/current/title-14/section-25.533) | Python script | Hand check of every formula; JRS-1 comparison below |
| Wheels on ground | Former 23.471-23.511 | Script; Loads Kernel for landing dynamics | Matches a gear supplier's drop test |
| Cargo restraint | [23.2270](https://www.ecfr.gov/current/title-14/section-23.2270); former 23.561 and 23.787 | Hand calculation | Every tie-down path followed to the hull frames |
| Engine failure | Former 23.367 | JSBSim time history into the load script | Includes fuel-cut *and* sudden engine stoppage, pilot reaction no earlier than 2 s |

**Cargo in numbers.** Former 23.787 used 9 g forward for cargo behind occupants. [25.561](https://www.ecfr.gov/current/title-14/section-25.561) uses 9 g forward, 6 g down, 3 g up, 3 g sideways and 1.5 g rearward. At 9 g, a 1,000 kg vehicle pulls forward with about 88 kN (nearly 20,000 lb). Design the floor around it.
### 2.2 Water loads: worked example
Former 23.527 and 25.527 use the same step-landing formula: load factor = 0.012 × V² ÷ (tan^⅔(deadrise) × W^⅓), and never less than 2.33. V is stall speed in knots with landing flaps, W is landing weight in pounds, and deadrise is the hull's V angle. The keel pressure formula in 23.533 is 0.00213 × K₂ × V² ÷ tan(deadrise), with V taken at takeoff flaps.

Our calculation at 16,700 lb and a 60-knot stall for both formulas (assumed), K₂ = 1:

| Deadrise | Step load factor | Local keel pressure |
|---|---|---|
| 20° | 3.3 g | 21 psi |
| 25° | 2.8 g | 16 psi |
| 30° | 2.4 g | 13 psi |

**Two lessons.** Stall speed enters squared, so ten knots matters more than most structural cleverness. Water may size the hull and boom roots before flight does. The full set also includes bow, stern, one-sided, takeoff and float cases.

**Best validation case: the JRS-1 flying boat.** [NACA RM SL9G01](https://ntrs.nasa.gov/citations/20090026524) measured real landings of a 19,000 lb, 20° deadrise flying boat, right at our weight limit. Total loads reached 2 g, about half the Navy design values of the time. **Local pressures exceeded 40 psi and equalled or beat the design values.** Our formula gives 2.8 g and about 19 psi for that aircraft. The landings were moderate and in calm water. The lesson: total load can look safe while a small skin panel is overloaded. For waves, use [NACA RM L6I03](https://ntrs.nasa.gov/citations/20050019374): model tests scaled to 4-ft waves gave up to 6.4 g and 130-200 psi on 2-inch circles. Average pressure over a third of the forward half-bottom was about 0.4 of the local peak. Never apply a tiny-spot peak to a whole panel, or an average to a small one.

**Little FAA help here.** [AC 23-19A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23-19A.pdf), the Part 23 airframe guide (2007), says "no policy available" for nearly every item in 23.521-23.537. Agree the water-load method with the FAA early.
### 2.3 Loads software
| Tool | Licence and price | Limits |
|---|---|---|
| Our own script | Free | Needs independent checking |
| **DLR Loads Kernel** 2026.12 | BSD-3, free | Manoeuvre, gust and wheel landing. Its [guide](https://elib.dlr.de/140268/1/DLR-IB-AE-GO-2020-136_V1.05.pdf) follows the large-aircraft rules (CS-25) and has **no hull water loads**. Its makers recommend validation for every new aircraft |
| [FAR 23 LOADS](https://www.darcorp.com/wp-content/uploads/2019/05/FAR-23-Loads-Brochure.pdf) | Commercial; price not found | Prints a loads report for certification; vendor says it was licensed to the FAA. No water module listed. Confirm how current it is |

F3116's simplified appendices are accepted only for Level 1-2 low-speed airplanes (one of them for Level 1 only). Check our level before using them. **Computer:** a baseline laptop is enough.
## 3. Finite-element workflow
A finite-element (FE) model divides structure into small pieces and solves for force and movement. Good practice uses several models, each answering one question.

1. **Stick model.** Beams for wing, hull, booms and tail, with lumped masses. Gives first modes and deflections.
2. **Global model.** Thin shells and bars in MYSTRAN, which reads Nastran text. Gives internal forces. Do *not* read peak stress from it.
3. **Sub-model.** One bay, frame or boom root, driven by forces from step 2.
4. **Joint detail.** Solid elements with contact, in CalculiX or Code_Aster.
5. **Second solver.** Rerun the worst cases in Nastran. Disagreement is a finding, not a nuisance.

| Solver | Use it for | Price and startup offer |
|---|---|---|
| **MYSTRAN** | Global model, modes, linear buckling | Free (MIT). Its authors say a large validation effort is still under way |
| **CalculiX** | Details, contact, non-linear buckling | Free (GPL). [PrePoMax](https://prepomax.fs.um.si/) adds a free screen interface; [Mecway](https://mecway.com/buy.html) is $500 perpetual |
| **Code_Aster** | Second opinion on contact, dynamics, fatigue | Free; steep learning |
| **Simcenter Femap with Nastran** | Format a DER knows; strength, modes, buckling | [Listed at €11,980 a year](https://www.siemens.com/en-us/products/simcenter/mechanical-simulation/femap/femap-nastran/xaas/). **The page does not list aeroelasticity (flutter)** |
| Siemens startup bundle | CAD and data management | [Over 90% off for two years](https://www.siemens.com/en-gb/company/siemens-software-for-startups/design-simulation-startups/); other Siemens products 75% off. Ask if Femap and flutter qualify |
| **Ansys** | Contact, printing distortion | [Startup programme](https://ansys.synopsys.com/startup-program/): private, under 10 years old, under $5M revenue, not a consultancy. Price on request |
| **MSC Nastran**, **Abaqus** | Industry reference; failure, adhesives and contact | Quote only; no startup offer found. MSC Nastran now belongs to Cadence **[S]** |

| Validation case | What it proves | Pass (suggested) |
|---|---|---|
| [NACA TN 2662](https://ntrs.nasa.gov/citations/19930083352) thin-web beams | Skins that buckle but still carry load, as most aircraft skins do | Stress within 10%; right failure mode |
| [NASA/TP-2012-217584](https://ntrs.nasa.gov/citations/20120011954) one-piece aluminum panel with T-stiffeners | **Closest public match to a printed stiffened panel.** NASA predicted failure at load factor 1.49 and measured 1.54 | Buckling load within 5%; failure within 10% |
| [NASA/TP-2011-217178](https://ntrs.nasa.gov/citations/20110016508) curved stiffeners, compression plus shear | Honest limits: after buckling, NASA's model matched well in some places and poorly in others | Strain before buckling within 10% |

**Routine checks on every model:** reactions equal applied loads; free model shows six zero-frequency modes; mass matches the weight sheet; halving the mesh changes key stress by under 5%; one hand calculation agrees within 10%. An agent can run these automatically. **Computer:** stick and coarse global models on a laptop (estimate: under about 200,000 unknowns). Joint contact and non-linear panels: rented Linux machine with 64-128 GB memory (estimate).
## 4. Hand calculations and references
A DER will expect to follow the load by hand. FE supports that story; it does not replace it.

| Reference | Use | Access |
|---|---|---|
| [NASA TM X-73305](https://ntrs.nasa.gov/citations/19760071125) *Astronautic Structures Manual* (first of three volumes) | General methods. **Best free start** | Free |
| NACA TN [3781](https://ntrs.nasa.gov/citations/19930084505), [3782](https://ntrs.nasa.gov/citations/19930084506), [3785](https://ntrs.nasa.gov/citations/19930084529) | Buckling of plates, stiffeners and panels | Free |
| [NASA SP-8007 Rev 2](https://ntrs.nasa.gov/citations/20205011530); [NASA RP-1228](https://ntrs.nasa.gov/citations/19900009424) | Buckling of cylinders, useful for round booms; bolts and fasteners | Free |
| [NASA CR-112235](https://ntrs.nasa.gov/citations/19740005082) (Hart-Smith) | Bonded double-lap joints | Free |
| Bruhn; Niu | The usual desk references† | Paid books. New Bruhn copies listed around $349-1,119 **[S]** |
| [AC 23-19A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23-19A.pdf) | FAA airframe guide. **Confirmed**, dated 30 April 2007 | Free |

**Buckling rule for us.** Allow thin skins to wrinkle only where tests show they recover and do not fatigue. Do not allow hull bottom, boom or spar-cap buckling below ultimate load (our proposal). Use linear buckling for screening, then non-linear analysis with a small built-in dent, then a panel test.
## 5. Joints between printed sections
Joints decide whether "many small printers" works. Every joint adds weight, inspection and crack starting points, and also gives cracks somewhere to stop.

**Recommendation: bolted primary joints. Add sealant or adhesive, but do not count it as strength.** Reasons:
- [AC 20-107B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-107B_with_change_1.pdf) says inspection that detects weak bonds has **not been reliably demonstrated at production scale**.
- If a failed bond would lose the aircraft, former 23.573(a)(5) requires one of three things: design features that stop the disbond, a limit-load proof test of *every* production joint, or proven inspection. It was written for composites; expect the same question for bonded metal.
- Bolts can be removed for inspection, but need sealing against salt water and isolation between unlike metals.

**Gap warning.** Printed sections rarely fit perfectly. An [FAA study of thick bonds](https://rosap.ntl.bts.gov/view/dot/94017/dot_94017_DS1.pdf) found strength falls as the glue line thickens. For one paste adhesive, going from about 0.013 to 0.12 inch cut average measured strength by about **31%** with thick aluminum pieces and **64%** with thin ones (our averages from its tables). The report blames peeling caused by the offset load. Machine the mating faces, and set a maximum gap on the drawing. **Fitting factor:** without a full test of the joint, former 23.625 and current [25.625](https://www.ecfr.gov/current/title-14/section-25.625) add at least 1.15 to fitting strength requirements.

| Joint check | Tool | Proof |
|---|---|---|
| Load shared between bolts | Hand calculation, then CalculiX with fastener springs | Strain-gauged multi-bolt specimen; each bolt within 15% |
| Bearing, tear-out, net section | Hand calculation | Joint tests in the printed metal, both directions |
| Bond shear and peel | Hart-Smith method; CalculiX | Thick-adherend shear (ASTM D5656), peel or wedge tests, hot-wet and salt-aged |
| Joint fatigue | Section 7 | At least three spectrum tests per joint type |
## 6. Material values for printed metal
**The number that goes in the stress report must come from our process, not a brochure.** The rule is in certification-path section 7. This section adds the test plan.

| Source | What it asks | Status |
|---|---|---|
| MMPDS Volume II, shown at a [2022 FAA-EASA workshop](https://www.faa.gov/sites/faa.gov/files/2022_FAA_EASA_AM_Workshop_Full_Proceedings.pdf) | **C-basis** (99% value): 100 tests, 10 powder heats, 20 lots, 5 machines, 20 builds; 299 tests if no statistical curve fits. **S-basis** (provisional): 30 tests, 3 heats, 3 lots, 3 machines, 3 builds | Slides, not the current handbook. Listed at about $699 **[S]** |
| [NASA-STD-6030](https://standards.nasa.gov/sites/default/files/standards/NASA/Baseline/0/2021-04-21_nasa-std-6030-approveddocx.pdf) | Mature data: at least 5 powder lots and 10 build and heat-treat lots. Each machine for the highest class: up to **51 test pieces** (our total of its Table 13) | Free; a NASA standard, not an FAA rule |
| [DOT/FAA/AR-03/19](https://rosap.ntl.bts.gov/view/dot/94432/dot_94432_DS1.pdf) for composites | Per property and condition: 5 batches × 11 = 55 tests (robust), or 3 × 6 = 18 (reduced) | Free. CMH-17 is the paid handbook; price not found |

**The hidden cost of many printers.** By the NASA count, ten printers need about 510 qualification pieces before the shared material programme starts (estimate: 10 × 51). Start with one alloy, one printer model and three machines. **Coupon types to start with:** tension in at least two build directions, compression, shear, bearing, fracture toughness, high-cycle fatigue (ASTM E466), low-cycle fatigue (E606) and crack growth (E647†), each with as-printed *and* machined surfaces, and a salt-water set. ISO/ASTM 52909 gives rules for naming print directions **[S]**.

**Validation case for our fatigue prediction:** the NIST and NASA [AM Bench 2025-03](https://ntrs.nasa.gov/citations/20250010298): printed titanium fatigue with X-ray scans of internal pores and [public data](https://data.nist.gov/od/id/mds2-3734). Those specimens were polished, so they do not cover rough printed surfaces. **Tools:** Python statistics on a laptop, plus an accredited test lab. An agent can calculate basis values; it cannot make too few tests acceptable.
## 7. Fatigue and damage tolerance
Two approaches exist. **Safe life:** retire the part before cracks are likely. **Damage tolerance:** assume a crack exists and inspect before it becomes dangerous. Use damage tolerance for wing, booms, tail and hull. Use safe life only where inspection is impractical.

**Scatter factor: why full-scale fatigue tests are long.** [AC 23-13A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23-13A.pdf) divides tested life by 4.96 for one aluminum test article, or 4.00 for two. Testing both wings together generally counts as two. Component spectrum tests need at least **three specimens per detail type** and 1.5 times the factor (5.55 for three). These numbers assume aluminum's spread in life. For another metal the AC's formula applies: if printed metal scatters 0.20 instead of 0.14, the single-article factor rises to about 9.8 (our calculation). **Reducing print variability is worth more than a stronger alloy.**

**How the aircraft is used matters.** The FAA's April 2026 [CL-415 usage report](https://rosap.ntl.bts.gov/view/dot/91143/dot_91143_DS1.pdf) covers about 4,700 flight hours of four amphibious water bombers. Missions with over 20 fills and drops were not unusual, and water-impact loads were significant. The sensors could not cleanly separate them from flight loads. *Our lesson:* fit strain gauges and a water-contact sensor to the first prototype and count every water landing. This is real spectrum data, but for a heavier aircraft doing a harsher job than ours.

| Tool | Licence and price | Use |
|---|---|---|
| **AFGROW** | [$1,730](https://afgrow.net/about/pricing.aspx) single user; $545 a year updates (its FAQ says $1,650). Windows | **Buy first.** Widely recognised†, affordable |
| **NASGRO** 11.2 | [$4,400 perpetual](https://swri.org/sites/default/files/2024-05/NASGROTerms.pdf), January 2024 terms. Windows | Second opinion; has a material database |
| [py-fatigue](https://owi-lab.github.io/py_fatigue/) 3.1.0 | Free download; licence not confirmed | Cycle counting, stress-life and simple crack growth. Good for agents |
| [easigrow](https://github.com/needsglasses/easigrow) | MIT | Fits crack models to test data. Last change 2019; learning only |

**Validation case:** [NASA TM-85787](https://ntrs.nasa.gov/citations/19840014911) compares predicted and measured surface-crack growth. NASA's own predicted lives were within about 30% of test. **Pass:** also within 30%. Do not claim better accuracy than NASA had. For crack stress formulas, check against [NASA TM-83200](https://ntrs.nasa.gov/citations/19810023035). **Computer:** Mac for free tools; a Windows machine for AFGROW and NASGRO.
## 8. Topology optimization: useful, with limits
It removes material where simple load cases say it is not needed. Risks for us:
- It is often run for stiffness, not fatigue. A [Politecnico di Torino study](https://iris.polito.it/bitstream/11583/2973267/1/Manuscript_post_print.pdf) found that including print defects significantly changed the best shape of an aerospace bracket.
- It forgets loads it was not given: handling, impact, ice, a failed neighbour. It also creates organic shapes that are hard to inspect.

**Rule:** use it for brackets, frames and fittings, not single-path wing or boom parts. Rebuild as clean geometry, recheck in a second solver, keep inspection access, then test. **Pass:** printed part fails within 10% of prediction, in the predicted place, over at least three samples (estimate).
## 9. Flutter
Flutter is vibration that feeds on airflow. It can destroy an aircraft in seconds. Current [23.2245](https://www.ecfr.gov/current/title-14/section-23.2245) requires freedom from it at all speeds within and sufficiently beyond the design envelope, in every configuration, and after critical failures.

**What guidance adds**
- [AC 23.629-1B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC23-629-1b.pdf) (2004): show freedom from flutter to **1.2 times dive speed**, commonly assuming 3% structural damping. Correct the model using ground vibration results. Flight flutter tests are needed as well.
- The cancelled 1985 version, [23.629-1A](https://rosap.ntl.bts.gov/view/dot/71218/dot_71218_DS1.pdf), named **"slender boom or twin-boom fuselages"** as special configurations needing analysis of critical parameters. The current version drops the list, but the warning still fits.
- [25.629](https://www.ecfr.gov/current/title-14/section-25.629) gives a useful failure list: engine-mount failure, feathered propeller, overspeed, ice and wrong fuel loading.

**Workflow**

| Stage | Tool | Output | Validation and pass |
|---|---|---|---|
| 1. Stick model | MYSTRAN or CalculiX | First 20-30 modes | [GARTEUR test structure](https://arxiv.org/pdf/1510.04632): measured 6.38, 16.10 and 33.13 Hz. First three within 5% after tuning |
| 2. Clean wing | [SDPM](https://gitlab.uliege.be/am-dept/sdpm) + [PyPK](https://gitlab.uliege.be/am-dept/pypk) | Damping against speed | [AGARD 445.6](https://ntrs.nasa.gov/citations/19880001820): speed within 10% at low Mach |
| 3. Wing with engine mass | Same | How mass position changes flutter | [NACA TR 966](https://ntrs.nasa.gov/citations/19930092029), a wing with an offset weight: within 10-15% |
| 4. Propeller whirl | Own script or specialist code | Safe engine-mount stiffness | [NASA TN D-1807](https://ntrs.nasa.gov/citations/19630009775): within 10% using its measured propeller data |
| 5. Whole aircraft | Specialist with Nastran or [ZAERO](https://www.siemens.com/en-gb/products/simcenter/mechanical-simulation/zona/) (quote only) | Certification analysis | Two methods within 10%, or the difference explained |
| 6. Corrected model | Ground test data | Final prediction | Main modes within 5%; shapes match at 0.9 or better on the usual scale (MAC) (estimate) |

**Cross-checks.** SHARPy suits very flexible slender aircraft. Use it as a cross-check of boom and wing bending, not the main evidence. DLR's [PanelAero](https://github.com/DLR-AE/PanelAero) is free and its authors report checks against MSC Nastran. It is a useful independent source of air forces. **We found no public twin-boom flutter test to validate against.** This is the main hole in the free chain. The answer is our own test: a scaled flexible boom-and-tail model, then the real aircraft.

**Cases to run every time the shape changes:** symmetric and antisymmetric; empty, full and half fuel; cargo in, out and shifted; ramp closed, open and removed; floats up and down if they retract; control cables tight and slack; one boom attachment weakened; one engine mount failed; propeller feathered.

**Ground vibration test (GVT).** Support the aircraft softly, shake it, measure frequency, shape and damping. AC 23.629-1B advises support frequencies below half the lowest flexible mode, for example on half-inflated tires. The free [pyOMA2](https://github.com/dagghe/pyOMA2) (MIT) can process the data.
- *Practice:* a [published low-cost recorder](https://arxiv.org/pdf/2601.07783) cost under €600 and was tested on a small drone. Good for learning, not for certification.
- *Real test:* hire a team with calibrated shakers and many sensors. No public price found; get quotes. **Computer:** Mac for stages 1-4; cloud or the specialist's machine for 5-6.
## 10. Hull slamming
| Level | Tool | Use | Check |
|---|---|---|---|
| 1 | Former 23.533 pressures | Sizes skins, stringers and frames | Hand calculation |
| 2 | [NACA TR 1103](https://ntrs.nasa.gov/citations/19930092141) and [TN 2583](https://ntrs.nasa.gov/citations/19930083405) methods in Python | Time history and pressure spread | JRS-1 and XJL-1 data (section 2.2): peak total load within 20% |
| 3 | OpenFOAM or DualSPHysics on a cloud machine | Steps, chines, waves | Same data, plus finer-mesh repeat |
| 4 | Pressure history applied to a CalculiX panel | Does the skin dent or crack? | Drop test of a real panel |
| 5 | Drop tests, tank model, then instrumented landings | Final evidence | Strain within 15% of prediction |

Use level 3 to *compare* hull shapes. Do not use it to lower rule loads until levels 4-5 agree. **Computer:** Mac for 1-2, cloud for 3.
## 11. Building-block test ladder
AC 20-107B describes this approach for composites; AIA recommends it for printed metal. Most tests sit at the bottom because they are cheap. Counts marked **E** are our estimates, to be agreed with the DER.

| Level | Test | Rough count | Basis |
|---|---|---|---|
| 1. Machine | Qualification pieces | Up to 51 per printer | NASA-STD-6030 Table 13 |
| 2. Coupon, early | Provisional values | 30 per property | MMPDS S-basis slide |
| 3. Coupon, mature | Certification values | 100 per property (299 worst case) | MMPDS C-basis slide |
| 4. Fatigue and cracks | Life curves, crack growth, salt | 60-150 total | **E** |
| 5. Element | Bolted, bonded, notched, thin wall, rough surface | 100-200 total | **E** |
| 6. Detail in fatigue | Boom root, wing joint, float fitting, frame splice | At least 3 each | AC 23-13A |
| 7. Panel | Compression, shear, hull-bottom drop | 3-5 each; 15-25 total | **E** |
| 8. Large section | Wing-boom joint; hull with step; ramp frame | 1-2 each | **E** |
| 9. Whole airframe, static | All critical limit cases, selected ultimate | 1 | **E**; former 23.305: hold ultimate 3 seconds |
| 10. Whole airframe, fatigue | Flight plus water spectrum, then leftover-strength test | 1 | AC 23-13A sets 4.0-4.96 lives for aluminum |
| 11. Flying aircraft | Vibration, stiffness, flutter, instrumented water landings | 1-2 aircraft | AC 23.629-1B |

**Order-of-magnitude total: 1,000-2,000 small specimens per alloy and process** (estimate), before large tests. Predict every result *in writing before the test*. A surprise means the method needs correcting, even if the part survived. **Conformity:** test articles count only if they match released drawings and the locked process. Arrange FAA-approved test plans, conformity inspection and witnessing in advance.
## 12. What the two reports should contain
| # | Stress report | Flutter report |
|---|---|---|
| 1 | Part, drawing revision, material, process specification and criticality | Configurations, speed-altitude envelope and margin required |
| 2 | Rules and accepted means of compliance | Stiffness and mass data, with sources and tolerances |
| 3 | Load cases, with links to the loads report revision | Mode shapes: predicted, measured and corrected |
| 4 | Load-path sketch and assumptions | Air-force method, mesh and Mach range |
| 5 | Material values, their basis (A, B, C, D or S), temperature and environment | Validation results, including misses |
| 6 | Model description, F3601 checks, solver version and file fingerprint | Damping and frequency plots for all cases |
| 7 | Hand calculations and margins for every failure mode, including joints and buckling | Propeller whirl, control balance, free play, ice and failure cases |
| 8 | Fatigue, crack growth, inspection interval and leftover strength | Sensitivity to fuel, cargo, ramp, boom stiffness and engine mounts |
| 9 | Test comparison, open items and limitations | Divergence and control reversal |
| 10 | Summary table of lowest margins; prepared, checked and approved signatures | Flight-test limits, step-by-step speed plan, stop rules, open items and signatures |
## 13. Who can do what
| AI agents plus free tools | Commercial software | Qualified person or test rig |
|---|---|---|
| Load scripts and thousands of cases | Second-solver check in Nastran | Choosing and approving critical load cases |
| Model building, unit and balance checks | Certification flutter analysis | Judging whether the model represents the aircraft |
| Hand-calculation drafts and margin tables | AFGROW or NASGRO crack growth | Signing or approving data (DER within limits) |
| Early flutter trends and layout choices | Vibration-test control and model correction | Vibration, static, fatigue, drop and flight flutter tests |
| Test plans, statistics, traceability | Adhesive failure and complex contact, if needed | Material programme, inspection reliability, conformity |

**Agents must never** invent material data, hide a failed check, or count agreement between two scripts they wrote as independent proof.
## 14. Main problems and solutions
| Problem | Solution |
|---|---|
| No experience base for printed primary structure | Agree the test ladder early. Keep a conventional option for spars, boom roots and hull bottom |
| Each printer adds qualification cost | One alloy, one printer model, three machines; add more only after they match |
| Joints leak, corrode and crack | Bolt plus sealant, machined faces, removable inspection covers, salt-aged joint tests |
| Weak glue bonds cannot be seen | Never rely on glue alone for a critical joint; add bolts or crack stoppers |
| Twin-boom flutter has no public benchmark | Validate parts (AGARD, TR 966, TN D-1807), then test our own scaled boom-and-tail model |
| Local water pressure exceeds averages | Design skins for local pressure and frames for average; drop-test panels |
| Fatigue spread multiplies test life | Control the process, machine critical surfaces, use several load paths |
| Free solver not known to the DER | Keep a validation file; repeat critical cases in Nastran |
| Every resize breaks old evidence | Re-run all load, flutter and margin checks automatically; freeze shape before large tests |
## 15. First four weeks
| Week | Do | Finished when |
|---|---|---|
| **1. Loads** | Code former 23.333-23.341 and 23.521-23.537. Make a first weight sheet. Contact list of three structures DERs and two flutter specialists for the user to approach | Table of cases; hand-checked formulas; JRS-1 comparison plotted |
| **2. Trust the solvers** | Run a beam, one TN 2662 beam and the NASA T-stiffened panel in CalculiX and MYSTRAN | Pass or fail recorded for each, misses explained |
| **3. First airframe model** | Stick model from the sizing tool. Apply the ten worst loads. Compare two boom depths and two tail layouts | Forces balance; first modes listed; lowest-stiffness item named |
| **4. Flutter and test plan** | Run AGARD 445.6 and TR 966, then the stick model as a trend only. Draft a first coupon and joint plan with lab quotes requested by the user | Validation plots; one-page layout advice; 30-piece starter test plan |

**First money to spend:** a few hours of DER review of the plan, ASTM F3601, F3116 and F3331, then AFGROW. Delay large commercial solver licences until the DER or flutter specialist says which one they will accept.

**Not confirmed:** current text of the paid ASTM standards, MMPDS and CMH-17; prices for ZAERO, MSC Nastran, Abaqus, Ansys, FAR 23 LOADS and vibration testing; whether SDPM builds on a baseline laptop; any public twin-boom flutter data.
