# Existing 3D models and shape data

*Research report. Last edited 2026-12-29 15:48 CST. Later corrections are in [decisions](../../decisions.md).*

Compiled 2026-12-29. It adds to the model sections in [dimensions](../sea-duck-dimensions.md), [reference aircraft](../reference-aircraft.md) and [builds](../sea-duck-builds.md).

**Marks:** **[O]** = I opened the page or file. **[N]** = search excerpt only, so check it. **[M]** = I measured the file.
**Terms:** a *solid* is true CAD geometry with volume. A *mesh* is a skin of flat facets, good for looks. *Watertight* means the skin has no gaps, which flow simulation and printing need. *STEP* is the common CAD exchange format. *OpenVSP* is NASA's free aircraft-shape tool.

## 1. The short answer

1. **No engineering-grade Sea Duck exists that I could find.** Every one found is a visual mesh, a toy or a game build.
2. **No engineering-grade flying boat hull is openly available either.** I found no CAD or hull offsets (cross-section tables) for the Goose, Albatross, PBY, S-38, S-42 or CL-415. We must build the hull ourselves from NACA reports.
3. **The donor aircraft do exist as visual meshes**, and most are close to true size. They help us see a layout. They do not give a hull bottom we can trust.
4. **Good open engineering data exists around the aircraft:** exact wing sections, a stepped-hull test case with its shape, a fuselage structure in STEP, a NASA parametric twin, human figures, a seat and pallets.
5. **I downloaded 52 files (about 63 MB)**, all without a login. They are in `references/models/` and listed in [models.csv](../../../data/library/models.csv).

## 2. Use these first

| Rank | Item | Use it for | Folder in `references/models/` |
|---|---|---|---|
| 1 | NACA 824 airfoil coordinates | Wing and tail sections, directly | `zenodo-naca-824-airfoils` |
| 2 | N15 stepped hull with tow-tank results | Testing our water simulation before we trust it | `zenodo-n15-stepped-hull` |
| 3 | NASA X-57 OpenVSP model | How a good parametric high-wing twin is organised | `nasa-x57` |
| 4 | Human figures, seat, pallet | Cabin and cargo fit | `freecad-mannequin`, `cpacs-seat`, `freecad-pallets` |
| 5 | F-28 fuselage section | Example of frames, stringers and floor beams | `zenodo-f28-fuselage` |
| 6 | Short S.23 water-force data | How to structure a flying boat flight model | `jsbsim-short-s23` |
| 7 | S-38, C-119, CL-415, Skyvan meshes | Side-by-side layout pictures | `flightgear-*` |

## 3. Sea Duck models

All show Disney's design, so a modeller's licence does not settle Disney's rights.

