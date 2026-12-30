# Air and water: the simulation and test chain

*Research report. Last edited 2026-12-29 14:51 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 29 December 2026. This builds on [engineering-tools.md](../engineering-tools.md) (tool versions, licences, Mac fit) and [reference-aircraft.md](../reference-aircraft.md) (hull and NACA reports), and does not repeat them. Paperwork for each test is in [1-evidence-packages.md](1-evidence-packages.md).

**How to read it**
- **[O]** = opened, relevant parts read. **[N]** = not opened; details come from a search excerpt. Many NACA reports are poor scans, so re-check any number against the page image before using it.
- **est.** = our estimate, not measured. **†** = general knowledge, not checked for this file. Nothing was installed or run.
- Pass levels are our proposals for an engineer to approve, not regulatory limits.
- **Trim** = nose-up angle on the water. **Porpoising** = bouncing nose-to-tail at speed. **Hump** = the speed where water drag peaks before the hull planes. **Deadrise** = the V angle of the bottom. **CΔ** = weight ÷ (water density × beam³). **Cv** = speed ÷ √(g × beam). **MAC** = average wing chord.

## 1. The short answer
1. **Prove the tools on three hulls, in this order:** a plain V-bottom (NACA TN 2876), the Sikorsky S-40 (NACA TN 512), then the Albatross prototype (RM L6J10). Only then trust a Sea Duck result.
2. **The Sikorsky S-40 is the best starting hull we found.** It was a flying boat with its tail carried on outriggers, so the hull is short, like ours. NACA published its full hull offsets (the coordinates that define its shape), every measured drag and trim value, and a take-off time that agrees with the real aircraft.
3. **RM L6J10 cannot validate water drag.** It has none. It tests trim, porpoising and spray, and it does not publish the hull shape.
4. **Full power may remove most of our pitch stability.** A powered wind-tunnel model of a twin-engine, twin-boom, high-wing transport lost about 22% of MAC in stability margin at take-off power (case V3). Test power-on early.
5. **Free tools can rank shapes. A towing tank decides.** No tool here is proven for porpoising or spray on a stepped hull with propellers running.

**Recommended chain:** AVL and AeroSandbox → VSPAERO with propellers → OpenFOAM in air → own hydrostatics script → OpenPlaning (rough only) → OpenFOAM on water → JSBSim fed by those results → towing tank and powered wind tunnel → flying scale model.

## 2. The ladder, step by step
Each step must pass before its results feed the next. "Input" is always generated from the master shape, never redrawn.

| # | Step | Input → output file | Question it settles | Machine, time (est.) | Cost (est.) |
|---|---|---|---|---|---|
| 1 | **XFOIL / NeuralFoil** | Section coordinates → polar table (lift, drag, moment) | Is this wing section good at our speed? | Mac; seconds; under 1 GB | $0 |
| 2 | **AVL, AeroSandbox** | `.avl` text file + mass file → stability derivatives | Is it stable with power off? Are the tails big enough? | Mac; seconds; under 1 GB | $0 |
| 3 | **VSPAERO** with propeller disks | OpenVSP model → load and stability files | What does propeller wash do to wing, booms and tail? | Mac; minutes to an hour; 2-6 GB | $0 |
| 4 | **OpenFOAM in air** (SU2 as second opinion, clean shape) | Sealed STL + case folder → `forces.dat`, fields | Stall, boom and hull drag, wake at the tail | Cloud; 10-30 million cells; 500-2,000 core-hours; 20-60 GB | $25-105 a point |
| 5 | **Hydrostatics script** (ours) | Sealed hull + compartments + weights → CSV of draft, trim, heel | Does it float level, upright, and still float when flooded? | Mac; seconds | $0 |
| 6 | **OpenPlaning** (Savitsky) | Beam, deadrise, weight, balance → drag, trim | Rough planing drag for a plain bottom | Mac; seconds | $0 |
| 7 | **OpenFOAM on water** | Sealed hull STL + mass and inertia → force, trim and heave histories | Drag at the hump, trim, wetted area | Cloud; about 20 million cells; see below | $15-55 fixed; $50-280 free to move |
| 8 | **Impact: OpenFOAM, then DualSPHysics** | Hull section, speed, angle → acceleration and pressure histories | How hard does it hit? Where does spray go? | Cloud; GPU for DualSPHysics; 10-60 h | $10-55 a GPU case |
| 9 | **JSBSim** | XML tables from steps 2-8 → time-history CSV | Can it be flown, and taken off from water? | Mac; faster than real time | $0 |
| 10 | **Tank, tunnel, flying model** | Model + test plan → measured data | Was any of this right? | Section 6 | Thousands to tens of thousands of dollars |

