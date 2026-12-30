# Engineering tools for a real, certifiable Sea Duck

*Research report. Last edited 2026-12-29 14:53 CST. Later corrections are in [decisions](../decisions.md).*

Checked 29 December 2026. Aircraft assumed: twin-engine, twin-boom amphibious cargo flying boat, about 5–17 tonnes, made of 3D-printed aviation-grade parts from resizable models. AI coding agents drive the tools through scripts.

**The short version**

1. Free tools are good enough to design, size and compare shapes. Eight of them make a sensible start (section 2).
2. Free tools are weak for two things that can kill people on this aircraft: **flutter** (wings, booms or tail shaking themselves apart) and **hull slamming** (water hitting the hull). See section 5.
3. No software certifies an aircraft. The regulator accepts evidence: calculations *backed by tests*. A tool earns trust by matching a published experiment first.
4. A baseline laptop (8 GB of memory, 12 GB of free disk) should run the whole starter stack (one item, SDPM, still needs its Mac build confirmed). Serious water, airflow, printing and optimization runs need a rented Linux machine.

## 1. How to read the tables

**Runs on a baseline laptop?** This is a judgement from download sizes and the kind of calculation. Nothing was installed or timed.
- **Yes**: comfortable on a laptop with 8 GB.
- **Small**: works for small or coarse cases only.
- **Cloud**: use a larger or rented Linux machine. **Windows**: needs a Windows machine.

**Agent use**: *High* = text files, Python or command line. *Medium* = scriptable with gaps. *Low* = mostly mouse-driven.

**†** = general knowledge, not confirmed on a page opened for this review. Trust ratings and "main limit" entries without a source number are engineering judgement. Numbers in [brackets] point to the source list.

**Weight matters for the rules.** US Part 23 (the lighter rulebook) stops at 19,000 lb (8,618 kg) and 19 passengers [1]. Our 5–17 tonne range crosses that line. Above it, Part 25 (airliner rules) normally applies, and the evidence expected from every tool below rises.

## 2. Recommended starter stack, in install order

Do not start using a tool for design until its test case passes. "Pass" levels are suggested targets, not regulatory limits.

