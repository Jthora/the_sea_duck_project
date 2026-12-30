# Reference library 3: blueprints and exact specifications

*Research report. Last edited 2026-12-29 16:01 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 29 December 2026. **23 files, 148 MB**, are in `references/blueprints/` (kept on this computer, not in git). Links, terms and fingerprints: [blueprints.csv](../../../data/library/blueprints.csv). Numbers we copied out: [group-weights.csv](../../../data/group-weights.csv) and [hull-offsets.csv](../../../data/hull-offsets.csv).

**How to read it**
- **[O]** = we opened it and looked at the page named. **[N]** = seen only in a search result or catalog, or general knowledge. Not checked.
- **PDF p** counts from the first page of the file.
- **Hull lines** = drawings of the hull's cross-sections at many points ("stations") along its length. **Offsets** = the same shape as a table of measurements. You need one or the other to build a true 3D hull.
- **Group weights** = an aircraft's empty weight split into wing, tail, hull, gear, engines and so on.

## 1. Short answer
1. **We now have real hull shapes, free.** The best is the Albatross: a full lines drawing with full-size stations. We also have five printed offset tables, including one designed for small amphibians and one from a twin-hull, twin-boom flying boat. This corrects [reference-aircraft.md](../reference-aircraft.md) section 8, which says no free station-by-station lines exist.
2. **We now have real part-by-part weights.** The best is a 1941 factory statement for the PBY-5A, a twin-engine amphibian with a metal hull. It lists the hull, wheels and tip floats separately. NASA adds two turboprops, the Metro II and CV-600.
3. **We did not find part-by-part weights for the three aircraft AP-001 must predict** (Arava, Twin Otter, Seastar). AP-001 can still be checked on their total empty weights. The parts can be checked on the PBY-5A and Metro II.
4. **Three gaps remain open:** boom structure, a watertight rear ramp in a hull, and modern engine-mount data. The first two probably need our own design and tests. The third needs a request to the engine maker.
5. **A warning from the CL-215.** The US Army weighed one in 1972. It could carry 10,759 lb, not the 12,000 lb the maker stated (PDF p 31) [O]. Our cargo promise needs a weight margin and an early weighing plan.

## 2. Ranked gap table
Ranked by how much each gap blocks the [plan](../../plan.md). **Have** = on this computer. **Link** = free to read, not copied.

| # | What is missing | Why it matters | Best source found | Status |
|---|---|---|---|---|
| 1 | Part-by-part weights, amphibian | AP-001; decides cargo and range | PBY-5A actual weight report, PDF pp 5-14 | **Link**; numbers in our CSV |
| 2 | Part-by-part weights, small turboprop | AP-001 | NASA CR-152364, PDF pp 20-24 | **Have** |
| 3 | Part-by-part weights: Arava, Twin Otter, Skyvan, CASA 212 | Closest aircraft to ours | Torenbeek or Roskam textbooks [N]; the makers | **Buy**, or request |
| 4 | Hull lines or offsets | First 3D layout, AP-002, all water work | Albatross lines; NACA TR 543 | **Have** |
| 5 | Balance limits | Step 5: loads can tip the aircraft tail-heavy | CL-215 limits graph, PDF p 48 | **Have** |
| 6 | Hull frames and bulkheads: spacing | First 3D layout, hull weight | PBY-5A station list, PDF p 69 | **Link**; numbers in our CSV |
| 7 | Hull frames and bulkheads: part drawings | Structure design | PBY microfilm; Do X structural details | **Link**; Goose set: **buy** |
| 8 | Rear ramp: hinge, latch, lock | First 3D layout, cargo safety | Boeing patents 4097009 and 4395000 | **Have** (ideas, not sizes) |
| 9 | Rear ramp: watertight seal in a hull | Flooding, P3 | Nothing found | **Not found**: design and test |
| 10 | Boom structure and stiffness | Flutter and tail loads | Nothing found with sizes | **Not found**: see section 6 |
| 11 | Floor strength and tie-downs | Cargo floor weight | MIL-HDBK-1791, PDF pp 173-186; R3Y-1, PDF p 3; CL-215, PDF p 20 | **Have** |
| 12 | Landing gear shape and folding | First 3D layout | Grumman patent 1859624; PBY gear weights | **Have** (layout only) |
| 13 | Tip float, strut and retraction | Weight, drag, water stability | Patent 2187040; PBY float weights | **Have** |
| 14 | Engine mounts, weight, exhaust, cooling air | Nacelle layout | P&WC installation manual | **Request** |
| 15 | Propeller weight, hub, thrust tables | Takeoff and water clearance | Hartzell or McCauley | **Request** |
| 16 | Wing section and twist | Wing model | C-119 sheet names NACA 2418 / 4409, PDF p 2; no twist found | Part **have** |
| 17 | Tail sizes | Stability | CL-215 areas; dimensioned three-views | **Have** |
| 18 | Loads and flight-test data | Later checking | CL-215 Army tests | **Have**, one aircraft |
| 19 | Fuel system and controls | Later detail | PBY maintenance manual, 168 MB | **Link**, not opened in full |

