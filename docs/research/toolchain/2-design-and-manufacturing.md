# From one resizable model to an accepted, sealed structure

*Research report. Last edited 2026-12-29 14:47 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 29 December 2026. This builds on [engineering-tools.md](../engineering-tools.md) (tool licences, Mac fit) and [certification-path.md](../certification-path.md) section 7 (printed-airframe rules). It covers what happens *after* the shape is chosen: drawings, print files, inspection records and assembly.

**How to read this.** Numbers in [brackets] are sources opened for this review. **†** = general knowledge, not confirmed on an opened page. **‡** = seen only in search results; the page blocked access or was not opened. "Our recommendation" means engineering judgement that a qualified engineer must review. No tool was installed or run.

## Short answer
1. **Keep the design as scripts, and release it as frozen files.** ESP holds the resizable aircraft. build123d turns each cut-out section into a detailed part. The thing people build and inspect to is a frozen STEP file plus a drawing with the same number and revision.
2. **Start with drawing plus model, not model only.** The FAA allows a 3D model to be the official design, but asks for a signed agreement, an approved procedures manual and round-the-clock FAA access first [1].
3. **Use free tools now. Add Onshape when the first controlled drawing is needed.** It runs in a browser on an 8 GB laptop, exports tolerances inside STEP AP242, and offers eligible startups up to five free seats for a year [2][3]. FreeCAD cannot yet export those tolerances [4].
4. **Fasten every critical joint, even if it is also bonded.** Inspection cannot yet reliably find a weak glue joint [5]. Sealant keeps water out; it is not counted as strength.
5. **Record the process, not only the part.** Any unplanned edit to a print file at the machine counts as a defect under NASA's printing standard [6].

