# Design tools, data and standards: what can we make ourselves?

*Research report. Started 2026-12-29 20:54 CST, finished 2026-12-29 21:03 CST. One AI agent; no person has checked it. Later corrections are in [decisions](../../decisions.md).*

> **Corrected by the [skeptic](8-skeptic.md):** at 2.60 m the propeller factor is 0.75 to 0.84. The answer depends on a blade width that we do not have.

## Short answer

**We can design this aircraft without buying software. What we lack is trustworthy data, and much of that is free and unused.** The three jobs worth doing first are a real propeller table, a typed table of official metal strengths, and more old tank and tunnel tests turned into files.

None of this carries cargo by itself. It shows which cargo figures to believe, and one looks too low. Our thrust sum uses a guessed propeller factor of 0.74. A free NASA-funded method gives about 0.81 to 0.85 in the same climb. If that is right, the 30 °C day costs the slim aircraft **almost none of its 1,115 kg of cargo, instead of about 390 kg**. This is a first trial, not yet compared with a measured propeller.

**Keep buying** the engine maker's performance program, laboratory tests, the final independent flutter analysis, and whichever current standards the authority asks for.

## What we already have

The [tool set](../../../tools/setup/README.md) covers shapes, wing sections, stability, strength, flutter, flight simulation and requirements. [Eleven comparisons with old tests](../../../validation/README.md) are listed. Lift and flutter have done well. Drag, balance and water drag have missed. More software would not have fixed those misses. More measured data might.

## The items

"Small" means one script, "medium" several scripts and a comparison, and "large" a project of its own. These are our estimates. Cargo figures are estimates too.

