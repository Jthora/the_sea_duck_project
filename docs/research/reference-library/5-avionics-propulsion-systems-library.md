# Avionics, propulsion, systems and certification library

*Research report. Last edited 2026-12-29 15:53 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 29 December 2026.

**How to read this page**
- Files are in `references/systems/<topic>/` on the computer that ran the study. That folder is not committed to Git. Links, terms and checksums are in [`data/library/systems.csv`](../../../data/library/systems.csv).
- **Level:** 1 = newcomer, 2 = working reference, 3 = specialist.
- **[N]** = found but not opened. **[est]** = our judgement.
- "p." is the page printed on the paper; "pdf" is the page number in the PDF viewer.
- **AC** here means an FAA *advisory circular*: a free document that explains one accepted way to meet a rule. It is not the rule. Our own requirements are also numbered AC-1 to AC-14, so they are written "**Req AC-8**" below.
- Every FAA circular listed was shown as **Active** on faa.gov on the date above, unless the table says otherwise.

## Short answer

1. **55 documents are downloaded (245 MB), plus 6 main links.** All are free and lawful to read. None carries a restriction marking that we found.
2. **The most useful single file is the 2016 edition of Part 23.** It is no longer the rule, but it still gives numbers for hull loads and flooded compartments. The FAA says old provisions may be proposed as a way to comply (AC 23.2010-1, p.4).
3. **The FAA already has a water test chapter for airplanes like ours**: AC 23-8C, pp.104-106. It includes engine failure on the water and spray at all loadings.
4. **Salt can stop several turboprop engines at once.** In 2007 a NOAA four-engine airplane lost three. Plan an engine rinse, and a check for lost power, from the start.
5. **No free document covers three things we need:** a hull-spray and salt test for turboprop amphibians, a gear warning that knows land from water, and approval of propulsion batteries on a Part 23 airplane. Fixes are proposed under [Gaps](#gaps-and-proposed-fixes).

## Learning path for the owner

Read in this order. Skip the maths on the first pass.

| # | Read | Why now | Stop when you can |
|---|---|---|---|
| 1 | Seaplane Handbook ch 1-3, then ch 4-6 | The words for a hull, and what water does to it | Explain step, chine, porpoising and glassy water |
| 2 | Pilot's Handbook ch 7 (systems), ch 8 (instruments) | How engines, fuel, electrics and instruments work | Sketch a simple fuel and electrical system |
| 3 | AC 91-69A, seaplane safety | How people escape a seaplane | List what must work with the cabin flooded |
| 4 | NASA Systems Engineering Handbook, sections 4.1-4.2 and 5.3 | How to write and prove a requirement | Turn one goal into a testable requirement |
| 5 | AC 23.2010-1 (8 pages) | How a small team agrees its proof with the FAA | Say what "means of compliance" is |
| 6 | 2016 Part 23 seaplane rules; AC 23-17C pp.83-85 | The numbers for our hull | Check two flooded compartments by hand |
| 7 | AC 23.1309-1E; Fault Tree Handbook ch 3-4 | How dangerous failures are ranked | Draw a fault tree for "gear down on water" |
| 8 | AC 43.13-1B ch 11; X-57 power analysis | How much electricity an aircraft needs | Fill in a one-page load table |
| 9 | AC 23-16A pp.35-36; NOAA salt report | Engines, spray and salt | Explain where the propellers must sit |
| 10 | AC 23-8C pp.104-106; AC 90-89C ch 2 | How water tests are flown | Write one test card |
| 11 | FAA AI roadmap; FAA hydrogen roadmap | What comes later, and what is not ready | Name three open questions in each |

## The library by topic

"Supports" points to [plan steps](../../plan.md), [problems](../../problems.md) P1-P10 and requirements.

### Certification

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [AC 23.2010-1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23_2010-1.pdf) **start here** | How do we propose our own way to prove a rule? | All 8 pages; ¶5.2 and ¶6.1, p.4 | 1 | 2017 | GOAL-1, Req AC-3 |
| [Part 23, 2016 edition](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/pdf/CFR-2016-title14-vol1-part23.pdf) | What did the detailed seaplane rules say? | Water loads 23.521-537, pdf 58-62; flotation 23.751-757, pdf 79-80; water handling, pdf 38 | 2 | **Superseded** by Amendment 23-64; design guide only | Req AC-5, 6, 7; steps 4-5 |
| [Current Part 23](https://www.ecfr.gov/current/title-14/part-23) (link) | What is the rule today? | Covered in [certification-path.md](../certification-path.md) | 2 | Current; not re-read here | Req AC-3 |

### Systems engineering

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [NASA Systems Engineering Handbook, Rev 2](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf) **start here** | How do goals become requirements, designs and proof? | 4.1-4.2 requirements; 5.3 verification | 1-2 | 2017; no Rev 3 found | All steps |

### Safety assessment

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [NTSB AIR-23-01](https://www.ntsb.gov/investigations/AccidentReports/Reports/AIR2301.pdf) **start here** | How can one small part kill ten people on a floatplane? | Summary; second locking device, p.35; cause, p.42 | 1 | 2022 accident | Req AC-12 |
| [Fault Tree Handbook](https://extapps.ksc.nasa.gov/reliability/Documents/Fault_Tree_Handbook_with_Aerospace_Applications_August_2002.pdf) | How do we find failure combinations? | ch 3 p.22; ch 4 p.33; shared causes, ch 5 | 2 | 2002 | Req AC-12 |
| [AC 23.1309-1E](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23_1309-1E.pdf) | How unlikely must each failure be? | Figure 2, p.23; sample hazard lists, Appendices 1-2 | 2 | 2011; Active, but written for the old rule | GOAL-1, Req AC-12 |

### Avionics: architecture, displays, navigation

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [Pilot's Handbook ch 8](https://www.faa.gov/sites/faa.gov/files/10_phak_ch8.pdf) **start here** | What do the instruments measure? | Electronic displays, pdf 12-14; attitude and heading sensor, pdf 20 | 1 | 25C, 2023 | Req AC-12 |
| [VectorNav inertial navigation primer](https://www.vectornav.com/resources/inertial-navigation-primer) (link) | How do motion sensors and GPS combine? | Six short web chapters | 2 | Maker's guide; reuse terms unclear | AI flight control |
| [AC 20-170A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-170A.pdf) | How can several functions share one computer? | ch 2, p.2-1; keeping faults apart, p.2-4 | 3 | **New, Nov 2026**; replaces 20-170 | Req AC-12 |
| [AC 23.1311-1C](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23_1311-1C.pdf) | What must screens and backups do? | Displays p.17; pilot view p.32; power p.48 | 2 | 2011 | Req AC-12 |
| [AC 20-138D, Chg 1-2](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-138D_with_Change_1__2.pdf) | How is GPS approved, also far over water? | Questions p.3; ch 5 p.26; ocean ch 10 p.75, Appendix 1 | 2-3 | 2016 | GOAL-3 |

### Electrical power, wiring, lightning and radio interference

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [AC 120-94](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_120-94.pdf) **start here** | Why does aircraft wiring fail? | 35-page training outline | 1 | 2007 | All later wiring |
| [AC 43.13-1B, Chg 1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_43.13-1B_w-chg1.pdf) | How are wires sized, joined and protected? | ch 11; load analysis, pdf 501-502; voltage drop, pdf 511 | 2 | 1998 with Change 1 | Load budget |
| [X-57 power analysis](https://ntrs.nasa.gov/citations/20230015691) | What does a finished load budget look like? | All 11 pages; includes landing on the essential bus only | 2 | Rev D | Layout to copy |
| [AC 25.1701-1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25_1701-1.pdf) | Which wires must be kept apart? | Separation p.14; safety p.20 | 2-3 | 2007; Part 25, comparison only | Boom wiring runs |
| [AC 20-136C](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-136C.pdf) | How are electronics protected from lightning? | Steps p.7; Part 23 table p.11 | 2-3 | **New, May 2026**; replaces B | Rule 23.2515 |
| [AC 20-158B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-158B.pdf) | How are they protected from strong radio fields? | Steps p.8 | 3 | 2024 | Later avionics |
| [Lightning Protection of Aircraft Handbook](https://rosap.ntl.bts.gov/view/dot/66184) (link, 33 MB) | How does lightning attach and spread, and what stops damage? | Only the front matter was read | 2-3 | DOT/FAA/TC-22/11; April 2026 reissue; replaces CT-89/22 | Skin and joint choice |

### Flight controls and autopilot

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [NASA digital fly-by-wire overview](https://ntrs.nasa.gov/citations/19760024052) **start here** | Why does a computer-flown airplane need more than one channel? | All 11 pages | 1-2 | 1976, historical | Req AC-12 |
| [AC 25.1329-1C, Chg 2](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25.1329-1C_CHG2.pdf) | How must a pilot switch off or overpower an autopilot? | ch 2 p.7; ch 3 p.14; override p.21 | 2 | Change 2, Feb 2026; Part 25, comparison only | Req AC-12 |

### Flight software and electronic hardware

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [AC 20-115D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf) **start here** | What does the FAA accept as proof for software? | §6, p.3 | 2 | 2017 | Req AC-12 |
| [AC 20-152A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-152A.pdf) | The same for complex chips | pp.1-2: needed for levels A to C, not D | 2-3 | 2022 | Req AC-12 |

### AI and autonomy

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [FAA AI safety roadmap, Version I](https://www.faa.gov/media/82891) **start here** | What will the FAA allow first? | Principles pp.7-12; start with low-risk uses p.12; milestones p.26 | 1 | July 2024; no later version found | Req AC-12 |
| [NASA/CR-2018-220080](https://ntrs.nasa.gov/citations/20180006312) | Can a simple monitor guard a complex AI? | ch 2 p.4; ch 3 p.18; monitoring pp.30-38 (pdf) | 2-3 | 2018 contractor report | AI flight control |
| [EASA AI Concept Paper, Issue 02](https://www.easa.europa.eu/en/downloads/139504/en) (link) | What evidence would a regulator want for machine learning? | Learning assurance p.50; matching effort to risk p.138 | 3 | Current final issue found. [Issue 03](https://www.easa.europa.eu/en/downloads/143701/en) is a June 2026 draft | AI flight control |

### Turboprops, propellers, fuel, spray and salt

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [Pilot's Handbook ch 7](https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf) **start here** | How do engines, propellers, fuel, electrics, hydraulics and gear work? | Turbines pdf 20-24; fuel 25; electrics 30; hydraulics 31; gear 33 | 1 | 25C, 2023 (chapter file made in 2016) | All systems |
| [AC 23-16A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23-16A.pdf) | How are engines and fuel installed? | Propeller clearance, 18 in (0.46 m) over water, pp.35-36; separate fuel feeds p.49 | 2 | 2004 | Req AC-8, 11; P6; step 3 |
| [AC 20-66B, Chg 1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-66B_CHG1.pdf) | Is a certified propeller still safe on *our* airplane? | Purpose p.1; discussion p.3 | 2-3 | Change 1, Dec 2025 | Req AC-11 |
| [AC 20-124](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-124.pdf) | How do you test an engine against thrown-up water? | All 5 pages. Runway water only, not hull spray or salt | 2 | 1985 | Req AC-8; P6 |
| [NOAA N42RF salt report](https://webarchive.library.unt.edu/eot2008/20090506102202/http:/www.omao.noaa.gov/aviationsafety/mishaps/N42RF_mishap_investigation_report_01-07.pdf) | How does sea salt stop turboprops? | Conclusions pp.8-12; warning conditions pp.15-16 | 1-2 | 2007 event | Req AC-8, 11 |
| [FAA bulletin NE-14-14](https://ad.easa.europa.eu/blob/NE1414.pdf/SIB_NE-14-14_1) | What does a salted engine look like to a pilot? | 1 page: hotter turbine at the same torque | 1 | 2014, information only (helicopter) | Req AC-8 |
| [AC 20-53C](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-53C.pdf) | How do we stop lightning igniting fuel vapour? | 9 pages | 2-3 | 2018 | Tank and vent layout |
| [AC 20-135A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-135A.pdf) | How are firewalls and engine-bay parts fire tested? | 9 pages | 2-3 | Sept 2025 | Printed parts near engines, P8 |

### Electric motors, batteries, fuel cells and hydrogen

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [FAA hydrogen roadmap](https://www.faa.gov/aircraft/air_cert/step/disciplines/propulsion_systems/hydrogen-fueled_aircraft_roadmap) **start here** | What is ready, and what is not? | Overview p.5-7; readiness p.10; hazards p.22 | 1 | Dec 2024 | P10, GOAL-5 |
| [NASA/TM-2006-214346](https://ntrs.nasa.gov/citations/20060056194) | How do you store liquid hydrogen in an aircraft? | Challenges p.3; insulation p.11; walls p.18 | 2 | 2006 | P10 |
| [NASA/TM-20250007133](https://ntrs.nasa.gov/citations/20250007133) | Which tank material lasts? | Abstract, pdf 5: favours metals, above all for outside tanks | 2-3 | 2025 | P10 |
| [NASA hydrogen safety standard, NSS 1740.16](https://ntrs.nasa.gov/citations/19970033338) | What makes hydrogen dangerous, and what controls it? | Hazards 2-3; materials 3-1; vents 5-49; detection 6-1 | 2 | 1997; **cancelled 2005**; learning only | P10 |
| [DOE Fuel Cell Handbook](https://www.netl.doe.gov/sites/default/files/netl-file/FCHandbook7.pdf) | How do fuel cells work? | ch 1, types p.1-7; ch 2 | 2 | 2004; principles hold, performance figures are old [est] | P10 |
| [AC 20-184A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC-20-184A.pdf) | How are lithium batteries approved? | Appendix G, small airplanes; fire spread G-7 | 2 | **New, Sept 2026**; not written for propulsion batteries | P10; ship's battery |
| [JSC-20793 Rev D](https://ntrs.nasa.gov/citations/20170009182) | How do you stop one bad cell burning the pack? | §5.1.5, p.43 | 2-3 | 2017; spacecraft, not aircraft, rule | P10 |
| [EASA SC E-19](https://www.easa.europa.eu/sites/default/files/dfu/sc_e-19_issue_1_electric_hybrid_propulsion_system_-_2021-04-07.pdf) (link) | What must an electric or hybrid engine prove? | Contents p.3; safety p.13; battery EHPS.380 | 2-3 | Final, April 2021; EASA, not FAA | P10, GOAL-5 |
| [MIT 6.685 Electric Machines](https://ocw.mit.edu/courses/6-685-electric-machines-fall-2013/) (link) | How do motors make torque and heat? | Notes, and problems with answers | 3 | 2013; CC BY-NC-SA (no commercial use) | P10 |

### Landing gear, brakes, ice, air and fire

Start with Pilot's Handbook ch 7, listed above.

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [AC 23-17C](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23-17C.pdf) | What did the FAA expect of hulls, gear and controls? | Floats and hulls pp.83-85; gear pp.48-49 | 2 | 2011 | Req AC-5, 6; GOAL-3 |
| [NACA TN 2755](https://ntrs.nasa.gov/citations/19930083518) | What loads does a gear leg see at touchdown? | How it works p.8; equations p.19 | 3 | 1952, classic | GOAL-3 |
| [AC 25.735-1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25_735-1.pdf) | What must brakes be able to stop? | 15 pages | 2 | 2002; Part 25 | GOAL-3 |
| [AC 20-73A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-73A.pdf) | What does icing approval need? | §8, from p.7 | 3 | 2006 | Space to reserve now |
| [AC 25-20](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25-20.pdf) | What do pressurised cabins need? | 12 pages; skip if we stay unpressurised | 3 | 1996; Part 25 | Later family members |
| [AC 120-80B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_120-80B_Ed_Upd_%283-19-25%29.pdf) | How are hidden and lithium fires fought? | 31 pages | 1-2 | 2023, updated 2025 | Hold and cabin layout |

### Cargo, weight and balance

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [AC 120-85B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_120-85B.pdf) **start here** | How is cargo, including a vehicle, tied down? | Restraint p.2-11; vehicles p.2-32 | 1-2 | 2022; for airline operators | Req AC-13 |
| [AC 120-27F](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_120-27F.pdf) | How much margin belongs in a balance limit? | §2.3, p.2-5 | 2 | 2019; for airline operators | Req AC-1, 2; P7; step 5 |

### Human factors, maintenance and corrosion

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [AC 00-74](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_00-74.pdf) | Where is the FAA's cockpit design advice? | 6 pages, mostly pointers | 1 | 2019 | Req AC-12 |
| [AC 43-4B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_43-4B_Ed_Upd_2.pdf) **start here** | How do we keep salt from eating the hull? | ch 2 basics; low hull areas p.4-2; prevention p.4-21 | 1-2 | 2018 | Req AC-9; drains, step 3 |
| [AC 43-206, Chg 1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_43-206_CHG_1.pdf) | How do we keep it out of electronics? | Problem areas p.21; cleaning p.45 | 2 | Aug 2024 | Avionics bay location |

AC 43.13-1B (above) also covers salt-water operation (pdf 284) and corrosion-proofing of seaplane conversions (pdf 309).

### Seaplane operation, survival and flight test

| Item | Question it answers | Most useful part | Level | Status | Supports |
|---|---|---|---|---|---|
| [Seaplane Handbook ch 1-3](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/seaplane_handbook/faa-h-8083-23-2.pdf) **start here** | What are the parts of a hull? | pp.2-1 to 2-3 | 1 | 2004 | Steps 3-4 |
| [Seaplane Handbook ch 4-6](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/seaplane_handbook/faa-h-8083-23-3.pdf) | How does a seaplane take off and land? | Porpoising pdf 9-10; glassy water pdf 15 | 1 | 2004 | Req AC-7, 8; P9 |
| [AC 91-69A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-69A_Ed_Upd.pdf) | How do people get out and stay alive? | Hull checks pp.2-3; escape p.7; survival p.8 | 1 | 1999 | Req AC-14 |
| [AC 120-47](https://www.faa.gov/documentLibrary/media/Advisory_Circular/ac120-47.pdf) | What goes in a raft kit? | 4 pages | 1 | 1987 | Req AC-14; weight, step 2 |
| [AC 90-89C](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_90-89C.pdf) | What does a safe test plan look like? | Plan §2.1.3; sample card p.2-7 | 1 | 2023; amateur-built, borrow the layout | Step 8 |
| [AC 23-8C](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23-8C.pdf) | What will the FAA test on water? | pp.104-106 | 2 | 2011 | Req AC-4, 8; P6, P9 |
| [NASA SIDPAC paper](https://ntrs.nasa.gov/citations/20030006686) | How does test data become stability numbers? | All 19 pages | 3 | 2002 | Steps 6 and 8 |

### Later shelf: useful, not part of the core set

- [AC 20-166A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-166A.pdf), how FAA issue papers work (opened).
- [AC 00-69](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_00-69.pdf), software tips; [AC 20-190](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-190.pdf), 3 pages that name the electrical-interference standard; [AC 20-147A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-147A.pdf), engine inlet icing (all opened).
- [NASA Glenn hydrogen chapter](https://www.nasa.gov/wp-content/uploads/2025/01/chapter-06.pdf), 83 pages. Only the front pages were read. Its printed expiry date was 15 November 2025, so check for a newer one.
- [Pratt & Whitney Canada salt-air tips](https://www.rtx.com/en/prattwhitney/blogs/airtime/2019/04/24/4-maintenance-best-practices-for-preventing-salt-air-corrosion) (read) and [MIT 16.885 Aircraft Systems Engineering](https://ocw.mit.edu/courses/16-885j-aircraft-systems-engineering-fall-2005/) (course page read; its example is the Space Shuttle).
- [N] [Full Pilot's Handbook](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/faa-h-8083-25c.pdf) (78 MB) and [Airframe Mechanic Handbook](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/FAA-H-8083-31B_Aviation_Maintenance_Technician_Handbook.pdf) (112 MB). By its subject, the second is the likely next step for hydraulics and gear.

## Paid standards: do not load these into AI

Prices were seen on 29 December 2026 where given. AI may read the free documents in the last column.

| Standard | What it is for | Price seen | Best free explanation |
|---|---|---|---|
| RTCA DO-178C | Proof for flight software | Reseller "from $630", search result only | AC 20-115D, AC 00-69 |
| RTCA DO-330, 331, 332, 333 | Add-ons: tools, model-based, object-oriented, formal methods | Not found | [RTCA summary](https://www.rtca.org/do-178/), AC 20-115D |
| RTCA DO-254 | Proof for complex electronic hardware | Not found | AC 20-152A |
| RTCA DO-160G | Lab tests: heat, vibration, salt, water, lightning, radio | Reseller $1,019, search result only | AC 21-16G [N], AC 20-136C |
| RTCA DO-297 | Shared avionics computers | Not found | AC 20-170A |
| RTCA DO-311A | Lithium battery tests | Not found | AC 20-184A, Appendix G |
| SAE ARP4754B | Developing the aircraft and its systems | €342.99 before tax ([DIN Media](https://www.dinmedia.de)) | NASA SE Handbook; AC 20-174 [N], which covers the older 4754A |
| SAE ARP4761A | Safety assessment methods | €343 before tax (from our earlier research) | Fault Tree Handbook, AC 23.1309-1E |
| SAE ARP60493 | Electrical interference between systems | Not found | AC 20-190 |
| SAE AS6826 | Engine-area fire tests | Not found | AC 20-135A |
| SAE AS6858, AS6679 | Hydrogen fuel cells and fuelling | Not found | FAA hydrogen roadmap p.9 |
| ANSI/AIAA G-095A | Hydrogen system safety | Not found | NSS 1740.16 (cancelled predecessor) |
| ASTM F3230, F2490 | System safety; electrical load analysis | $101 and $91 (from our earlier research) | AC 23.1309-1E; AC 43.13-1B ch 11. **ASTM text is for people only** |

**A free file that AI must not open:** the FAA/Volpe [flight deck human factors report](https://rosap.ntl.bts.gov/view/dot/12411) (DOT/FAA/TC-16/56) reprints RTCA and SAE text. A person can read it. We removed our copy.

## What this means for certification-path.md

That file was not edited. These are suggested corrections.

| Statement there | What the documents say | Result |
|---|---|---|
| Obtain AC 23.1419-2D for icing | The FAA **cancelled it on 10 March 2020** (one-page memo AIR600-20-690-GM01). Use the AC 23.2010-1 route; AC 20-73A is still active | **Contradicted** |
| "They add engine failure on the water" (Part 25 seaplane rules) | AC 23-8C p.104 ¶1.c already asks for the effects of one engine failing on water, for multi-engine Part 23 airplanes | **Too narrow** |
| Old seaplane rules are a good free design guide | AC 23.2010-1 p.4 ¶6.1 lets applicants propose earlier provisions; ¶5.2 keeps the existing Part 23 circulars in effect | Confirmed, stronger |
| AC 23-8C covers water operations | pp.104-106: taxi, takeoff and landing up to the highest approved wave; spray across all loadings and at highest reverse power | Confirmed |
| Two adjacent flooded compartments at 5,000 lb or more; step factor 2.33 | 2016 rules, pdf 79-80 and 59; AC 23-17C p.85 | Confirmed |
| Not verified: current flutter, fatigue and composite circulars | Listed Active: AC 23.629-1B, AC 23-13A, AC 20-107B with Change 1 (status checked, text not read) | Gap closed |
| "G-2 papers. We could not open the FAA order" | AC 20-166A, pdf 2-3: G-1 is the certification basis, **G-2 is how compliance is determined**, G-3 environment, G-4 import/export | Gap closed |
| DO-178C through AC 20-115D; DO-254 through AC 20-152A | AC 20-115D p.3; AC 20-152A pp.1-2 (levels A-C only) | Confirmed |
| Catastrophic failures "extremely improbable" | AC 23.1309-1E p.23: under one in a billion per flight hour for the old commuter class, and no single failure may cause one. Whether Level 4 inherits this is for the FAA to agree | Number added |
| FAA AI pages were blocked | The roadmap was read; p.5 says industry lacks a method for assuring AI. No accepted route found | Consistent |

## Gaps and proposed fixes

| Gap | Proposed fix | Test that would prove it |
|---|---|---|
| No free hull-spray and salt test for turboprop amphibians | Combine AC 23-8C water runs with AC 20-124's coatings and video; add salt-rinse steps from the engine maker | Scale-hull spray runs first; later, engine power before and after salt exposure and rinse |
| The old gear warning rule covered landplanes only (AC 23-17C p.48) | Write our own requirement: the pilot confirms land or water, and the system checks it against gear position | Try every gear and surface combination on a bench rig, including sensor failures |
| No FAA circular found for propulsion batteries on Part 23 airplanes | Use EASA SC E-19 as a checklist and AC 20-184A Appendix G for fire spread; ask the FAA early | One-cell fire test in a representative pack, at a qualified lab |
| Electrical load analysis guides (Australia, New Zealand) blocked our tools | The owner opens [CASA AC 21-38](https://www.casa.gov.au/node/55070) [N] in a browser; use the X-57 layout meanwhile | Recreate the X-57 totals before doing ours |
| No verified free tutorial on data buses (how avionics boxes talk) | The owner downloads a maker's ARINC 429 or MIL-STD-1553 guide by hand | Two simulated boxes exchange a known message, with errors injected |
| Hydraulics and gear have only newcomer cover | Read the Airframe Mechanic Handbook when disk space allows | Hand-check one actuator's force and flow |
| No official copy found of the military cargo-restraint standard | Use Part 23 and AC 120-85B; ask a cargo engineer | Pull-test one tie-down and floor sample |
| Engine and propeller installation manuals not collected | The owner asks makers once engines are shortlisted | Check mounts, limits and salt-care terms against our layout |
| Canadian seaplane escape study would not open | The owner opens [SA9401](https://bst-tsb.gc.ca/eng/rapports-reports/aviation/etudes-studies/sa9401/sa9401.html) [N] | Timed exit trial in a mock-up, first dry, then with a specialist trainer |
| No guidance found on autonomous water landing | Keep AI advisory; use a simple monitor and pilot override | Simulator trials, with the monitor made to face bad AI commands |

## Not verified

- We read selected pages, not every document from cover to cover. Page pointers come from those readings or from contents pages.
- "No restriction found" means a word search of the text plus a look at the front pages. It is not legal advice. The SIDPAC paper and the DOE handbook have their own notices; check them before sharing copies.
- Pilot's Handbook ch 7 and 8 have 2016 creation dates inside the files. We found them at FAA chapter addresses, but did not compare them with the full 25C edition.
- The hydrogen standard's cancellation and replacement come from search results.
- RTCA prices are from search results. We could not confirm whether a DO-160H exists.
- Items marked [N] were not opened. Status for them, where given, comes from the FAA list.
- Free disk space dipped to about 4.3 GB during the work, so downloads paused until it was back above 5 GB.
