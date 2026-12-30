# Sea Duck (Conwing L-16): full-scale size and proportions

*Research report. Last edited 2026-12-29 14:45 CST. Later corrections are in [decisions](../decisions.md).*

Compiled 2026-12-29 for the parametric 3D model.

## 1. The short answer

- **No official size was found.** Every figure in feet below is an estimate. No show source or Disney document with a dimension turned up.
- **The shape is much better known than the size.** A fan-hosted three-view drawing agrees with a real frame of the show to within about 5% on most front-view ratios.
- **Working size: span 75 ft (22.9 m), length 65 ft (19.9 m).** Plausible span range: 62 to 96 ft.
- **Biggest uncertainty:** scale. Nothing ties the drawing to feet except seats, doors and people, and cartoons draw those loosely. Second: the drawing's own side and top views disagree on length by 25%.

**Labels used:** **[S] stated** by a source. **[M] measured** by me from picture pixels. **[I] inferred** by calculation or judgement.

**Model rule:** build everything as a fraction of span `b` (section 3). Then changing one number rescales the aircraft.

## 2. Sources

### 2.1 Pictures used for measuring

| Ref | Picture | What it is | Trust |
|---|---|---|---|
| A | [Three-view with interior plan](https://static.wikia.nocookie.net/disney/images/c/cd/The_Sea_Duck.png/revision/latest?cb=20131020201500), 2040 x 2950 px | Titled "Conwing Aircraft Corporation, Model L-16 Transport". Uploaded to a Disney fan wiki in 2013 with no author or licence. Probably fan-made | High for front-view shape, medium for length, **no scale bar** |
| B | [Head-on frame from the show](https://static.wikia.nocookie.net/disney/images/2/27/Sea_Duck_Front.png/revision/latest?cb=20120716051550) | Animation frame, slightly stretched sideways (propeller circle is 9% wider than tall) | High: this is the show |
| C | [Production model sheet, "New Final", 11/30/89](https://static.wikia.nocookie.net/disney/images/e/e6/Sea_Duck_Model_Page.jpeg/revision/latest?cb=20231130223502) | Disney drawing in perspective | High for features, not measurable |
| D | [Moored frame, side-on](https://static.wikia.nocookie.net/disney/images/e/e9/The-Sea-Duck-1.png/revision/latest?cb=20160429104317) | Animation frame | Good for boom length |
| E | [Dock frame with a standing character](https://static.wikia.nocookie.net/disney/images/a/aa/Sea_Duck_Landed.png/revision/latest?cb=20120716051627), 400 x 278 px | Animation frame | Weak: character is only about 37 px tall |

The [early concept painting](https://static.wikia.nocookie.net/disney/images/5/57/Early_Design_of_the_Sea_Duck.jpg/revision/latest?cb=20150529124524) shows a different aircraft (engines on struts above the wing, no visible booms). Do not use it.

### 2.2 Models, toys and games

Full-size values exist only where the maker stated a scale. A designer's guess is not canon.

| Source | Span | Length | Height | Scale | Full-size span | Length/span | Trust as evidence of size |
|---|---|---|---|---|---|---|---|
| Drawing A | none | none | none | none | none | 0.87 side, 0.66 top [M] | Shape only |
| [Flite Test FT Sea Duck](https://www.flitetest.com/articles/ft-sea-duck-build) | 56 in [S] | not stated | not stated | none | none | not stated | None. Shape altered to fly |
| Flite Test giant version | about 104 in [I]: 56 x 1.85 | not stated | not stated | none | none | not stated | None. [Article](https://www.flitetest.com/articles/giant-sea-duck-build-behind-the-scenes) says to enlarge plans by 185% |
| [SimplePlanes game build 1](https://www.simpleplanes.com/a/66cI2p/Conwing-L-16-Sea-Duck) | 41.2 ft [S] | 34.3 ft [S] | 13.3 ft [S] | 1:1 in game | 41 ft | 0.83 | Very low. Too small to stand up in (section 4) |
| [SimplePlanes game build 2](https://www.simpleplanes.com/a/Irlg0V/Sea-Duck-TaleSpin) | 50.6 ft [S] | 48.4 ft [S] | 20.0 ft [S] | 1:1 in game | 51 ft | 0.96 | Very low |
| [SimplePlanes game build 3](https://www.simpleplanes.com/a/Q8m9s9/Sea-Duck-Tale-Spin) | 75.2 ft [S] | 50.7 ft [S] | 17.1 ft [S] | 1:1 in game | 75 ft | 0.67 | Low |
| [Paper model, Zealot forum](https://www.zealotmodels.com/goto/post?id=810932) | not given | not given | not given | 1/72 [S] | none | not given | None until printed and measured |
| [LEGO Technic 42152 alternate build](https://www.eurobricks.com/forum/forums/topic/194452-42152-conwing-l-16-cargo-seaplane-alternate-build/) | 46 cm [I] | 40 cm [I] | 12 cm [S] | none | none | 0.87 | Shape only. Page says "40x46x12cm"; I assume the larger is span |
| [LEGO build by "anira"](https://www.openstuds.com/mocs/anira-the-sea-duck-from-talespin) | 64 cm [S] | not stated | not stated | tagged "minifig scale" | not meaningful | not stated | None. Minifigures are too wide to give one scale |

**Could not open (site blocked me), so treat as leads only.** Figures come from search excerpts:

- Arma Models AM72236, 1/72, listed on Scalemates as a 2024 new tool. No part or box dimensions in the excerpt. **Buying or asking the maker is the best single check:** measured span x 72.
- eBay hand-made "1/144, 8 in wingspan": 8 x 144 = 1,152 in = **96 ft**. The seller's scale is probably nominal.
- Printables 206938: 35 cm span, 32 cm long, ratio 0.91. Printables 1700692: 38 by 33 cm, ratio 0.87.
- Cults3D radio-control files: 1,250 mm span. A mahogany desk model: 11.5 in span. No scale given for either.

**Not found:** dimensions for the Disney/ERTL toys, a flight-simulator add-on, or a dimensioned official drawing.

## 3. Proportions that do not depend on size

Measured on drawing A. Front-view span is 2007 - 31 = **1,976 px**. The top view is drawn 3% wider: 2,034 - 4 = 2,030 px. Line picking is good to about 2%; treat each ratio as +/-5% unless noted.

| Item | Pixels / span | Ratio to span `b` | Cross-check, show frame B | Use |
|---|---|---|---|---|
| Overall length, side view | 1,724 / 1,976 | 0.872 | n/a | **0.87** (range 0.66 to 0.91) |
| Overall length, top view | 1,332 / 2,030 | 0.656 | n/a | see note 1 |
| Hull length, side view | 1,085 / 1,976 | 0.549 | n/a | **0.55** |
| Hull length, top view | 887 / 2,030 | 0.437 | n/a | see note 1 |
| Hull maximum beam | 333 / 1,976 | 0.169 | 0.164 | **0.168** |
| Boom (engine) spacing | 612 / 1,976 | 0.310 | 0.300 | **0.31** |
| Boom, front of cowling to fin trailing edge | 1,210 / 1,976 | 0.612 | n/a | **0.61** |
| Propeller diameter | 337 / 1,976 | 0.171 | 0.158 to 0.173 | **0.17** |
| Engine cowling diameter | 172 / 1,976 | 0.087 | not measured | **0.087** |
| Tail span | 476 / 935 (reduced copy) | 0.509 | 0.488 (0.481 in top view) | **0.49** |
| Float spacing | 744 / 935 (reduced copy) | 0.796 | 0.760 | **0.78** |
| Float length | 330 / 1,976 | 0.167 | n/a | **0.167** |
| Wing chord, average | area / span | 0.117 | n/a | **0.117** |
| Wing chord, thickest part | 281 / 2,030 | 0.138 | n/a | **about 0.13** |
| Wing area / span squared | traced outline | 0.117 | n/a | **0.117** |
| Aspect ratio (span / average chord) | 1 / 0.117 | 8.6 | n/a | **8.6** |
| Tail arm, wing to tailplane quarter-chords | 862 / 1,976 | 0.436 (0.33 top view) | n/a | **0.44** |
| Keel to fin tip | 483 / 1,976 | 0.244 | n/a | **0.24** |
| Ground to fin tip, wheels down | 553 / 1,976 | 0.280 | n/a | **0.28** |
| Hull length / beam | 1,085 / 333 | 3.3 | n/a | **3.3** |

**Positions (side view, from the nose, as a fraction of span):** propeller 0.26; wing quarter-chord 0.36; main wheels 0.39; hull stern 0.55; tailplane quarter-chord 0.80; fin trailing edge 0.87. The engine centreline sits just above the wing, and the bottom of the propeller circle is 0.048 above the keel.

**Note 1: the length conflict.** The top view is shortened fore-and-aft by about 20 to 25% compared with the side view. I prefer the side view because:

- In show frame D, the far boom measures about 9.6 cowling-heights long. The side view gives 1,210/147 = 8.2. The top view gives 959/168 = 5.7.
- Four models in section 2.2 fall between 0.83 and 0.91. One game build is longer (0.96) and one (0.67) supports the top view. Some may have copied drawing A, so this is weak support.

**Flite Test check:** I scaled its plan sheets (20 px = 1 in). Hull side 27.1 in / 56 in = 0.48; tail 25.3 / 56 = 0.45; wing chord 9.0 / 56 = 0.16. So it has a shorter hull, smaller tail and much fatter wing than the show. Good for flying, poor for copying the look.

## 4. Full-scale size: low, likely, high

### 4.1 Clues to scale

Formula: full-size span = real size of object x (span px / object px).

| Clue | Assumed real size [I] | Arithmetic | Span |
|---|---|---|---|
| Floor grid in drawing A | one square = 1 ft (**not labelled**) | 2,030 / 28.8 px | 70 ft |
| Cockpit-to-hold door | 22 to 26 in wide | 2,030 / 54 x 1.83 to 2.17 ft | 69 to 81 ft |
| Outside cockpit door | 4 to 5 ft tall | 1,976 / 117 x 4 to 5 ft | 68 to 84 ft |
| Pilot seats | 22 to 26 in wide | 2,030 / 46 x 1.83 to 2.17 ft | 81 to 96 ft |
| Bunk | 6 to 6.5 ft long | 2,030 / 102 x 6 to 6.5 ft | 119 to 129 ft, outlier |
| Room to stand in the hold | 6 to 6.75 ft, plus 1.5 ft of floor and hull bottom | 1,976 / 207 x 7.5 to 8.25 ft | 72 to 79 ft |
| Character on the dock, frame E | 5 to 6 ft tall | cowling is 41 px, character 36.5 px: 1.12 x 5 to 6 / 0.087 | 65 to 77 ft, +/-15% or worse |
| Fan-wiki "four tons" of cargo | 8,000 lb | see below | 74 to 85 ft |

**Cargo clue:** the [fan wiki text](https://talespin.fandom.com/api.php?action=parse&page=Sea_Duck&prop=wikitext&format=json) says the hold takes "up to four tons". I have not traced that to an episode.

- C-82 carries 18,000 of 54,000 lb (33%). Arava carries 5,181 of 15,000 lb (35%).
- So 8,000 lb of cargo implies about 23,200 to 24,000 lb takeoff weight.
- At wing loadings of 36.2 (Albatross) and 28.7 lb/sq ft (Mallard): 23,200/36.2 = 641 sq ft; 24,000/28.7 = 836 sq ft.
- Span = square root of (area / 0.117) = 74 to 85 ft.

**Why not 41 or 51 ft?** Hull depth under the wing is 0.105 of span. At 51 ft that is 5.3 ft, less 1.5 ft of structure: 3.8 ft of headroom. The show's characters stand and walk.

### 4.2 Estimates

| | Low | **Likely** | High |
|---|---|---|---|
| Span | 62 ft (18.9 m) | **75 ft (22.9 m)** | 96 ft (29.3 m) |
| Length at 0.87 | 54 ft | **65 ft (19.9 m)** | 84 ft |
| Length if the top view is right (0.66) | 41 ft | 49 ft | 63 ft |
| Height on wheels | 17 ft | **21 ft** | 27 ft |
| Hull length x beam | 34 x 10.4 ft | **41 x 12.6 ft** | 53 x 16 ft |
| Wing area | 449 sq ft | **657 sq ft** | 1,076 sq ft |
| Average chord | 7.2 ft | **8.8 ft** | 11.2 ft |
| Boom spacing | 19 ft | **23 ft** | 30 ft |
| Tail span | 30 ft | **37 ft** | 47 ft |
| Propeller diameter | 10.5 ft | **12.8 ft** | 16.3 ft |
| Closest in wing area | Mallard, 444 sq ft | between the two | Albatross, 1,035 sq ft |

- **Low:** the smallest where an adult nearly stands in the hold (6.5 - 1.5 = 5.0 ft; people stoop).
- **Likely:** 75 ft falls inside five of the eight clue ranges (inner door, outer door, headroom, dock character, cargo).
- **High:** set by the seats and the 1/144 model. Real C-82 propellers (15 ft 2 in) also fit here: 15.2/0.17 = 89 ft.
- My confidence that a careful show-based study would land in 62 to 96 ft: about 80%. In 68 to 84 ft: about 60%. These are judgement, not statistics.

**Weight check at 75 ft:** 19,000 lb (the US small-aircraft "normal category" limit) over 657 sq ft is 28.9 lb/sq ft, the same as a Mallard. At 23,000 lb it is 35, like an Albatross. Either is flyable; the choice is about certification.

## 5. Compared with real aircraft

Real figures are from the linked Wikipedia pages [S]; ratios are mine [I].

| Aircraft | Span ft | Length ft | Length/span | Wing area sq ft | Aspect ratio | Max or gross lb | lb/sq ft |
|---|---|---|---|---|---|---|---|
| **Sea Duck, likely** | **75** | **65** | **0.87** | **657** | **8.6** | 19,000 to 23,000 | 29 to 35 |
| [Goose](https://en.wikipedia.org/wiki/Grumman_G-21_Goose) | 49.0 | 38.5 | 0.79 | 375 | 6.4 | 8,000 | 21 |
| [Mallard](https://en.wikipedia.org/wiki/Grumman_G-73_Mallard) | 66.7 | 48.3 | 0.72 | 444 | 10.0 | 12,750 | 29 |
| [Albatross HU-16B](https://en.wikipedia.org/wiki/Grumman_HU-16_Albatross) | 96.7 | 62.8 | 0.65 | 1,035 | 9.0 | 37,500 | 36 |
| [C-82](https://en.wikipedia.org/wiki/Fairchild_C-82_Packet) | 106.5 | 77.1 | 0.72 | 1,400 | 8.1 | 54,000 | 39 |
| [S-38](https://en.wikipedia.org/wiki/Sikorsky_S-38) (biplane) | 71.7 | 40.4 | 0.56 | 720 | 7.1 | 10,479 | 15 |
| [Arava](https://en.wikipedia.org/wiki/IAI_Arava) | 68.8 | 42.7 | 0.62 | 470 | 10.1 | 15,000 | 32 |

**What stands out:** the wing is ordinary, and the booms are long, not short. The odd parts are the wide, stubby hull and the big engines.

| Hull | Length / beam |
|---|---|
| Sea Duck | 3.3 |
| Sikorsky S-38: 30 ft / 82 in ([NACA Circular 79](https://ntrs.nasa.gov/api/citations/19930090672/downloads/19930090672.pdf)) | 4.4 |
| Albatross prototype: (312 + 252) / 95 in ([NACA RM L6J10](https://ntrs.nasa.gov/api/citations/20050019370/downloads/20050019370.pdf)) | 5.9 |

## 6. Cargo bay

As drawn in the top view of A [M], then scaled [I]:

| | Ratio | 62 ft | **75 ft** | 96 ft |
|---|---|---|---|---|
| Floor length, bulkhead to ramp hinge | 0.20 (0.245 if stretched to match the side view) | 12 to 15 ft | **15 to 18 ft** | 19 to 24 ft |
| Width, front / back | 0.076 / 0.068 | 4.7 / 4.2 ft | **5.7 / 5.1 ft** | 7.3 / 6.6 ft |
| Ramp clear width | 0.059 | 3.6 ft | **4.4 ft** | 5.6 ft |
| Hull depth under wing | 0.105 | 6.5 ft | **7.9 ft** | 10.1 ft |
| Headroom, less 1.5 ft of structure | | 5.0 ft | **6.4 ft** | 8.6 ft |

Volume at 75 ft: 15 to 18 x 5.4 x 6.4 ft = about **520 to 620 cu ft**.

**What fits at 75 ft:**

- People, stretchers, crates, motorcycles, a small quad bike: yes.
- **A small vehicle: not as drawn.** A [Willys Jeep](https://en.wikipedia.org/wiki/Willys_MB) is 62 in (5.2 ft) wide, 11 ft long and 52 in tall folded. The ramp is 4.4 ft wide. With 3 in of clearance each side it needs 5.7 ft, which means a span of 5.7/0.059 = 97 ft.
- **Easy fix:** the drawing wastes space. The outer hull at the wing trailing edge is 253/2,030 = 0.125 of span, or 9.4 ft at 75 ft, around a hold only 5.1 ft wide. A 7 ft clear hold and ramp leaves 1.2 ft per side for structure. The outside look does not change.

## 7. Proportions likely to cause trouble

Calculated at 75 ft. All fixes are proposals [I] and need tank and wind-tunnel work.

| # | Problem | Evidence | Fix that keeps the look |
|---|---|---|---|
| 1 | **Stubby hull, almost no afterbody.** Risk of porpoising (pitching on the water), heavy spray and drag | Length/beam 3.3 against 5.9. If the step is under the wing, about 1.0 beam of hull is behind it, against 252/95 = 2.7 on the Albatross | Keep the wide flared upper hull and snub nose. Narrow the planing bottom to about 0.12 of span. Extend a slim afterbody back under the booms, where shadow hides it |
| 2 | **No hull step.** Without one, water suction holds the aircraft down | None visible in the side view of A | Add a faired step just behind the balance point. Paint the colour break along it |
| 3 | **Rear door against waterline.** Dry sill or standing headroom, not both | The hinge is about 0.05 of span up the stern: 3.8 ft above the keel. Estimated draft is 2.3 to 2.6 ft, so it is dry by only about 1.3 ft. But a floor at that level leaves 7.9 - 3.8 = 4.1 ft of headroom. A floor low enough to stand on is under the waterline at the back | Deepen the hull by 0.02 to 0.03 of span and set the wing on the roof. Slope the last few feet of floor up to a high sill. Fit a watertight inner door |
| 4 | **Propellers close to the water** | Circle bottom is 0.048 x 75 = 3.6 ft above the keel. Less draft: 12 to 15 in. US large-aircraft rules ask for [18 in](https://www.law.cornell.edu/cfr/text/14/25.925), before counting waves | Same wing raise as #3 adds 1.5 to 2.2 ft. Use five or six blades at about 0.145 of span (10.9 ft). Add spray rails |
| 5 | **Propellers close to the hull.** Noise and fatigue | Tip to hull 25/1,976 x 75 = about 11 in; to the nose lamps about 5 in. Legal minimum is 1 in plus vibration margin | Smaller propellers (#4) add about 11 in. Reinforce the skin in the propeller plane. Move the lamps forward |
| 6 | **Oversized engine cowlings.** Drag | 0.087 x 75 = 6.5 ft across. A Pratt & Whitney R-1830 engine is [48 in](https://en.wikipedia.org/wiki/Pratt_%26_Whitney_R-1830_Twin_Wasp) | Keep a round front, cut to 0.06 to 0.065. Turboprops fit inside a round nose ring; use spare space for cooling, wheels or fuel |
| 7 | **Fin size is only average** for engine failure, with a big hull side area ahead | Fin volume 0.041 (top view) to 0.054 (side view). One [design example](https://computationaldesignlab.github.io/aircraft-design/tail_sizing.html) uses 0.065 | Make the fins 20 to 30% taller or broader; the show's fins are already bold. Add ventral area under the booms |
| 8 | **Wing-tip floats sit low.** Both would drag at rest | Float bottoms are 0.014 x 75 = 1.1 ft above the keel, below the waterline by 1.2 to 1.5 ft | Shorten the struts so floats touch at 1 to 2 degrees of heel, or retract them |
| 9 | **Wing passes through the hold.** Cuts headroom | The side view puts the wing in the top of the hull | Same wing raise as #3 |

**Correction to a common worry: the tail arm is not short.** At 0.44 of span it is about 3.7 average chords. Tail volume is 1.18 by the side view and 0.74 by the top view; the same design example uses 0.8. The real price of long booms is weight and flexing, so check stiffness and flutter early. If weight is tight, booms could shrink about 10% before the look suffers.

**One change does most of the work:** raising the wing, engines and booms by 0.02 to 0.03 of span eases problems 3, 4, 5 and 9.

**Draft estimate:** a V-shaped bottom 12.6 ft wide, 33.8 ft long and 2.8 ft deep to the chine, with 0.7 end-shape allowance, displaces 0.5 x 12.6 x 2.8 x 33.8 x 0.7 = 417 cu ft (26,700 lb of fresh water). Draft scales with the square root of weight: 2.3 ft at 19,000 lb, 2.6 ft at 23,000 lb. Error perhaps +/-20%.

## 8. Existing models and plans

| Item | Licence | Use it for |
|---|---|---|
| [Sketchfab, "Conwing L-16 / Sea Duck / Tale Spin" by UlissesVinicios](https://sketchfab.com/3d-models/conwing-l-16-sea-duck-tale-spin-50fd19cae9e346348276691970dbdb5e) | **CC BY 4.0**, credit required, commercial use allowed; downloadable, 4,896 faces | **Best starting mesh.** Visual reference only: too coarse for airflow or hull lines. I read its listing but did not download or measure it |
| [Flite Test plans (PDF)](https://s3.amazonaws.com/plans.flitetest.com/stonekap/FT_Sea_Duck_v1.0_Full-Size.pdf) | On the sheet: free, "personal use only. Not for commercial use" | A cheap flying test model. Do not derive product geometry from it |
| [Sketchfab, stocktrajer](https://sketchfab.com/3d-models/conwing-l-16-sea-duck-talespin-dadfd1670c7343e2ac4267ae05234e1c) (5.0M faces) and [hangar.b.productions](https://sketchfab.com/3d-models/the-sea-duck-391dbb37689440ab96e436c8a8ab664b) (2.6M faces) | None given; not downloadable | Look, or ask the authors |
| [DeviantArt profile art by Katana70065](https://www.deviantart.com/katana70065/art/Conwing-Model-L-16-Sea-Duck-837754766) | CC BY-NC-ND 3.0: no commercial use, no changes | Look only |
| Drawing A | Unknown author, Disney subject | Measure ratios; do not copy into the repository |
| CGTrader, Printables, Cults3D, MakerWorld files | Not confirmed: pages blocked me | Check each licence before use |

**Rights warning [I]:** a CC licence covers only the modeller's own work. Disney may still hold rights in the Sea Duck design and name. Before selling anything, get legal advice.

## 9. What would settle the open questions

1. **Measure the 1/72 Arma kit** (span and length). It settles that maker's opinion, not canon.
2. **Trace drawing A's author.** The TaleSpin Sourcepage (talespinsourcepage.i8.com) is said to have hosted L-16 exterior and interior diagrams. The archived [home page](https://web.archive.org/web/20051222084001/http://talespinsourcepage.i8.com/) opens; I could not reach its aircraft page.
3. **Measure 10 to 20 clean show frames** with a character beside the aircraft. This is the best way to narrow the scale.
4. **Decide length by eye:** model 0.87 and 0.75 side by side against sheet C.
5. **Then stop chasing canon.** Choose span from the mission, and keep the ratios in section 3 except where section 7 says to change them.
