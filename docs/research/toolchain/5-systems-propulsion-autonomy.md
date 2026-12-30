# Systems, propulsion and autonomy: from idea to accepted evidence

*Research report. Last edited 2026-12-29 14:51 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 29 December 2026. Builds on [engineering-tools.md](../engineering-tools.md) (tool licences and Mac fit) and [certification-path.md](../certification-path.md) (rules, sections 5 and 6). Those points are not repeated. **How to read this.** Numbers in [brackets] point to sources opened for this review. **Est.** = our estimate. **†** = general knowledge or a search-result summary, not confirmed on an opened page. "Reviewer" means a human engineer first, then an FAA-authorized engineer (DER) or the FAA. Nothing was installed or run.

## Short answer
1. **Use one evidence chain:** StrictDoc requirements → hazard and fault-tree files → models → tests → one compliance record. Free tools cover this well. They organize evidence; they do not approve it.
2. **Buy the engine, propeller, autopilot and avionics.** Their approvals are worth more than any model we could write.
3. **Engine-out climb picks the engine.** At 7.6 t we estimate about 810 kW from the *one* remaining engine (range 630–1,045). That points to the larger PT6A models, not Twin Otter-size engines.
4. **Two of the newest engines are unavailable to us today.** The GE Catalyst and P&WC PT9A-11 won European approval in December 2026 for single-engine aircraft only [1].
5. **Autonomous water landing was flown at small scale in 2001, 2006 and 2007** [2][3][4]. We found no approved system on a crewed aircraft.
6. **Machine learning advises; simple software decides.** The coming industry standard for machine learning stops at the middle assurance level, "C" [5]. That is below what a landing controller would normally need.
7. **Do not feed ASTM standards to our AI agents.** ASTM's store states that using AI on its standards is prohibited [6]. A person must read them.

## 1. Recommended chain
| Step | Tool | Input | Output (the artifact) | Who accepts it |
|---|---|---|---|---|
| 1. Requirements | StrictDoc; FRET for timing and logic rules | Rules, mission, hazards | Numbered requirements with trace links | Chief engineer, then DER |
| 2. Architecture | SysML v2 text files | Requirements | Function list, interfaces, power and signal paths | Systems reviewer |
| 3. Safety | Spreadsheet hazard table + PFTA fault trees | Function list | Hazard assessment, failure tables, fault trees | System-safety DER |
| 4. Systems models | OpenModelica, ngspice, KiCad, WireViz | Component data | Load analysis, schematics, tank and gear models | Discipline DER, after rig tests |
| 5. Propulsion | Maker's performance data; CCBlade.jl and pyCycle as checks | Drag, weight, altitude, temperature | Thrust, fuel and engine-out climb tables | Propulsion DER; confirmed in flight |
| 6. Flight model | JSBSim with our own water model | Aero, mass, hull-tank data | Trim, stability and takeoff runs | Flight-test engineer |
| 7. Control | ArduPilot simulation → on hardware → scale model | Flight model | Logs, pass/fail tests, limits | Internal safety board; not certification credit |
| 8. Autonomy guard | Run-time monitor (section 8) | Hazard limits | Proven switch-over to a simple fallback | FAA, case by case |
| 9. Flight evidence | Calibrated sensors, PlotJuggler, AeroID or SIDPAC | Flight logs | Measured vs predicted report | Flight-test DER, FAA |

## 2. Requirements and safety analysis
**Three analyses, in plain words.** A *functional hazard assessment* (FHA) asks, for each function, "what if it is lost, wrong, or acts when it should not?" and rates the result from minor to catastrophic. A *failure modes and effects analysis* (FMEA) starts from each part and asks what its failure causes. A *fault tree* starts from the bad event and works down to the combinations that cause it. The rule: catastrophic failures must be extremely improbable, hazardous ones extremely remote, major ones remote [7].

| Standard | Use | Status and price | Note |
|---|---|---|---|
| ASTM F3230 | Safety assessment for Part 23, Levels 1–4 | F3230-26 is current; the F3230-25 page shows $101 [8] | The FAA list names **F3230-25** (see certification-path.md). Use the accepted edition, not simply the newest |
| ASTM F3309 | Simplified version | F3309-24a is current; the -24 page shows $91 [9] | Written for Levels 1–2 with conventional systems. We plan Level 4, so do not rely on it |
| SAE ARP4761A | Detailed methods | December 2023, 692 pages, €343 before tax [10] | Lists Part 23 among its uses |
| SAE ARP4754B | Development process | December 2023 [11]; price not on the page | Written against Part 25; scale it down with the FAA's agreement |

