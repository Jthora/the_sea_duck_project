# Evidence packages: what to hand over at each step

*Research report. Last edited 2026-12-29 14:48 CST. Later corrections are in [decisions](../../decisions.md).*
Checked 29 December 2026. Rules were read from eCFR, current to 23 December 2026. This builds on [certification-path.md](../certification-path.md) (which rules apply) and [engineering-tools.md](../engineering-tools.md) (which software to use). It covers the paperwork between them: what must exist, in what form, and who must accept it. It is not legal advice.

**How to read it**
- **Rule**: the law says so. **Guidance**: a regulator, NASA or a test facility says so, but it is not law. **Judgement**: our own advice. FAA orders bind FAA staff; for us they are guidance, but they show what the person across the table will check.
- Numbers in [brackets] point to the sources in section 8. Every source there was opened unless marked otherwise.
- faa.gov opened this time, so the FAA orders, forms and circulars below were read directly. ASTM and ASME standards are paid documents. We confirmed titles and FAA acceptance, but did not read their text.

## The short version
1. **People accept evidence, not software.** An FAA specialist's 2023 slides say the FAA "approves the data, not the analytical technique" and keeps no list of approved codes [1]. EASA's draft memo says the same of its own role [2].
2. **Every package answers five questions:** What is claimed? About exactly which design? How was it shown? How wrong could it be? Who checked it and signed?
3. **The FAA has accepted a standard for checking structural computer models in Part 23:** ASTM F3601-23, "Structural Finite Element Model Verification and Validation" [3]. Buy it before doing any stress analysis meant for certification.
4. **AI can prepare almost every document here. It cannot sign or accept any of them.**
5. **Make first:** a reproducible sizing baseline, then a towing-tank request, then the model-flight file (section 7).

## 1. The ladder at a glance
| Step | Main package | Who accepts it | What usually gets it rejected (judgement) |
|---|---|---|---|
| 1. Uncrewed model flights | Flight-test file | Your remote pilot; the FAA only if you need a waiver, airspace approval or exemption | No stop conditions; model weight or balance not measured |
| 2. Tank and tunnel tests | Test request and model strength report | The facility's test manager | Vague goal; model too weak; test speeds the facility cannot reach |
| 3. University or DER review | Design review pack | The reviewers, in writing | Results without assumptions; no list of open problems |
| 4. FAA meeting and application | Briefing, then application with certification plan | FAA certification branch | Plan shows the applicant does not grasp the size of the job |
| 5. Experimental certificate | Form 8130-6 and program letter | FAA inspector or authorized designee | Program letter too vague to set safe limits |
| 6. Conforming test articles | Signed conformity statement and records | FAA inspector or designee | Part does not match its drawing, or changed after inspection |

