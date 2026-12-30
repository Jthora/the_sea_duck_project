# Reference library 4: airframe engineering and physics

*Research report. Last edited 2026-12-29 15:58 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 29 December 2026. **54 PDFs, 243 MB**, are in `references/airframe/` (kept on this computer, not in git). Links, terms and fingerprints are in [airframe.csv](../../../data/library/airframe.csv).

**How to read it**
- Bold file names are local, under `references/airframe/`. Other items are links only.
- **PDF p.** counts from the file's first page. **Printed p.** is the number on the sheet.
- **Level:** Start = readable by a newcomer. Work = needs some engineering. Data = tables or test results to look things up in.
- **Text:** S = searchable. P = searchable but garbled in places. I = treat as page pictures. **For P and I, never copy a number from the text; read the page image.**
- **[N]** = we did not open it. **†** = general knowledge, not checked here. Local items were opened and their key parts read, not studied cover to cover.

## 1. Short answer
1. **Start with three things:** the seaplane handbook, Marchman's aerodynamics book and the FAA weight handbook. All are free and written for non-engineers or first-year students.
2. **Seven of our eight validation cases are covered on this computer.** The eighth, V-05 (thin-web beams), is a 43 MB link. See section 4.
3. **NACA's 1930s-50s flying-boat reports are still the best free hull data we found.** Nothing newer and free replaces them.
4. **One useful finding.** NACA's table of 12 flying boats includes the Sikorsky S-43: 17,800 lb, close to our weight, with a hull bottom only **7.5 ft wide**. Our 12.6 ft bottom would be loaded far more lightly than any boat in that table (section 6). This supports the narrow planing bottom proposed for P2.
5. **Free sources are thin on** current metal strength data, static-test practice, printed aluminum in salt water, and twin-boom flutter.

## 2. Learning path for the owner
Times are our estimates.

### First ten hours: the ideas
| Order | Read | Hours | You will then understand |
|---|---|---|---|
| 1 | Seaplane handbook, chapters 2-3 (`references/systems/seaplane/faa-h-8083-23_ch1-3_seaplane-basics.pdf`) | 1 | Steps, chines, displacement, planing, waves |
| 2 | **vt_aerodynamics-and-aircraft-performance-3e**, chapters 1 and 4 | 3 | Lift, drag, stall, thrust needed. Skip the derivations |
| 3 | **faa-h-8083-1_weight-and-balance**, chapters 1-2 (PDF pp. 15-32) | 1.5 | Why the balance point matters (P7) |
| 4 | **naca-wr-l-731**, all 9 pages, mainly Table I | 0.5 | What real flying-boat proportions look like |
| 5 | **vt_aerospace-structures**, chapter 1 and sections 2.1-2.4 | 1.5 | What skins, frames and spars do; the speed-load diagram |
| 6 | **mit-3.11_fatigue**, then **nasa-tm-4720** introduction | 1.5 | Why parts crack, and what flutter is |
| 7 | Corrosion circular, chapters 2 and 4 (`references/systems/maintenance/faa-ac-43-4b_corrosion-control.pdf`) | 1 | Why salt water shapes every joint |

### First month: enough to question an AI agent's work
| Week | Read | Then do |
|---|---|---|
| 1 | Marchman chapters 6, 7 and 9 (range, takeoff, sizing) | Repeat one worked example by hand, then check the sizing tool the same way |
| 2 | **usna-en400** chapters 3-4 (PDF pp. 96-190): floating, stability, flooding | Work out by hand how deep a simple box floats (P3) |
| 3 | **vt_aerospace-structures** chapters 3 and 11; **nasa-rp-1228** first half | Read the margin of safety on one simple bolted joint |
| 4 | **nasa-tp-1435** (scale models); **baker_fe-meaningful-results** | Write a one-page checklist for accepting any simulation |

Refresh physics and mathematics as needed: section 3.10.

### Reference shelf: open when the job arrives
| Job | Open |
|---|---|
| AP-001 weight | FLOPS, GASP, TM-110392 |
| AP-002 S-40 hull | TN 512 (already in `references/tn512.pdf`), WR W-70 |
| Step 3 layout | TR 824, WR L-731, WR L-410 |
| Step 5 flooding | EN400 |
| Step 6 stability and flutter | TR 927, WR L-25, TM-4541, TM-100492, TR 966 |
| Step 7 printed joint | RP-1228, CR-112235, NASA-STD-6030 |
| Step 8 hull model | TP-1435, WR W-70, WR L-468 |