| # | Install | Why now | Prove it with this public case | Pass |
|---|---|---|---|---|
| 1 | **Git LFS + StrictDoc** | Every requirement, model and result needs a traceable home before work starts | *No experiment exists for this kind of tool.* Do a trace drill: enter the hull load rule 14 CFR 25.527 [2] as a requirement, link it to a calculation and a test, then change it | Every affected item is flagged; a fresh clone rebuilds the result |
| 2 | **ESP 1.30** (includes AVL and XFOIL) | The master resizable model, plus two trusted aerodynamics codes in one Mac download [3][4] | Geometry: build the AGARD 445.6 wing from NASA TM-100492 [5]. XFOIL: NACA 0012 wind-tunnel data, NASA TM-4074 [6]. AVL: tapered-wing data, NACA TN 1677 [7] | Dimensions match exactly; lift slope within about 5%; drag within about 10% before stall |
| 3 | **AeroSandbox + NeuralFoil** | Fast whole-aircraft trade studies in Python | Same wings as AVL [7], then propellers against full-scale tests in NACA TR 640 [8] | Agrees with AVL and with the test |
| 4 | **OpenPlaning** (Savitsky method) | First answers on water drag, trim angle and porpoising (bouncing on the water) | Planing tests of V-shaped hulls with 20° and 40° deadrise, [NACA TN 2876](https://ntrs.nasa.gov/citations/19930083757) (corrected: TN 3939 [9] covers trim angles outside this method's limits) | Lift and center of pressure within about 10–15%; check drag and free trim against the planing-hull tests in [18] |
| 5 | **CalculiX + Gmsh** | Stress, buckling and vibration of parts | Start with a textbook beam, then NACA TN 2662: measured stresses and failures of thin-web aircraft beams [10] | Stress within about 10%; correct failure mode |
| 6 | **JSBSim** | Flight behaviour; the base for autopilot work | First NASA's simulator check-cases, TM-2015-218675 [11] (simulator against simulator). A clean-aircraft flight record is still needed (corrected: NASA CR-2000-210561 [12] is a tail-icing study) | Matches check-cases closely; right shape and timing against flight |
| 7 | **OpenMDAO** (add Aviary later) | Connects the tools so a resize updates everything | *No direct experiment: it is a connector.* Rebuild `tools/sizing/sea_duck_sizing.py` in it, then predict a real aircraft that was left out of the fit | Same answer as the script; derivative check passes |
| 8 | **PyPK + SDPM** (flutter, learning only) | Twin booms make flutter a layout decision, so learn it early | AGARD 445.6 flutter test [5], then the Van Zyl T-tail. SDPM's repository contains model files for both [13] | Flutter speed within about 10% at the lower Mach numbers |

**Fitting it on a small Mac**
- Known downloads: ESP 528 MB [4]; optional extras FreeCAD 606 MB [14] and native OpenFOAM 265 MB [15]. Unpacked sizes were not measured. Plan on 4–6 GB for the stack.
- Keep at least 5 GB of disk free: with 8 GB of memory, macOS uses the disk as overflow. An external SSD for results is the cheapest useful upgrade.
- Skip Docker on this machine. It is not installed, and it takes disk and memory the solvers need. Use it in the cloud.
- Run one solver at a time, and keep stress models modest (roughly under 200,000 unknowns as a first guess).
- Install notes: ESP must be fetched from the command line, not a browser, and some of its add-ons need Rosetta 2 and XQuartz [4]. CalculiX 2.24 has a native Apple Silicon build on conda-forge [16]. SDPM contains C++ and must be compiled [13]; its Mac build is **not confirmed**.
- Pin every version. AeroSandbox published four releases in the four days before this check [17].

**Next, on a rented Linux machine:** OpenFOAM for hull water flow, tested against the Generic Prismatic Planing Hull; a Virginia Tech thesis compares OpenFOAM with new experiments at seven speeds [18].

## 3. One master model that resizes, including the inside structure

**Recommendation: ESP as the master model, build123d for individual printed parts, FreeCAD as a free viewer and drawing tool.** Move to CATIA or NX when a certification partner joins.

| Rank | Tool | How well does a resize reach the ribs, frames and skins? |
|---|---|---|
| 1 | **ESP** | Best free fit. One text script makes the outer shape, internal structure and simplified analysis versions together. A published example cuts a "waffle" of ribs and spars to the outer shape, so they follow it [19]. It feeds AVL, Nastran-type codes and SU2. Learning curve is steep. |
| 2 | **OpenVSP** | Easiest start. Ribs, spars and skins can be attached to a wing or body and meshed, also by script [20]. Good for structural *estimates*, not for printable detailed parts. |
| 3 | **build123d / CadQuery** | The model *is* a Python program, so anything can follow a resize if you code it. No aircraft features: you write the rib and frame logic yourself. |
| 4 | **FreeCAD** | Spreadsheet-driven models work, but large resizes can break references between features†. |
| 5 | **TiGL (CPACS format)** | Built for aircraft shapes and structure exchange. Useful for sharing with research groups; less useful for manufacturing detail. |
| Pro | **CATIA, NX** | Industry standard for exactly this ("skeleton" models driving thousands of parts)†. |
| Pro | **Onshape** | Runs in a browser, so the computer's memory matters less. Has a documented programming interface [21]. |

**A warning about "dynamically resize".** Geometry scales; strength does not. If every dimension doubles, weight rises about 8 times but the metal carrying it only 4 times, so stress doubles. Loads, flutter speed and water behaviour change too. The master model must therefore hold *rules* ("choose skin thickness from this load") rather than fixed thicknesses, and every resize must re-run the analyses. A donor aircraft's certification does not carry over to a resized copy.

## 4. Tool catalogue

### 4.1 Shape and parts (CAD)

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **ESP / CAPS** | What is the whole aircraft's shape and structure at this size? | LGPL 2.1 [3] | 1.30, Nov 2026; yes [4] | Yes, native [4] | High: text scripts, Python | Used in published aerospace research [19] | Steep learning; small community |
| **FreeCAD** | Does the part fit? What does it weigh? | LGPL 2.1 | 26.3, 3 Dec 2026; yes [14] | Yes, native; Small for big assemblies | High: Python | Broad hobby and small-firm use; no aviation pedigree | Big assemblies; not a certified data system |
| **build123d** | Can code generate this part at any size? | Apache 2.0 | 0.15.0, 18 Dec 2026; yes [22] | Yes, native | High: Python | Uses the same Open Cascade kernel as FreeCAD [22] | Still version 0.x; interface changes |
| **CadQuery** | Same as build123d | Apache 2.0 | 2.8.0, Jun 2026; yes [23] | Yes, native | High: Python | Same kernel; longer history | Pick one of the two, not both |
| **OpenVSP** | What does this layout look like; what are its areas and volumes? | NASA Open Source 1.3 | 3.57.1, 24 Nov 2026; yes [24] | Yes, native ARM download [24] | High: Python, command line | NASA origin; very widely used | Concept shapes, not manufacturing parts |
| **TiGL** | Can we exchange the aircraft with others in one format? | Apache 2.0 | 3.5.0, Sep 2026; yes [25] | Mac build not confirmed | High | From DLR, the German aerospace centre | Few users outside research |
| **Onshape** (commercial) | Team CAD with built-in version control | Subscription | Cloud; continuous | Yes, browser | High: web API [21] | Commercial product | Data in vendor's cloud; check export-control rules |
| **CATIA, NX** (commercial) | Production definition of the aircraft | High-cost licence† | Current | Windows. Siemens retired NX on Mac [26]; CATIA Windows-only per search results only | Medium | What certified aircraft programmes use† | Cost; training |

### 4.2 Quick aerodynamics

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **AVL** | Is it stable? How big must the tails be? | GPL | 3.52; author still updates [27] | Yes: ARM build is 3.40b [27]; also inside ESP | High: text input | Decades of use | No stall, no thick-body or water effects |
| **XFOIL** | How does this wing section perform? | GPL | 6.99 (6.996 also posted); finished, rarely changed [28] | Yes, inside ESP [4] | Medium: can crash or hang | The low-speed reference | Single sections; optimistic near stall |
| **AeroSandbox** | Which overall design is best? | MIT | 4.6.2, 29 Dec 2026; very active [17] | Yes | High: Python | Good for trade studies; check against AVL | Mostly one lead author; changes fast |
| **NeuralFoil** | XFOIL-type answers, instantly, without crashes | MIT | 0.4.9, 28 Dec 2026; yes | Yes | High | Learned from XFOIL†, so shares its bias | Not independent proof of XFOIL |
| **VSPAERO** (in OpenVSP) | How do propeller wash and the full shape change lift? | As OpenVSP | As OpenVSP | Yes; Small for fine meshes | High | A 2024 paper checks it against wind-tunnel data and finds limits [29] | Sensitive to setup; weak on separated flow |
| **XFLR5** | Same as AVL, with a friendly screen | GPL 3 | Marked "Abandoned" on its project page [30] | Not checked | Low | Popular with model builders | Use flow5 instead |
| **flow5** (successor) | As XFLR5, plus better panel methods | GPL 3 | 7.59, 27 Dec 2026; yes [31] | Mac build not confirmed | Medium: has an API | Newer, less published checking | Overlaps AVL + AeroSandbox |

### 4.3 Detailed airflow and water

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **OpenFOAM** (air) | What does airflow do where simple methods fail (stall, hull step, booms)? | GPL 3† | Two editions: v14, Jul 2026 [32]; v2612, Dec 2026 [33] | Small: community native app, macOS 15+ [15]. Cloud for real work | High: text files | Very widely validated, case by case | Easy to get a wrong answer that looks right |
| **OpenFOAM** (air + water) | Hull drag, trim and spray at planing speed | as above | as above | Cloud | High | Checked against planing-hull tests [18] | False air layers under the hull are a known trap†; slow |
| **SU2** | Airflow, shape optimization, flutter coupling | LGPL 2.1 [34] | 8.6.0, 30 Oct 2026; yes [34] | Small: the Mac download is an Intel build, needs Rosetta (binary inspected) | High: text and Python | Public checking collection [35] | Not the tool for planing water |
| **DualSPHysics** | Violent splashes and impacts | LGPL 2.1 | 6.0, 15 Dec 2026; yes [36] | Cloud with NVIDIA graphics card; no Mac build confirmed | High: XML files | Strong in coastal engineering | Peak pressures are noisy; thin spray needs huge models |
| **OpenPlaning** | Planing drag, trim, porpoising | MIT | 0.4.9, Sep 2026; yes [37] | Yes | High: Python | Uses Savitsky's published test-based formulas [37] | Constant V-shape, boat-style hulls: no step, no wing lift, no "hump" speed |
| **Rule formulas** (14 CFR 25.521–25.537) | What water loads must the hull survive? | Public law | Current | Yes: a short script | High | Regulatory starting point [2][38] | Conservative and simple; no flexibility |
| **NACA towing-tank reports** | How do real flying-boat hulls behave? | Public | Historic | Yes: data | Medium: scanned pages | Real flying-boat tests, e.g. TN 1648 [39] | Old shapes; must be digitized |

### 4.4 Structures

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **CalculiX** | Will this part break, buckle or bend too far? | GPL 2 | 2.24, Nov 2026; yes [40] | Yes to Small, native [16] | High: Abaqus-style text | Long record; wide use | Less suited to whole-aircraft shell models |
| **MYSTRAN** | Whole-airframe loads, vibration modes, buckling | MIT | 20.0.0, Dec 2026; very active [41] | Yes to Small: conda ARM build is older (16.0.0); newest must be compiled | High: Nastran text | Own validation repository; "large validation effort is underway" [41] | Linear only; no flutter solution in its feature list |
| **Code_Aster** | Advanced cases: contact, fatigue, dynamics | GPL† | 18.2.2, Dec 2026; yes [42] | Cloud: Linux and Windows builds only | High: Python-like | 4,600 test cases [43]; made by the French utility EDF | Hard to learn; much documentation in French |
| **pyNastran** | Lets agents read and write Nastran files | BSD† | 1.4.1 stable (2024); 1.5 in testing [44] | Yes | High | Widely used helper | Not a solver |
| **MSC / Simcenter Nastran** (commercial) | The same, in the form regulators know | Commercial | Current | Cloud or Windows† | High | Industry standard for 50+ years, per vendor [45] | Cost |

### 4.5 Flutter

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **SDPM** | Unsteady air forces on moving wings and tails | Apache 2.0 | 1.4.0, Dec 2026; yes [13] | Likely, not confirmed | High: Python, OpenMDAO link | Ships AGARD and T-tail cases [13] | Isolated or multiple wings; subsonic; small team |
| **PyPK** | At what speed does flutter start? | Apache 2.0 | 1.2.0, late 2026; yes [46] | Yes, pure Python | High | Has an AGARD test case [46] | Needs vibration modes and air forces from other tools |
| **SDPMflut** | Flutter of complete aircraft | Called open source; licence not confirmed | Announced 2026 [47] | Not confirmed | High: Python | Authors report many experimental checks, including a T-tail [47] | Very new; no public repository found |
| **SHARPy** | Behaviour of very flexible, slender aircraft | BSD 3 | 2.4, Mar 2025; still developed [48] | Yes to Small: Apple M2 listed as tested [48] | High: Python | Peer-reviewed | Beam-type structures only |
| **ASWING** | Loads, control and flutter of flexible aircraft, including propeller whirl flutter [49] | **Commercial use needs a licence from MIT** [49] | 5.9x series†; version not confirmed | Not confirmed | Medium | Highly respected | Beam-type only; licence |
| **MYSTRAN + SU2** | Flutter with detailed airflow | Free | See above | Cloud | Medium | Framework checked on AGARD 445.6 [50] | Research code; must be assembled |
| **Simcenter Zona (ZAERO), Nastran aeroelastic** (commercial) | Flutter evidence for certification | Commercial | Current [51][45] | Cloud or Windows† | Medium | What professionals use | Cost; needs a specialist |

### 4.6 Whole-aircraft sizing and missions

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **OpenMDAO** | If I change one thing, what else changes? | Apache 2.0 | 3.46.0, Dec 2026; yes [52] | Yes | High: Python | NASA-developed; mature | A framework: garbage in, garbage out |
| **Aviary** | Fuel, weight and range for a full mission | Apache 2.0 | 1.0.2, Aug 2026; yes [53] | Yes | High: Python | Built on NASA's older FLOPS and GASP codes [53]; has a turboprop example [54] | No seaplane hull, water takeoff or twin-boom weights† |
| **OpenAeroStruct** | Best wing shape and thickness together | Apache 2.0 | 2.12.2, Dec 2026; yes [55] | Yes | High: Python | Published academic tool | Simple physics; wings only |
| **SUAVE** | Same as Aviary | LGPL 2.1 | 2.5.2, Mar 2022; **dormant** since Feb 2024 [56] | Not recommended | High | Well cited | Use its successor |
| **RCAIDE** (successor) | Missions with unusual or hybrid propulsion | **AGPL 3** | 2.5.1, Dec 2026; yes [57] | Yes | High: Python | University of Illinois; growing | AGPL can oblige you to share linked code: take advice first |

### 4.7 Flight dynamics and autopilot

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **JSBSim** | How does it fly, trim and respond? | LGPL 2.1 | 1.3.3, Oct 2026; yes [58] | Yes, native | High: Python and XML | One of seven simulators compared by NASA in 2015 [58][11] | Only as good as the data; ships basic [hull](https://raw.githubusercontent.com/JSBSim-Team/jsbsim/master/systems/hydrodynamics.xml) and [planing](https://raw.githubusercontent.com/JSBSim-Team/jsbsim/master/systems/hydrodynamic-planing.xml) models for flat water; waves, spray and our own hull data must be added |
| **PX4** | Autopilot for a scale model | BSD 3 | 1.18.0, Nov 2026; yes [59] | Yes to Small | High | Very widely flown on drones | Not certified for crewed aircraft |
| **ArduPilot** | Same; also supports boats and planes | GPL 3 | Active; 2026 releases [60] | Yes to Small | High | Same | Same; GPL sharing duties |

Certified flight software follows DO-178C and its electronics DO-254†. An AI-controlled takeoff or landing system has no settled path to approval today†, so treat PX4 and ArduPilot as research tools for models.

### 4.8 Engines and propellers

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **pyCycle** | How would a new or changed turbine perform? | Apache 2.0† | 4.4.1, Dec 2026; yes [61] | Yes | High: Python | Modelled on NASA's NPSS [61] | Authors say documentation is "nearly non-existent" [61] |
| **CCBlade.jl** | Propeller thrust and efficiency | Not confirmed | 1.0.0, Jun 2025; yes [62] | Yes | High: Julia | Standard blade-element method | Single propeller, no wing |
| **OpenProp** | *Marine* propellers and turbines | Free | 3.3.4; development ran to 2019 [63] | Needs MATLAB (paid) | Medium | Academic | Wrong tool for aircraft propellers |

Buy a certified engine and propeller. The maker's performance data beats any model here. Design a new engine only as a separate project.

### 4.9 Systems and electronics

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **OpenModelica** | Do fuel, hydraulic, electrical and gear systems work together? | Own open licence† | 1.28.0, 24 Dec 2026; yes [64] | Yes: conda ARM build [16]; Mac app is unsigned [65] | High: text and command line | Academic and industrial users | Some commercial libraries unavailable |
| **KiCad** | Circuit boards | GPL 3 | 10.0.9, Dec 2026; yes [66] | Yes, native | High: command line [67] | Professional use | Design tool only; no aviation evidence |
| **ngspice** | Does this circuit behave? | Mixed open licences | 47, Aug 2026; yes [68] | Yes, native | High: text | Standard circuit methods | Needs good part models |

### 4.10 Requirements and file control

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **StrictDoc** (recommended) | Which test proves which requirement? | Apache 2.0 | 0.33.1, Dec 2026; very active [69] | Yes | High: text, Python | Documents its own requirements with itself [69] | Still 0.x; no approval workflow |
| **Doorstop** | Same, simpler | LGPL 3 | 3.2, Jul 2026; yes [70] | Yes | High: one text file per item | Older, stable | Fewer reports |
| **Git LFS** | Where do large CAD files live? | MIT | 3.8.1, Oct 2026; yes [71] | Yes, native | High | Standard; GitHub blocks files over 100 MiB without it [72] | Cannot merge CAD files: use file locking |

**Working rule:** store the *script* that makes the shape in normal git, and only released STEP files and test data in LFS. Never store files that can be regenerated. A certification project will later need a formal product-data system (such as Teamcenter, Windchill or ENOVIA†) with controlled approvals.

### 4.11 Printed parts: shape optimization and lattices

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **beso** (uses CalculiX) | Where can material be removed from this bracket? | LGPL 3 | No formal releases; last change Apr 2025 [73] | Small | High: Python | Worked examples include an aircraft bearing bracket [73] | Slow maintenance; rough surfaces to rebuild |
| **TopOpt.jl** | Same, including truss-like structures | Not confirmed | 0.18.7, Dec 2026; very active [74] | Small | High: Julia | Academic | You build the workflow |
| **FEniTop** | Same, larger 3D problems | GPL 3 | No releases; last change Nov 2024 [75] | Cloud: authors recommend Docker | High: Python | Academic | Apparently paused |
| **PicoGK** | Generate lattices and organic shapes by code | Apache 2.0 | 2.4.1, Dec 2026; yes [76] | Small: Apple Silicon library included (package inspected) | High: C# | Maker uses it for printed rocket engines [76] | Geometry only: no strength calculation |
| **nTop** (commercial) | Same, industrial grade | Commercial | Current [77] | Windows; Linux command-line version. **64 GB memory minimum** [77] | High: command line | Aerospace customers | Cost; cannot run here |
| **Simcenter Inspire / OptiStruct** (commercial, formerly Altair) | Optimized, printable, checkable parts | Commercial | Current [78] | Windows or cloud† | Medium | Long industrial record† | Cost |

There is no public experiment for "optimization" itself. Rebuild the optimized part as clean geometry, re-check it in CalculiX with a finer mesh, then print and break it. Lattices are hard to inspect inside and have huge rough surface area where cracks can start, so keep them out of critical structure at first.

### 4.12 Printed parts: distortion and residual stress

| Tool | Question it answers | Licence | Latest; maintained? | 8 GB laptop | Agent use | Trust | Main limit |
|---|---|---|---|---|---|---|---|
| **CalculiX, "inherent strain" method** | Roughly how will this part warp? | GPL 2 | As CalculiX | Small | High, but we write it | Method is common†; AscentAM (TU Munich) is a CalculiX-based example, seen in search results only | Must be calibrated for each printer and metal |
| **MOOSE** | Heat and stress during printing | LGPL 2.1 | Sep 2026 release; yes [79] | Cloud | High: text | Idaho National Laboratory | Expert tool |
| **AdditiveFOAM** | How does the melt pool heat and freeze? | GPL 3† | 2.0.0, Aug 2026; yes [80] | Cloud; needs OpenFOAM 14 | High | Oak Ridge National Laboratory; peer-reviewed | Melt scale only: does not predict part warping |
| **ExaCA** | What metal grain structure results? | MIT | 2.1.0, Oct 2025; yes [81] | Cloud | High | US national laboratory | Research; not strength |
| **Ansys Additive Suite** (commercial) | Warping, stress, failed builds, compensated shape | Commercial | Current [82] | Windows or cloud† | Medium | Industrial use | Cost |
| **Simufact Additive** (commercial) | Same, including heat treatment | Commercial | Vendor page blocked; seen in search results only | Windows or cloud† | Medium | Industrial use | Cost |

**Validation case:** NIST AMB2018-01, a printed metal bridge with 12 legs. NIST measured residual stress and how the part bent when cut free [83].

**Printing and certification.** FAA advice for metal powder-bed printing, AC 33.15-3, covers *engine* parts [84]; no equivalent FAA circular for airframe structure was found. Europe's CM-S-008 Issue 04 (September 2025) covers additive manufacturing more broadly, including airframe rules [85]. Simulation will not replace the main cost: printing and breaking many samples to prove strength and fatigue life for each metal, machine and setting. Future factories may print faster, but they do not remove that step.

## 5. Where free tools are weak, and what professionals do

### Flutter: the largest gap
- **Why us:** twin booms joined by a tail, heavy engines and propellers on the wing, and floats or fuel far outboard create many ways to vibrate together.
- **What the rule asks (Part 25):** freedom from flutter with a 15% speed margin beyond dive speed, including propeller whirl modes and failure cases. Proof is by analysis, wind-tunnel, ground-vibration and flight tests as found necessary [86]. Part 23 also requires freedom from flutter, including after critical failures [87].
- **Free tools:** they can rank layouts and find obvious danger. None found here has a certification record, and most are checked on single wings, not complete twin-boom aircraft.
- **Professionals use:** Nastran aeroelastic solutions or Simcenter Zona (ZAERO), a model corrected to match a ground vibration test, and a stepwise flight-flutter test, led by a flutter specialist. **Hire one before the layout is frozen.**

### Hull slamming: the second gap
- **Why it is hard:** pressure peaks are tiny, moving and last milliseconds. The bottom flexes, and trapped air changes the answer.
- **Free tools:** OpenFOAM and DualSPHysics can study impacts, but results depend on mesh and settings. OpenPlaning gives steady planing, not bottom pressures for design.
- **Start with the rule formulas.** 14 CFR 25.527 gives the hull load factor from stall speed, hull V-angle and weight, with a minimum step load factor of 2.33 [2]. 14 CFR 25.533 gives bottom pressures [88]. 14 CFR 25.521 allows a "more rational analysis" instead [38], which then has to be justified. NACA impact tests of a 22.5° V-bottom float give public data to check against [89].
- **Professionals use:** those formulas, scale-model towing-tank and drop tests, plus LS-DYNA or similar for impact. NASA used LS-DYNA for an FAA-sponsored airliner ditching study; its aircraft model had been checked against a crash test onto *soil*, not water [90]. Even the professional tools need tests.

### Other gaps
| Area | Free tools are fine for | Professionals add |
|---|---|---|
| Strength | Sizing, comparing, finding hot spots | Nastran models, approved material data, full-scale static and fatigue tests |
| Water handling, spray into propellers | First drag and trim | Towing tank, powered scale model, STAR-CCM+ type water simulation |
| Stall and icing | Clean cruise | Wind tunnel, icing tunnel, flight test |
| Flight software | Simulation, scale models | DO-178C process and qualified tools† |
| Records | Early traceability | Controlled product-data system with approvals |

EASA has published a *proposed* memo (CM-S-014, 2020) on using simulation for large-aircraft structures. It appeared in search results; a final version could not be confirmed.

## 6. What needs what machine

| Baseline laptop | Rented Linux (start at 32–64 GB memory, many cores) | Windows or vendor licence |
|---|---|---|
| ESP, AVL, XFOIL, OpenVSP, AeroSandbox, OpenPlaning, JSBSim, OpenMDAO, Aviary, PyPK, StrictDoc, Git LFS, KiCad, ngspice, build123d; *small* CalculiX, MYSTRAN, beso and PicoGK jobs | OpenFOAM hull runs, SU2 3D, DualSPHysics (with NVIDIA card), Code_Aster, MOOSE, AdditiveFOAM, FEniTop, large optimization | CATIA, NX, nTop desktop, vendor printing-simulation suites |

Agents should write and test a coarse case on a laptop, then send the same text files to the cloud.

## 7. Not confirmed
- No tool was installed or run. Mac fit, memory limits and total disk use are estimates.
- Mac builds of SDPM, SDPMflut, flow5, TiGL and DualSPHysics. SDPMflut's licence and download location.
- NACA TN 1677, TN 3939 and TR 640 were confirmed from NASA catalogue records or abstracts; the full text was not read, so check that each has the tables you need.
- Whether CATIA is Windows-only; commercial prices; every item marked †.
- The exact accuracy each tool should reach. The pass levels in section 2 are proposals for an engineer to approve.

## 8. Sources opened
Versions and dates without a number come from each project's GitHub release feed, PyPI or Homebrew record, read on 29 December 2026.

- **[1]** https://www.law.cornell.edu/cfr/text/14/23.2005 · **[2]** https://www.law.cornell.edu/cfr/text/14/25.527 · **[3]** https://acdl.mit.edu/ESP/ (with LICENSE.txt and ESPreadme.txt)
- **[4]** https://acdl.mit.edu/ESP/PreBuilts/ (with macREADME.txt) · **[5]** https://ntrs.nasa.gov/citations/19880001820 · **[6]** https://ntrs.nasa.gov/citations/19880019495
- **[7]** https://ntrs.nasa.gov/citations/19930082315 · **[8]** https://ntrs.nasa.gov/citations/19930091715 (catalogue search result) · **[9]** https://ntrs.nasa.gov/citations/19930084991 (catalogue search result)
- **[10]** https://ntrs.nasa.gov/citations/19930083352 · **[11]** https://ntrs.nasa.gov/citations/20150001263 (catalogue search result) · **[12]** https://ntrs.nasa.gov/citations/20010020314
- **[13]** https://gitlab.uliege.be/am-dept/sdpm and manual: https://orbi.uliege.be/bitstream/2268/324280/1/qrg_sdpm_140_202612.pdf · **[14]** https://github.com/FreeCAD/FreeCAD/releases · **[15]** https://github.com/gerlero/openfoam-app
- **[16]** https://api.anaconda.org/package/conda-forge/calculix (also /mystran, /openmodelica, /code-aster) · **[17]** https://github.com/peterdsharpe/AeroSandbox/releases · **[18]** https://vtechworks.lib.vt.edu/items/17abbceb-11b9-4fc5-854c-faa3fc65b4e9
- **[19]** https://acdl.mit.edu/ESP/Publications/AIAApaper2016-4007.pdf · **[20]** https://openvsp.org/wiki/doku.php?id=feamesh · **[21]** https://onshape-public.github.io/docs/
- **[22]** https://build123d.readthedocs.io/en/latest/ and https://github.com/gumyr/build123d/releases · **[23]** https://github.com/CadQuery/cadquery/releases · **[24]** https://openvsp.org/download.php
- **[25]** https://github.com/DLR-SC/tigl/releases · **[26]** https://support.sw.siemens.com/en-US/okba/PL8002208/NX-Retirement-from-Mac-OS/index.html (title only) · **[27]** https://web.mit.edu/drela/Public/web/avl/
- **[28]** https://web.mit.edu/drela/Public/web/xfoil/ · **[29]** https://www.scipedia.com/public/Rosas-Cordova_et_al_2024a (abstract) · **[30]** https://sourceforge.net/projects/xflr5/
- **[31]** https://github.com/techwinder/flow5 · **[32]** https://openfoam.org/version/14/ · **[33]** https://www.openfoam.com/current-release
- **[34]** https://su2code.github.io/download.html and https://github.com/su2code/SU2/releases · **[35]** https://su2code.github.io/vandv/home/ · **[36]** https://github.com/DualSPHysics/DualSPHysics and https://dual.sphysics.org/downloads/
- **[37]** https://openplaning.readthedocs.io/en/latest/readme.html · **[38]** https://www.law.cornell.edu/cfr/text/14/25.521 · **[39]** https://ntrs.nasa.gov/citations/19930082265
- **[40]** https://www.calculix.de/ and https://github.com/Dhondtguido/CalculiX · **[41]** https://github.com/MYSTRANsolver/MYSTRAN · **[42]** https://gitlab.com/codeaster/src
- **[43]** https://code-aster.org/ · **[44]** https://github.com/SteveDoyle2/pyNastran/releases · **[45]** https://www.siemens.com/en-us/products/simcenter/mechanical-simulation/nastran/
- **[46]** https://gitlab.uliege.be/am-dept/pypk and https://orbi.uliege.be/handle/2268/324281 · **[47]** https://ifasd2026.dglr.de/fileadmin/dglr_cfp/67/IFASD2026_0148_abstr.pdf and https://aeroconsult.gr/sdpmflut-software/ · **[48]** https://github.com/ImperialCollegeLondon/sharpy and https://ic-sharpy.readthedocs.io/en/latest/content/installation.html
- **[49]** https://web.mit.edu/drela/Public/web/aswing/ · **[50]** https://par.nsf.gov/servlets/purl/10273619 · **[51]** https://www.siemens.com/en-gb/products/simcenter/mechanical-simulation/zona/
- **[52]** https://github.com/OpenMDAO/OpenMDAO/releases · **[53]** https://github.com/OpenMDAO/Aviary · **[54]** https://openmdao.github.io/Aviary/examples/intro.html
- **[55]** https://github.com/mdolab/OpenAeroStruct/releases · **[56]** https://github.com/suavecode/SUAVE · **[57]** https://www.rcaide.leadsresearchgroup.com/ and https://pypi.org/pypi/rcaide-leads/json
- **[58]** https://github.com/JSBSim-Team/jsbsim · **[59]** https://github.com/PX4/PX4-Autopilot/releases · **[60]** https://github.com/ArduPilot/ardupilot/releases
- **[61]** https://github.com/OpenMDAO/pyCycle · **[62]** https://github.com/byuflowlab/CCBlade.jl/releases · **[63]** https://www.epps.com/openprop
- **[64]** https://github.com/OpenModelica/OpenModelica/releases · **[65]** https://openmodelica.org/download/download-mac/ · **[66]** https://github.com/KiCad/kicad-source-mirror/releases
- **[67]** https://docs.kicad.org/10.0/en/cli/cli.html · **[68]** https://ngspice.sourceforge.io/news.html · **[69]** https://strictdoc.readthedocs.io/en/stable/ and https://github.com/strictdoc-project/strictdoc/releases
- **[70]** https://doorstop.readthedocs.io/en/latest/ and https://github.com/doorstop-dev/doorstop/releases · **[71]** https://github.com/git-lfs/git-lfs/releases · **[72]** https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
- **[73]** https://github.com/calculix/beso · **[74]** https://github.com/JuliaTopOpt/TopOpt.jl/releases · **[75]** https://github.com/missionlab/fenitop
- **[76]** https://github.com/leap71/PicoGK and https://picogk.org/ · **[77]** https://docs.ntop.com/help-articles/access-and-installation/system-requirements/system-requirements-guide.md (Windows-only and Linux details from search results) · **[78]** https://www.siemens.com/en-us/products/simcenter/mechanical-simulation/inspire/
- **[79]** https://github.com/idaholab/moose/releases · **[80]** https://github.com/ORNL/AdditiveFOAM · **[81]** https://github.com/LLNL/ExaCA/releases
- **[82]** https://ansys.synopsys.com/products/additive/ansys-additive-suite (page opened; features from search results) · **[83]** https://www.nist.gov/ambench/amb2018-01-description · **[84]** https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1041938
- **[85]** https://www.easa.europa.eu/en/downloads/142437/en · **[86]** https://www.law.cornell.edu/cfr/text/14/25.629 · **[87]** https://www.law.cornell.edu/cfr/text/14/23.2245
- **[88]** https://www.law.cornell.edu/cfr/text/14/25.533 · **[89]** https://ntrs.nasa.gov/citations/19930093048 (catalogue search result) · **[90]** https://rosap.ntl.bts.gov/view/dot/58010/dot_58010_DS1.pdf