| Tool | Does | Licence | Maintained? | Limit |
|---|---|---|---|---|
| **StrictDoc** | Requirements and trace links | Apache 2.0 | Yes, Dec 2026 | No approval workflow |
| **FRET** (NASA) | Turns restricted English into logic; finds conflicts; makes test cases [12] | Apache 2.0 | v3.1.0, Mar 2026 | Learning curve |
| **SysML v2 pilot tools** | Text models in Jupyter or Eclipse; the language was formally adopted 30 June 2025 [13] | EPL 2.0 | Yes, Dec 2026 | Reference software, not a polished product |
| **SysON** | Web diagrams for SysML v2 [14] | EPL 2.0 | v2026.12.0, Dec 2026 | Heavier to run; text exchange still described as a plan |
| **PFTA** | Fault trees from plain text; outputs cut sets and diagrams [16] | GPL 3 | v0.5.0, 29 Dec 2026 | No common-cause groups; no NOT gates; small project |
| **SCRAM**, **EMFTA** | Fuller fault trees; SCRAM adds common cause [17][18] | GPL 3; BSD | **Both dormant:** last releases 2018 and 2017 | Old build instructions |

**Recommendation.** Start with StrictDoc, a spreadsheet FHA and PFTA. Keep SysML v2 to one page of functions and interfaces until the team needs more. Capella (EPL 2.0, v7.1.1, Nov 2026 [15]) is a mature alternative with its own method. **Validation.** Solve three small fault trees by hand and match PFTA. Add a manual common-cause check, because PFTA cannot do it: *what single event (salt water, lightning, one connector, one software bug) defeats both channels?* If a tool's output replaces a human check, it may need formal qualification under DO-330†. If a person verifies every result, usually not†.

**First hazards to assess (our list):** gear down on water; gear up on land; asymmetric thrust on water; undetected hull flooding; cargo door open; propeller reverse in flight; wrong height above water; autopilot nose-down near the surface; both generators lost at night over sea.

## 3. Electrical power, wiring and environmental testing
The rule: supply every connected load, survive any single power-system failure, and keep essential loads running after the main source is lost [19].

| Need | Tool or standard | Output | Licence or price | Validation | Who accepts |
|---|---|---|---|---|---|
| Load analysis | Python or spreadsheet, following ASTM F2490 | Load vs capacity for normal, one-generator and battery-only | F2490-20 page shows $91; F2490-20R26 is current [20] | Measure real loads on the rig | Electrical DER |
| Circuits and boards | ngspice, KiCad 10 | Voltage drop, fault current, schematics, board files | Free (KiCad GPL 3) | Bench measurements | Supporting evidence only |
| Wiring | WireViz for prototypes: text in, diagram and parts list out [21]; commercial harness software for production | Harness drawings | GPL 3, last release 2024, "work in progress"; commercial by quote | Continuity test, conformity inspection | FAA or designee, production drawings only |
| Environment | **DO-160** tests at a specialist lab | Test report per unit | Lab quote; no published price found | Accredited lab, witnessed when needed | FAA or designee |

**F2490 excludes electric-propulsion loads** [20]. A hybrid needs its own load analysis. **DO-160 edition.** The committee's plan showed DO-160H for publication in September 2026 [22]. We could not confirm its release. Ask which edition applies before booking. **Tests that matter most here (judgement):** salt fog, waterproofness, humidity, vibration, temperature-altitude, power input, lightning and radio-frequency susceptibility.

**Lightning and strong radio fields need whole-aircraft design.** Critical electronics must keep working through high-intensity radio fields [23]. Printed or composite skins may not shield like riveted aluminum†, so set bonding paths before freezing structure. **Cheap early checks:** a week-long salt-spray exposure and a bench vibration run find weak connectors first. These are learning tests, not DO-160 credit.

## 4. Fuel, bilge, landing gear and hydraulics
Main tool: **OpenModelica** with three free libraries. The Modelica Standard Library (v4.1.0, BSD 3) covers tanks, pipes, mechanics and electrics. DLR's ThermofluidStream (v1.4.1, 2026) covers cooling and fluid loops; its fit with OpenModelica is "to a large extent" [24]. OpenHydraulics (v2.0.0, 2022, BSD 3, now quiet) covers cylinders, pumps and valves; its page mentions only Dymola testing [25]. We found no free, validated aircraft fuel-system or landing-gear library. Expect to write small models ourselves. A fuel or mechanical-systems DER accepts them only alongside the tests below.