## 2. Package contents, step by step
### Step 1: Subscale uncrewed flights
**Rule**
- Under 55 lb at takeoff, everything on board included ([107.3](https://www.ecfr.gov/current/title-14/section-107.3)). A certificated remote pilot is needed ([107.12](https://www.ecfr.gov/current/title-14/section-107.12)).
- Register the model ([48.100](https://www.ecfr.gov/current/title-14/section-48.100)) and broadcast Remote ID, for example with an add-on module ([89.105](https://www.ecfr.gov/current/title-14/section-89.105), [89.115](https://www.ecfr.gov/current/title-14/section-89.115)).
- Assess the site and brief the crew before flight ([107.49](https://www.ecfr.gov/current/title-14/section-107.49)). Limits include 87 knots and 400 ft ([107.51](https://www.ecfr.gov/current/title-14/section-107.51)). Report serious injury, or damage to others' property above $500, within 10 days ([107.9](https://www.ecfr.gov/current/title-14/section-107.9)).

| Deliverable | Contents | Format | Prepared by | Signs or accepts |
|---|---|---|---|---|
| Legal file | Pilot certificate, registration, Remote ID serial number, airspace approval if needed | PDF folder | Project lead | Remote pilot |
| Model definition | Drawing or CAD version, scale, measured weight, balance point, inertia | CAD, PDF, table | Model builder | Second person re-weighs |
| Test plan and cards | Goal, one change per flight, predicted result, limits, stop conditions | One page per card | Test engineer | Remote pilot can refuse |
| Risk assessment | Hazards, controls, spectators, water rescue, lost-link action | Table | Safety lead | Remote pilot |
| Data record | Raw logs, sensor calibration, video, wind and waves, faults | CSV plus notes | Data lead | Independent checker |

- **Examples opened:** AC 107-2A has risk-assessment tools (Appendix A) and a preflight checklist (Appendix E) [4]. AC 90-89C has a sample flight test card (Figure 2-2) [5]. It is written for amateur-built aircraft, so borrow its layout, not its authority.
- **Judgement:** research flights are not "strictly recreational". Do not rely on the hobby exception.
- A true dynamic model of a 17,500 lb aircraft must weigh 17,500 ÷ scale³. At 1/7 scale that is about 51 lb. Anything larger passes 55 lb.
- At 55 lb or more, the FAA route is an exemption under 49 U.S.C. 44807 [6], or an experimental certificate for the uncrewed aircraft under Order 8130.34D [7].

### Step 2: Towing-tank and wind-tunnel bookings
No aviation rule applies unless you want certification credit. The facility sets the terms.

| Deliverable | Contents | Prepared by | Signs or accepts |
|---|---|---|---|
| Test request, then requirements document | Question to answer, model type, scale, size, weight, top speed, waves, dates; then hardware, instruments, data needs and prioritized run list | Test engineer | Facility test manager |
| Model drawings | Model, mount, balance interface, reference area, length and moment center | Designer | Facility checks fit |
| Model stress report | Worst loads, method, stresses, safety factors, inspection results | Structures engineer | Facility |
| Prediction file, dated before the test | Expected value and uncertainty for every run | Analyst | Independent checker holds it |
| Contract file | Quote, work agreement, insurance, NDA if needed | Project lead | Both parties |

| Facility (guidance) | What it asks for |
|---|---|
| US Naval Academy tank form [8] | Scale, length, beam, displacement, top speed, test matrix, sketch. Its fastest carriage reaches 32 ft/s. It assumes 6 test hours a day and 15-20 minutes a run in the 380 ft tank. It is a form for its own students and faculty: use it as a template |
| University of Washington intake workbook, planning page and rates [9][10] | Reference dimensions, mounting, sensors. "In general", models should have a **safety factor of 5** for expected static loads. The customer pays for damage and must carry insurance. Scope and quote about 3 months out, contract about 1 month out. $995 an hour; its worked 5-day example costs $48,605 |
| NASA Ames high-speed tunnel guide [11] | Requirements document one week before the planning meeting, which is about 12 weeks before the test. Stress report 6 weeks before. Safety factor 4 on ultimate and 3 on yield strength. Too fast for us, but the best public template |

**Judgement: check speed before choosing scale.** Tank models run at full-scale speed ÷ √scale. If the aircraft lifts off at an assumed 75 knots (127 ft/s), a 32 ft/s carriage needs a model of about 1/16 scale or smaller. That model weighs only about 4 lb, so small weight errors matter. Ask for a faster tank, or accept data only up to a lower speed.

### Step 3: University or consultant design review
**Rule and guidance**
- A designated engineering representative (DER) may approve data within FAA limits ([183.29](https://www.ecfr.gov/current/title-14/section-183.29)). A *consultant* DER can work for clients.
- FAA Form 8110-3 is a DER's **only** way to approve technical data. They must not sign until all supporting data is available and understood [12].
- A DER's signature on *your* report is not FAA approval [12].
- **Example opened:** NASA NPR 7123.1D, Appendix G, Table G-6 lists entry and success criteria for a preliminary design review [13]. It is written for space projects; trim it.
- **Judgement:** a review before application is paid advice. It is still the cheapest place to find a fatal flaw. A university review carries no regulatory weight.

| Deliverable | Contents | Prepared by | Signs or accepts |
|---|---|---|---|
| Review charter | Exact questions, scope, what "pass" means, conflicts of interest | Project lead | Reviewers agree first |
| Design description | Three-view, weights, balance range, speeds, load paths, material choices | Designers | Discipline leads |
| Compliance matrix and analysis packages | Section 6 format; section 4 format, one per claim | Systems lead, analysts | Independent checker first, then reviewers |
| Issue list and review record | Known errors, missing data, untested assumptions. Each comment, answer, action, owner, closure date | Project lead | Each reviewer signs their own comments |

### Step 4: First FAA meeting and type-certificate application
- **Rule:** apply on the FAA's form with a three-view drawing and available basic data ([21.15](https://www.ecfr.gov/current/title-14/section-21.15)).
- **Guidance (Order 8110.4C, Change 7 [14]):** the application package must *also* include a certification plan. If the plan does not show you understand the scope, FAA staff are told to reject the application and consider another briefing.

| Deliverable | Contents | Prepared by | Signs or accepts |
|---|---|---|---|
| Familiarization briefing | Design, novel features, intended use, suppliers, schedule, planned designees | Project lead | No approval given; keep minutes |
| FAA Form 8110-12 | Applicant, product, model | Project lead | Authorized company official signs |
| Three-view and basic data | Dimensions, weights, engines, seats, speeds | Designers | Submitted with the form |
| Certification plan | The 11 items below | Certification lead | FAA certification branch |

- **The 11 plan items in Order 8110.4C, shortened:** general information; design description; intended operations; proposed certification basis; how compliance will be shown; document list with compliance checklist; test articles; continued safety after approval; schedule; DERs; other delegated work.
- **Examples opened:** the FAA's certification plan template in Word [15], and Form 8110-12 [16]. For Part 23, AC 23.2010-1 explains how to propose your own means of compliance [17].
- **Check by asking the FAA:** the posted Form 8110-12 is the June 2020 edition and shows a 2021 expiry date. Its block numbers do not match those in the order. Ask which edition to use.

### Step 5: Experimental certificate for a crewed prototype
**Rule:** [21.193](https://www.ecfr.gov/current/title-14/section-21.193) asks for the purpose, enough detail on the aircraft and tests, estimated flights or hours, flight areas, identification and three-views. The FAA may ask for more to protect the public. An R&D certificate lasts up to 3 years ([21.181](https://www.ecfr.gov/current/title-14/section-21.181)). Fly only over open water or sparsely populated areas ([91.305](https://www.ecfr.gov/current/title-14/section-91.305)).

| Deliverable | Contents | Prepared by | Signs or accepts |
|---|---|---|---|
| Registration, then FAA Form 8130-6 | Registration must be in place first. Form: aircraft, purpose, owner's statement that it was inspected and is airworthy | Owner | **Owner or agent signs**; an agent needs a notarized letter |
| Program letter | 21.193 items, project, duration, flights, areas and airports, high risks and how each is reduced | Test lead | FAA "neither approves nor disapproves" it, but uses it to set limits |
| Three-view; weight, balance and maintenance records | Dimensioned drawings or photographs; measured values for the actual aircraft | Designers, builder | FAA; records available at inspection |
| Safety case *(judgement: the FAA order's document list does not name one)* | Static test, ground vibration test, flutter margin, taxi results, envelope steps, emergency plan | Chief engineer | Independent review board, then the test pilot |

- **Example opened:** Order 8130.2M, effective 24 July 2026, Appendix C [18]. It covers letter content and includes a sample. Form 8130-6 is the January 2026 edition [19].
- **Traps:** do not mark the program letter "proprietary", because inspectors are told to return it. An experimental certificate is not evidence that the design meets Part 23.

### Step 6: Conforming test articles
"Conforming" means the part matches its drawings, materials and process documents. Without it, a test earns no certification credit. **Rule:** the applicant inspects first, and nothing may change between that inspection and the FAA test ([21.33](https://www.ecfr.gov/current/title-14/section-21.33)). A statement of conformity is required for each aircraft or part presented ([21.53](https://www.ecfr.gov/current/title-14/section-21.53)).

| Deliverable | Contents | Prepared by | Signs or accepts |
|---|---|---|---|
| Released design data | Drawings, build files, material and process specifications, revision list | Design office | FAA engineer or DER reviews |
| Test plan | Items tested, equipment, calibration, required conformity, rules addressed, step-by-step method, pass/fail limits | Test engineer | **FAA approves before the test** |
| Request for conformity, Form 8120-10 | What to inspect | FAA, or a DER where permitted | FAA |
| Inspection record | Measured dimensions, material and powder batches, machine, settings, heat treatment, scans, every deviation | Inspector | Company quality lead |
| Statement of conformity, Form 8130-9 | Article, drawing revision, deviations | Applicant | **Responsible manufacturing official signs**; FAA or designee records its own findings on Form 8100-1 |
| Witnessed test record and report | Raw data, photos, results against limits | Test lead | FAA-authorized witness signs the test record |

- Before official certification flight tests, the FAA reviews your own test results and issues a Type Inspection Authorization, Form 8110-1 [14].
- **Example opened:** Form 8130-9, July 2025 edition, with a filled-in sample [20].
- **For printed parts (guidance):** inspectors are told to look for a specification for each special process, traceability from raw material to part, and statistical or other evidence that the process gives consistent parts [14]. *Judgement:* give each printed section a "birth record" linking design file, slicer version, machine, operator, powder batch, build log, witness samples and scan.

## 3. Making a simulation believable
| Word | Plain question | Typical evidence |
|---|---|---|
| **Code verification** | Does the software solve its equations correctly? | Known-answer problems, repeated for each version |
| **Solution verification** | Did *this run* solve them accurately enough? | Finer meshes, small residuals, balanced forces |
| **Validation** | Are they the right equations for the real thing? | Comparison with a physical test not used for tuning |
| **Uncertainty** | How far off could the answer be? | A range covering inputs, mesh, model and test error |
| *Example* | *Both can disagree:* a hull drag run can be fully converged (verified) and still wrong because spray was left out (not validated) | |

### Which documents matter
| Document | Status | Use for us |
|---|---|---|
| ASTM F3601-23 | On the FAA's Part 23 accepted list from 18 Nov 2026, under 23.2235 [3] | **First choice for stress models.** Search excerpts say it covers aircraft up to 19,000 lb and excludes checking the software's own code; full text not read |
| AC 20-146A, Change 1 | FAA guidance, active; covers seat crash simulation only [21] | Best public list of report contents (section 12). Copy the structure |
| AC 23.629-1B | FAA guidance, 2004, written for the older rule [22] | Flutter model compared with a ground vibration test, then used for flight-test planning |
| AC 25.307-1 | FAA guidance, Part 25 only [23] | Principle: models of complex structure are reliable only when validated by full-scale tests |
| EASA CM-S-014 | **Still proposed.** Issue 01 draft, July 2020; consultation closed. EASA's list (file dated August 2026) says "CRD review", meaning comments are being handled. No final version found [2][24] | Clear free textbook; CS-25 structures only; do not cite as accepted policy |
| NASA-STD-7009B and handbook NASA-HDBK-7009B | Active NASA standard, March 2024 [25]; handbook approved February 2026 [26] | Best free checklist: intended use, criticality, limits, input origins, warnings, reviews. The handbook adds a worksheet and a section on AI models. Not FAA requirements |
| ASME VVUQ 10, 20, 40 (formerly V&V) [27] | Paid voluntary standards | 10: solid mechanics. 20: fluid flow, with numbers for error. 40: medical devices; borrow only its idea that more risk needs more proof |

### Numbers people will ask for
- **Mesh study:** use at least three meshes. NASA's tutorial applies a safety factor of 1.25 to the error estimate with three or more grids, and 3.0 with only two [28].
- **Match with tests:** the EASA draft calls ±5% on deflection, ±10% on strain and ±10% on vibration frequency commonly acceptable. It says these are not hard limits [2]. Agree yours before the test.
- **Blind prediction:** the EASA draft says analysts should not see validation test data before they predict [2].
- **Stay inside the tested range:** NASA requires a visible warning on results used outside it [25].
- **Rule reminder:** Part 23 needs an *accepted* means of compliance ([23.2010](https://www.ecfr.gov/current/title-14/section-23.2010)). The FAA list says it is meant for traditional airplanes and may need changes for novel designs [3]. Printed primary structure may well count as novel (judgement).

### When AI does the work
**What authorities say.** The FAA's AI roadmap warns that AI content "can be inaccurate, misleading, or entirely false". Companies stay responsible for showing compliance "regardless of how those artifacts are created" [29]. NASA says AI models used to predict behaviour need the same credibility checks as other models, with test data kept separate from training data [26]. We found no FAA instruction specific to AI-drafted compliance reports. Our working rules (judgement):
1. **A named person owns every result.** "The AI did it" is never an entry in the signature block.
2. **Record the AI's part:** model name and version, date, task given, files changed, and what a person altered afterwards.
3. **AI writes scripts; ordinary software produces the numbers.** No number may come only from chat text.
4. **Open every cited source.** Check quoted rules against eCFR.
5. **A second AI is a useful critic, not an independent check.** Independence means a different person plus a different method, test or hand calculation.
6. **Test the checker.** Plant a known error now and then, such as a wrong unit, and see whether review finds it. **Keep failed runs and rejected results.** Hiding them makes the good ones look better than they are.
7. **Learned shortcuts such as NeuralFoil are for exploring.** Confirm final values with a physics code and a test.

## 4. The reproducible analysis package
**Definition (judgement):** a stranger with the folder, and no help from the author, gets the same key answers within a stated tolerance and can see why they should be trusted.

```text
AP-012_hull-step-load_revB/
  README.md            claim, result, status, how to run in one command
  report.pdf           one-page summary plus detail (section 5)
  inputs/              geometry export, loads, materials, each with source and units
  model/               scripts, solver settings, mesh recipe
  environment/         lock file or container digest, OS, processor, solver version
  verification/        known-answer cases, mesh study, residuals, force balance
  validation/          test data source, comparison plot, tested range
  results/             key numbers (CSV), plots, full solver logs with warnings
  review/              checker's own calculation, comments, answers, sign-off
  ai-use.md            which parts AI produced and how they were checked
  MANIFEST.sha256      fingerprint of every file, including large ones stored elsewhere
```

| Item | Minimum to pass |
|---|---|
| Design link | Git commit and drawing revision. A changed design marks the package "out of date" |
| Inputs | Every value has a unit, source and range. No unexplained numbers |
| Software | Exact version, never "latest". On a Mac use a lock file; in the cloud use a container named by its digest, a fixed fingerprint [30], not a tag that can move |
| Mesh and convergence | Three mesh levels, the key result at each, estimated error, picture of the critical area. Residual plot *and* a plot showing the key result has settled |
| Checks | Hand estimate, units, total weight, reactions equal applied loads, every solver warning explained. The three inputs that move the answer most, and by how much |
| Re-run | Another person runs it from a fresh copy. Suggested tolerance: 0.1% for simple scripts; for flow solvers, less than the stated mesh error |
| Reviewer record | Name, qualification, relation to author, date, what was checked, what was not |
| Storage | Keep inputs, final model and key outputs for the life of the design. Huge flow fields may be deleted if they can be recreated |

| Class: match effort to consequence (judgement) | Used for | Needs |
|---|---|---|
| A. Explore | Comparing ideas | README, inputs, versions |
| B. Decide | Freezing a shape, building a model, booking a test | A, plus mesh study, hand check, second-person re-run |
| C. Prove | Flight safety or certification | B, plus validation test, uncertainty, qualified independent reviewer, method agreed with the FAA or DER |

## 5. One-page analysis report template
```text
ANALYSIS REPORT  No. ____  Rev __  Date ______  Class A / B / C   Status: draft / checked / released
 1. CLAIM          One sentence that could be proved false.
 2. DECISION       What this result will be used for. What happens if it is wrong?
 3. REQUIREMENT    Rule or requirement number; accepted means of compliance; agreed with whom?
 4. DESIGN         Drawing / CAD revision ______  Git commit ______
 5. METHOD         Theory, software and exact version, why it suits this problem
 6. INPUTS         Loads, materials, geometry: value | unit | source | range
 7. ASSUMPTIONS    Each with its reason and likely effect (safe side / unsafe side / unknown)
 8. VERIFICATION   Known-answer case ____  Mesh 1/2/3 results ____  Error ± ____
 9. VALIDATION     Test ____  Difference ____ %  Is our case inside the tested range? Y / N
10. RESULT         Value ____ ± ____   Limit ____   Margin ____  (strength: strength ÷ required load − 1; not negative)
11. SENSITIVITY    Three inputs that matter most
12. LIMITS         Do NOT use this result for: ____   Unexplained warnings: ____
13. AI USE         Tool and version ____  Parts produced ____  How checked ____
14. PACKAGE        Location ____  Fingerprint ____  Command to re-run ____
Prepared by (person) ________  Independently checked by ________  Method used to check ________
Approved by ________           FAA/DER finding, if any: form no. ____ (separate document)
```

## 6. Compliance matrix example
The columns follow the compliance checklist in the FAA's template [15]. Rule wording was checked in eCFR and accepted standards in the FAA's November 2026 table [3]. The evidence and document names are **our proposals**. Nothing here has been agreed with the FAA. Template codes: AN analysis, GT ground test, FT flight test, T engineering certification test, DR design review, CI compliance inspection.

| Rule | What it requires, shortened | Accepted standard or route | How we would show it | Planned documents | Finding by | Status |
|---|---|---|---|---|---|---|
| [23.2310](https://www.ecfr.gov/current/title-14/section-23.2310) Buoyancy | 80% more buoyancy than needed at maximum weight in fresh water; stays afloat without capsizing after likely flooding | ASTM F3061 does **not** cover it. FAA says former 23.751, 23.755 and 23.757 (amendment 23-63) may be used, or propose another | AN volume and flooding cases; T flooding test | Buoyancy report; flooding test plan and report | FAA or DER | Open: confirm route |
| [23.2220](https://www.ecfr.gov/current/title-14/section-23.2220) Ground and water loads | Loads from taxi, takeoff, landing and handling, in normal and adverse attitudes | F3116/F3116M-24, with F3331-18(2023) for water loads | AN formula loads; tank and drop tests as support | Water loads report; tank test report | FAA or DER | Open: buy standards |
| [23.2235](https://www.ecfr.gov/current/title-14/section-23.2235) Strength | Carry limit loads without harmful permanent bending; carry ultimate loads | F3114-21, with F3601-23 for computer models | AN stress model; T static test of a conforming airframe | Stress report; model validation report; static test plan and report | FAA or DER | Not started |
| [23.2245](https://www.ecfr.gov/current/title-14/section-23.2245) Aeroelasticity | No flutter, control reversal or divergence at or sufficiently beyond design speeds, including critical failures | F3093/F3093M-24e1; F3232/F3232M-25a for controls | AN flutter; GT ground vibration; FT flutter flights | Flutter report; vibration test report; flight flutter report | FAA or DER | Hire specialist |
| [23.2260](https://www.ecfr.gov/current/title-14/section-23.2260) Materials and processes | Consistently sound parts; approved specification where close control is needed; design values based on statistics from enough tests | F3114-21. *Our reading:* printing needs an added, FAA-agreed plan | T coupons to sub-assemblies; CI process checks | Print process specification; design values report | FAA; DER only if authorized | Raise at first meeting |

**How to use it:** one row per rule *paragraph*. No row closes without a document number, revision and named finder. The amendment level goes in its own column in the real version. A closed row reopens when its design changes.

## 7. What to make first (judgement)
1. **Sizing baseline package.** Wrap [the sizing calculator](../../../tools/sizing/sea_duck_sizing.py) in the section 4 folder. Add a one-page mission statement, a three-view, a weight and balance table and the first matrix. Every later package depends on these numbers. *Done when another person reproduces the takeoff weight from a fresh copy.*
2. **Towing-tank request package.** Goal, hull lines, scale and speed check, run matrix, model strength note and sealed predictions. *Done when a facility can quote from it without a follow-up call.*
3. **Model-flight test file.** Legal folder, measured model data, ten test cards, risk table and data format. *Done when the remote pilot agrees to fly it and knows every stop condition.* The step 3 review pack is then mostly a collection of these three.

**Not verified**
- Text of any ASTM or ASME standard. The F3601 scope comes from search excerpts because seller pages blocked access.
- Whether EASA finalized CM-S-014 after August 2026, and whether the June 2020 Form 8110-12 is still the accepted edition.
- Any facility's availability, or willingness to test a seaplane hull. Nobody was contacted.
- How the FAA will treat AI-prepared evidence or printed primary structure. Ask at the first meeting.

## 8. Sources opened
- **[1]** FAA, *M&S Issues in the FAA*, 2023 workshop slides; authors' views, not policy: https://www.faa.gov/aircraft/air_cert/design_approvals/dah/m_s_issues · **[2]** EASA proposed CM-S-014 Issue 01: https://www.easa.europa.eu/sites/default/files/dfu/proposed_cm-s-014_modelling_simulation_-_for_consultation.pdf · **[3]** FAA, *Part 23 Accepted Means of Compliance Based on ASTM Consensus Standards*: https://www.faa.gov/aircraft/air_cert/design_approvals/small_airplanes/small_airplanes_regs/part_23_moc · **[4]** AC 107-2A: https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_107-2A.pdf
- **[5]** AC 90-89C: https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_90-89C.pdf · **[6]** FAA, Section 44807: https://www.faa.gov/uas/advanced_operations/certification/section_44807 · **[7]** Order 8130.34D (2017; current status not checked): https://www.faa.gov/documentLibrary/media/Order/FAA_Order_8130.34D.pdf · **[8]** US Naval Academy planning form, August 2026: https://www.usna.edu/Hydromechanics/NAHL_Experiment_Planning_And_Preparation_Form_2026.pdf
- **[9]** University of Washington intake workbook: https://www.uwal.uw.edu/files/2026/02/UWAL_Test_Intake.xlsx · **[10]** https://www.uwal.uw.edu/plan-your-test/ and https://www.uwal.uw.edu/files/2026/09/UWAL-EXTERNAL-rate-guide-September-2026-V8.pdf · **[11]** NASA Ames test planning guide, Rev. 8.1: https://www.nasa.gov/wp-content/uploads/2023/11/a027-9391-xb2-tpg-rev8.1.pdf · **[12]** Order 8110.37G, DER Handbook, 17 September 2026: https://www.faa.gov/documentLibrary/media/Order/Order_8110.37G.pdf
- **[13]** NPR 7123.1D, Appendix G: https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=AppendixG · **[14]** Order 8110.4C Change 7, paragraphs 2-3, 2-4, 2-6 and 5-3: https://www.faa.gov/documentLibrary/media/Order/Order_8110.4C_CHG_7.pdf · **[15]** FAA certification plan template: https://www.faa.gov/sites/faa.gov/files/aircraft/air_cert/design_approvals/dah/pscp_template.docx · **[16]** Form 8110-12: https://www.faa.gov/documentLibrary/media/Form/FAA_Form_8110-12.pdf
- **[17]** AC 23.2010-1: https://www.faasafety.gov/files/events/SO/SO35/2021/SO35105695/AC_23_2010-1.pdf · **[18]** Order 8130.2M: https://www.faa.gov/documentLibrary/media/Order/Order_8130.2M.pdf · **[19]** Form 8130-6: https://www.faa.gov/documentLibrary/media/Form/FAA_Form_8130-6.pdf · **[20]** Form 8130-9: https://www.faa.gov/documentLibrary/media/Form/FAA_8130-9.pdf
- **[21]** AC 20-146A Change 1: https://www.faa.gov/documentLibrary/media/Advisory_Circular/20-146A_CHG_1.pdf · **[22]** AC 23.629-1B: https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC23-629-1b.pdf · **[23]** AC 25.307-1: https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25.307-1.pdf · **[24]** EASA memo status list and consultation page: https://www.easa.europa.eu/en/downloads/17491/en and https://www.easa.europa.eu/en/document-library/product-certification-consultations/proposed-certification-memorandum-modelling
- **[25]** NASA-STD-7009B: https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf · **[26]** NASA-HDBK-7009B (cover says approved; page headers still say draft): https://standards.nasa.gov/system/files/tmp/NASA-HDBK-7009B_Final%2002-03-2026.pdf · **[27]** ASME VVUQ brochure, March 2026: https://www.asme.org/getmedia/c9d712f3-cc5b-4326-b6e4-bd53c50ed9a6/ASME-VVUQ-Standards-Portfolio-Brochure-3-2026_FINAL.pdf · **[28]** NASA Glenn grid convergence tutorial: https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html
- **[29]** FAA, *Roadmap for Artificial Intelligence Safety Assurance*, Version I: https://www.faa.gov/media/82891 · **[30]** Docker, image digests: https://docs.docker.com/dhi/explore/security-concepts/digests/