**Basis for the cloud numbers**
- Rented machine: AWS c7a.8xlarge, 32 virtual CPUs and 64 GB, **$1.642 an hour** on demand ([Vantage](https://instances.vantage.sh/aws/ec2/c7a.8xlarge) [O], read 29 Dec 2026), or about $0.05 per core-hour. For big runs, [hpc7a.96xlarge](https://instances.vantage.sh/aws/ec2/hpc7a.96xlarge) [O]: 192 CPUs, 768 GB, $9.08 an hour. Storage and data transfer are extra.
- Graphics card: RTX 4090 at $0.89 an hour ([Runpod](https://www.runpod.io/pricing) [O], same day).
- Water run time: a published planing-hull study used about 20 million cells and **300-1,080 core-hours per run, hull held fixed**, in the commercial code STAR-CCM+ ([Gray-Stephens et al. 2020](https://strathprints.strath.ac.uk/73194/1/Gray_Stephens_etal_JMSE_2020_Numerical_modelling_of_the_nearfield_longitudinal_wake_profiles.pdf) [O]). OpenFOAM may be slower. A free-moving hull is assumed 3-5 times longer (est.).
- A full proof set (4 speeds × 3 mesh sizes, hull free to move) is roughly **$600-3,400** (est.). Set a spending alarm.

## 3. How each step fails, and its acceptance check
| Step | Known failure modes | Accept only if |
|---|---|---|
| 1 Sections | Optimistic near stall; NeuralFoil learned from XFOIL, so the two agreeing proves little | Matches NACA 0012 tables in [NASA TM-4074](https://ntrs.nasa.gov/citations/19880019495) [O]: lift slope within 5%, drag within 10% before stall |
| 2 AVL | Its author says it suits thin surfaces at small angles, and that bodies need "caution" ([AVL guide](https://web.mit.edu/drela/Public/web/avl/avl_doc.txt) [O]). No stall. **Our deep hull and booms are its weak spot** | Case V1 passes; result changes under 1% with twice the panels |
| 3 VSPAERO | Linear method; [actuator disks](https://openvsp.org/wiki/doku.php?id=vspaerotutorial) [O] (a disk that adds thrust and swirl in place of blades) must be given the right thrust; weak once flow separates | Cases V2 and V3: right **direction and rough size** of the power effect |
| 4 Air CFD | A smooth-looking wrong answer; stall depends on turbulence model; mesh too coarse at boom joints | Three meshes agree within 3% on lift and 5% on drag; V2 power-off matched; SU2 agrees on the clean shape |
| 5 Hydrostatics | Leaky CAD solid; forgetting free water sloshing in a flooded bay | A box and a wedge match hand calculation within 0.1%; S-40 drafts at rest match TN 512 figure 9 within 3% |
| 6 Savitsky | See section 4 | Every input inside the method's stated range, and V4 matched |
| 7 Water CFD | **Numerical ventilation:** false air smeared under the hull, which lowers drag. The study above calls it one of the main problem sources and could reduce, not remove, it. Also: wrong trim from a too-short run | V4 then V5 pass; water fraction on the wetted bottom inspected and reported; three meshes; force averages steady |
| 8 Impact | Peak pressure depends on mesh or particle size; trapped air often ignored; thin spray needs huge models | V8 passes on **acceleration**. Do not use peak pressure for design |
| 9 JSBSim | Correct maths on bad data; looks convincing | Runs NASA check-cases; reproduces its own input tables; then V5 take-off time |

## 4. What each water method can and cannot tell us
**Savitsky (OpenPlaning).** The program's own [source code](https://raw.githubusercontent.com/elcf/python-openplaning/main/openplaning/openplaning.py) [O] warns outside these limits:
- Lift: Cv 0.60-13, trim 2-15°, wetted length no more than 4 beams.
- Porpoising: deadrise **0-20°** and lift coefficient 0.0338-0.18. The Albatross has 22.5° and the S-40 has 22°, so **both our reference hulls fall outside its porpoising chart**.
- It has no step, no afterbody, no wing lift, no propellers and no hump. Use it to sanity-check the forebody at planing speed, nothing more.

**NACA tank method.** Two test styles matter, and our simulations should copy both:
- *Fixed trim ("complete" or "general" test):* hold speed, load and trim; measure drag, moment and draft. TN 512 did this. It gives tables that feed JSBSim directly. **Simulate this first:** cheaper and more stable.
- *Powered dynamic model:* correct weight and inertia, propellers running, free to pitch and rise. L6J10 did this. It finds porpoising and spray.

**Free-surface CFD.** Good candidate for drag, trim and wetted area. Porpoising limits need many long free-motion runs per speed, so check only a few points near the edge the tank finds. OpenFOAM is the free choice; STAR-CCM+ is the usual commercial one†, price by quote. Consider one paid consultant run as an independent check.

**DualSPHysics.** Models water as particles, so splashes come naturally. A 2011 paper by its authors fitted 9 million particles on a card with 1.5 GB, and ran 1 million at about 10 steps a second ([arXiv 1110.3711](https://arxiv.org/abs/1110.3711) [O]). Modern cards are far faster, but spray sheets a few millimetres thick remain out of reach (est.). Use it for impact and for *where* bow spray goes, not for steady drag.

**JSBSim on water: a useful find.** JSBSim already ships a flying-boat example, the Short S.23, with a [hydrodynamics file](https://github.com/JSBSim-Team/jsbsim/blob/master/aircraft/Short_S23/Systems/Short_S23-hydrodynamics.xml) [O]. It covers buoyancy, water drag, side force, lift, pitch, roll and yaw, wing floats and simple waves. So we need not start from zero, as [engineering-tools.md](../engineering-tools.md) implies. Limits:
- Its water data is the **S-40 hull from TN 512**, not the S.23's own hull.
- It contains hand-set "tweak factors" (0.5 on drag, 20 on lift, 1.5 on pitch, 4 on yaw).
- The author says it is validated only to the extent that it "may seem to fly right".
- The aircraft files are GPL, stricter than JSBSim's LGPL. Copy the *structure*, write our own file, and take advice before merging code.

**Water-contact model we should build:** tables of drag, lift and pitching moment against Cv, CΔ and trim (from step 7 or the tank), plus static buoyancy by compartment, plus an impact term from step 8, plus propeller-wash effects from step 3. Every table entry carries its source.

**Flooding check (step 5).** Run every loading at 180% buoyancy, then flood each compartment alone, then **each adjacent pair**, in fresh water. Report draft, trim, heel, lowest opening above water, and whether it returns upright. The rules behind this are in [certification-path.md](../certification-path.md). Repeat with the ramp seal failed.

## 5. Validation plan: eight cases with public data
Do them in this order. All NACA and NASA reports are free. "Printed p." is the page number on the sheet; "PDF p." counts from the file's first page.

### V1. Tapered wings, no propellers: [NACA TN 1677](https://ntrs.nasa.gov/citations/19930082315) [O]
- **Geometry:** complete. Table I (printed p. 14): span 15 ft, area 22.393 sq ft, aspect ratio 10.05, taper 2.5, washout, root and tip sections. One wing uses NACA 23020/23012, the same family as the Goose and Albatross.
- **Data:** Table II (p. 15): lift slope, best lift/drag, maximum lift. For the 230-series wing: lift slope 0.0835 per degree, best lift/drag 30.7, maximum lift coefficient 1.45.
- **Tools:** steps 1-4. **Pass:** lift slope within 5%, zero-lift angle within 0.5°, drag within 10% at cruise lift.

### V2. Twin-engine aircraft with power: [NASA TN D-4983](https://ntrs.nasa.gov/citations/19690007971) [O]
- **Geometry:** good. Figure 2(a) is a dimensioned three-view. Span 35.98 ft, wing 178 sq ft, chord 5 ft, propellers 6 ft, section a modified NACA 64₂A215. Missing: exact modified section and fuselage cross-sections.
- **Data:** a full-size aircraft in a wind tunnel: lift, drag, pitching moment with propellers off and at thrust coefficients 0, 0.20 and 0.44 (longitudinal data from figure 4); one engine out; downwash at the tail (figure 73).
- **Tools:** steps 2-4 and 9. **Pass:** power-off neutral point within 3% of MAC; change due to power has the right sign and is within 30%.

### V3. Twin booms in propeller wash: the closest layout to ours
**(a) [Petrov, Stepanov and Shmakov 2004](https://ojs.cvut.cz/ojs/index.php/ap/article/view/530) [O]**, five pages, free. A Russian (TsAGI) wind-tunnel model of a twin-engine, twin-boom, high-wing light transport with its fins in the propeller wash.
- **Geometry (p. 28):** span 2.43 m, area 0.54 m², chord 0.24 m, two six-blade 0.36 m propellers, tail area and arm ratios. **Missing:** wing section, chord distribution, boom shape and dimensioned drawing; figure 1 is a small sketch. The printed horizontal-tail arm (3.8) looks like a misprint. So this is a **trend case**, not an exact one.
- **Data:** lift, pitch and yaw at three power settings (figure 3, p. 29), yaw against sideslip (figure 4), rudder power (figure 5), one engine out (figure 6, p. 30).
- **What it found, at take-off flap:** the aerodynamic center moved from 53.7% to 32% of chord with power. Rudder power rose 1.6-1.7 times. Because both propellers turned the same way, the aircraft yawed even when flying straight. Losing the critical engine made this worse.

**(b) [NACA TN 1649](https://ntrs.nasa.gov/citations/19930082266) [O]**, a powered 1/7-scale twin-boom model. **Geometry:** Table I (printed p. 23) and a dimensioned three-view, figure 3(a) (p. 31): much better than (a). **Data:** directional stability table (p. 13), from −0.00045 to −0.00078 per degree of yaw. **Difference:** four propellers on the wing and no fuselage.
- **Pass:** (b) directional stability within 25%, power off and on; (a) right direction for all four effects, stability shift within one third.

### V4. Plain V-bottom, planing: [NACA TN 2876](https://ntrs.nasa.gov/citations/19930083757) [O]
- **Geometry:** complete: straight V, 4 in beam, 36 in long, deadrise 20° and 40°.
- **Data:** Table I (20°) and Table II (40°): load, drag, wetted lengths, center of pressure. The 20° table starts at 2° trim. Accuracy is stated on p. 4.
- Then add chine flare, as on real seaplanes: [NACA TN 2804](https://ntrs.nasa.gov/citations/19930083524) [O], 20° deadrise, section in figure 2, Tables I-II.
- **Use this instead of TN 3939**, which [engineering-tools.md](../engineering-tools.md) suggests. We read TN 3939's V-bottom tables: they cover 12-34° of trim, and no point sits inside Savitsky's speed *and* trim limits together.
- **Tools:** steps 6-7. **Pass:** lift and center of pressure within 10%, drag within 10%, wetted length within 10%.

### V5. Complete stepped hull, short afterbody: [NACA TN 512, Sikorsky S-40](https://ntrs.nasa.gov/citations/19930081307) [O]
- **Geometry:** offsets station by station in Table I (printed p. 13); main dimensions pp. 2-3. At 1/7 scale: length 99.42 in, beam 17.86 in, forebody 50.42 in, afterbody 31.79 in, step 0.57 in, deadrise 22°.
- **Data:** Table II (from p. 14): speed, load, drag, moment and draft at fixed trims up to 11° (lowest appears to be 2°; the scan is unclear) and loads of 20-120 lb (CΔ about 0.1-0.57). Drafts and righting moments at rest: figures 8-9.
- **Full-scale check (pp. 10-11):** NACA calculated 38 s to take off at 110 ft/s; Sikorsky reported 40 s. NACA itself warns that errors may have cancelled.
- **Watch:** measured drag **includes the model's air drag**. High-speed drag points scatter because spray hits the afterbody. The step is shallow (3.2% of beam).
- **Tools:** steps 5, 7, 9. **Pass:** drag within 10% at the hump and 15% at planing speed; moment sign correct; JSBSim take-off time within 15% of NACA's calculation.

### V6. Modern hull family with drag: [NACA TR 766, Model 84 series](https://ntrs.nasa.gov/citations/19930091845) [O, text version]
- **Geometry:** offsets in Tables I-III, near the end. Model 84-EF-3 has a 0.70 in deep step.
- **Data:** for 84-EF-3 the report gives "complete data": free-to-trim drag and trim (figure 39), fixed-trim design charts (figure 40), drafts at rest (figure 41). It also has wind-tunnel drag of the same hulls, so **one shape checks both air and water**. Loads reach CΔ 0.8, which covers a heavier Sea Duck.
- **Watch:** data are in charts, so they must be digitized; we read the text, not the chart images.
- **Tools:** steps 4 and 7. **Pass:** as V5, plus the correct *ranking* when step depth or afterbody angle changes. Ranking is what design needs.

### V7. Albatross prototype: [NACA RM L6J10](https://ntrs.nasa.gov/citations/20050019370) [O]
1/7-scale powered model of the Grumman XJR2F-1. Multiply model speed by 2.65 for full scale.

| Can be compared | Where | Note |
|---|---|---|
| Effective thrust against speed | Fig. 3, PDF p. 19 | Input, not a check |
| Lift and pitching moment, power off | Figs. 4-5, PDF pp. 20-21 | Flaps 20° and 45° |
| Same, full power | Figs. 6-8, PDF pp. 22-24 | Three elevator settings |
| Speeds where spray enters propellers and hits flaps | Figs. 13-14, PDF pp. 29-30 | About 8-13 ft/s model speed at heavy load |
| Trim limits of porpoising, power on and off | Fig. 15, PDF p. 31 | **The key figure.** Stable band about 6.5° with power, 8° without |
| Trim against speed during take-off | Figs. 16-18, 21, PDF pp. 32-34, 37-38 | Hump trim about 8-9° |
| Porpoising size and stable balance range | Figs. 19-20, 22, PDF pp. 35-36, 39 | Flaps up: 18-28% MAC at 26,000 lb, elevators at −10° |
| Skipping on landing, step vents open or closed | Table, printed p. 8 | Seven trims open, eight closed |

**Cannot be compared: water drag, bottom pressure, landing g, wetted length, draft.** None is given. Landing g is in [RM L7E14](https://ntrs.nasa.gov/citations/20050019391) [O].

**Geometry present:** Table I (PDF pp. 13-14) and a three-view (figure 1, PDF p. 17).
**Geometry missing:**
- Hull offsets or cross-sections. The report says Grumman supplied the lines but does not print them.
- Bow shape and how deadrise changes along the hull; exact chine flare; vent layout beyond total area.
- Wing sections and twist, flap and slat shape, wing floats, tail sections, propeller blade shape.

**The model was not a true miniature.** Propellers were oversize (19.5 in in Table I, 19.60 in on the drawing; true scale is 19.0). The balance point sat 1.5 in high. Pitch inertia was 12% too large. Slats were added to delay stall. **Simulate the model as built, not the aircraft.**

- **Tools:** steps 3, 7, 9. **Pass (weak case, because we must guess the hull):** hump trim within 1.5°; lower porpoising limit within 1.5° at three speeds; spray-entry speeds within 20%. Run three plausible bow shapes and report the spread.
- **Close relative:** the Goose, [NACA WR L-475](https://ntrs.nasa.gov/citations/19930093028) [O]. It adds wing sections and pitch inertia (Table I, printed pp. 11-12). Full power raised lift about 43%, and it lowered the lower porpoising limit by 5° at 25 ft/s. Its hull lines are also missing.

### V8. Landing impact: [NACA RB L5F15](https://ntrs.nasa.gov/citations/19930092987) [O] and [RB L5A24](https://ntrs.nasa.gov/citations/19930093048) [O]
- **Geometry:** float forebody, 22.5° deadrise like the Albatross, **offsets in Table I** of L5F15.
- **Data:** L5F15 figure 2: impact load against descent angle, trims 3-12°. L5A24 figures 2-3: 1,100 lb float, 3° trim, at 45 and 98 ft/s. Peak load rises with descent angle to the power 1.36. Stated accuracy is ±0.5 g.
- **Then waves:** RM L7E14 figures 4-6. The *most probable* peaks were about 4 g and 6 g in the two wave heights; the 6.5 g and 8.5 g usually quoted are maximums. Wave contact point was not controlled, so compare **spread, not single runs**.
- **Pass:** peak acceleration within 15% or 0.5 g; exponent 1.2-1.5.

**Gaps.** No public case found covers porpoising *and* full hull offsets *and* propellers together. None covers a ramp behind a step. For flight behaviour, NASA CR-2000-210561 (suggested in engineering-tools.md) turns out to be a **tail-icing study** [O]: the comparisons we read have ice shapes fitted, and it calls overall agreement only "fair" in one maneuver. Do not use it as a clean-aircraft check. A clean Twin Otter flight record is still needed.

## 6. Physical tests
### Scaling: why one small model cannot do everything
- **Waves and spray height follow Froude:** model speed = full speed ÷ √scale; weight ÷ scale³; time ÷ √scale; g stays the same.
- **Friction and stall follow Reynolds,** which a small model cannot match. Using the L6J10 numbers (95 in beam, 106 ft/s), full scale is about 78 million; a 1/7 model reaches about 4 million.
- **So:** tank drag must be split into wave part and friction part, and friction recalculated for full size. Model wings stall early (hence the slats above). Model spray droplets are relatively too large. Measure lift and stall in a wind tunnel, not in the tank.

Model needed for an assumed 17,500 lb aircraft lifting off at an assumed 75 knots, with an assumed 80 ft span:

| Scale | Speed | Weight | Span | Comment |
|---|---|---|---|---|
| 1/6 | 15.8 m/s | 36.8 kg (81 lb) | 4.1 m | Best data; too heavy for the 55 lb drone limit |
| **1/7** | 14.6 m/s | 23.1 kg (51 lb) | 3.5 m | **Recommended:** same scale as L6J10 and TN 512; just under 55 lb |
| 1/10 | 12.2 m/s | 7.9 kg (17.5 lb) | 2.4 m | Fits more tanks; poorer friction and spray |

### Towing tanks open to outside customers

| Tank | Top speed, size | Our 1/7 model? | Price |
|---|---|---|---|
| **[Davidson Laboratory, Stevens](https://www.stevens.edu/davidson-laboratory/facilities)**, New Jersey [O] | 100 ft/s (30.5 m/s); 320 × 16 ft | **Yes** | Not published |
| [QinetiQ Haslar](https://www.qinetiq.com/en/what-we-do/services-and-products/marine-towing-tank), UK [O] | 12.25 m/s; 270 × 12.2 m | Up to 84% of lift-off speed; 1/10 just fits | Not published |
| [Boldrewood, Southampton](https://www.nwtf.ac.uk/facility/towing-tank/), UK [O] | 10 m/s; 138 × 6 m | Hump and early planing only | Not published |
| [Memorial University](https://mun.ca/engineering/research/centres-and-facilities/research-centres/oerc/user-policy/), Canada [O] | Not confirmed | Ask | **$1,000 a day**, $250 an hour after hours; may vary |

**Davidson is the clear first choice.** Its tank was built in 1944 for seaplane series tests. In 2024 a startup with three co-founders, Tidal Flight, tested porpoising, drag and directional stability there with a **3D-printed 1/6-scale fuselage** taken from its own flying model ([Stevens, 18 Dec 2024](https://www.stevens.edu/news/tidal-flight-tests-first-3d-printed-model-in-davidson-laboratorys-high-speed) [O]). That is almost exactly our plan. The Grumman hull was also developed at Stevens (L6J10, reference 2).

### Low-speed wind tunnels

| Tunnel | Test section | Price |
|---|---|---|
| **[University of Washington (UWAL)](https://www.uwal.uw.edu/files/2026/09/UWAL-EXTERNAL-rate-guide-September-2026-V8.pdf)** [O] | 8 × 12 ft† | **$995 an hour, 9-hour minimum ($8,955 a day)**, from 1 Sept 2026. Power supply for electric propellers (up to 40 kW): $2,900 a test |
| [Embry-Riddle](https://erau.edu/research-and-innovation/labs/wind-tunnel-facility), Florida [O] | 4 × 6 ft, 230 mph | **$600 an hour, 8-hour days ($4,800)**; undated |
| [Glenn L. Martin, Maryland](https://research.umd.edu/capabilities/core-facilities/glenn-l-martin-wind-tunnel) [O] | 7.75 × 11 ft, 230 mph | On request |
| [Texas A&M](https://lswt.tamu.edu/services/) [O] | Not confirmed | On request |

Plan for a powered model of about 7 ft span in an 8 × 12 ft tunnel: near 1/11 scale (est.). A useful first entry is 3-5 days: roughly **$30,000-50,000 before the model** (est., from the UWAL rate).

### Order of testing
1. Bare hull, fixed trim, three step positions: feeds JSBSim and checks step 7.
2. Same hull, correct weight and inertia, wing and propellers on: porpoising and spray.
3. Wind tunnel, power on and off, one engine out, with fins at two sizes.
4. Flying 1/7 model from calm water, then small waves.

**Write each prediction down and date it before the test.** A prediction made afterwards proves nothing.

## 7. Making results others can trust
- **One folder per run:** geometry hash, input files, solver version, container image, machine type, log, output CSV, plot, cost, and a one-page result with pass or fail.
- **Digitize once, twice:** two independent readings of every NACA chart; the difference is the reading error. Keep both.
- **Report error bars:** mesh error + test error + reading error. "Agrees" means inside the combined band.
- **Hold one back:** tune settings on V4 and V5, then run V6 with settings frozen.
- **A second agent repeats** each passed case from the text files alone, on a clean machine.
- **Failures stay in the record.**

## 8. Main problems and ways through
| Problem | Solutions |
|---|---|
| **No published hull matches ours**, and L6J10 omits its lines | Start from S-40 offsets; blend towards Albatross dimensions; test the spread of plausible bows. Ask Stevens for its report 292 and Grumman's successor for lines (a person must do this) |
| **Power removes pitch stability** (V3) | Larger or higher tailplane; more forward balance limit; propellers that turn in opposite directions; less thrust-line offset. Compare all in VSPAERO in week 3 |
| **Fins sit in swirling wash; engine-out yaw** | Opposite-turning propellers if a certified pair exists; larger fins; rudder sized for one engine out at take-off power |
| **CFD hides false air under the hull** | Fixed-trim runs first; fine mesh at the waterline; always publish the wetted-bottom picture; tank data as judge |
| **Porpoising cannot be predicted cheaply** | Copy proven step position and afterbody angle; adjustable step on the tank model, as NACA did; find the limits in the tank |
| **Spray reaching propellers and booms** | High engines; chine flare; spray strips; use L6J10 figure 13 as the target. Powered tank model decides |
| **Ramp and step junction has no data** | Keep the ramp sill above water; test "ramp closed", "seal leaking" and "ramp removed" hulls in the same tank visit |
| **Laptop is too small for steps 4, 7, 8** | Coarse case on a laptop to catch errors, then identical files in the cloud with a cost cap |
| **Fast tanks are rare** | 1/7 at Davidson; or 1/10 at QinetiQ; or accept hump-only data elsewhere |
| **Agents can produce confident nonsense** | Frozen pass levels, held-back case, independent rerun, and a paid seaplane hydrodynamicist reviewing V5-V7 |

## 9. First four weeks, in order
**Week 1: data and air basics**
1. Set up the run-folder template and the pass/fail sheet.
2. Type in the TN 1677, TN 2876 and TN 512 tables from page images; second reader checks.
3. Run V1 in AVL, AeroSandbox and VSPAERO.

**Week 2: hull and floating**
4. Build the S-40 hull from TN 512 offsets as a sealed solid. Compare with its printed dimensions.
5. Write the hydrostatics and flooding script. Pass the box, wedge and S-40 draft checks.
6. Run V4 in OpenPlaning, inside its limits only.

**Week 3: propeller wash and first water run**
7. Run V2, then V3, in VSPAERO. Then a first Sea Duck layout, power off and on. **Decision: tail size, propeller rotation, engine height.**
8. Rent one machine. Run one V4 point in OpenFOAM on three meshes, with a $200 cap.

**Week 4: the real hull**
9. If step 8 passed: S-40 fixed trim at three speeds (below, at and above the hump).
10. Build the JSBSim water file from TN 512's measured tables, not from CFD, and check take-off time.
11. Draft the Davidson test request at 1/7 scale. A person sends it.
12. **Review:** continue with CFD on water, or put the money into the tank sooner? If V5 drag misses by more than 20%, choose the tank.

## 10. Not confirmed
- All run times, memory and costs marked est. No case was run.
- TR 766 and TN 512, 2876, 2804, D-4983 and L5F15 were read as scanned text, not page images. Offsets exist, but some digits are garbled there.
- The Generic Prismatic Planing Hull thesis named in engineering-tools.md was too large to open here. No public CAD file for that hull was found.
- TU Delft lists an open wing-propeller dataset (PROWIM-C) [N]; its site blocked us. It could be a sharper wash-on-wing check than V2.
- Any price not shown; Memorial's carriage speed; whether a rented CPU core matches the study's cores.
- Whether the US Naval Academy tank (32 ft/s) takes outside work.