| Item | What we get past | Our open version | Verdict | Work | Cargo |
|---|---|---|---|---|---|
| Propeller performance table | Waiting for a maker's data, and our own guessed factor | Table for 2 to 8 blades from [NASA CR-2066](https://ntrs.nasa.gov/citations/19720017355), using the code in [Aviary](https://github.com/OpenMDAO/Aviary) (Apache 2.0) | **Design it now** | Small | 0 to +390 kg on a hot day, as a correction. About 0 on a normal day |
| Metal strengths | MMPDS, the paid handbook, seen at [about $1,127](https://shop.standards.ie/en-ie/standards/mmpds-2025-1343046_saig_mmpds_mmpds_3639212) (search result) | Typed table from [MIL-HDBK-5J](https://everyspec.com/MIL-HDBK/MIL-HDBK-0001-0099/MIL_HDBK_5J_139/), with table and page for each value | **Design it now** | Small | About -60 to 0 kg |
| Test database for flying boats | Tank and tunnel time | Add to our [28-test list](../../../validation/library/tests.csv): shapes, readings and sealed answers as files | **Design it now** | Large, in small pieces | None directly |
| Water loads | FAR 23 LOADS (commercial, no water part listed). DLR's free [Loads Kernel](https://github.com/DLR-AE/LoadsKernel) has [none either](../toolchain/4-structures-and-flutter.md) | One checked module for hull, float and beaching loads, from the public rules | **Design it now** | Medium | Unknown. Hull weight depends on it |
| Rule checklist | Paid ASTM standards as the only route | StrictDoc file linking today's rules to the detailed 2016 ones | **Design it now** | Medium | None |
| Flutter of struts, booms and propellers | Commercial flutter software for early choices | Three small additions to our SDPM and PyPK chain | **Design it now**, then buy the final check | Medium | None directly |
| Wing-box sizing | Commercial Nastran, [€11,980 a year](https://www.siemens.com/en-us/products/simcenter/mechanical-simulation/femap/femap-nastran/xaas/) with Femap | [TACS](https://github.com/smdogroup/tacs) (Apache 2.0), with our loads and strengths | **Share the work** | Medium | +100 to +370 kg, [already counted](../../../analysis/AP-013_card-gains/README.md) as "lighter structure" |
| Fault trees | Commercial safety software | [PFTA](https://github.com/public-fta/pfta) (GPL 3), plus our check for one cause that defeats two backups | **Share the work** | Small | None |
| Flow and splash simulation | Commercial flow and crash solvers | OpenFOAM through [PhysForge](https://github.com/Jthora/PhysForge). For splashes, [OpenCourant](https://github.com/OpenCourant/OpenCourant) (AGPL 3) | **Share the work** | Large | None directly |
| Flight simulator | Commercial simulators | [JSBSim](https://github.com/JSBSim-Team/jsbsim) (LGPL 2.1) with our own hull-on-water tables | **Share the work** | Medium | None |
| Crack growth | AFGROW, [$1,730](https://afgrow.net/about/pricing.aspx), and NASGRO, [$4,400](https://swri.org/sites/default/files/2024-05/NASGROTerms.pdf) | Small calculator using the constants in [DOT/FAA/AR-05/15](https://everyspec.com/DOT/DOT-FAA-AR-05_15__AUG2005_37908/) | Design it later | Small | None yet |
| Part records | Commercial product-data systems | Git and StrictDoc for designs. [InvenTree](https://docs.inventree.org/en/stable/stock/traceability/) (MIT) for serial numbers and test results | Design it later | Medium | None |
| Engine data | | | **Buy it** | | |
| Current standards and laboratory tests | | | **Buy it**, when an authority names them | | |

## The best three

### 1. A propeller table instead of a guess

Our [takeoff and climb sums](../../../analysis/AP-002_hull-and-takeoff/takeoff.py) use an ideal propeller times one factor. We ran the published method, as coded in NASA's Aviary, for five blades, 2.69 m, 1,700 rpm and 744 kW at 43 m/s and 30 °C. First we checked that our copy repeats Aviary's own three test values.

| Blade width (activity factor, a standard measure) | Factor, after 2.6% loss to the engine housing |
|---|---|
| 100 to 140, our guess at a normal blade | 0.81 to 0.85 |
| 80 to 160, with more or less curved blades | 0.74 to 0.87 |
| **Used today** | **0.74** (range tried: 0.70 to 0.82) |

Feeding the factor into the [AP-013 sums](../../../analysis/AP-013_card-gains/gains.py) gives hot-day cargo of 444 kg at 0.70, 728 kg at 0.74, 1,006 kg at 0.78 and 1,115 kg at 0.80. Above that, the takeoff weight limit takes over.

**So the propeller needs checking before we choose stronger engines or a longer wing.** Much of what those two win on a hot day could already be there, and the gains would not add up. At walking pace on the water the same table gives only 0.66 to 0.70, so takeoff should use the table too. The trial leaves out the drag of propeller wash over the wing. The 2.6% loss assumes a housing about 0.9 m across.

- **First free test:** predict the four-blade, full-scale (3.05 m) propellers of [NACA TR 640](https://ntrs.nasa.gov/citations/19930091715) before typing in the measurements. **Pass:** thrust within 5% on average at equal power, for advance ratios of 0.3 to 0.8, and no point more than 10% off.
- **An authority would still need** an approved propeller, vibration tests on this engine and airframe, and measured climbs.

### 2. Official metal strengths, typed once and used everywhere

Our [material list](../../../data/airframe/materials-and-joints.csv) says its metal values are "recalled, not opened". We opened the handbook. It is marked for unlimited public release. The FAA's [AC 25.613-1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25_613-1.pdf) says that its A and B values "are acceptable". That circular is for large aircraft, so the small-aircraft office would have to agree. An **A value** is one that at least 99% of the metal will beat, and a **B value** 90%, both with 95% confidence.

| Metal, breaking strength | We use | Handbook A | Handbook B | Table |
|---|---|---|---|---|
| 2024-T3 sheet, 0.25 to 3.25 mm | 450 MPa | 441 | 448 | 3.2.3.0(b1) |
| 7075-T6 sheet, 1.0 to 3.2 mm | 560 MPa | 538 | 552 | 3.7.6.0(b1) |
| 5083 marine plate (H321; ours is H116) | 317 MPa | 303 | 317 | 3.5.2.0(b) |

We also tried handbook values in the [structure sizing](../../../analysis/AP-008_structure-weight/README.md), on its earlier "best candidate" shape. Using 2024-T3's lower compression value adds about 60 kg, nearly all in the hull. Using 7075-T6's much higher one in the wing saves only 5 kg, because stiffness and minimum sheet thickness decide most of it. **A stronger alloy is not the way to a lighter wing here.**

For carbon and glass fibre, the [NCAMP](https://www.wichita.edu/industry_and_defense/NIAR/research/ncamp.php) database is public, and [EASA](https://www.easa.europa.eu/sites/default/files/dfu/certification-docs-certification-memorandum-'final'-EASA-CM-S-004-Issue-01_Composite-Materials--Shared-Databases_PUBL.pdf) describes when it accepts the values. The builder must still show that its own parts match.

- **First free test:** two people or agents type 2024, 7075, 7050, 6061 and 5083 separately from the page images. **Pass:** no differences, and every value has a page. Then rerun the sizing and publish the change in weight, whichever way it goes.
- **An authority would still need** purchase records, joint and salt-water tests, and probably the current MMPDS. Printed metal is not covered. Never copy MMPDS text or tables into this project.

### 3. The open flying-boat test library

Our tool surveys found no product shown to predict drag, balance and landing loads for a stepped hull. NACA measured dozens. Four tests are ready to use, and each new one makes our water sums better.

**One addition matters now.** Our wing has struts, but none of our flutter tests do. NASA's [braced-wing test, volume III](https://ntrs.nasa.gov/citations/20150017040), reports a half-model with wing and strut stiffness, weights, vibration tests and flutter points. Its flutter was found near Mach 0.65 to 0.8, and we cruise near 0.25. So it checks how struts change the vibration, more than our flutter speed. Many of its values are in graphs and must be read off.

- **First free test:** model that wing and strut as beams, then predict its first four vibration frequencies before opening the vibration-test table. **Pass:** each within 10%.
- **Second:** propeller whirl, where an engine wobbles on its mount, against [NASA TN D-1807](https://ntrs.nasa.gov/citations/19630009775). **Pass:** within 10%, using its measured propeller data.
- **An authority would still need** a shake test of the real aircraft, flight flutter tests, and analysis by an independent specialist.

## The rule checklist: paid standards are one route, not the only one

FAA [AC 23.2010-1](https://www.faasafety.gov/files/events/SO/SO35/2021/SO35105695/AC_23_2010-1.pdf), paragraph 6.1, says that the detailed rules in older versions of Part 23 "may be used as one means of compliance", where applicable. The [2016 version](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/xml/CFR-2016-title14-vol1-part23.xml) is free, machine-readable and has 377 sections. [Today's](https://www.ecfr.gov/current/title-14/part-23) has 68. A linked checklist would show, rule by rule, where the free route works and where it has a hole, such as electric systems.

The same circular says that accepted industry standards are the quickest route, so some purchases may save time later. A person must read any ASTM text, never an AI.

**First free test:** every one of today's 68 sections gets a row. A person checks 20 at random. **Pass:** no missing sections and at most one wrong link.

## What to keep buying, and why

| Buy | Why ours would be worse |
|---|---|
| Engine performance program from the maker | Approval and warranty rest on it. Aviary's free 1,120 hp table burns 0.43 kg per kWh at 400 kW, against the 0.35 we use for the PT6A. It does support our idle-fuel figure: 23% of full-power fuel, against our 24% |
| Salt, lightning, vibration and radio tests | They are physical tests by an accredited laboratory. A free standard would not replace them |
| Final flutter and strength check | A second, independent method matters more than the licence cost |
| Current MMPDS, and any standard an authority names | The free handbook stopped in 2003 |

## What we could not check

- The propeller trial and strength trial are quick runs. Their scripts are not in the project yet, because this group could change only its own files. The inputs above are enough to repeat them.
- We have no blade width for a real 2.69 m propeller, so 100 to 140 is a guess.
- The FAA's own NCAMP memo and the NRC Fault Tree Handbook would not open. We read EASA's memo instead.
- The free crack-growth report has no data for 5083 or for 7075-T6 sheet.
- FAA AC 120-78B covers electronic signatures for operators. We found no equivalent text for design records.
- We did not run TACS, PFTA, OpenCourant, Loads Kernel or InvenTree. Prices for Nastran, AFGROW and NASGRO come from our [earlier report](../toolchain/4-structures-and-flutter.md).
- We did not search patents on any of this software. Everything here **needs a patent lawyer's check** before release, and each licence must be kept: GPL and AGPL code stays separate from our own.