| System | Model question | Rule or target | Test that makes it credible |
|---|---|---|---|
| **Fuel** | Can either tank feed? Does a steep attitude or slosh uncover the pump? | Independent supplies, contamination protection, at least 30 minutes at maximum continuous power [26] | Full-size fuel rig, tilted; water-contamination test |
| **Bilge** | How fast does each compartment fill? Does the pump keep up? What if power fails? | Afloat with two adjacent compartments flooded (our target) | Fill and pump each hull bay; repeat on battery. Never count pumps as buoyancy |
| **Landing gear** | Retraction force and time; landing load vs strut stroke | Positive lock and a backup way to extend [27] | Iron-bird cycles, wet and salty; instrumented drop test |
| **Hydraulics** | Pressure loss, leaks, one pump out | Fault tree | Pressure and endurance rig |

**The best seaplane safety feature is simple.** The original Dornier Seastar's special conditions included *hull water detectors* [28]. Fit two different types per critical bay, plus a gear-position warning that asks "land or water?" before each approach. **Design choice to test first:** electric gear and flap actuators instead of central hydraulics. This removes fluid lines from a salty hull but raises peak electrical load. Compare both in OpenModelica.

## 5. Engine and propeller matching
**How much power?** Level 4 needs a 2% climb with one engine failed. **Est.** at 110 knots, sea level, standard day. Middle case: lift-to-drag 8, propeller efficiency 75%. Range: 10 and 80% down to 6.5 and 70%.

| Takeoff weight | Shaft power needed from the remaining engine | Compare |
|---|---|---|
| 5,670 kg | 610 kW (470–780) | Twin Otter 400: 462 kW (620 shp) each [29] |
| 7,580 kg (sizing tool, typical) | 810 kW (630–1,045) | L 410 NG at 7,000 kg: 634 kW each [30] |
| 7,940 kg (17,500 lb target) | 850 kW (660–1,095) | SkyCourier: 828 kW each [31][32]; its weight was not on the pages we opened |
| 8,618 kg (Part 23 limit) | 925 kW (720–1,190) | |

The Twin Otter and L 410 NG are certified with less than our middle case. Likely reasons are lower drag and, perhaps, different climb rules; we did not check their certification basis. **Our hull drag is therefore the number to pin down before ordering engines.** Hot days and altitude cut available power, so allow a further margin.

**Candidate certified engines.** "EASA" numbers were read on the data sheets. The "Fit" column is **Est.** from the table above. FAA equivalents must be checked by hand because faa.gov blocks automated access. A type certificate does not guarantee new engines are for sale: ask makers about availability, water-operation limits, salt-washing rules and corrosion coatings.

| Engine | Takeoff / continuous power | Data sheet | Flying on | Fit |
|---|---|---|---|---|
| PT6A-34 (or -27) | 462 kW (620 shp) flat rated | Transport Canada E-6, cited in [29] | Twin Otter 400 (also has floatplane history†) | Up to about 5 t |
| PT6A-135A | 559 kW | EASA IM.E.094 [33] | Dornier Seastar CD2, limited to 478 kW [28] | About 4–5.5 t; real flying-boat precedent |
| TPE331-10 | 533 kW as installed | German LBA 7015/EN, cited in [34]; FAA E4WE† | Dornier 228 (6,400 kg in its heaviest listed version) | About 5–6 t; saves fuel† but is loud on the ground† |
| GE H80-200 / H85-200 | 597 / 634 kW | EASA E.070 [35] | L 410 family | About 5–6.5 t |
| **PT6A-65SC** | 828 kW | EASA IM.E.078 [32] | Cessna 408 SkyCourier twin | **First choice for 7–7.6 t** |
| PT6A-60A / PT6A-65B | 783 / 875 kW | EASA IM.E.078 [32] | Not checked | About 6–7.5 t / 7–8 t |
| **PT6A-67D** | 954 / 906 kW | EASA IM.E.008 [36] | Not checked | **Backup for 7.9–8.6 t.** The PT6A-67F on the same sheet reaches 1,268 kW |

**Candidate certified propellers**

| Propeller | Limits | Data sheet | Note |
|---|---|---|---|
| Hartzell HC-B3TN (3 blades) | About 373–634 kW continuous by blade; up to about 2.7 m | EASA IM.P.126; FAA P15EA [37] | On the Twin Otter |
| **McCauley 4HFR34C779** (4 blades) | 828 kW at 1,700 rpm; 2.69–2.79 m; about 82 kg | EASA IM.P.192 [38] | Sheet says "intended for" the Cessna 408. A new aircraft needs the maker's support |
| Hartzell HC-E5A-3 (5 blades) | 895 kW at 1,700 rpm; 2.41–2.69 m; about 69 kg | EASA IM.P.125, Nov 2026 [39] | Carbon blades. Smaller diameter helps spray clearance |