## 3. Best finds

### 3.1 Hull shapes
| Aircraft | What the file holds | Where | Quality |
|---|---|---|---|
| **UF-2 Albatross** [O] | Side view, top view and cross-sections of the original hull, plus two modified hulls | [Report](https://archive.org/details/DTIC_AD0268183), PDF pp 25-27; modified hulls follow; propeller, flap and tail layout pp 35-37 | Legible. Split over three slightly crooked scans |
| **NACA model 40** [O] | Offsets for two front bodies and three rear bodies, meant for small flying boats and amphibians | [TR 543](https://ntrs.nasa.gov/citations/19930091618), lines PDF p 6, tables PDF p 33 | Clear |
| **Savoia S-55-X** [O] | Offsets for one of its two hulls, plus photos of the twin-boom aircraft | [TN 635](https://ntrs.nasa.gov/citations/19930081474), PDF pp 13-14 | Clear |
| **Boeing PB-1** [O] | Offsets, including the deck | [TN 576](https://ntrs.nasa.gov/citations/19930081331), PDF p 12 | Clear |
| **Short Calcutta** [O] | Offsets with radii | [TN 590](https://ntrs.nasa.gov/citations/19930081393), PDF p 13 | Clear |
| **P3M-1** [O] | Offsets, including the curved deck | [TN 681](https://ntrs.nasa.gov/citations/19930081447), PDF p 10 | Clear |

**Albatross, full size** (PDF p 21 and drawing) [O]: hull length 587 in (14.9 m), beam 95 in (2.41 m), tested at 34,000 and 36,000 lb. The main step is at station 332 in.

**What this means for us.** The Albatross weighs nearly twice our limit, yet its hull is 7.9 ft wide. Our working width is about 12.6 ft. That is one more sign that the *planing bottom* should be narrower than the cargo body above it.
- **Fix to try:** build the first hull with TR 543 forebody A and afterbody C, scaled by beam. Compare widths of 7.5, 9 and 12.6 ft.
- **Test:** spray height and hump drag for each width, by calculation first, then a tank model.

**How to use the tables**
1. `hull-offsets.csv` holds the S-55-X and model 40 (A with C) tables in full. The other three tables are in the PDFs.
2. S-55-X values are model inches. Multiply by 5.25 for full size. Its deck was flattened for the model, so do not copy the top.
3. Model 40 has no fixed scale. Size it by beam.
4. The Albatross is a drawing. Straighten and join the scans, then trace points at each station. **Check:** the model must come out at 95 in beam and 587 in length.

### 3.2 Part-by-part weights
| Group | PBY-5A, 1941 | Metro II | CV-600 |
|---|---|---|---|
| Wing | 4,543 lb | 1,366 lb | 4,068 lb |
| Tail | 516 lb | 373 lb | 1,098 lb |
| Hull or body | 4,261 lb | 1,444 lb | 4,023 lb |
| Wheels and gear | 1,963 lb | 623 lb | 1,590 lb |
| Tip floats and retraction | 460 lb | none | none |
| **Empty, total** | **20,420 lb** (9,262 kg) | **7,715 lb** (3,500 kg) | **25,828 lb** (11,715 kg) |
| Takeoff weight | 29,239 to 32,743 lb | 12,500 lb | 46,200 lb |

Sources: [PBY-5A report](https://archive.org/details/detail-specification-for-model-pby-5-a-zd-28-010-may-21-1940-75-pgs.), PDF pp 5-14 [O]; [NASA CR-152364](https://ntrs.nasa.gov/citations/19800024888), PDF pp 20-24 [O].

- **The PBY hull carries about 302 lb of armour.** Without it the hull is about 3,959 lb, or 13.5% of the 29,239 lb loading (our arithmetic). The fuel tanks are self-sealing, so they are also heavier than ours would be.
- **Being amphibious costs weight twice.** PBY wheels plus tip floats are 2,423 lb, or 8.3% of that loading. The Metro's gear is 5.0% of its takeoff weight.
- **The hull is itemized** on PDF pp 11-12: plating, bulkheads, frames, stringers, keel, step, doors, wheel wells. This is the best check we have for a hull weight model.
- **Weight formulas miss.** NASA reports that its own computed Metro wing missed the real one by more than 21% (PDF p 25) [O]. AP-001 should show a range, not one number.
- **Sikorsky S-38**, a twin-boom amphibian: 5,875 lb empty with a five-line split, [AC 79](https://ntrs.nasa.gov/citations/19930090672), PDF p 13 [O].

**Checks we ran:** PBY-5A and Metro II groups add up to their printed totals. CV-600 is 1.5 lb out. Its propeller line does not match its subtotal as we read it, so check that page before using it.

### 3.3 Frame spacing
PBY-5A station list, PDF p 69 [O]: most frames are 16 to 26 in apart (0.41-0.66 m). The last gap, to the tail post, is 32 in. Start our first layout at about 20 in (0.5 m) and let the strength check change it. That starting value is our estimate.

### 3.4 Cargo floor, ramp and tie-downs
| Fact | Value | Source |
|---|---|---|
| CL-215 floor | 150 lb/sq ft, or 500 lb per foot of length | [Forest Service](https://archive.org/details/nfsl_1000310_03), PDF p 20 [O] |
| R3Y-1 cargo flying boat floor | 300 lb/sq ft local, 750 lb per foot of length | [Navy sheet](http://www.ibiblio.org/hyperwar/USN/SAC/R3Y-1_TradewindSAC-520401.pdf), PDF p 3 [O] |
| Military cargo restraint | 3 g forward, 1.5 g aft, 1.5 g sideways, 2 g up, 4.5 g down | [MIL-HDBK-1791](https://everyspec.com/MIL-HDBK/MIL-HDBK-1500-1799/MIL-HDBK-1791_21646/), PDF p 173 [O] |
| Tie-down grid, C-141 | 10,000 lb rings, 20 in apart | Same, PDF p 178 [O] |
| Aft ramp angle, C-5 | 13.5 degrees | Same, PDF p 185 [O] |
| C-119 cargo hold | 36 ft 11 in x 9 ft 10 in wide x 8 ft high | [Navy sheet](http://www.ibiblio.org/hyperwar/USN/SAC/R4Q-1_FlyingBoxcaSAC-491001.pdf), PDF p 3 [O] |

- The CL-215 page prints 150 lb/sq ft as 880 kg/m². The correct conversion is 732. Use the pound figure until confirmed.
- The restraint figures are military guidance from 1997, not our certification rule. Our copy has been superseded [N].

### 3.5 Balance limits
CL-215 in the utility category: the balance point may sit between 22.0% and 31.8% of the average wing chord, narrowing at high and low weight. Restricted category: 26.1% to 31.8%. [Army report](https://archive.org/details/DTIC_ADA109513), PDF p 48 [O]. That is a band 4 to 10% wide, depending on weight and category. Use it as a first comparison in step 5, not as our limit.

### 3.6 Patents worth studying
All are past their term by age. They show how a mechanism works, not proven sizes.

| Patent | Shows |
|---|---|
| [1859624](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/1859624), Grumman, 1932 | Amphibian wheels folding into the hull |
| [2187040](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2187040), 1940 | Tip float that folds up to form the wingtip: strut, latch, housing |
| [2752114](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2752114), 1956 | Twin-boom freighter with a rear-opening body |
| [4097009](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4097009), Boeing, 1978 | Ramp door hinge cranks and locking pins |
| [4395000](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4395000), Boeing, 1983 | Ramp and door latches that cannot lock out of order |

Also saved: 1874570 (Boeing gear), 2404195 (cargo pod), 2547811 (rear doorway).

## 4. Buy or request
Nothing here was bought and nobody was contacted. Each needs the owner's approval.

| Priority | Item | From | Why |
|---|---|---|---|
| 1 | Torenbeek, *Synthesis of Subsonic Airplane Design*; Roskam, *Airplane Design Part V* | Bookseller or library loan | Expected to hold group weights for aircraft of our class [N]. Check the contents before buying |
| 2 | Goose drawing set, 1,535 drawings; also PBY | AirCorps Library: $9 a month or $75 a year | Hull frames, gear and floats. Look first for a "lines" or "loft" drawing |
| 3 | Installation manual and drawing for the chosen engine | Pratt & Whitney Canada | Mounts, weight, exhaust, cooling. Terms may limit AI use, so ask |
| 4 | Propeller data for that engine | Hartzell, McCauley | Weight, thrust tables, clearance |
| 5 | HU-16, C-119 and C-82 manuals | Specialist manual sellers; price not recorded | Boom and hull structure. Check markings before purchase |
| 6 | FAA data sheets A22SO, A33SO, A23NM, A24WE, 654, 785 | FAA website, by a person in a browser | Official limits. The site was not machine-readable for us |
| 7 | Arava data sheet and weights | FAA, Israeli authority or IAI | AP-001; we could not find the sheet number |
| 8 | Group weights for Twin Otter and Seastar | The makers | AP-001; they may refuse |
| 9 | S-38, S-42, S-43 lines | Sikorsky Archives | The S-43 is close to our weight |
| 10 | Permission to keep and use the PBY scans | San Diego Air & Space Museum | No licence is stated on the page |

**Free but only linked**
- [PBY microfilm drawings](https://archive.org/details/pby-roll-a), rolls A to M, 17-116 MB each. Roll B includes hull bulkhead drawings. No lines drawing turned up in a text search.
- [PBY-5A Erection and Maintenance, 1942](https://archive.org/details/erection-maintenance-pby-1942), 168 MB. Check its markings before saving.
- [Dornier Do X structural details](https://ntrs.nasa.gov/citations/19930092446): 37 cross frames in a large metal hull.
- [NACA TN 836](https://ntrs.nasa.gov/citations/19930081590): Latécoère 521 offsets, PDF p 14 [O].

## 5. Do not use
| Item | Reason |
|---|---|
| PBY structural repair handbook AN 01-5M-3 (1945) | The scan is marked RESTRICTED, an old wartime class. Probably long released, but a person must confirm it. We deleted our copy |
| UF-XS flight test, AD0625722 | Marked "no foreign dissemination except as authorized". Deleted |
| P5M-2S characteristics sheet (1962) | We have no confirmed release marking. Deleted |
| Some PBY and PBM handbooks on archive.org | File names point to a pirate library |
| Scans of Torenbeek, Raymer and other in-copyright books | Not lawful copies as far as we can tell |
| Current makers' drawings: De Havilland Canada, Dornier, ShinMaywa, IAI, Gweduck | Protected. Use published facts, do not trace |
| Canadair brochure drawing inside the Forest Service report, PDF p 20 | Facts are fine. Do not trace it |
| ASTM standards | Project rule: never give them to AI |

## 6. Gaps to close with our own work
| Gap | Solution | Test that proves it |
|---|---|---|
| Watertight rear ramp | Keep the sill well above the loaded waterline. Use a compression seal, latches with position sensors, and a sealed bulkhead or drained sill ahead of the ramp | Full-size door frame in a water box: pressure, twist and 1,000+ cycles, measuring leakage |
| Boom structure | Size it from tail loads and stiffness, then check flutter. Compare total weight with the S-38 and S.55 | Stiffness test of a boom section, then a vibration test of the full aircraft |
| Weights for our class | Fit the parts to the PBY-5A and Metro II. Predict the totals for Arava, Twin Otter and Seastar without adjusting | AP-001 target: within 3 percentage points on all three |
| Gear and float mechanisms | Start from the patent layouts, then model the motion in 3D | Clearance check, then a full-size rig with salt spray |

The 1,000-cycle figure is our placeholder, not a rule.

## 7. Not verified
- "Not found" means our searches missed it. It does not prove the item does not exist.
- We did not find free group weights for the Twin Otter, Skyvan, CASA 212, SkyCourier, OV-10 or HU-16; Mallard drawings; or lines for the S-42, S-43 or BV 138.
- We read the numbers from page images. Totals were checked, but single digits in faint scans may be wrong. Unclear ones are flagged in the CSV.
- The UF-2 drawing has not been traced, so its accuracy is unknown.
- The S-38 circular does not say where it counts booms and landing gear.
- Many Navy sheets give maker's estimates, not weighed values. The C-119 figures are marked as estimated.
- Patent expiry is judged by age. We did not check legal records.
- The PBY report shows no restriction marking in our text search, but its copyright status is unknown.
- We did not check current prices.
