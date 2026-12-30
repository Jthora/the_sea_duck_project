# Similar projects, and how to turn old drawings into a resizable 3D aircraft

*Research report. Last edited 2026-12-29 15:41 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 29 December 2026.

**Labels.** None: read on the linked page or measured here. **[N]**: search excerpt only. **[claim]**: the company says so. **[est]**: our estimate or judgement.

## Short answer

1. **No project exactly like ours was found.** Nobody we found is engineering a full-size, crewed, certifiable Sea Duck, or digitizing several proven aircraft and resizing them into one new printed airframe. Each *part* of our plan has been done separately.
2. **Copy three projects first:** Replica 55 (old flying-boat drawings into 3D parts), OpenSky M-02J (a cartoon aircraft that really flew, in small steps), and Ju 52 NG (measure an old design, then redesign it to today's rules).
3. **Best method: numbers first, pictures second.** Type published tables into a script, build surfaces station by station, then check against something independent. Use photos and AI meshes only to look at.
4. **The S-40 table is usable, and we tested it.** It is a clean, near-complete table of a 1/7-size model. A trial hull built from it in Engineering Sketch Pad (ESP) came out as one closed solid. It also floats almost exactly as NACA's own 1934 graphs show.
5. **Resize the outer shape, not the whole aircraft.** People, doors, engines, bolts and minimum skin thickness keep their real size. Frames are added by rule, not stretched.

## Part A. Similar projects

### A1. Full-size aircraft rebuilt from drawings, measurements or scans

| # | Project | Data source and 3D method | Team, money, time | Result | Copy | Avoid |
|---|---|---|---|---|---|---|
| 1 | **Replica 55** (Savoia-Marchetti S.55X twin-hull flying boat, Italy) | [Over 14,000 original drawings scanned; 3D parts made where needed](https://vintageaviationnews.com/vintage-aviation/savoia-marchetti-s-55x-flying-boat-rebuild-update-fall-2022.html). [Drawing and CAD shown side by side; parts planned for computer-controlled cutting](https://www.icas.org/icas_archive/ICAS2018/data/papers/ICAS2018_0437_paper.pdf) | Mostly retired SIAI-Marchetti staff, plus Turin Polytechnic. Began 2015. Cost not published | Designed to fly at first; [now a museum exhibit](https://vintageaviationnews.com/vintage-aviation/rebuilding-savoia-marchetti-s-55.html), [unveiled unfinished in 2023](https://vintageaviationnews.com/vintage-aviation/work-continues-on-savoia-marchetti-s-55x-reproduction-after-volandia-unveiling.html) | Drawing beside CAD for every part. Listing what no longer fits: people, seat belts, engines, glue | Starting before knowing where it can operate: Italian lakes were largely closed to it |
| 2 | **Team S55** (1/8-size flying model, Turin) | [Simplified the Replica 55 CAD](https://www.icas.org/icas_archive/ICAS2020/data/papers/ICAS2020_0766_paper.pdf). SolidWorks for mass, AVL and STAR-CCM+ for air | Student team | Design published | Mass and balance checked after every part. Metal-printed engine mount | Shrinking everything: the mount plates became too small for real bolts |
| 3 | **Westland Whirlwind** (UK) | [Few drawings, plus patents, manuals and a related surviving aircraft](https://vintageaviationnews.com/restorations/building-the-impossible-inside-the-westland-whirlwind-fighter-project.html); complete 3D "digital twin" first. SolidWorks [N] | Donations; since 2011. A flying one is put at over £5 million | Static; fuselage and tail joined | Complete 3D model before metal. Each stage fully funded before it starts | Assuming gaps can be filled without judgement: label every guess |
| 4 | **Me 262 Project** (US) | [Borrowed Navy aircraft taken apart and copied](https://www.smithsonianmag.com/military-aviation/stormbird-12695578) [N] | Began 1993 [N]; [first flight 2002, tests finished 2012](https://en.wikipedia.org/wiki/Me_262_Project) | Flying aircraft, with modern engines | Keeping the outside while changing what is unsafe inside | Underestimating time |
| 5 | **Hughes H-1** (Jim Wright, US) | [Museum measurements; no blueprints found after several hundred hours](https://airandspace.si.edu/air-and-space-quarterly/issue-16/hughes-h1_racer). CAD and computer-cut parts [N] | 35,000 hours | Flew 2002; [fatal crash 2003 after a propeller counterweight failed](https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/57648/pdf) [N] | Asking the museum for measuring visits | Unproven modified propeller. A true shape does not make safe systems |
| 6 | **Bugatti 100P** (US) | No plans known. [Copied from the museum original](https://www.thedrive.com/news/4747/historic-bugatti-100p-replica-crashes-pilot-scotty-wilson-killed.md); method not published | Over $400,000 and 10,000 hours (same page) | [Fatal crash on third flight, 2016, after an engine anomaly, likely a slipping clutch](https://www.flyingmag.com/aftermath-an-aircraft-built-for-speed-loses-power/) | Publishing the accident findings | New shape, new gearbox and converted engines all at once |
| 7 | **People's Mosquito** (UK) | [About 22,300 microfilm drawings rescued and catalogued](https://vintageaviationnews.com/restorations/the-peoples-mosquito-project-update-february-2018.html). [CAD bought from a New Zealand builder](https://en.wikipedia.org/wiki/The_People%27s_Mosquito) [N] | Charity. [Scanning cost £4,000](https://www.deeside.com/thousands-drawings-discovered-broughton-hanger-will-help-ww2-mosquito-bomber-fly/) | In progress | Written gift of the drawings, with the owner's consent. Catalogue first | Believing drawings are the expensive part: they are cheap beside building |
| 8 | **Ju 52 NG** (Switzerland) | [Whole aircraft measured inside and out, then parts scanned by hand scanner](https://www.creaform3d.com/en/resources/blog/measuring-a-junkers-ju-52-ng) [claim] | Company; since 2019 | Goal: new approval to carry passengers. No flight found | **Joint points measured precisely; parts between them redesigned.** Closest to our approach | Dates: 2026 passenger flights were hoped for [N] |
| 9 | **Flug Werk Fw 190** (Germany) | [Original plans and some original press dies](https://planesoffame.org/aircraft/plane-190A-9) | From 1996; 20 or 21 kits (sources differ) [N] | Several flew | Small batch shares the tooling cost | Relying on scarce engines |
| 10 | **DH.88 Comet** (Derby, UK) | [Original de Havilland plans, still being digitized](https://www.cometracerproject.co.uk/news/) [N] | Volunteer-led | In progress | Digitize on day one | Rediscovering lost processes late |
| 11 | **Curtiss *America*** flying boat (US) | [Partial plans, photographs and material records](https://www.usni.org/magazines/naval-history/2010/june/museum-report) [N] | Museum volunteers; built 2004-2007 [N] | First attempt lacked power; later flew [N] | Trials on water in small steps | A 20 hp shortfall stopped take-off |
| 12 | **Sikorsky S-38, 55% size** (US) | [A model builder's drawings, scaled](https://avweb.com/features/sikorsky-s-38-project/); hull built up from the keel | One builder; over 6,000 hours, about nine years | Not flown at time of article | Good hull method | Scaled doors and hatches did not work; he replaced them |
| 13 | **Swiss P-16 jet** (measured, not rebuilt) | [No drawings survive; 40 million points in two days, then 7.2 million triangles](https://www.digitalengineering247.com/article/cold-war-era-swiss-jet-reverse-engineered-for-aerodynamic-testing-leica-t-scan-digitizes-entire-aircraft-surfaces) [claim] | Student project with a scanner maker | Digital surface for a wind-tunnel model | Scanning is quick | Stopping at the triangle mesh |

### A2. Fiction made real, open source, universities, printed and digital-first

| # | Project | What they did and how | Result | Copy | Avoid |
|---|---|---|---|---|---|
| 14 | **OpenSky M-02J** (Japan; glider from the film *Nausicaä*) | Artist-led, with [an aircraft designer and an aircraft manufacturer](https://en.wikipedia.org/wiki/OpenSky_Aircraft_Project). [Half-size radio model, unpowered M-01, unpowered M-02, then jet](https://newatlas.com/opensky-jet-powered-glider/28225). 33.5 million yen by 2013 | **Flew with a person aboard** | The ladder of steps. Calling it "inspired by". Not releasing plans that could injure people | Assuming the film owner approved: we found no statement either way |
| 15 | **Flite Test Sea Duck** ([kit](https://www.flitetest.com/articles/ft-sea-duck-build), [giant version](https://www.flitetest.com/articles/giant-sea-duck-build-behind-the-scenes)) | Radio-controlled foam model with a changed shape | Flies | Proof the layout can fly at model size | Taking geometry from plans marked personal use only |
| 16 | **MakerPlane** (Canada; open-source two-seater) | Digital manufacturing, open licence planned | [Scale model flew in 2014; no full-size flight or released airframe files found](https://en.wikipedia.org/wiki/MakerPlane) | Publishing useful small tools early | Announcing a flight date before the design exists |
| 17 | **IDINTOS** (University of Pisa; two-seat amphibian) | [Region-funded, 30 months from 2011](https://people.unipi.it/vittorio_cipolla/?p=519). CAD, airflow study, [quarter-size wind-tunnel and 1/3-size tank models](https://core.ac.uk/download/80270042.pdf) [N] | Full-size prototype shown in 2014 [N]. Full-size flight not confirmed | **Same shape tested by computer, tunnel and tank before building** | Funding that ends when the prototype is built |
| 18 | **Airbus THOR** (drone) | [About 50 printed plastic parts, about four weeks to print](https://3dprintingindustry.com/news/airbus-unveils-printed-unmanned-aircraft-81276/) | Flew 2015 | Print-swap-fly test vehicle | Treating plastic drone results as proof for a crewed aircraft |
| 19 | **Saab and Divergent fuselage** | [5 m section, 26 printed metal parts, robot assembly without special tooling](https://aerospaceglobalnews.com/news/saab-3d-printed-ai-designed-aircraft-fuselage/) [claim] | Passed proof load. No flight report found | Few large printed parts joined precisely | Copying the joining method: [patent warning](../toolchain/2-design-and-manufacturing.md) |
| 20 | **DARPA Liberty Lifter** (cargo flying boat) | Simulation and [test pieces of new building methods](https://www.defensenews.com/air/2025/07/09/darpa-ends-cargo-seaplane-program-eyes-new-uses-for-tech/); about $98 million | [Ended June 2025; no aircraft built](https://www.darpa.mil/research/programs/liberty-lifter) | Test the riskiest parts first. **Ask for the public reports** | Scale before a customer |
| 21 | **Antilles Super Goose** (US) | [Held a type certificate; turned Goose blueprints into CAD](https://ainonline.com/aviation-news/general-aviation/2009-02-27/works-antilles-seaplanes) [claim] | [Factory foreclosed by 2009](https://en.wikipedia.org/wiki/Grumman_G-21_Goose) | Securing rights first | Thinking CAD plus a certificate is a business |
| 22 | **Catalina SPAR** (US) | [All-new design carrying the Catalina name; digital twin just started, 18-24 months](https://aopa.org/news-and-media/all-news/2026/august/19/a-legend-reborn) [claim] | On paper. Approval hoped for in 2033 | Honest framing: new airframe, new certificate | Expecting quick certification |

**Legal handling was rarely published.** The clear cases are Mosquito (written gift), Antilles (certificate) and the borrowed or visited museum aircraft. That silence is a lesson: keep our [source log](../../../data/source-log.csv).

**Patterns [est].** Digitizing is the quick, cheap part; engines, propellers and proof stop projects. Both fatal crashes (rows 5 and 6) began with the propeller or, probably, the drive, not the shape. That supports our rule of certified engines first.

## Part B. Which method gives usable geometry?

### B1. Four kinds of 3D model

| Kind | Everyday picture | Good for | Not good for |
|---|---|---|---|
| **Visual mesh** (STL, OBJ, GLB) | Papier-mâché made of flat triangles | Pictures, games, plastic toys | Exact sizes, resizing, strength |
| **Surface model** | A perfectly smooth, thin eggshell. It may have gaps | Airflow, checking smooth lines | Weight, printing |
| **Solid** (STEP) | The egg with a sealed boundary: the computer knows inside from outside | Volume, floating, weight, cutting into parts | Knowing how it carries load |
| **Structural model** | A skeleton of sheets and beams, each with a material and thickness | Stress, buckling, vibration | Looks; printing directly |

One script should make the last three from the same numbers. A visual mesh sits beside them as a picture.

### B2. Methods compared

| Method | Accuracy | Effort, skill, cost [est] | Cannot do | Legal |
|---|---|---|---|---|
| **1. Offset table to surface** | **Best for hulls.** S-40 model tolerance: ±0.02 in, which is ±0.14 in at full size | Low; careful typing; free | Shape between stations, inside structure | US government reports are the safest source. Check each record |
| **2. Station-by-station factory drawings** | Can equal the original | High; blueprint reading; library fees | Missing or conflicting sheets. [A set runs from 784 to 27,000 drawings](https://aircorpslibrary.com/blog/calling-all-warbird-model-builders/) | Owning a scan is not owning design rights |
| **3. Trace a three-view, then loft** | About 2-5% [est]. Our own Sea Duck views disagree by 25% in length | Low; free | True cross-sections. It invents them | Measure ratios, do not republish the drawing. Never trace the ME-1A |
| **4. Photos to 3D (photogrammetry)** | [About 3 mm on a real light aircraft; over 500 photos, about an hour of shooting](https://isprs-archives.copernicus.org/articles/XLIII-B2-2020/459/2020/isprs-archives-XLIII-B2-2020-459-2020.pdf) | Medium; low cost | Shiny paint, glass, hidden parts. Size, without a measured scale bar | Written museum permission for access, photos and reuse |
| **5. Laser scan** | [2-3 mm on the same aircraft, 6-8 hours](https://isprs-archives.copernicus.org/articles/XLIII-B2-2020/459/2020/isprs-archives-XLIII-B2-2020-459-2020.pdf). Hand survey of marked points: 1 mm | Medium to high; hired equipment | Inside structure, thickness, material. Old aircraft sag and carry dents | Same as photos |
| **6. Parametric script** | Exact to its inputs | Medium to learn; free | Tell you whether the inputs are right | Ours to license |
| **7. Mesh to solid** | Never better than the mesh. One Spitfire scan model had to be [rebuilt from scratch in SolidWorks](https://www.jhmay.com/case-studies/bespoke-models-case-studies/bespoke-supermarine-spitfire/) | High for curved shapes | Recover design intent, or resize cleanly | Mesh licence applies |
| **8. AI photo to 3D mesh** | See below. Not engineering grade | Very low | Unseen sides, true size | Tool terms plus picture rights |
| **9. AI photo to CAD code** | See below. Simple parts only | Low, plus full checking | Aircraft surfaces | Tool terms |

**AI accuracy measured in 2026**
- **One photo to a 3D mesh.** [Italian researchers tested three tools on museum-type objects](https://isprs-archives.copernicus.org/articles/XLIX-B2-2026/833/2026/isprs-archives-XLIX-B2-2026-833-2026.pdf), mostly 65-315 mm long plus one 1 m panel. The median typical scatter was 4.6-7.9 mm and the median worst error 23-36 mm. On a 315 mm pot, scatter was 7-15 mm: 2-5% of its size. All three failed on a saw. The tools do not estimate true size, so errors were measured after fitting to the real object.
- **Same percentage on our 19.9 m aircraft: about 0.5-1 m [est].** Fine for a mood picture. Useless for a hull.
- **One clean computer picture to CAD.** In [CADBench](https://arxiv.org/html/2605.10873) the best image result overlapped the true part by 0.41 on a 0-1 scale (1 is perfect). Clean *meshes* reached 0.86 with the best tool. Real photographs were not its main test.
- **Where AI does help:** reading tables for a person to check, writing scripts, finding inconsistencies, and suggesting shapes for people to redraw.

**Legal notes (not legal advice)**
- A US appeals court ruled that [exact digital copies of Toyota cars were not original enough for their own copyright](https://caselaw.findlaw.com/us-10th-circuit/1291978.html) [N]. That does not remove any rights in the original object, or contract terms you accepted.
- US law has a separate registration right for original boat hulls. Its definition covers [passenger-carrying craft that steer themselves "on or through water"](https://www.law.cornell.edu/uscode/text/17/1301). Whether a flying boat counts is a question for a lawyer.
- Resizing an old design does not carry over its certificate. Disney's rights in the Sea Duck remain, however we model it.

## Part C. Our recipe

### C1. The S-40 table: what we found

Source: [NACA TN 512](https://ntrs.nasa.gov/citations/19930081307), Table I, PDF page 14. We read the scan, not its text layer.

| Question | Answer |
|---|---|
| **Legible?** | Yes. Clean typing at 300 dots per inch. **The built-in text layer is bad:** it reads 3.12 as "3.1G" and one 4.79 as "1.79". Type it by hand |
| **Scale?** | **1/7-size model, in inches.** Multiply by 7 for full size, or by 0.1778 for metres. Full-size hull: 17.7 m long, 3.18 m wide |
| **Complete?** | Nearly. 31 rows plus bow and stern. Blank: half-widths just behind the second step (42,A), most bow-tip values, and the sternpost position |
| **How to fill blanks** | 42,A: use 5.75, the value just ahead of the step. Sternpost: Figure 1 puts it 1.06 in ahead of the end, so 98.36. Mark both "inferred" |
| **Which way is up?** | **Heights are measured DOWN from a line along the deck.** Use z = minus the value |
| **Deck** | The model had a flat deck. The real aircraft's was rounded, and that shape is not given |

**Sample, checked against the scan** (inches, model size)

| Station | From bow | Keel | Chine | Flare tangency | Radius centre | Half-width: chine | tangency | centre | deck | Radius |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.12 | 7.63 | 4.83 | 5.25 | 5.65 | 1.46 | 1.16 | 2.13 | 2.21 | 1.06 |
| 7 | 14.83 | 12.05 | 7.64 | 8.94 | 15.59 | 6.95 | 4.37 | 9.32 | 7.04 | 8.28 |
| 17 | 33.85 | 12.99 | 9.58 | 10.81 | 24.03 | 8.93 | 4.79 | 11.01 | 8.93 | 14.58 |
| 27,F (ahead of step) | 50.42 | 13.00 | 10.07 | 11.14 | 26.39 | 8.93 | 4.79 | 10.93 | 8.93 | 16.44 |
| 27,A (behind step) | 50.42 | 12.43 | 8.90 | | | 8.93 | | | 8.93 | |
| 35 | 67.21 | 10.50 | 7.22 | | | 8.29 | | | 8.29 | |
| 44 | 87.06 | 7.45 | 5.52 | | | 4.50 | | | 4.50 | |

*Chine: the sharp corner between hull bottom and side. Flare: the curve that turns spray down near it.*

**The table checks itself**
- Its radius column can be recalculated from the other columns. All 16 rows agree within 0.03 in.
- Step depths (0.57 and 0.36 in), total length and 17.86 in width all match the report's text and Figure 1.
- **Hidden detail found:** the flare geometry only fits if the keel has a flat strip about 0.19 in either side of centre. With it, the bottom angle at the step is 21.9°, against the stated 22°. Without it, 21.2°. Include the strip, marked "inferred".
- 34,000 lb full weight divided by 7³ is 99 lb, inside the tested loads of 5-120 lb.

**Trial build (temporary, not in the repository)**

| Check | Result |
|---|---|
| ESP straight-line surfaces (`RULE`) | One closed solid, 210 faces, 13,037 in³ |
| ESP smooth surfaces (`BLEND`) | One closed solid, 24 faces, 13,059 in³ |
| Hand sum of station areas | 13,053 in³: within 0.12% and 0.05% |
| Full size | 73.4 m³; 1 joined body; STL with no open edges |
| **Drafts at rest, against Figure 9 (level trim)** | Ours 0.14 in less at 59 lb and 0.06 in less at 121 lb: 3% and 1% |
| **Balance at rest, against Figure 8** | Level trim: 36, 44, 49 and 52 lb-ft against about 36, 42, 47 and 49. Balance angles within about 0.1° |

The last two rows matter most: they compare with NACA's results, not with our own typing. We read the graphs by eye, and the report does not say whether those curves were measured or calculated. The first 1.33 in of the bow is missing from the trial.

### C2. Recipe 1: S-40 hull

| Step | Tool and file | Pass mark | Common mistake and fix |
|---|---|---|---|
| 1. Log the source | `data/source-log.csv` | Link, terms, fingerprint recorded | Losing the page number: record it |
| 2. Type the table **twice**, by two people or two separate passes | `s40_offsets.csv` | Files identical. Blanks stay blank | Trusting text recognition: use the image |
| 3. Check the numbers | Python; `s40_checks.csv` | Radius within 0.03 in. Each value within 0.04 in of a smooth curve through its neighbours | Smoothing across a step: check front, middle and tail separately |
| 4. Correct errors | `s40_corrections.csv` | Every change has old value, new value and reason | Silent fixes: keep the original |
| 5. Build sections | ESP; `s40.csm` | Width, depth and length within 0.02 in at model size | Upside down: remember z is negative |
| 6. Join sections | ESP `BLEND`, plus a `RULE` copy | `@itype` is 3 (solid); the two volumes agree within 0.5% | Blending across a step: build three bodies, then `UNION` |
| 7. Check smoothness | ESP viewer, section cuts | No width beyond the table by more than 0.02 in; no waves in the reflection lines | Steep bow: bulge between stations 1 and 2 was 0.15 in. Compare with Figure 1 |
| 8. Export | ESP `DUMP`; `.step`, `.stl` | Reopen it: volume within 0.1%, no open edges | **Wrong units.** See below |
| 9. Float it | Python; `s40_hydrostatics.csv` | Draft within 5% and balance angle within 0.2° of Figures 8 and 9 | Skipping this: it is the only independent check |

**What the check in step 3 catches.** We added false errors to the tested values. It caught all 102 errors of 0.10 in and 94 of 102 at 0.05 in, but only 14 of 102 at 0.03 in. It cannot test the first two or last two stations of each segment. Double typing covers the rest. One keel value (station 2) fails honestly because the bow curves so steeply there.

**Unit trap, confirmed here.** ESP labels STEP files as millimetres unless told otherwise. Our metre-size hull was labelled 17 mm long. **Fix:** add `ATTRIBUTE .lengthUnits $m` before export. build123d then still read bare numbers, so check overall length after every import. Convert to millimetres for printing.

**One station in ESP** (behind this: `BLEND`, then `UNION`)
```
SKBEG     50.42   8.93    0                                  # deck edge
   LINSEG 50.42   8.93  -10.07                               # down the side to the chine
   CIRARC 50.42   6.8252 -10.4707   50.42  4.79  -11.14      # spray flare
   LINSEG 50.42   0.19  -13.00                               # bottom to the flat keel strip
   LINSEG 50.42  -0.19  -13.00                               # then mirror back up the other side
```

### C3. Recipe 2: our Sea Duck outer shape

| Step | Tool and file | Pass mark | Common mistake and fix |
|---|---|---|---|
| 1. Write one parameter list | ESP; `sea_duck_params.udc` from the [dimensions](../sea-duck-dimensions.md) | Each value has a source and an uncertainty | Bare numbers in the script: name everything |
| 2. Block layout from simple bodies | ESP; `sea_duck_block.csm` | Ratios match section 3 of the dimensions within 5% | Detail too soon |
| 3. Hull sections **designed**, not traced | ESP; stations as fractions of hull length and beam | Hold, door, waterline and step rules met | Copying the cartoon hull or the narrow planing-tail hull: neither suits a ramp |
| 4. Wing and tail from published wing sections | ESP `naca` or `kulfan` with `BLEND` | Wing area within 0.5% of span × average chord | Sharp trailing edges too thin to print: set a real minimum |
| 5. Booms and engine covers around a real engine | ESP; engine box fixed in metres | Clearance rules met at every size | Scaling the engine |
| 6. Join | ESP `UNION`; `sea_duck_oml.csm` | One solid; volume and wetted area within 1% of hand sums | Surfaces that just touch: overlap them clearly |
| 7. Resize test | Same script at 0.8, 1.0 and 1.25 | Builds every time. Volume follows size³ and area size² within 0.1%, before fixed-size parts | Testing one size only |
| 8. Weight, balance, float | `mass_properties.csv` | [Requirements](../../../requirements/) AC-5 and AC-6 | Using a solid's volume as its weight |

The S-40 hull is a tool check, not our hull.

### C4. Recipe 3: frames, ribs, skins and section joints

| Step | Tool and file | Pass mark | Common mistake and fix |
|---|---|---|---|
| 1. Place joints first | ESP; `joints.csv` | Every section fits the chosen printer with room for machining | Joints through doors, steps or wing fittings |
| 2. Cut frames and ribs from the outer shape | ESP `waffle` or a box, then `INTERSECT` | No frame outside the skin. Count matches spacing rule | Drawing frames by hand: they will not follow a resize |
| 3. Make the thin-sheet model | ESP; `sea_duck_structure.csm` | Neighbouring sheets share edges; no gaps | Sending a solid full of thin walls to stress software |
| 4. Tag material, thickness, part name | ESP attributes, plus `.json` | No untagged face | Tags vanish in STEP: keep the `.json` |
| 5. Mesh and solve | Gmsh, CalculiX; `.inp`, `.frd` | A finer mesh changes stress by under 5%. Support forces equal loads within 1% | Trusting a colourful picture |
| 6. Set thickness from load | Python; `sizing.csv` | Safe margins, never below the printing minimum | Scaling thickness with span |

**Tested here:** frames at a fixed 0.60 m spacing followed the S-40 hull. Making the hull 1.25 times larger changed the count from 29 to 36 by itself. Volume grew by 1.25³ and skin area by 1.25², as they should.

### C5. Recipe 4: printable parts

| Step | Tool and file | Pass mark | Common mistake and fix |
|---|---|---|---|
| 1. Export one section and its joint planes | ESP; `.step`, `.json` | Volume within 0.1% | Exporting the whole aircraft |
| 2. Add thickness, stiffeners, joint lands, holes | build123d; `.py`, `.step` | `is_valid` true. Mass near area × thickness × density | Hollowing inward at sharp corners can fail: thicken by region |
| 3. Add 1-3 mm where joints are machined | build123d | Three datum pads per section | Printing final holes |
| 4. Export for printing | build123d; `.3mf` | Reopen: closed, volume within 0.5%, right size | STL has no units: prefer 3MF |
| 5. Print a small plastic pair | Slicer project | Gap within 0.25 mm of plan | Starting with metal |
| 6. Weigh and scan | `SN0001_scan.ply` | Mass within 3%; shape within tolerance | Checking only the easy faces |

**Tested here:** a 0.6 m slice of the S-40 hull became a valid 3 mm shell in build123d. Its volume matched area × thickness within 0.03%, and the reopened 3MF was within 0.3%. In 2,700 kg/m³ aluminium that bare shell is 49 kg. It is not a designed part. Records and approvals continue in the [manufacturing chain](../toolchain/2-design-and-manufacturing.md).

### C6. Resizing without breaking the design

| Follows span | Follows a rule, recalculated each time | Stays fixed |
|---|---|---|
| Outer lengths, wing planform, hull lines, boom spacing | Skin, frame and spar thickness (from load) | People, seats, aisle, headroom |
| Tail size at first, then stability decides | Number of frames and ribs (from spacing) | Doors, hatches, cargo and stretcher sizes |
| Float positions | Number of sections (from printer size) | Engine and propeller: change in steps, by choosing another |
| | Step depth, spray rails, propeller clearance | Bolts, sealant gaps, minimum printable wall |
| | Fuel, weight, balance, boom stiffness | Rule minimums, such as clearances |

If all sizes grow by a factor *s*, area grows by *s*², weight by *s*³ and stress from weight by *s*. Water tests compare at speeds multiplied by √*s*. A 10% stretch means about 21% more area and 33% more weight.

**Resize rules**
1. Do not use ESP's `SCALE` on a finished aircraft: it would stretch the people and the bolts. Change the named parameters and rebuild. (`SCALE` is fine for a bare test hull.)
2. If the fixed items no longer fit, the script must stop with a message. Use ESP's `ASSERT`.
3. Every resize marks earlier strength, balance and flutter results out of date.

### C7. Does ESP really support this?

Yes for modelling. Checked in version 1.30, folder `~/sea-duck-tools/esp/ESP130/EngSketchPad`:

| Need | Evidence |
|---|---|
| Join sections, keep a sharp break | `ESP/ESP-help.html`, tutorial 4: repeat a section once for a smooth-slope join, twice for a corner |
| Sections from typed points | `data/wingbody.csm`, `ESP/examples/rule_1`, `blend_3` |
| Ribs and frames that follow the shape | `waffle` in the help file; `data/basic/waffle6b.csm` |
| Whole aircraft with structure | `data/gallery/uCRM/`, `udc/viewSkinStructure.udc` |
| Reading OpenVSP models | [Published ESP paper](https://acdl.mit.edu/ESP/Publications/AIAApaper2024-4304.pdf); needs OpenVSP installed |

Limits: no ready-made flying-boat hull sample was found. ESP's analysis links (CAPS) are not set up on a baseline laptop.

## Main problems and solutions

| Problem | Solution |
|---|---|
| Nobody has done the whole combination | Prove each link alone: S-40 hull, resize, frames, one printed joint |
| Good data exist for old hulls, not for the Sea Duck | Learn the method on the S-40, then design our own hull |
| One wrong digit makes a false bump | Double typing, smoothness check, then the floating check |
| Museum shapes are attractive but permission is slow | Use public tables first. Ask for a scan only where a table is missing |
| AI meshes look finished | Put them in a "visual only" folder. No sizes may be taken from them |

**Next three actions:** (1) type the S-40 table twice and commit it with its checks; (2) commit the ESP hull and compare it with Figures 8 and 9; (3) build the block-level Sea Duck and run the 0.8, 1.0 and 1.25 resize test.

## Not verified

- **Existence search:** web only, mostly English. A private or non-English project like ours could exist.
- **Blocked pages:** Smithsonian Magazine, US Naval Institute and the Spitfire scanning article refused access. The Me 262, *America* and part of the H-1 rows rest on excerpts.
- **Bugatti:** we read a magazine's account of the accident finding, not the final NTSB report. Sources differ on how firmly the clutch is blamed. The H-1 report was seen as an excerpt.
- **Flight status:** no confirmation either way for the full-size IDINTOS, the Saab fuselage or Ju 52 NG.
- **Rights:** Antilles is said to have held only the later McKinnon Goose certificate [N]. Disney, Studio Ghibli and museum terms were not researched here.
- **S-40:** the flat keel strip and filled blanks are inferred. The second typing pass has not been done. Real aircraft may differ from the model lines.
- **ESP:** hollowing a hull and the `waffle` tool on a hull were not proven. One attempt to cut a re-imported STEP file failed; cutting inside the original script worked.
- **Pass marks** are starting values [est] for an experienced engineer to review.