**An approved engine plus an approved propeller is not an approved pair.** Each new airframe needs blade-vibration tests, normally with the propeller maker†. Twin booms and spray add risk, so book this early.

**Tools for matching.** Use the **maker's performance program or tables** for all design and compliance numbers. Certification relies on these plus our own measured thrust, cooling, fuel flow and climb. **CCBlade.jl** (v1.0.0, 2025): checks propeller size, tip speed and off-design thrust, not blade stress or spray erosion. Validate on the NACA TR 640 tests. **pyCycle** (4.4.1, Dec 2026): hybrid and altitude studies only. Match one published engine sheet within about 5% first (target). **OpenProp** (3.3.4, GPL): needs MATLAB [40] and suits marine propellers. Skip it.

## 6. Hybrid and electric propulsion (separate test vehicle)
**Precedent:** a Saab 340B with a megawatt-class hybrid system flew above 30,000 ft in May 2026. It came after an altitude-chamber demonstration in 2022 and ground tests simulating taxi, takeoff, climb and cruise [41]. NASA's supporting project has since concluded [42]. **Rules are still forming.** ASTM F3239-26a covers electric propulsion installation ($84) and includes hybrids only "implicitly" [43]. ASTM F3338-24 covers electric engines ($84) and does not fully cover hybrids [44].

| Stage | Tool | Output | Gate |
|---|---|---|---|
| Concept | OpenConcept (MIT, v1.3.0, Oct 2026): electric and hybrid sizing with cooling [45] | Fuel saved vs weight added | Saves fuel on *our* route, not an ideal one |
| Battery and system | PyBaMM (BSD 3, active), OpenModelica | Heat, voltage, ageing and fault behaviour | Matches cell and bench tests |
| Bench | Motor, inverter, battery and load machine, behind a barrier | Efficiency, fault and fire results | No propeller until faults are contained; then a 50-hour run on a thrust stand (our proposal) |
| Flying testbed | Small uncrewed aircraft, or one engine position on a proven aircraft | Flight data | The normal engine can finish the flight alone |

**Our reading:** batteries are heavy, so long ocean flights gain little from them. The most useful hybrid may be a short boost during the high-drag takeoff run and engine-out climb. Study that case first.

## 7. Flight-control development
**Water-surface support: what exists**

| Tool | Water support found | Verdict |
|---|---|---|
| **JSBSim** | **Already ships hull and planing systems plus a Short S.23 flying-boat example** [46]. The planing file splits the hull into fore, middle and after sections, using a 1933 method [47] | **Best start.** Assumes a *flat* surface. We must add waves, spray and our own hull data. The S.23 example is GPL, so study it rather than copy it into a product |
| **Gazebo** | Buoyancy in waves, for hulls treated as cylinders, plus damping [48] | Good for floating and taxi. Planing is not mentioned |
| **asv_wave_sim, VRX** | Richer waves and hull drag, GPL 3, last change Sep 2025, older Gazebo Garden [49]; robot-boat worlds on current Gazebo, Apache 2.0 [50] | Useful scenes for camera tests |
| **ArduPilot** | Planes *and* boats, but its automatic-takeoff page lists only hand, catapult, bungee and runway launches [51] | We must write a water mode |
| **PX4** | A 2026 paper added water navigation for a flying drone, in simulation only [52] | Research example |

This corrects a note in [engineering-tools.md](../engineering-tools.md): the water forces need not be written from nothing. **Which autopilot for the scale model? Choose ArduPilot + JSBSim.** ArduPilot documents a JSBSim link [53] and native Apple Silicon simulation [54]. PX4 lists JSBSim as community-supported: "not maintained, tested, or supported" by its core team [55]. PX4 with Gazebo Harmonic is the fallback; its Mac setup is tested on Apple Silicon [56]. PX4's BSD licence is also easier than ArduPilot's GPL 3 if we later sell a product. Keep our control laws in a separate module so either can host them.

| Test level | What runs | Finds | Evidence |
|---|---|---|---|
| Model, then software in the loop | Control law in Python with JSBSim, then the real autopilot code | Bad logic, poor stability, timing and mode errors | Logs, thousands of randomized runs |
| Hardware in the loop | Real flight computer, simulated sensors. ArduPilot supports this, but Plane firmware must be built by us [57] | Overload, wiring, reboot faults | Logs and fault-injection table |
| Iron bird | Real servos, power and wiring on a bench | Jams, voltage dips | Rig report |