| Model | Author and licence | Type and size | Verdict |
|---|---|---|---|
| [Sketchfab, low-detail](https://sketchfab.com/3d-models/none-50fd19cae9e346348276691970dbdb5e) [O] | UlissesVinicios, CC BY 4.0 | Mesh, 4,896 faces. No scale stated | **Visual only.** Still the best licence. Download needs a login, so the owner must fetch it |
| [Sketchfab, detailed](https://sketchfab.com/3d-models/none-dadfd1670c7343e2ac4267ae05234e1c) [O] | stocktrajer, no licence | Mesh, 5.0M faces, not downloadable | Ask permission |
| [Sketchfab, detailed](https://sketchfab.com/3d-models/none-391dbb37689440ab96e436c8a8ab664b) [O] | hangar.b.productions, no licence | Mesh, 2.6M faces, not downloadable | Ask permission |
| [CGTrader print kit](https://www.cgtrader.com/3d-print-models/miniatures/vehicles/conwing-l-16-sea-duck-from-talespin-stl-files) [N] | "Royalty Free License (no AI)" | 21 STL files, 42 MB; 38 cm span, 33 cm long | **Avoid.** The licence label bars AI use |
| [Printables 206938](https://www.printables.com/model/206938-seaduck-captain-baloos-plane) [N] | Licence not seen (site blocked me) | STL, made in Blender | Check licence by hand |
| [SolidWorks print by Denny Hadel](https://htxt.co.za/?p=177205) [N] | No file offered in the excerpt | 60.5 cm span, built from the show's DVDs | **Worth asking.** The only one said to be made in real CAD |
| [MakerWorld 1929900](https://makerworld.com/models/1929900) [N] | Not seen | Appeared in Sea Duck search; not confirmed as one | Check by hand |
| [LEGO Ideas entry](https://ideas.lego.com/projects/28ca967a-8bff-4de5-b8dc-0bbf385f11f6) [N] | LEGO site terms | 758 parts, no file or size found | No engineering use |

**Not found:** a GrabCAD or Thingiverse Sea Duck, a Rebrickable file, or a simulator aircraft with its own 3D model. GrabCAD and Thingiverse blocked me, so this rests on a search engine.

**Recommendation:** build our own from the proportions already measured. A borrowed mesh saves little, and brings rights questions.

## 4. Donor aircraft

### 4.1 FlightGear meshes, downloaded and measured

Source: the [FlightGear add-on collection](https://sourceforge.net/p/flightgear/fgaddon/HEAD/tree/trunk/Aircraft/) [O]. Format: AC3D mesh, metres. "Published" sizes are from Wikipedia unless stated, so treat them as a rough check.

| Aircraft | Span, model / published | Length, model / published | Comment |
|---|---|---|---|
| Short S.23 | 34.72 / 34.75 m | 26.82 / 26.82 m | Best size match. Author used it to compute buoyancy |
| Sikorsky S-38 | 21.60 / 21.84 m | 12.22 / 12.32 m | Twin-boom flying boat. Many gaps |
| Fairchild C-119 | 32.94 / 33.30 m | 26.36 / 26.37 m | Twin booms, rear cargo doors |
| Short Skyvan | 19.76 / 19.79 m | 12.15 / 12.21 m | Box cabin, rear ramp |
| Bombardier 415 | 28.79 / 28.6 m | 19.80 m; not checked | Closest modern layout |
| Boeing 314 | 47.18 / 46.33 m | 32.53 / 32.31 m | Notes list the afterbody shape as unfinished |
| PBY-6A | 31.90 / 31.70 m | Not usable | An extra object stretches the file to 31 m |
| HU-16 Albatross | 28.83 / 29.46 m | Not checked | Coarse. The name says A model; the span fits the later long wing |
| DHC-6 Twin Otter | 19.57 / 19.81 m (JSBSim file) | 15.75 / 15.77 m (same) | Includes a float set |
| CASA C-212 | 21.50 / 20.28 m | 16.97 / 16.15 m | **About 5-6% oversize**, or a different version |

**Faults [M]:** every aircraft mesh has open edges (596 to 7,058) and edges shared by more than two faces. None is watertight. None can go straight into flow simulation, strength analysis or printing.

**Licence:** GPL version 2 or later, under [FlightGear's policy](https://www.flightgear.org/about/policy) [N]. We may use and change them, but anything built from one and passed on must also be GPL. That conflicts with the hardware licence we are considering.

**Verdict: visual reference only.** Look and measure overall layout. Do not trace, convert or import them into our master model. A matching length and span says nothing about the hull bottom.

Also in that collection, not downloaded: Noratlas, SM-55, SM-64, OV-10, P-38, Sea Vixen, Cessna 337, Dornier Do X, BV 238, Saunders-Roe Princess, Douglas Dolphin, C-160, L-410, DHC-4.

### 4.2 Sketchfab scans and meshes (login needed, so not downloaded)

| Item | Licence | Why it matters | Verdict |
|---|---|---|---|
| [Albatross wreck scan](https://sketchfab.com/3d-models/none-50b709521c5448eabc3fb562b8055435) by holger.buss [O] | CC BY | **Best new lead.** A scan of a real HU-16 on the seabed, 2.4M faces, "minimal damage". Seabed probably hides part of the hull. No scale given | Owner downloads it; we scale it from known span and compare hull sections with NACA data |
| [Short Sunderland wreck scan](https://sketchfab.com/3d-models/none-3be976d6c87d47129067be221053d4bf) [O] | CC BY | Real hull at 70 m depth, coarser | Visual only |
| [PT6A-114 engine](https://sketchfab.com/3d-models/none-e9be66f528d64473b9b2021e8d3f443c), [installed on a Caravan](https://sketchfab.com/3d-models/none-18f75a86dee14d42b26f035350b93c48), [bare engine bay](https://sketchfab.com/3d-models/none-2a8e602a6eb54d0bad80ddbfbfe00f79) by MAF Technical Training [O] | CC BY | A real certified engine and its mounts. The author calls the gantry scan "quite low" quality | Visual only: pipe runs, mount layout, access |
| [BV 138](https://sketchfab.com/3d-models/none-17cf3dda2f5646af882904dcb22e8da6), [PBY-6A](https://sketchfab.com/3d-models/none-3d59b109c8b741ebad48cb9bc346679a) by mgg8 [O] | CC0 (public domain) | Easiest licence. Made in Blender with AI help; author says some details are approximate | Visual only |
| [HU-16](https://sketchfab.com/3d-models/none-cf1bb2bd1d1d4150b915bbd6e9f4cd16) by johnnokomis [O] | CC BY | No accuracy statement | Visual only |
| Meshes labelled "War Thunder" or "Stormworks" | Labelled CC BY | Appear to come from commercial games, so the uploader may not own them (inference) | **Avoid** |

Searches for a Mallard, CL-415, US-2, Seastar, C-82, Arava or OV-10 returned no matching free download on Sketchfab.

### 4.3 OpenVSP Airshow

I read the title and description of all 436 models. No page I read states a licence, so apart from NASA's own work the verdict is **ask permission**. New items beyond the earlier report:

| Model | Why it matters |
|---|---|
| [Amphibious C-130](https://airshow.openvsp.org/vsp/vV4WrUx9PmjmCqljBRqz) [O], University of California San Diego | An amphibious high-wing cargo aircraft made for propeller and wing research. **First to ask** |
| [Cessna 337](https://airshow.openvsp.org/vsp/4Sz1C0adCCU3kbYubouo) [O], by a NASA Langley author | Twin booms, built from detailed scale drawings |
| [DHC-6](https://airshow.openvsp.org/vsp/yE1Y37CFtzweY9c1lJ39) and [Dornier 228](https://airshow.openvsp.org/vsp/13ZfhR8UgXiUWuBco06A) [O], Michael Kruger | From maker brochures; meant for layout. The 228's airfoil is a reconstruction |
| [NACA propeller 5868-9](https://airshow.openvsp.org/vsp/IXDSSpcS8zugmlz4IAv0) [O] | A full-size propeller with published test data |
| [90th-percentile man](https://airshow.openvsp.org/vsp/Tbw109KnhChQJZvlPfrB) [O] | Posable; based on US military body measurements |
| [Cargo container array](https://airshow.openvsp.org/vsp/Zb9ye5SP7qK7mAep1GUg) [O] | Script, not data, so I did not consider it for download |
| [BD-6](https://airshow.openvsp.org/vsp/zerYBfsnuqXeGbuCxuZq) [O], NASA | Released as US government work, fitted to maker CAD within 0.005 in where feasible. Wrong type of aircraft, but the best accuracy statement I saw |

### 4.4 NASA, universities and design tools

| Item | Type | Licence | Verdict |
|---|---|---|---|
| [NASA X-57](https://github.com/nasa/NASA-3D-Resources/tree/master/3D%20Models/X-57) [M] | OpenVSP; 26 fuselage-type parts, 20 wings, 7 propellers. Inches | "Free and without copyright" (repository) | **Use directly** as a method example. Downloaded |
| [NASA OpenVSP lessons](https://www.nasa.gov/software/openvsp-ground-school/) [O] | Zip of small models: hinges, propellers, linked parameters, a human, a Cessna 210 | NASA public download, no licence file | **Use directly.** Downloaded; I listed it but did not open each model |
| [NASA RAVEN and BD-6](https://www.nasa.gov/raven) [O] | OpenVSP | NASA public release | Available, not needed now |
| [NASA PEGASUS](https://ntrs.nasa.gov/citations/20205001314) [O] | Hybrid-electric version of an ATR 42 shape | Public notice only; I found no model file | Ask NASA later |
| [FUTPRINT50](https://zenodo.org/records/8108613) [O] | ATR 42 lookalike and hybrid-electric version. Results tables, no obvious 3D files | CC BY 4.0 | Use for sizing checks. 264 MB, not downloaded |
| [RCAIDE](https://github.com/leadsgroup/RCAIDE_LEADS) [O] | Twin Otter, Dash 8 and ATR 72, including electric, hybrid and hydrogen versions | AGPL-3.0 (strict sharing rule) | Read for ideas; do not copy in |
| [CPACS](https://github.com/DLR-SL/CPACS) and [TiGL](https://github.com/DLR-SC/tigl) [O] | Data format and samples; mostly jets | Apache-2.0 | Optional later |
| ESP sample files | Parametric solids, including Beluga and C-5 cargo shapes | ESP is LGPL-2.1; origin of each shape not checked | **Installed with the full tool set**, in `EngSketchPad/data/gallery` and `data/vsp3`. Study, do not reuse the shapes |

## 5. Hull, water and flight data in digital form

| Item | What I found | Verdict |
|---|---|---|
| [N15 double-stepped hull](https://zenodo.org/records/23017862), US Naval Academy tank [M] | Mesh 1.56 x 0.34 x 0.19 m with 106,012 triangles and **no open edges**. 534 edges are shared by more than two faces and need cleaning. Includes force data | **Use directly** as a validation case. CC BY 4.0. It is a speedboat hull, not a flying boat |
| [Short S.23 water-force tables](https://github.com/JSBSim-Team/jsbsim/tree/master/aircraft/Short_S23) [O] | Resistance and moment tables based on NACA TN 512, **the same Sikorsky S-40 report we already hold** | **Example only.** GPL. See the fault below |
| [JSBSim](https://github.com/JSBSim-Team/jsbsim) DHC-6, OV-10, L-410, C-130, PT6A [O] | Areas, weights, inertia, coefficients | Rough start values. Files say "guesses" and "not to be sold" |
| Flying boat hull offsets | No digital file found on Zenodo, DataCite, GitHub or in web search | **Must be made by us** |

**Fault in the S.23 tables [O]:** in the resistance table, the row for 2 degrees of trim is identical at loads 0.39 and 0.78. Resistance should change when the load doubles, so one row looks copied. The author also calls the trim conversion a "rough guess". **Fix:** digitize TN 512 ourselves and use these tables only as a cross-check.

## 6. Airfoils and propellers

| Item | Check | Verdict |
|---|---|---|
| [NACA 824 set](https://zenodo.org/records/24131043), 118 files [M] | I compared 23012, 23015, 23018, 23021, 2418 and 4415 with the published NACA formulas: they match to 5 decimal places | **Use directly.** CC BY 4.0 |
| AeroSandbox airfoil library, already installed (about 2,170 files) [M] | Its `naca23015` and `naca4415` differ from the formula by up to 0.6% of chord. `naca23012` and `naca23018` are fine. Includes Sikorsky GS-1 for the S-38 | Use the NACA 824 set where both exist |
| Sections neither set covers | 23017, 4409 and 4417 come straight from the formula. The CL-415's "modified" 4417 does not. OV-10's 64A315 needs its own source | Generate or research |
| Propellers | No open blade CAD from Hartzell, McCauley, Dowty or MT found. JSBSim has a PT6 propeller performance table, not a shape | Build a generic blade from NACA 5868-9 reports; get the real one from the maker |

## 7. Components

| Need | Best open find | Verdict |
|---|---|---|
| Human figure | [FreeCAD mannequin](https://github.com/FreeCAD/FreeCAD-library/tree/master/DummiesAndSculptures/Mannequin_mp), 1.85 m, standing and seated. Real solids; the two largest parts I tested are valid [M] | **Use directly.** The author's README allows free use. The file's built-in label still says "All rights reserved", probably a default. Not a certified body-size standard |
| Seat | [DLR passenger seat](https://github.com/DLR-SL/CPACS/blob/develop/examples/seat.stp), STEP, 15 valid solids, about 0.93 x 0.83 x 0.43 m [M] | **Use directly** for space only. It sits far from the origin, so move it first |
| Pallet | [Euro pallet type 1](https://github.com/FreeCAD/FreeCAD-library/tree/master/Logistics/Shipping%20Containers/Euro%20Palettes), one valid solid, 1200 x 800 x 144 mm [M] | **Use directly** |
| Pallet type 2 | Same source | **Fault: drawn at one-tenth size** (100 x 120 mm). Scale it by 10 |
| Fuselage structure | [Fokker F-28 section](https://zenodo.org/records/7724227), STEP, 3.28 m diameter, 1.65 m long, 978 faces [M] | **Use as an example.** Surfaces only: no thickness or volume. CC BY 4.0 |
| Small vehicle | [Honda Civic 2002](https://github.com/FreeCAD/FreeCAD-library/blob/master/Vehicles/hondaCivic2002.FCStd): library says CC BY 3.0, file says "All rights reserved" | Unclear, so I deleted my copy. **Use a plain box** of the right size. A [Silverado crash model](https://www.ccsa.gmu.edu/models/2007-chevrolet-silverado/) also exists; I saw no licence |
| Fasteners | [bd_warehouse](https://github.com/gumyr/bd_warehouse), Apache-2.0, made for build123d. Not installed or tested | Good for generic screws. Aircraft-standard parts still need the maker's data |
| PT6A, TPE331, Catalyst | No maker CAD found. The TPE331 certificate sends readers to installation drawings [N] | **Request from the maker.** Until then, model a simple envelope from certificate data |
| Landing gear, wheels, brakes | Scans that cannot be downloaded, or marketplace files of unknown accuracy [N] | Model ourselves; ask Beringer, Cleveland or Parker |
| Avionics boxes | No Garmin or Dynon CAD found [N] | Make boxes from installation manual dimensions |
| Tie-down track, military pallet | Shop pages only [N] | Make from published dimensions |

**Shop and maker sites:** [GrabCAD's rules](https://help.grabcad.com/article/246-how-can-models-be-used-and-shared) [O] allow private use and public display with credit, but business use needs the author's permission. **Avoid it for anything in our released design.**

## 8. What we must model ourselves

| Missing | How to make it | Test that proves it |
|---|---|---|
| Sea Duck outer shape | Parametric ESP model from our measured ratios | Overlay on the reference drawing; error under 2% of span |
| Flying boat hull with a true bottom | Digitize offsets from NACA TN 512 first, then later NACA hull reports | Rebuilt sections match the printed table; model is one valid watertight solid |
| Rear ramp in a flying boat hull | New design; no donor exists | Tank test, leak test and load test |
| Boom, wing and hull joints | New design, using the F-28 file only as a style guide | Strength and flutter analysis, then a test part |
| Engine and propeller envelope | Simple solids from certificate data, replaced by maker CAD later | Compare with the maker's installation drawing |
| Landing gear | Own model sized from loads | Fit, retraction and drop tests |

## 9. Next steps

1. **Owner:** log in to Sketchfab and download the Albatross scan and the low-detail Sea Duck. Both are CC BY.
2. **Owner approves, then we ask:** permission for the Amphibious C-130 and Cessna 337 OpenVSP models.
3. **Us:** rebuild the TN 512 hull as our first solid, then compare it with the report's own table.
4. **Us:** run the N15 hull as a water-simulation case after cleaning its mesh.

## 10. Not verified

- Hull-bottom accuracy of any donor mesh. I checked overall size only.
- The Albatross scan: how much of the hull is visible, and its scale. I read its listing only.
- Whether the installed ESP reads `X-57.vsp3`. OpenVSP itself is not installed.
- Licences on Printables, MakerWorld, Cults3D, Thingiverse, CGTrader and GrabCAD pages. All blocked me or returned nothing.
- Whether each FlightGear author had the right to contribute their mesh. I relied on the collection's GPL terms and the licence file, which is present for 8 of the 10 aircraft. The Short S.23 and DHC-6 folders have none.
- The car, ESP sample and game-model ownership questions above.
- Free disk space fell below 5 GB for a while, so I paused. Downloads resumed only when each file left at least 5 GiB free. Other agents were also using the disk, and it was back to 4.8 GiB when I finished.