## 3. The library by topic
"Supports" gives plan steps and problem numbers.

### 3.1 Whole-aircraft design and weight (`design-and-weight/`)
| Item | Question it answers | Most useful part | Level | Text | Supports |
|---|---|---|---|---|---|
| **faa-h-8083-1_weight-and-balance** ([FAA](https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf)) | How is balance worked out and kept in limits? | Ch. 2, PDF p. 21; ch. 5, p. 49 | Start | S | P7, step 5 |
| **nasa-tm-2017-219627_flops-weights** ([NASA](https://ntrs.nasa.gov/citations/20170005851)) | What does each part weigh? | Wing PDF p. 15, fuselage p. 29, gear p. 31. Has general-aviation versions | Work | S | P1, AP-001 |
| **nasa-cr-152303-v5_gasp-weights** ([NASA](https://ntrs.nasa.gov/citations/19810010566)) | The same, from smaller aircraft | Wing and body trends, PDF pp. 38-50; includes a tail-boom weight term, p. 47 | Data | P, microfiche | P1, AP-001 |
| **nasa-tm-110392_wing-fuselage-weight** ([NASA](https://ntrs.nasa.gov/citations/19960025262)) | Can weight be built up from loads, not trends? | Comparison with real aircraft, PDF pp. 24-38. Large transports only | Work | S | P1 |
| **glasgow-2012_seaplane-conceptual-design** ([Glasgow](https://theses.gla.ac.uk/4030/)) | How do seaplane sizing steps fit together? | Section 3.3.2, PDF pp. 46-51. Master's thesis: use for method, not numbers | Work | S | P1, P2 |
| Loftin, [NASA RP-1060](https://ntrs.nasa.gov/citations/19800020744) (243 MB) | How do weight, wing and power fit a mission by hand? | Chapters 5-7, propeller aircraft | Start-Work | S | Steps 2-3 |

None of the three weight methods has a hull, step, float or ramp term that we saw. Those must be added and tested against real amphibians, as AP-001 plans.

### 3.2 Aerodynamics, stability and control (`aerodynamics/`)
| Item | Question it answers | Most useful part | Level | Text | Supports |
|---|---|---|---|---|---|
| **vt_aerodynamics-and-aircraft-performance-3e** ([Virginia Tech](https://vtechworks.lib.vt.edu/handle/10919/96525)) | How does an aircraft fly, climb, cruise and take off? | Ch. 1, 4, 6, 7, 9 | Start | S | Steps 2, 6 |
| **naca-tr-824_airfoil-data** ([NASA](https://ntrs.nasa.gov/citations/19930090976)) | Which wing section, and what is its exact shape? | Choosing root and tip: printed pp. 51-52. Coordinates: from printed p. 99. Includes the 230 series | Data | P in tables | Steps 3, 6 |
| **naca-tr-938_flap-data** ([NASA](https://ntrs.nasa.gov/citations/19930092003)) | How much lift do slotted and double-slotted flaps add? | Summary PDF pp. 32-33; tables pp. 19 and 27 | Data | S | P5, P9 |
| **naca-tr-927_flying-qualities** ([NASA](https://ntrs.nasa.gov/citations/19930091992)) | What makes an aircraft pleasant and safe to fly? | Effect of propellers on stability, printed pp. 3-6 | Work | S | Step 6 |
| **naca-wr-l-25_propeller-slipstream-stability** ([NASA](https://ntrs.nasa.gov/citations/19930092551)) | How do I estimate the destabilizing effect of propellers? | The whole report: 27 pages of formulas | Work | S | Step 6 |
| **nasa-tm-4541_propeller-wash-on-flapped-wing** ([NASA](https://ntrs.nasa.gov/citations/19940025432)) | What does propeller wash do to a wing with flaps down? | Concluding remarks PDF p. 7; tables pp. 9-11 | Data | S | Step 6, P9 |
| **nasa-1975_drag-cleanup** ([NASA](https://ntrs.nasa.gov/citations/19760003912)) | Where does careless detail add drag? | All 18 pages: leaks, cooling, exhausts | Start-Work | S | AP-001 |
| **nasa-tm-4074_naca-0012** ([NASA](https://ntrs.nasa.gov/citations/19880019495)) | Is our wing-section tool right? | Tables I-V, PDF pp. 8-16 | Data | S | V-07 |

Bigger cases, links only: [TN 1677](https://ntrs.nasa.gov/citations/19930082315) tapered wings; [TN D-4983](https://ntrs.nasa.gov/citations/19690007971) full-size twin with power; [TN 1649](https://ntrs.nasa.gov/citations/19930082266) powered twin-boom model (36 MB). [Toolchain report 3](../toolchain/3-air-and-water-simulation.md) explains how to use each.

### 3.3 Hull and water (`hydrodynamics/`)
| Item | Question it answers | Most useful part | Level | Text | Supports |
|---|---|---|---|---|---|
| Seaplane handbook, [ch. 1-6](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/seaplane_handbook) (local in `references/systems/seaplane/`) | What do pilots need from a hull? | Ch. 2-3; ch. 4 for takeoff and porpoising | Start | S | P2, P6 |
| **usna-en400_ship-stability-notes** ([Naval Academy](https://www.usna.edu/NAOE/academics/en400.php)) | Does it float level, upright, and when flooded? | Hydrostatics PDF p. 96; stability p. 138; damage p. 162; free water p. 167 | Start-Work | S | P3, step 5 |
| **naca-wr-l-731_loading-afterbody-correlation** ([NASA](https://ntrs.nasa.gov/citations/19930093018)) | How wide and long should the hull bottom be? | Table I, PDF p. 6; figure 2, p. 8 | Data | P | P2, step 3 |
| **naca-wr-l-410_forebody-spray-criteria** ([NASA](https://ntrs.nasa.gov/citations/19930092500)) | How long must the front of the hull be to control spray? | Table I, PDF p. 9 | Work | P | P6 |
| **naca-tn-1091_main-spray-full-size** ([NASA](https://ntrs.nasa.gov/citations/19930081715)) | How high does spray reach at the propellers? | All 15 pages | Work | I | P6 |
| **naca-wr-l-468_porpoising-stability** ([NASA](https://ntrs.nasa.gov/citations/19930093639)) | Which hull changes cure bouncing? | Summary, first pages: step depth about 8% of beam, or vents near the keel | Work | P | P2, step 8 |
| **naca-wr-l-282_optimum-hull** ([NASA](https://ntrs.nasa.gov/citations/19930093019)) | How do we trade air drag against water behaviour? | Summary and design principles | Work | P | P2 |
| **naca-wr-w-70_general-resistance-tests** ([NASA](https://ntrs.nasa.gov/citations/19930092996)) | How should hull drag be tested and plotted? | Figures 7-8 | Work | P | AP-002, step 8 |
| **naca-tn-2876_v-bottom-planing** ([NASA](https://ntrs.nasa.gov/citations/19930083757)) | Is our planing calculation right? | Table I (20°) PDF pp. 9-12; Table II (40°) pp. 13-16 | Data | P in tables | V-02 |
| **naca-tr-1103_water-impact** ([NASA](https://ntrs.nasa.gov/citations/19930092141)) | How hard does the water hit? | Limits of the theory PDF p. 21; comparison with tests p. 22 on | Work | P | P5, V-08 |
| **naca-tn-2583_impact-pressure-distribution** ([NASA](https://ntrs.nasa.gov/citations/19930083405)) | Where on the bottom is pressure highest? | Proposed procedure and its limits, PDF pp. 12-14 | Work | I | P5 |
| **naca-rm-sl9g01_jrs-1-landing-loads** ([NASA](https://ntrs.nasa.gov/citations/20090026524)) | What loads did a real 19,000 lb flying boat see? | Tables I-IV, PDF pp. 12-15 | Data | S | V-08, P5 |
| **naca-rb-l5f15_float-impact-loads** ([NASA](https://ntrs.nasa.gov/citations/19930092987)) | A second impact check, with the float's shape given | Tables and figures from PDF p. 4 | Data | P | V-08 |
| **naca-rm-l7e14_albatross-rough-water-landing** ([NASA](https://ntrs.nasa.gov/citations/20050019391)) | How much worse are waves? | All 14 pages | Data | P | P5 |

Good next reports, links only: [TR 543](https://ntrs.nasa.gov/citations/19930091618) hulls for small amphibians (26 MB); [TR 766](https://ntrs.nasa.gov/citations/19930091845) hull family with air and water drag (84 MB); [WR L-475](https://ntrs.nasa.gov/citations/19930093028) Goose tank tests; [TN 923](https://ntrs.nasa.gov/citations/19930081652) porpoising from the pilot's seat; [TN 678](https://ntrs.nasa.gov/citations/19930081428) wing-tip floats **[N]**; [RM L6I03](https://ntrs.nasa.gov/citations/20050019374) local pressures up to 200 psi.

### 3.4 Structures and joints (`structures/`)
| Item | Question it answers | Most useful part | Level | Text | Supports |
|---|---|---|---|---|---|
| Alderliesten, [Introduction to Aerospace Structures and Materials](https://books.open.tudelft.nl/home/catalog/book/197) (33 MB, CC BY-NC-SA) | What are aircraft made of, and why? | Read online; few equations early on | Start | S | All structure work |
| **vt_aerospace-structures** ([Virginia Tech](https://vtechworks.lib.vt.edu/handle/10919/102306)) | How do I calculate loads, bending, shear and buckling? | Loads PDF p. 21; thin walls p. 45; buckling p. 329 | Work | S | Steps 5-6 |
| **naca-tn-3785_stiffened-panel-strength** ([NASA](https://ntrs.nasa.gov/citations/19930084529)) | When does a stiffened skin fail? | Methods by stiffener type; design charts from PDF p. 28 | Work | I | P5, V-06 |
| **naca-tn-3782_buckling-composite-elements** ([NASA](https://ntrs.nasa.gov/citations/19930084506)) | When does a stiffener itself buckle? "Composite" here means built-up shapes, not carbon fibre | Charts | Data | I | V-06 |
| **nasa-sp-8007_cylinder-buckling** ([NASA](https://ntrs.nasa.gov/citations/20205011530)) | Will a round boom crumple? | Section 4, from PDF p. 39 | Work | S | P4 |
| **nasa-rp-1228_fastener-design** ([NASA](https://ntrs.nasa.gov/citations/19900009424)) | Which bolt or rivet, how tight, and will it corrode? | Corrosion PDF p. 9; design criteria p. 21; rivets p. 30 | Start-Work | S | P8, step 7 |
| **nasa-cr-112235_bonded-double-lap-joints** ([NASA](https://ntrs.nasa.gov/citations/19740005082)) | How strong is a glued joint, and when does it peel? | Conclusions, PDF pp. 55-56 | Work | S | P8, step 7 |
| **nasa-tp-2012-217584_t-stiffened-panel** ([NASA](https://ntrs.nasa.gov/citations/20120011954)) | Can we predict when a one-piece panel fails? | Predicted against measured, PDF p. 29 | Data | S | V-06 |

Too large to store; download when stress work starts: thin-web beams, method [TN 2661](https://ntrs.nasa.gov/citations/19930083335) (67 MB) and tests [TN 2662](https://ntrs.nasa.gov/citations/19930083352) (43 MB, V-05); flat-plate buckling [TN 3781](https://ntrs.nasa.gov/citations/19930084505) (41 MB); [NASA TM X-73305](https://ntrs.nasa.gov/citations/19760071125) structures manual, volume 1 (29 MB), whose loads and buckling methods can stand in for part of Bruhn.

### 3.5 Fatigue and cracks (`fatigue/`)
| Item | Question it answers | Most useful part | Level | Text | Supports |
|---|---|---|---|---|---|
| **mit-3.11_fatigue** and **mit-3.11_fracture** ([MIT](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/)) | Why do parts break below their strength? | Both in full: 28 pages | Start | S | P8 |
| **faa-ct-93-69-v1_damage-tolerance-handbook** ([copy](https://everyspec.com/DOT/CT93-69_VOL-I_37876/)) | How do we set inspection intervals? | Old and new approaches PDF p. 31; crack life p. 158 | Work | S | P8 |
| **nasa-tm-83200_crack-stress-formulas** ([NASA](https://ntrs.nasa.gov/citations/19810023035)) | How severe is a crack at a hole? | The equations | Data | S | Crack tools |
| **nasa-tm-85787_crack-growth-prediction** ([NASA](https://ntrs.nasa.gov/citations/19840014911)) | How accurate can a prediction be? | PDF pp. 8-9: about 30% on life | Data | S | Crack tools |

Deeper: the US Air Force [Handbook for Damage Tolerant Design](https://afgrow.net/applications/DTDHandbook/), free online; we opened its contents page only.

### 3.6 Flutter and vibration (`flutter/`)
| Item | Question it answers | Most useful part | Level | Text | Supports |
|---|---|---|---|---|---|
| **nasa-tm-4720_flight-flutter-history** ([NASA](https://ntrs.nasa.gov/citations/19960004074)) | What is flutter and how is it tested safely? | All 22 pages | Start | S | P4 |
| **mit-16.20_vibration-multi-mass**, **mit-16.20_vibration-beams** ([MIT](https://ocw.mit.edu/courses/16-20-structural-mechanics-fall-2002/)) | What are vibration modes? | Both in full: 41 pages | Work | S | P4, step 6 |
| **nasa-tm-x-56678_propeller-whirl-review** ([NASA](https://ntrs.nasa.gov/citations/19660012890)) | Why can an engine wobble itself loose? | Abstract PDF p. 2; conclusions p. 23 on | Work | P | P4 |
| **nasa-tn-d-1807_propeller-whirl-test** ([NASA](https://ntrs.nasa.gov/citations/19630009775)) | Is our whirl calculation right? | Table II, PDF pp. 23-24 | Data | P | P4 |
| **nasa-tm-100492_agard-445-6** ([NASA](https://ntrs.nasa.gov/citations/19880001820)) | Is our flutter tool right? | Mode shapes from PDF p. 9; measured flutter tables pp. 51-52; wing size p. 53 | Data | S | V-03 |
| **naca-tr-966_wing-with-mass** ([NASA](https://ntrs.nasa.gov/citations/19930092029)) | How does an engine's position change flutter? | Table I, PDF p. 10 | Data | S | V-04 |

A third check case, link only: [NASA/TP-2015-218765](https://ntrs.nasa.gov/citations/20150014000) recomputes NACA's classic 1935 flutter results with modern methods (26 MB).

### 3.7 Materials, salt water and printed metal (`materials/`)
| Item | Question it answers | Most useful part | Level | Text | Supports |
|---|---|---|---|---|---|
| FAA AC 43-4B (local in `references/systems/maintenance/`) | How does corrosion start, and where? | Theory PDF p. 12; galvanic table p. 52 | Start | S | P8 |
| **msfc-std-3029a_stress-corrosion-metals** ([NASA](https://standards.nasa.gov/standard/msfc/msfc-std-3029)) | Which metals crack in salt under steady load? | Aluminum: high resistance PDF p. 31, moderate p. 36, low p. 38 | Data | S | P8 |
| **nasa-std-6030_printed-metal** ([NASA](https://standards.nasa.gov/sites/default/files/standards/NASA/Baseline/0/2021-04-21_nasa-std-6030-approveddocx.pdf)) | What must be controlled and tested for printed metal? | Test counts: Table 13, PDF p. 97; part classes, section 4 | Work | S | P8 |
| **nasa-rp-1351_laminated-composites** ([NASA](https://ntrs.nasa.gov/citations/19950009349)) | How do layered composites carry load? | Sections II-III | Work | S | Alternative skins |

Links only:
- **Three years of tidewater exposure on aircraft metals, including riveted and mixed-metal samples:** [TN 736](https://ntrs.nasa.gov/citations/19930081498) and [TN 842](https://ntrs.nasa.gov/citations/19930081609) (40-46 MB each). Old alloys, but the joint lessons fit us.
- **Metal strength data:** [MIL-HDBK-5J](https://everyspec.com/MIL-HDBK/MIL-HDBK-0001-0099/MIL_HDBK_5J_139/) **[N]**, 2003, cancelled, 70 MB. Useful for early sizing. Certification needs its paid successor, MMPDS.
- **Printed titanium fatigue test data:** [AM Bench 2025-03 slides](https://ntrs.nasa.gov/citations/20250010298).

### 3.8 Trustworthy simulation (`simulation-practice/`)
| Item | Question it answers | Most useful part | Level | Text | Supports |
|---|---|---|---|---|---|
| **baker_fe-meaningful-results** ([arXiv](https://arxiv.org/abs/1811.05753)) | How do I avoid fooling myself with a structural model? | Checking results, PDF pp. 19-24 | Start | S | V-05, V-06 |
| **nasa-cr-4675_fe-model-checks** ([NASA](https://ntrs.nasa.gov/citations/19950020950)) | Which checks should every whole-aircraft model pass? | Step-by-step procedure, PDF p. 15 on. Written for Nastran | Work | S | Global model |
| **nasa-std-7009b_models-and-simulations** ([NASA](https://standards.nasa.gov/standard/nasa/nasa-std-7009)) | How do we report how far a result can be trusted? | Reporting PDF p. 35; scoring p. 62 | Work | S | Every V- case |
| [ITTC ship CFD guideline 7.5-03-02-03](https://www.ittc.info/media/8165/75-03-02-03.pdf) | What mesh and settings suit a hull at the water surface? | Mesh p. 6; free surface p. 15 | Work | S | V-01, P2 |
| [Turbulence Modeling Resource](https://tmbwg.github.io/turbmodels/) | Is our airflow solver set up right? | Standard test cases. Moved to this address in February 2026 | Data | web | OpenFOAM, SU2 |

### 3.9 Testing (`testing/`)
| Item | Question it answers | Most useful part | Level | Text | Supports |
|---|---|---|---|---|---|
| **nasa-tp-1435_scale-model-rules** ([NASA](https://ntrs.nasa.gov/citations/19790022005)) | How heavy and fast must a model be? | Worked example PDF p. 31; free-flying model table p. 44 | Start-Work | S | Step 8 |
| **nasa-2024_x-57-ground-vibration-test** ([NASA](https://ntrs.nasa.gov/citations/20240011864)) | What happens in a real vibration test? | Summary, PDF p. 25: control surfaces were the least well predicted | Work | S | P4, stage 5 |
| **naca-tr-1178_strain-gauge-load-calibration** ([NASA](https://ntrs.nasa.gov/citations/19930090978)) | How do strain gauges become load measurements? | Method, from PDF p. 5 | Work | S | Stages 4-5 |

Also: NACA's own towing tank, [TR 470](https://ntrs.nasa.gov/citations/19930091544) (23 MB), link only. For an early vibration test method, [TM-88272](https://ntrs.nasa.gov/citations/19870018222) (19 MB).

### 3.10 Physics and mathematics refreshers (web; too large to store)
| Item | Use it for | Licence |
|---|---|---|
| [OpenStax University Physics, volume 1](https://openstax.org/books/university-physics-volume-1/pages/preface) | Forces, energy, rotation, fluids, vibration | CC BY-NC-SA 4.0 |
| [OpenStax Calculus, volume 1](https://openstax.org/books/calculus-volume-1/pages/preface) | Rates and areas | CC BY-NC-SA 4.0 |
| [Engineering Statics: Open and Interactive](https://engineeringstatics.org/) | Balance of forces; the base of all stress work | Not checked |
| [Leishman, Introduction to Aerospace Flight Vehicles](https://eaglepubs.erau.edu/introductiontoaerospaceflightvehicles/) | One readable book covering nearly every topic here, including flutter and wind tunnels | CC BY-NC-ND 4.0 |

## 4. Where each validation case is
| Case | File | Look at |
|---|---|---|
| V-01 S-40 hull | `references/tn512.pdf` | Tables I-II |
| V-02 V-bottoms | **naca-tn-2876** | PDF pp. 9-16 |
| V-03 AGARD wing | **nasa-tm-100492** | PDF pp. 9-32 (mode shapes), 51-53 (flutter data, wing size) |
| V-04 Wing with weight | **naca-tr-966** | PDF p. 10 |
| V-05 Thin-web beams | Link: [TN 2662](https://ntrs.nasa.gov/citations/19930083352) | Needs TN 2661 for the method |
| V-06 Stiffened panel | **nasa-tp-2012-217584** | PDF p. 29. NASA's catalogue lists it as 217583; the cover says 217584 |
| V-07 NACA 0012 | **nasa-tm-4074** | PDF pp. 8-16 |
| V-08 Landing loads | **naca-rm-sl9g01**, **naca-rb-l5f15** | PDF pp. 12-15; p. 4 on |

## 5. Paid books worth having
Contents are general knowledge (†) unless stated. Borrow first: try interlibrary loan. Never use pirated scans. Check the publisher's terms before loading a paid book into an AI tool.

| Priority | Book | What it uniquely offers |
|---|---|---|
| 1 | Raymer, *Aircraft Design: A Conceptual Approach*, 7th ed., 2024. [$204.95 at one seller](https://www.aircraftspruce.ca/catalog/bvpages/aircraft-design-concept-7e.php) (search result) | The whole design process in one place, including a short seaplane section |
| 2 | Gudmundsson, *General Aviation Aircraft Design* | Worked methods at our size; seaplane appendix |
| 3 | Niu, *Airframe Structural Design* | Pictures of how real joints, frames and cut-outs are built. Best for a visual learner |
| 4 | Bruhn, *Analysis and Design of Flight Vehicle Structures* | The hand methods a certification engineer expects to see |
| 5 | Roskam, *Airplane Design*, Part V | Weight breakdowns of many real aircraft, for P1 |
| 6 | Hoerner, *Fluid-Dynamic Drag* | Drag of almost any shape or detail. McKinney's NASA paper above calls it "the Bible on the subject" |
| 7 | Faltinsen, *Hydrodynamics of High-Speed Marine Vehicles* | Modern planing and slamming theory |

Buy Raymer first. Borrow the rest until a specific job needs them.

## 6. Worked example of using the library
Hull loading is CΔ = weight ÷ (water density × beam³), with sea water at 64 lb/ft³. WR L-731 Table I lists 12 flying boats, from **0.44 to 1.05**.

| Hull bottom width at 19,000 lb | CΔ (our calculation) | Compared with the table |
|---|---|---|
| 12.6 ft (3.84 m), our full body width | 0.15 | A third of the lowest boat |
| 9.05 ft (2.76 m) | 0.40 | Just below the lowest |
| 7.9 ft (2.41 m) | 0.60 | Middle of the range; the S-43 is 0.66 |

**What it means:** NACA's proportion rules do not cover a bottom as wide as our cargo body. **Solution:** a planing bottom about 8-9 ft wide under the wider body (P2). **Test:** include both widths in the scale-model plan. This is a first check, not a design choice.

## 7. Gaps and what to do
| Gap | Way forward |
|---|---|
| No free, current metal strength data | MIL-HDBK-5J for early sizing; buy MMPDS access before detailed design |
| No twin-boom flutter test | Our own flexible boom-and-tail model (P4) |
| No hull with a rear ramp | Model test, ramp open and closed (P3) |
| No free guide found to full-scale static testing | Ask a structures DER for a sample test plan; a person must do this |
| No printed-aluminum salt-water fatigue data found | Add salt-aged samples after the plastic joint trial (P8) |
| No open book on seaplane design as a whole | Combine Gudmundsson, EN400 and section 3.3 |
| Hull weight has no free formula here | Cranfield thesis below; check it against real amphibians |

**Get by hand in a browser.** These sites refused our automated download, and we did not work around it. All **[N]**:
- [Cranfield 1999 PhD](https://dspace.lib.cranfield.ac.uk/handle/1826/9945) on waterborne and amphibious aircraft. Its summary promises mass equations for flying boats. **Most valuable missing item for P1.**
- [CAA Report 45](https://apps.dtic.mil/sti/pdfs/ADA955270.pdf), simplified flutter prevention. Good background, but our layout may not use its shortcut.
- [Damage tolerance handbook, volume II](https://rosap.ntl.bts.gov/view/dot/93458), airframes.
- [AG-300 volume 14](https://apps.dtic.mil/sti/pdfs/ADA444990.pdf), NATO introduction to flight testing.
- AGARD Corrosion Handbook [volume 1](https://apps.dtic.mil/sti/pdfs/ADA160638.pdf) (case histories) and [volume 2](https://apps.dtic.mil/sti/pdfs/ADA181680.pdf).

## 8. Rights and markings
- NASA's catalogue lists every NASA and NACA file here as public, with public use permitted. Older hull reports still show "Restricted" or "Confidential" headings; their covers say the classification was cancelled or that they are now unclassified.
- **Do not republish:** the Glasgow thesis (personal study only) and the Bäker paper (author keeps the rights). MIT, *Aerospace Structures* and OpenStax are non-commercial: do not copy their text or figures into anything sold.
- EN400 is openly posted, but we found no licence statement.
- The damage-tolerance and stress-corrosion files came from EverySpec, a public mirror. Compare them with official copies before citing them in certification work.

## 9. Not verified
- Paid-book contents, editions other than Raymer's, and all current prices.
- Every item marked [N]; the licence of *Engineering Statics*; terms of the ITTC guide.
- Link-only reports were read as NASA's text versions, in part. Page images were not checked.
- Most NASA and NACA scans open normally but give minor file-structure warnings. TN 2876 has extra bytes before its PDF header, as NASA serves it; a strict program may refuse it.
- Whether any 1930s-50s method would be accepted by a certification authority today.
- Reading times are estimates.