**Fit on a baseline laptop:** JSBSim and ArduPilot simulation are light. The JSBSim Python package is under 3 MB. Run Gazebo without graphics, or on a rented Linux machine. Do camera training in the cloud. **None of this earns certification credit by itself.** For the crewed aircraft, buy a certified autopilot. Garmin Autoland shows that automatic *runway* landing can be certified [58].

## 8. Perception and safe AI
**Seeing water, waves and obstacles**

| Source | What it offers | Licence | Gap for us |
|---|---|---|---|
| **SeaDronesSee** | Drone images of people and boats, some with height and camera angle [59] | Data CC0, code MIT | Low, slow drone view; no wave height |
| **LaRS** | 4,000+ labelled water scenes [60] | Own terms; read before use | Boat-level view |
| **LARD v2** | 100,000+ synthetic runway-approach images [61] | Code MIT; data licence not stated | Runways only |
| **Our own flights** | Camera, lidar, radar height and a wave buoy, time-matched | Ours | Must be collected; **no public seaplane-landing set was found** |

**Wave sensing.** A 2006 US Navy-funded seaplane drone measured waves with a laser sensor and used that to help choose its landing path [3]. ShinMaywa is developing sensor-based automatic night landing for the US-2, with no timeline [62]. A laboratory stereo camera on a moving mount matched reference wave sensors within 0.5 cm RMS [63]. That is a small water channel, not an open sea at 80 knots. **Recommendation:** use different kinds of sensor: radar height, laser height, a stereo camera and satellite-inertial navigation. Glassy water defeats cameras and can defeat lasers†, so radar is the anchor. Accept nothing from one sensor alone.

**Run-time assurance (also called "simplex").** A clever but unproven controller flies while a simple, fully proven monitor watches. If a limit is about to be crossed, control switches to a simple, proven fallback.

- **ASTM F3269-21 is confirmed:** "Methods to Safely Bound Behavior of Aircraft Systems Containing Complex Functions Using Run-Time Assurance". Active, $109, written for uncrewed aircraft but possibly useful for crewed ones [6]. A paper with an FAA co-author calls it a certification strategy and sees value in general aviation [64]. We found no FAA acceptance of it for Part 23.
- **The machine-learning standard (ED-324/ARP6983) reached consensus in August 2026**, with publication planned for late 2026 [5]. Publication is not confirmed. Issue 1 covers fixed, supervised networks up to level C only. Reinforcement learning is out.
- **Precedent:** Merlin's flight computer passed the third of its regulator's review stages in New Zealand in August 2026; final approval remains. Its machine-learning issue paper covers *speech* with air traffic control, not flying [65]. Reliable Robotics has FAA-accepted requirements for automating all flight phases [66].

**The hard question is the fallback on water.** In the air, it is "climb away". After touchdown, neither climbing nor stopping may be safe.

| Phase | Monitor watches | Simple fallback |
|---|---|---|
| Approach, above decision height | Path, speed, wave limit, obstacle, sensor agreement | Automatic go-around |
| Decision height to touchdown | Sink rate, pitch, height agreement | Go-around if energy allows; otherwise hold a fixed safe attitude |
| Planing (fast on the water) | Pitch swings (porpoising), heading, bounce | Hold proven pitch; pilot-selected power cut |
| Slow on the water | Drift, flooding, obstacles | Idle; steer into wind |

The monitor and fallback carry the safety case. Build them to the highest assurance level the hazard assessment demands, without machine learning. **Free building blocks:** NASA's Copilot (v4.8.2) and Ogma (v0.17.0) generate C monitors from formal rules [67]. They are useful for research; we found no qualification package for DO-178C.

## 9. Software and hardware assurance (DO-178C and DO-254)
These standards ask for *process evidence*: plans, requirements, design, code, reviews, tests, coverage and change records. The effort rises with the hazard. AI-written code gets no discount.

| Need | Free or low-cost choice | Status | Commercial step up |
|---|---|---|---|
| Requirement-to-test trace | StrictDoc | Active | DOORS, Polarion† |
| Coding errors; proof of no crash or overflow | Cppcheck 2.23.1 (GPL 3); CBMC 6.11.0; Frama-C† | Active | LDRA, Polyspace, Astrée† |
| Test coverage, including MC/DC (the level-A measure); safer language | **GNATcoverage** for Ada and C [68]; SPARK/Ada (GPL 3) | Active | AdaCore supported edition with qualification papers†; quote |
| Flight framework, test vehicles | NASA cFS or F Prime (Apache 2.0) | Active | Certified real-time system; quote |
| The standards | – | RTCA prices not confirmed; reported from $630 (DO-178C) and $1,019 (DO-160G)† | Single-user licences† |