## 1. The chain at a glance
| Step | Tool | File it creates | Who accepts it, and as what |
|---|---|---|---|
| Aircraft shape, section cuts, joint planes | ESP | `.csm` script, `.egads`, `.step` | The team, as design input. Not a build document |
| Detailed part | build123d | `.py`, `.step`, `.3mf` | Released STEP: part of the design data |
| Drawing | FreeCAD TechDraw, later Onshape | PDF drawing, or STEP AP242 with tolerances | **FAA or its designee, as type design data** ([14 CFR 21.31](https://www.law.cornell.edu/cfr/text/14/21.31)) |
| Release and change control | Git, later Onshape or Teamcenter X | Release tag, change record, drawing list | FAA and auditors, as proof of configuration |
| Print preparation | Slicer or printer maker's software | Project file, machine build file | Quality team, as a frozen process |
| Printing | Printer | Machine log, test pieces, traveler | Quality team, as process evidence |
| Inspection | CMM, scanner, CT, test lab | Measurement, CT and test reports | Inspector, as **conformity evidence** ([14 CFR 21.33](https://www.law.cornell.edu/cfr/text/14/21.33)) |
| First article | AS9102 Forms 1, 2, 3 | First-article report | Customer or quality manager |
| Assembly | Traveler, leak and load tests | Signed assembly record | Inspector, then statement of conformity ([14 CFR 21.53](https://www.law.cornell.edu/cfr/text/14/21.53)) |

No software output is "certified". A person accepts each record against an approved requirement.

## 2. Handing over from ESP or OpenVSP to detailed CAD
STEP is the neutral file format every CAD system reads. It carries finished shapes, not the recipe that made them.
| Information | ESP to STEP | OpenVSP to STEP | build123d to STEP |
|---|---|---|---|
| Exact curved surfaces, closed body | Kept, if the model is a solid | Surfaces kept, but **no closed body in the basic export**: parts pass through each other uncut [7]. Use its Trimmed Surfaces analysis | Kept |
| Names and colors | Faces: only the attribute called `Name`, as far as we could see in the source code [8]; colors optional, `putColors=1` [10] | Not checked | Part names and colors kept [9] |
| Other tags (material, thickness, load) | **No code found that writes them** [8] | Lost† | Lost† |
| Size parameters and build steps | **Lost**† | **Lost**† | **Lost** (they stay in the Python file)† |
| Tolerances, datums, finish notes | Never existed | Never existed | No support found |
| Units | Check every time | You must choose units and accuracy at export [7] | Set in the export call [9] |

**Hand-off rules (our recommendation)**
1. ESP exports only the *boundary* of each section: skin surface, cut planes, joint lines and datum points. The detailed part is then built in build123d from those surfaces.
2. Next to every STEP file, write a small `.json` file with what STEP drops: parameters, units, material, design loads, tool versions and the Git commit.
3. After import, compare volume, area, center of gravity and overall size with the source. Reject differences above 0.1% (a starting value).
4. **A released part never changes by itself.** A resize creates a new revision that must be checked and approved again.
5. Use ESP as the master and OpenVSP only for quick studies. Two masters will disagree.

## 3. Which CAD system for certifiable work?
**No regulation we found names a required CAD brand.** 14 CFR 21.31 asks for drawings, specifications and a list of them. The FAA circular on 3D models asks how data is protected, approved, found and kept readable for the life of the product [1]. A small free tool with strong control beats an expensive tool without it. The big systems earn their price later, with large assemblies and suppliers.

US list prices, 29 December 2026, before tax:
| Tool | Price per user | Startup offer | 8 GB laptop | Accepted artifact | Verdict |
|---|---|---|---|---|---|
| **build123d** | Free | n/a | Yes | STEP, 3MF, drawing views as DXF/SVG [11] | **Now**: detailed parts by script |
| **FreeCAD 26.3** | Free | n/a | Yes | PDF drawing, STEP. **No tolerance import or export in STEP AP242**: both are open requests from May 2026 [4] | **Now**: drawings, viewing, mass check |
| **Onshape** | Standard $1,500/yr; Professional $2,500/yr; Free plan is public and non-commercial [2] | Up to 5 free seats for one year; can reapply yearly. New customers building their own hardware only [2] | Yes, browser | Drawing PDF; STEP AP242 with machine-readable tolerances [3] | **Phase 2 choice** |
| **Fusion** | $680/yr launch offer to 27 January 2027, then $1,150/yr for Professional ‡ | $150 for 3 years, 10 or fewer staff, under $100,000 revenue ‡ | Yes† | Drawing PDF, STEP, machine code | Good for machining; not our release system |
| **SolidWorks** | $2,820, $3,456 or $4,716/yr [12] | First year free if accepted, then discounts; up to 3 years [13] | No, Windows† | Drawing PDF. Tolerances in AP242 need a separate MBD licence ‡ | Good if a partner already uses it |
| **CATIA** | From $7,229/yr (Mechanical Designer) [14] | None found | No, Windows† | Drawing, 3D-annotated model | Only if a partner requires it |
| **NX** | About $239/month for the entry level ‡; higher levels by quote | "Over 90%" off for 2 years, then the discount shrinks yearly. Bundle includes NX X Design Premium and one Teamcenter X Standard seat [15] | No, Windows† | Drawing, AP242 model, full release record | **Phase 3 choice** if assemblies outgrow Onshape |

**Three warnings about Onshape**
- **Script limit:** Professional allows 5,000 programming calls per user *per year*; Standard and Free allow 2,500 [16]. AI agents can use that up in days. Generate shapes locally and use Onshape for drawings, tolerances and release.
- **Export control:** support for US export rules (ITAR/EAR) is listed only on the separately priced Government plan [2]. Get legal advice before uploading controlled data.
- **Young feature:** built-in tolerancing arrived in February 2026 and began in Part Studios only, not assemblies [17]. Test it before relying on it.

## 4. Drawing, model, or both?
**Model-based definition** (MBD) means dimensions, tolerances and notes live inside the 3D model. **Semantic** means software can read them, not just people.
| | 2D drawing only | **Drawing + STEP (recommended start)** | Model only (MBD) |
|---|---|---|---|
| What rules the shape | Printed dimensions | STEP for the shape; drawing for tolerances, material, process, inspection | STEP AP242 |
| Fits printed organic shapes | Poorly | Well | Best |
| Regulator effort | Lowest | Low; model and drawing must agree [1] | Agreement, approved procedures manual, training, 24-hour FAA access [1] |
| Inspection | By hand | By hand plus scan | Can feed measuring machines directly |
| Main trap | Curves cannot be described | Two files drift apart | Once approved, inspectors may not convert it to paper without approval [1] |

**The standards, in plain words**
| Standard | What it controls | Buy when |
|---|---|---|
| ASME Y14.100 and Y14.5-2018 | General drawing practice; tolerance symbols and their meaning | Phase 2 (about $139 and $249 ‡) |
| **ASME Y14.46-2022** | Notes special to printed parts, such as supports and data packages for the as-built and finished part [18][19] | Phase 2: often missed, and written for us |
| ASME Y14.41; Y14.24, Y14.34, Y14.35 | Tolerances on 3D models; drawing types, parts lists, revisions† | When moving to MBD; phase 3 |

**Check the file, not the promise.** STEP AP242 is itself a standard, now in its fourth edition [20], and CAD systems support it unevenly†. NIST's free STEP File Analyzer reports whether tolerances in a STEP file are machine-readable and well formed [21]. It needs Windows 10 and Excel, so run it on a rented Windows machine.

## 5. Numbers, drawing tree, weight and change control
**Part numbers (our recommendation).** Use short numbers with almost no meaning built in, because meanings change.
- `SD1-2001-01`: aircraft, drawing number, version (`-01` left, `-02` right). Revision is a separate letter: `Rev A`.
- If a new version cannot be swapped with the old one, give it a **new number**, not a new revision. Each printed piece also gets a serial number, such as `SN 0007`. The FAA requires a unique serial number on parts with a mandatory life or inspection interval ([14 CFR 45.15](https://www.ecfr.gov/current/title-14/section-45.15)(c)).

**Drawing tree.** One top drawing lists the assemblies; each assembly lists its parts, down to every fastener and sealant: `SD1-0001 Aircraft` → `SD1-1000 Hull` · `SD1-2000 Wing and boom joints` · `SD1-3000 Booms` · `SD1-4000 Tail` · `SD1-5000 Wing` · `SD1-9000 Process specifications`.

**Weight and balance.** Keep one table with a row per part: number, quantity, mass, center of gravity (x, y, z), and status.
- Status moves from *estimated* to *calculated* to *weighed*. Suggested growth allowance: 15%, 8%, then 0% (placeholders for a weights engineer to replace).
- build123d and FreeCAD's new Mass Properties command [22] give calculated values. Printed parts must still be weighed: rough skin and sealant add mass.
- **Accepted artifact:** a weight statement. The traditional form, MIL-STD-1374, was cancelled in favor of SAWE RP-8 ‡. A script should fail the release if weight or balance leaves its limits.

**Change control and PLM.** PLM (product lifecycle management) software records what was approved, by whom, and which aircraft has it.
| Choice | Cost, 29 Dec 2026 | Gives you | Limits |
|---|---|---|---|
| **Git + LFS + signed tags** | Free tier | Full history, reviews, file fingerprints. A new workbench brings Git into FreeCAD [23] | No part structure; approvals need a written rule. Fine for phases 1–2 |
| **Onshape Professional** | In the plan [2] | Drawings, parts and customizable release approvals together | Vendor cloud: export everything at each release |
| OpenBOM | $30, or $90 with revisions and change orders, per seat per month billed yearly [24] | Parts lists across CAD systems | Another cloud service |
| Aras Innovator Community | No licence fee; up to 50 named users for small production use [25] | Full PLM on your own server | Needs Windows and SQL Server, and someone to run it |
| Teamcenter X | By quote; change management starts at Standard, not Essentials [26] | Industry-grade record | Cost and training |

**Working rules:** one authority per part; nobody approves their own work; AI agents may propose a release but never approve one; every release exports STEP, PDF and a SHA-256 fingerprint list to storage the team owns. The last rule answers the FAA's question about data surviving a dead software vendor [1].

## 6. Splitting the structure into printable sections
### What has been done before
| Example | What it shows | What it does not show |
|---|---|---|
| **Saab and Divergent fuselage**: over 5 m, 26 printed metal parts [27], joined and bonded by robots without dedicated tooling [28] | Our basic idea works at small-aircraft size. It passed proof loading [27] | Uncrewed. Flight was planned for 2026; **we found no report that it flew** |
| **MAMBO boat**, about 6.5 m: printed in Milan and Birmingham, joined in a third place into one sandwich hull [29]; 50 sections and 26 knots ‡ | Two print sites can feed one watertight hull | A boat, not an aircraft. The sections were also laminated, so the joints are not bare |
| **NASA Integral Airframe Structures** program [30] | One-piece skin and stiffener panels matched or beat conventional ones on weight and structural integrity. The cheapest design **fastened separate frames** to them | Machined, not printed |

No certified crewed aircraft with a mainly printed airframe was found ([certification-path.md](../certification-path.md) section 7).
### Choosing a joint
| Joint | Strengths | Weaknesses | Use it for |
|---|---|---|---|
| **Bolted or riveted** | Inspectable, removable, familiar | Holes start fatigue cracks; leaks unless sealed | Boom, wing and engine fittings; removable sections |
| **Bonded only** | Light, smooth, naturally sealed | Weak bonds cannot be reliably detected [5]. Surface preparation is everything | Ducts, fairings, non-critical parts |
| **Hybrid: bonded and fastened** | Sealed and stiff; fasteners take over if the bond fails | Heavier. Do not add the two strengths together† | **Default for hull and boom sections** |
| **Friction-stir welded** | Continuous and watertight | In one study of printed Scalmalloy, heat treatment raised the metal from about 400 to 500 MPa, but welded joints stayed near the as-printed level [31]. Needs heavy fixtures | Flat, straight seams, after our own tests |
| **Fusion welded** | Cheap, familiar | Heat distortion and pores† | Tooling, test rigs |

**The key rule.** FAA composite guidance quotes a former Part 23 rule. If a bonded joint's failure could destroy the aircraft, do one of three things: use design features that stop the bond opening too far, load-test every production joint, or prove an inspection method that ensures joint strength. The FAA says that third option has not been reliably shown at production scale [5]. It was written for composites; *our reading* is to apply it to bonded metal too.

**So size the fasteners to carry limit load (the highest load expected in service) with the bond completely failed.** FAA tests on composites found fasteners do slow or stop a growing disbond, but only once it reaches the fastener, and hole clearance affects how well they work. Two fasteners stopped a crack in about 2 inches, one in about 5 [32]. Place closely spaced rows near joint ends and ream the holes to fit.
### Stopping cracks
- End each printed skin panel at a joint, and bolt separate frames across it, so a crack cannot run around the hull.
- Give every main load at least two paths, and test with one path cut. If an area cannot be inspected, redesign it.
### Alignment and tolerances across many printers
1. **Print rough, machine the interfaces.** Leave 1–3 mm of extra metal on joint faces and holes (starting value). As-printed surfaces only matter where nothing mates.
2. **Three datum pads per section**, machined first. Every later measurement starts from them.
3. **Drill final holes at assembly**, or machine both sides from the same datums.
4. **Control the glue gap.** FAA tests from 0.010 to 0.160 inch (0.25–4 mm) found that thicker bonds are weaker, though less so than feared [33]. Aim near 0.25 mm and set the allowed range by test.
5. **Measure, then shim.** Scan both sections and calculate the gap *before* they meet. Never pull parts together with bolts.
6. **Qualify each printer.** Industry guidance requires a statistical comparison before a second machine is treated as equal [34]. In a three-machine study of one nickel alloy, dimensions matched, but fatigue life differed slightly, possibly because of heat treatment [35]. **Send all sections through the same heat-treatment recipe and track the furnace too.**
### Sealing the hull
Proven float practice is a good starting point. Wipaire's repair manual uses PR-1422 or an equivalent sealant and sets rivets "wet" with polysulfide sealant between all parts. Its bulkheads keep a leak inside one bay [36]. NASA's sealing specification calls sealant standard practice between touching surfaces of different metals [37].
1. Pressure-test each printed section alone; printed metal can leak through its own pores†.
2. Seal mating faces, every fastener, and the inside edges. Keep carbon fiber off aluminum, and isolate titanium fasteners†.
3. Leak-test each bay with water, then low-pressure air or tracer gas. Record it by bay, and repeat after load tests. Leave access for resealing.

**Patent warning.** Divergent holds an active US patent on printed parts joined by vacuum-drawn, injected adhesive [38]. Get a patent check before copying that method.

## 7. Printing: files and process records
**3MF** is the best open print format: shape, units, colors, part numbers and notes in one file. It is now ISO/IEC 25422:2025 [39]. build123d can write part numbers and notes into it [40]. STL carries only triangles, without units†. A 3MF normally holds triangles too, so record the allowed deviation from the STEP file (for example 0.02 mm).
| Record | Made by | Accepted as |
|---|---|---|
| Part production plan: orientation, supports, recipe, inspection | Engineer, in a template | The frozen process, once approved |
| Slicer project and machine build file | PrusaSlicer or OrcaSlicer for models†; printer maker's software for metal† | The "same file every time" proof, by fingerprint |
| Material certificate and powder or filament log | Supplier and shop | Material traceability |
| Machine log; witness coupons (test bars printed beside the part) | Printer; test lab | Log: supporting evidence, **not proof alone**. Test bars: acceptance evidence for that build |
| Traveler (step-by-step sign-off sheet) | Shop | The part's life story |

**Free rulebook to copy: NASA-STD-6030.** It is written for spacecraft but free to read. It requires version control, a file fingerprint whenever a file leaves the controlled system, a defect report for unplanned file edits or interruptions, and test bars built with each independent build [6]. An unplanned interruption goes to an engineer, not the operator. For contracts, aerospace buyers also use **SAE AMS7003A** for metal powder-bed printing [41] and **ISO/ASTM 52920** for print sites ‡.

## 8. Inspection tools
| Tool | Answers | Outputs | Accepted? | Cost and fit |
|---|---|---|---|---|
| Calipers, scale | Right size and weight? | Inspection sheet | **Yes**, if calibrated | Buy now |
| **CloudCompare 2.14.0** [42] | Where does the scan differ from the design? | Color map, distances | Screening only | Free; runs on a baseline laptop |
| ZEISS INSPECT, free version | Same, with inspection reports ‡ | Report | Yes, once the method, scanner and operator are validated | Free version cannot edit finished steps and reads only neutral CAD files [43]; Windows† |
| **CMM** (touch-probe measuring machine) | Are datums, holes and faces in tolerance? | Measurement report, ideally QIF, a free open format [44] | **Yes: the main dimensional evidence** | Hire a calibrated lab |
| **CT scan** | Are there hidden pores or cracks? | CT volume, defect report | Yes, if the smallest detectable flaw is proven on parts with known flaws | Hire. No reliable aerospace price found. Thick metal limits it |
| Dye penetrant, ultrasonic | Surface cracks; thickness and bonds | Signed inspection report | Yes, by qualified inspectors† | Hire |

**Scan-to-CAD** (rebuilding CAD from a scan) is design input only: useful for reference parts, never a way to redefine a bad part. Split large sections so every critical region *can* be CT-scanned or reached by ultrasound. That is a design rule, not a later inspection problem.

## 9. Quality system
- **What the law asks:** a production certificate needs a written quality system: design control, supplier control, inspection, calibration, defect handling and records. Records are kept at least 5 years, and 10 for critical components ([14 CFR 21.137](https://www.ecfr.gov/current/title-14/section-21.137)).
- **What the industry asks:** AS9100. Its successor, **IA9100:2026, was published on 19 December 2026**; the transition plan is expected in 2027 [45]. Do not pay for AS9100 Rev D certification now without asking the auditor about the change.
- **First article inspection (AS9102):** a full check of the first production part. Form 1 lists the part, Form 2 materials and special processes, Form 3 every measured feature [46].
- **The trap for a printer fleet:** a change of process, location, tooling, material or machine program triggers at least a partial new first article [46]. *Our reading:* moving a part to another printer site does so too. Qualify a small set of printers per critical part, not the whole army.

**Sequence:** write simple procedures now; use certified suppliers for the first flight-worthy metal; seek our own certification only when we run a factory.

## 10. Recommended toolchain by phase
| | **1. Now, on a laptop** | **2. Scale model** | **3. Full-scale parts** |
|---|---|---|---|
| Shape master | ESP | ESP | ESP for shape; frozen interfaces |
| Detailed parts | build123d | build123d | build123d, plus Onshape or NX |
| Definition | FreeCAD drawing + STEP | **Onshape** drawing + STEP AP242 | Drawing + AP242; model-only after an FAA agreement |
| Control | Git, LFS, StrictDoc, weight table | Add Onshape release approvals | Onshape Professional **or** Teamcenter X, with approved procedures |
| Print | 3MF; trial joints in plastic | 3MF, slicer project, printer logs, test bars | Certified metal supplier, frozen build files, production plan |
| Inspect | Calipers, scale | Scanner + CloudCompare | CMM, CT, penetrant, test lab |
| Quality | Checklists | Practice AS9102 forms | AS9100/IA9100 suppliers; full first article |
| Software cost | $0 | $0 if accepted as a startup; otherwise $2,500 per user per year | Quote; budget after a partner is chosen |
| **Leave when** | The fitting in section 11 passes its paper drill | Printed hull bays seal, and two printers make swappable sections | Test joints meet predicted strength, and a designee accepts the records |

**Timing tip:** apply for the Onshape startup plan when the first drawing is ready for release, not before. The offer is for new customers and runs one year at a time [2].

## 11. Worked example: one boom-to-wing fitting
`SD1-2001-01`, the left front fitting joining boom to wing spar. It is among the most critical parts on the aircraft. Practice the *paperwork* with it early, but fly a conventionally machined version until printed strength data exist. The same drawing system serves both.
| # | Step | Tool | File created | Accepted by |
|---|---|---|---|---|
| 1 | State the need | StrictDoc | `REQ-STR-014.sdoc` | Lead engineer |
| 2 | Set size and position | ESP | `sea_duck.csm` (commit recorded) | Lead engineer |
| 3 | Export boundary | ESP | `SD1-2001_interface_A.step`, `.json` | Checker: size and volume match |
| 4 | Loads at the joint | Loads tools | `LDS-2001_A.csv` | Loads engineer |
| 5 | Model the part | build123d | `sd1_2001.py`, `SD1-2001-01_A.step` | Checker |
| 6 | Check strength, one bolt missing, fatigue | CalculiX | `STR-2001_A.inp`, `.frd`, `.pdf` | Stress engineer; later a designee |
| 7 | Update weight | Script | `mass_properties.csv` | Weights owner |
| 8 | Draw it | FreeCAD or Onshape | `SD1-2001_A.pdf`; AP242 file in phase 2 | Checker, then approver |
| 9 | Check the AP242 file | NIST analyzer | `SD1-2001-01_A_sfa.xlsx` | Checker |
| 10 | Release | Git or Onshape | `ECO-0031.pdf`, `SHA256SUMS`, tag `SD1-2001-01_A` | **Approver (not the author)** |
| 11 | Plan the print | Template | `PPP-2001_A.pdf` | Materials and quality |
| 12 | Add supports, extra metal, test bars | Print software | `BLD-2001_A.3mf`, machine build file, fingerprints | Quality: frozen |
| 13 | Print | Printer | `SN0007_machine.log`, `SN0007_traveler.pdf`, photos, powder certificate | Operator and inspector |
| 14 | Heat treat, remove, machine | Suppliers | Furnace chart, certificates, CNC program | Quality |
| 15 | Test the bars | Test lab | `SN0007_coupons.pdf` | Materials engineer |
| 16 | Look inside and at the surface | CT, penetrant | `SN0007_ct.pdf`, CT data, `SN0007_pt.pdf` | Qualified inspector |
| 17 | Measure | CMM, scan | `SN0007_cmm.qif`, `.pdf`, `SN0007_scan.ply` | Inspector |
| 18 | Handle any defect | Form | `NCR-0012.pdf`: use, repair or scrap | Engineer **and** quality |
| 19 | First article | AS9102 forms | `FAI-2001-01_A_Form1.pdf`, `Form2`, `Form3`, numbered drawing | Quality manager, customer |
| 20 | Accept the part | Record | `SN0007_CoC.pdf` (certificate of conformity), marked part, actual weight | Quality manager |
| 21 | Join boom to wing | Traveler | `SD1-2000_SN001_assembly.pdf`: gaps, shims, hole sizes, bolt torque, sealant batch | Inspector |
| 22 | Prove the joint | Test rig | `TST-2000_proof.pdf`, `TST-2000_leak.pdf` where it meets a wet bay | Test witness; FAA or designee when for credit |
| 23 | Close the loop | StrictDoc | Requirement linked to files 6, 15, 19 and 22 | Lead engineer |

**First drill, now:** do steps 1–10 for this fitting, then change the wing span by 5%. Every affected file should be flagged, and revision A must stay unchanged.

## 12. Main problems and solutions
| Problem | Solution |
|---|---|
| Resizing silently changes approved parts | Freeze released files; a resize only *proposes* new revisions |
| STEP drops parameters and tags | Companion `.json` file and automatic size, volume and mass checks |
| Free CAD cannot export machine-readable tolerances | Drawing plus STEP now; Onshape for AP242; follow FreeCAD's open requests |
| AI agents use up Onshape's yearly call limit, or the vendor changes terms | Generate parts locally; upload only at release; export everything each time |
| Hidden weak bonds | Fasteners sized to carry limit load alone; controlled surface preparation; test every batch |
| Sections from different printers do not fit, or differ in strength | Machined interfaces, datum pads, scan before joining, shims; qualify each machine, one heat-treatment recipe, test bars every build |
| Hull seams leak after flexing | Seal faces, fasteners and edges; separate bays; leak-test before and after load |
| Cracks cross the hull, or hide in thick parts | End panels at joints, bolt on frames, keep two load paths; size sections so CT can see through them |
| Each new site triggers inspections, and paperwork swamps the team | Few qualified printers per critical part; scripts fill in forms, people review and sign |

## 13. Not confirmed
- Everything marked † or ‡. Autodesk, ISO and G2 (NX price) pages blocked access, so Fusion and NX prices and ISO/ASTM 52920 need a manual check.
- ESP's STEP behavior was read from a public copy of its source code, not tested; check it with ESP 1.30. Also unknown: whether the free Onshape startup seats have the 5,000-call limit. The offer's full terms were not read.
- The FAA circular on 3D models dates from 2010; ask the FAA whether it is current. The text of AS9102, IA9100, AMS7003A and the ASME standards is paid and was not read. First-article details come from Lockheed Martin's public supplier guide.
- Our numbers for extra metal, growth allowance, mesh deviation and import checks are starting points, not standards.
- No published fatigue or salt-water test data were found for full-size bonded and fastened joints between printed metal hull sections. **We must create that data.**

## 14. Sources opened
- **[1]** FAA AC 21-48: https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_21-48.pdf · **[2]** https://www.onshape.com/en/pricing?in=usd · **[3]** https://www.onshape.com/en/blog/cloud-native-model-based-definition-mbd-product-manufacturing-information-pmi · **[4]** FreeCAD requests 29796 and 29797 (titles and status read through GitHub's search service): https://github.com/FreeCAD/FreeCAD/issues/29796 · https://github.com/FreeCAD/FreeCAD/issues/29797 · **[5]** FAA AC 20-107B: https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC20-107B.pdf · **[6]** NASA-STD-6030, items AMR-16, 23, 27, 29: https://standards.nasa.gov/sites/default/files/standards/NASA/Baseline/0/2021-04-21_nasa-std-6030-approveddocx.pdf · **[7]** https://www.nasa.gov/reference/openvsp-model-export · **[8]** `egadsIO.cpp` in https://github.com/flexcompute/EngineeringSketchPad · **[9]** https://build123d.readthedocs.io/en/latest/_modules/exporters3d.html · **[10]** ESP help, DUMP command: https://flexcompute.github.io/EngineeringSketchPad/EngSketchPad/ESP/ESP-help.html · **[11]** https://build123d.readthedocs.io/en/v0.11.1/_sources/import_export.rst.txt · **[12]** https://www.3ds.com/store/solidworks-design
- **[13]** https://3dswym.3dexperience.3ds.com/wiki/solidworks-for-startups-program/frequently-asked-questions-for-3dexperience-works-for-startups-program_jA8glzrBTO6RICIWMw_idw · **[14]** https://www.3ds.com/store/what-price-catia.md · **[15]** https://www.siemens.com/en-gb/company/siemens-software-for-startups/design-simulation-startups/ · **[16]** https://onshape-public.github.io/docs/auth/limits/ · **[17]** https://forum.onshape.com/discussion/30191/improvements-to-onshape-february-20-2026 · **[18]** Y14.46 contents: https://www.asme.org/getmedia/055c1c67-3542-4894-b581-9459000c92e4/Table-of-Contents_Y14-46_2022.pdf · **[19]** https://www.nist.gov/news-events/news/2022/06/updated-standard-provides-fundamental-3d-printing-design-guidance · **[20]** https://steptools.com/docs/stp_aim/notes_ap242e4.html (edition notes) · **[21]** https://www.nist.gov/services-resources/software/step-file-analyzer-and-viewer · **[22]** https://github.com/FreeCAD/FreeCAD/releases/tag/26.3 · **[23]** https://blog.freecad.org/2026/08/28/history-workbench-brings-git-powered-file-versioning-to-freecad/ · **[24]** https://www.openbom.com/pricing
- **[25]** https://aras.com/en/download · **[26]** https://www.siemens.com/en-us/products/teamcenter/teamcenter-x-cloud-plm/teamcenter-x-plans-and-pricing/ · **[27]** https://www.saab.com/newsroom/stories/2025/december/saab-announces-worlds-first-software-defined-aircraft-fuselage-with-divergent-technologies · **[28]** https://defence-industry.eu/divergent-and-saab-deliver-large-additively-manufactured-fuselages-for-autonomous-aircraft-tests/ · **[29]** https://www.proboat.com/2021/01/mambo-prototype/ · **[30]** https://ntrs.nasa.gov/api/citations/20000057324/downloads/20000057324.pdf · **[31]** https://iris.polito.it/bitstream/11583/2978282/2/Accepted%20manuscript.pdf · **[32]** DOT/FAA/TC-18/5: https://rosap.ntl.bts.gov/view/dot/57775/dot_57775_DS1.pdf · **[33]** DOT/FAA/AR-01/33: https://rosap.ntl.bts.gov/view/dot/94017/dot_94017_DS1.pdf · **[34]** AIA 2025, section 7.3.2: https://www.aia-aerospace.org/wp-content/uploads/2025-Recommended-Guidance-for-Certification-of-AM-Components.pdf · **[35]** https://utw10945.utweb.utexas.edu/sites/default/files/2025/24%20Assessing%20the%20Reproducibility%20of%20IN718%20Parts%20on.pdf · **[36]** https://www.wipaire.com/wp-content/uploads/2026/01/Structural-Repair-Manual-Rev-L.pdf
- **[37]** NASA PRC-4004: https://www.nasa.gov/wp-content/uploads/2026/11/prc-4004-current.pdf · **[38]** https://patents.google.com/patent/US11267236 · **[39]** https://3mf.io/spec/ · **[40]** https://build123d.readthedocs.io/en/latest/_modules/mesher.html · **[41]** https://saemobilus.sae.org/standards/ams7003a-laser-powder-bed-fusion-process · **[42]** https://cloudcompare.org/release · **[43]** https://qualityforum.zeiss.com/topic/27116-inspect-optical-3d-free-version-vs-pro-version/ · **[44]** https://qifstandards.org/ · **[45]** https://kyodonewsprwire.jp/release/202612192706 · **[46]** https://www.lockheedmartin.com/content/dam/lockheed-martin/eo/documents/suppliers/mfc/mfc-quality-fai-guidebook.pdf