**NASA says its open cFS bundle has not been fully verified and "should not be flown as is"** [69]. Free code is a start, not evidence. **Avoid custom complex chips.** Use simple parts and approved units. This removes most DO-254 work. **Practical path:** practise the full process on *one small item*, the hull-flood and gear-position warning unit. Then buy or partner for anything that moves a control surface.

## 10. Flight-test instruments and data
| Need | Low-cost choice | Output | Validation |
|---|---|---|---|
| Record and archive | Autopilot log plus an independent logger; MCAP files (MIT) with checksums | Time-stamped, read-only record | Clock sync check each flight; restore test |
| View and compare | PlotJuggler (MPL 2.0, 4.2.3, Dec 2026) | Plots | – |
| Estimate aircraft behaviour | **AeroID** (MIT, 0.5.0): fits models to flight data with error bars, links to JSBSim [70] | Updated flight model | Very new; cross-check with SIDPAC |
| Same, established | **SIDPAC** (NASA): 300+ MATLAB programs† [71] | Same | Needs MATLAB; request from NASA |
| Loads and air data | Strain gauges, hull pressure sensors, accelerometers; nose boom with angle vanes | Load, pressure, speed and angle history | Calibrate before and after; GPS four-way runs |

**Who accepts it:** the internal safety board for models; the FAA for the crewed aircraft. For compliance flights, instruments need current calibration certificates and the aircraft must match its drawings.

## 11. Staged autonomy plan
Numbers are proposed gates for an engineer to approve, not rules.

| Stage | What is allowed | Evidence needed to leave |
|---|---|---|
| **A. Desk simulator** | JSBSim with flat water, then waves | Matches published hull-tank data within about 15%. S.23 example reproduced. 10,000 randomized landings with every failure explained |
| **B. Software and hardware in the loop** | Real autopilot, simulated aircraft | Every listed sensor, power and computer fault injected. Fallback triggers every time, within the time limit |
| **C. Small model, pilot flies** (under 55 lb) | Data collection only | 50 water cycles. Model updated, then predicts new flights. Porpoising limits mapped |
| **D. Small model, automatic** | Runway first, then calm water, then waves. Safety pilot ready | 100 runway and 100 water cycles in each approved wave band; no unexplained event. Fallback tested in flight |
| **E. Large uncrewed demonstrator** | Same functions with aircraft-grade sensors. Above 55 lb this needs FAA permission beyond Part 107 | Scaling predictions hold. Independent safety review. Several hundred cycles, salt exposure included |
| **F. Shadow mode on the crewed prototype** | AI watches and records; it controls nothing | Advice compared with test pilots and a wave buoy over several hundred landings. False "safe" calls counted and explained |
| **G. Pilot advice** | Shows wave height, best landing direction, obstacles, go-around cue | Hazard assessment accepted. Pilot workload tested. Loss or error of advice is no worse than the approved level |
| **H. Pilot assistance** | Conventional software holds attitude or centerline. Pilot can override with one action | FAA-agreed basis and test plan. DO-178C and DO-254 evidence. Failure tests flown |
| **I. Automatic water landing** | Later aircraft only | FAA special conditions or agreed method; monitor and fallback fully assured |

**Three old lessons to build in.** NASA's 2001 amphibious drone had no heading control during takeoff. It turned 90° in a crosswind and took off downwind on both automatic flights. An earlier attempt ended when salt water damaged the avionics [2]. *Add water steering and seal everything.* Michigan's "Flying Fish" made 22 automatic cycles in 2007 by replaying a recorded pattern, blind to waves [4]. *Repeating a success is not sensing.* 100 clean landings do not prove safety. Zero failures in 100 trials only shows, with 95% confidence, a failure rate below about 3%. *Rare hazards need analysis and a proven fallback, not just more flights.*

## 12. Main problems and solutions
| Problem | Solution |
|---|---|
| Engine choice rests on uncertain hull drag | Tank-test the hull early. Carry two engine options (65SC and 67D) until drag is measured |
| New efficient engines are single-engine-only | Design the nacelle and mounts for a later swap. Ask GE and P&WC about twin approval |
| Salt spray into engines and propellers | Mount engines high; powered model spray tests; washing points; smaller 5-blade option |
| Free simulators have flat water or no planing | Extend JSBSim with our tank data and waves. Use Gazebo only for floating and cameras |
| No landing dataset for seaplanes | Record every model and chase-boat flight from day one. Offer it publicly to attract partners |
| Machine learning cannot carry the safety case | Limit it to advice. Put safety in a simple monitor, simple fallback and pilot |
| No safe "abort" just after touchdown | Restrict wave height, find a safe fixed attitude in the tank, and test it at scale |
| ASTM forbids AI use of its standards | A person reads them and writes requirements in our own words. Ask ASTM for written terms. Check SAE and RTCA licences too |
| Free safety tools miss common causes | Manual common-cause review, plus an independent safety engineer |
| Agents produce plausible but wrong results | Hand-solved cases, locked versions, a second method, named human sign-off. Seal each prediction *before* its test |
| Lightning protection found late | Decide bonding, wire routing and shield paths with the structure team now |

## 13. First four weeks
| Week | Work | Result to show |
|---|---|---|
| **1. Hazards** | Set up StrictDoc. List about 30 functions. Draft the hazard table for the nine hazards in section 2. A person buys and reads F3230 | Hazard table v0.1; 40 requirements |
| **2. Power** | Build the engine-out and takeoff-run spreadsheet. Load engine and propeller tables. Draft, but do not send, data requests to P&WC, McCauley and Hartzell | Engine-weight chart with uncertainty bands |
| **3. Water model** | Install JSBSim. Run the S.23 example. Compare its planing with one NACA hull test. Start a twin-boom model | Comparison plot with honest errors |
| **4. Loop closed** | Connect ArduPilot simulation. Fly a runway circuit, then a calm-water takeoff. Write one monitor (pitch and sink rate). Solve one fault tree by hand and in PFTA. Draft the electrical load table | Recorded demo; one requirement traced from hazard to test |

**Decision at the end of week 4:** is the hull model good enough to design a scale model, or must a towing test come first? **Needs a person:** buying standards, contacting manufacturers, hiring a part-time system-safety engineer.

## 14. Not confirmed
**Data sheets:** FAA numbers, except P15EA (cited by EASA). A00016WI (SkyCourier) and E4WE (TPE331) came from search results only. **Market:** whether each engine is still sold new, prices, and water-operation limits. **Standards:** release of DO-160H and ED-324/ARP6983; RTCA and DO-160 lab prices; FAA acceptance of F3269 for a crewed Part 23 aircraft. **Tools:** nothing was run. OpenHydraulics in OpenModelica, SysON on a baseline laptop, and JSBSim's planing accuracy are untested; we found no comparison of that planing model with measurements. **Power estimates** assume speed, drag and efficiency. They exclude hot days, altitude and trim drag from the dead engine.

## 15. Sources opened
Versions and dates without a number come from each project's GitHub page, release feed or PyPI record, read 29 December 2026.

- **[1]** https://www.flightglobal.com/business-general-aviation/2026/12/easa-approves-catalyst-and-pt9a-turboprop-engines/ · **[2]** https://ntrs.nasa.gov/citations/20020079421 (full PDF read) · **[3]** https://flightglobal.com/flying-boat-uav-makes-a-splash-with-successful-water-landings/67778.article · **[4]** https://phys.org/news/2007-12-fish-unmanned-aircraft.html · **[5]** https://www.easa.europa.eu/en/downloads/144162/en (EASA AI Days, September 2026) and the [August 2025 working-group slides](https://na.eventscloud.com/file_uploads/115fca49330a77ce92d7fe04e9874faf_Day1-Jahn-202508ED-324ARP6983presFAAAI-MLTechExchangeMeeting_8-5-25-Read-Only.pdf) · **[6]** https://store.astm.org/f3269-21.html · **[7]** https://www.law.cornell.edu/cfr/text/14/23.2510 · **[8]** https://store.astm.org/f3230-25.html · **[9]** https://store.astm.org/f3309_f3309m-24.html · **[10]** https://dinmedia.de/en/standard/sae-arp-4761a/376303770 · **[11]** https://saemobilus.sae.org/content/ARP4754B · **[12]** https://github.com/NASA-SW-VnV/fret · **[13]** https://github.com/Systems-Modeling/SysML-v2-Release · **[14]** https://github.com/eclipse-syson/syson · **[15]** https://github.com/eclipse-capella/capella · **[16]** https://pypi.org/project/pfta/ · **[17]** https://github.com/rakhimov/scram · **[18]** https://www.sei.cmu.edu/blog/emfta-an-open-source-tool-for-fault-tree-analysis/ · **[19]** https://www.law.cornell.edu/cfr/text/14/23.2525 · **[20]** https://store.astm.org/f2490-20.html · **[21]** https://github.com/wireviz/WireViz · **[22]** https://www.rtca.org/wp-content/uploads/2025/10/SC-135-TOR-Approved-2025-09-25.pdf · **[23]** https://www.law.cornell.edu/cfr/text/14/23.2520 · **[24]** https://github.com/DLR-SR/ThermofluidStream · **[25]** https://github.com/modelica-3rdparty/OpenHydraulics · **[26]** https://www.law.cornell.edu/cfr/text/14/23.2430 · **[27]** https://www.law.cornell.edu/cfr/text/14/23.2305
- **[28]** Seastar, EASA.A.640: https://www.easa.europa.eu/de/downloads/22412/en · **[29]** Twin Otter, EASA.IM.A.575 Issue 6: https://www.easa.europa.eu/en/downloads/7070/en · **[30]** L 410, EASA.A.026 Issue 35: https://www.easa.europa.eu/en/downloads/7473/en · **[31]** SkyCourier engine and propeller, Mexican validation: https://www.gob.mx/cms/uploads/attachment/file/853522/convalidacion-no-ia-927-2023-certificado-tipo-a00016wi-rev-1-textron-aviation-inc-01092023.pdf · **[32]** IM.E.078 Issue 02: https://www.easa.europa.eu/nl/downloads/7669/en · **[33]** IM.E.094 Issue 03: https://www.easa.europa.eu/fr/downloads/16560/en · **[34]** Dornier 228, EASA.A.359 Issue 08: https://www.easa.europa.eu/en/downloads/7178/en · **[35]** E.070 Issue 09: https://www.easa.europa.eu/en/downloads/7685/en · **[36]** IM.E.008 Issue 06: https://www.easa.europa.eu/en/downloads/7787/en · **[37]** IM.P.126 Issue 02: https://www.easa.europa.eu/lv/downloads/7829/en · **[38]** IM.P.192 Issue 03: https://www.easa.europa.eu/en/downloads/21699/en · **[39]** IM.P.125 Issue 08: https://www.easa.europa.eu/en/downloads/7831/en · **[40]** https://www.epps.com/openprop · **[41]** https://www.geaerospace.com/news/articles/switched-scenes-worlds-first-high-altitude-hybrid-electric-flight · **[42]** https://www.nasa.gov/directorates/armd/iasp/epfd/ · **[43]** https://store.astm.org/f3239_f3239m-26a.html · **[44]** https://store.astm.org/f3338-24.html · **[45]** https://github.com/mdolab/openconcept · **[46]** https://raw.githubusercontent.com/JSBSim-Team/jsbsim/master/systems/hydrodynamics.xml and `aircraft/Short_S23/` in the same repository · **[47]** https://raw.githubusercontent.com/JSBSim-Team/jsbsim/master/systems/hydrodynamic-planing.xml · **[48]** https://gazebosim.org/api/sim/9/surface_vehicles.html · **[49]** https://github.com/srmainwaring/asv_wave_sim · **[50]** https://github.com/osrf/vrx
- **[51]** https://ardupilot.org/plane/docs/automatic-takeoff.html · **[52]** https://arxiv.org/abs/2609.20691 · **[53]** https://ardupilot.org/dev/docs/sitl-with-jsbsim.html · **[54]** https://ardupilot.org/dev/docs/building-setup-mac.html · **[55]** https://docs.px4.io/main/en/simulation/community_supported_simulators.html · **[56]** https://docs.px4.io/main/en/dev_setup/dev_env_mac.html · **[57]** https://ardupilot.org/dev/docs/sim-on-hardware.html · **[58]** https://www.garmin.com/en-US/blog/aviation/garmin-autoland-achieves-faa-certification-for-general-aviation-aircraft/ · **[59]** https://github.com/ben93kie/SeaDronesSee · **[60]** https://lojzezust.github.io/lars-dataset/ · **[61]** https://github.com/deel-ai/LARD · **[62]** https://www.janes.com/osint-insights/defence-news/defence/shinmaywa-looks-to-upgrade-us-2-amphibious-aircraft · **[63]** https://carleton.ca/mdl/wp-content/uploads/manuscript_dynamic-waveplane.pdf · **[64]** https://elib.dlr.de/144352/ (paper PDF read) · **[65]** https://leehamnews.com/2026/08/17/merlin-clears-ai-certification-hurdle-in-new-zealand/ · **[66]** https://www.flyingmag.com/faa-reliable-robotics-agree-on-testing-criteria-for-automated-aircraft-system/ · **[67]** https://github.com/nasa/ogma · **[68]** https://github.com/AdaCore/gnatcoverage · **[69]** https://github.com/nasa/cFS · **[70]** https://pypi.org/pypi/aeroid/json · **[71]** https://software.nasa.gov/software/LAR-16100-1
