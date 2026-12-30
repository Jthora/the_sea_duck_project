# Reference aircraft: public engineering data worth borrowing from

*Research report. Last edited 2026-12-29 14:34 CST. Later corrections are in [decisions](../decisions.md).*

Compiled 2026-12-29. Purpose: find proven solutions, and rebuildable geometry, for a certifiable twin-engine, twin-boom, high-wing amphibious cargo flying boat (about 5-17 t).

**How to read this file**

- **[O]** = I opened the link and it loaded. For long documents I read the relevant parts, not every page.
- **[N]** = not opened: the site refused or failed, or it needs a browser app. The details come from a search excerpt or another document, so check them.
- **Fact** = stated in the linked source. **Inference** = my engineering judgement.
- "Free" means viewable at no cost. It does not mean free to copy into a product.
- **TCDS** = type certificate data sheet, the public summary of what was certified. **AD** = airworthiness directive, a mandatory safety fix.
- Weights and ranges are already in `tools/sizing/sea_duck_sizing.py` and are not repeated.

## 1. The short answer

| Need | Best donor | Why |
|---|---|---|
| Hull shape and water behaviour | Grumman Albatross (prototype XJR2F-1) | NACA published its full-size hull numbers and tank tests, free |
| Smaller hull, with structural drawings | Grumman Goose | Same kind of NACA data, plus 1,535 drawings by subscription |
| Twin-boom flying boat layout | Sikorsky S-38, BV 138 | The two real examples; S-38 has a free dimensioned three-view |
| Twin booms with rear loading | IAI Arava, Fairchild C-119, Noratlas | Arava is closest in weight |
| Certifying a modern amphibian of this size | Canadair CL-215/415 | Certified to FAR Part 25 with documented deviations |
| Composite hull certification | Dornier Seastar | All-composite, certified, special conditions are listed |
| Rough-water capability and spray control | ShinMaywa US-2 family | NASA flew and documented its test-bed, the UF-XS |

**No aircraft found combines a flying-boat hull, twin booms and a rear ramp.** That junction (sealed ramp, step, afterbody, boom clearance from spray) has no donor and will need original testing. (Inference, from the types reviewed here.)

**Weight matters legally.** US "normal category" (Part 23) stops at 19,000 lb (about 8.6 t) and 19 passengers: [14 CFR 23.2005](https://www.law.cornell.edu/cfr/text/14/23.2005) [O]. Above that, expect Part 25. See `certification-path.md`.

## 2. How completely could each be rebuilt in 3D from public data?

Ranking is my judgement. "Public" includes low-cost subscriptions.

| Rank | Aircraft | Outside shape | Hull lines | Structure | Verdict |
|---|---|---|---|---|---|
| 1 | Grumman Goose | Dimensioned three-view, full-size inches | Key hull numbers; full lines may be in the drawing set | 1,535 drawings, structural repair manual | Best overall |
| 2 | PBY Catalina | Drawing set | Not found free; check the drawing set | 7,967 drawings, repair instructions | Deepest structural set |
| 3 | HU-16 Albatross | Three-view plus full table (prototype) | Key hull numbers, no station-by-station table | Parts breakdowns only | Best **free** hull at our size |
| 4 | Sikorsky S-38 | Dimensioned three-view | None found | Text and factory photos | Good shape, approximate hull |
| 5 | OV-10 Bronco | NASA three-view and dimension table | n/a | Not found | Good boom and tail model |
| 6 | Fairchild C-119 / C-82 | Manuals | n/a | 760-page maintenance manual (paid) | Usable layout |
| 7 | Noratlas | Manuals (French) | n/a | Illustrated systems volumes (paid) | Usable layout |
| 8 | CL-215/415 | Overall dimensions only | Proprietary | Proprietary | Shape only |
| 9 | Grumman Mallard | Little found | None found | Wing detail in accident report | Wing-root lesson only |
| 10 | IAI Arava | Overall dimensions | n/a | None found | Shape only |
| 11 | Dornier Seastar | Overall dimensions | Proprietary | Proprietary | Shape only |
| 12 | BV 138 | Short German manual (paid) | None found | One recovered wreck | Shape only |
| 13 | US-2 | Not found (its UF-XS ancestor is good) | Spray-groove section, UF-XS only | Not found | Use UF-XS instead |
| 14 | Gweduck | Overall dimensions | Proprietary | Proprietary | Shape only |

**Three warnings for the resize plan (inference):**

1. A three-view gives outlines, not surfaces. Without hull lines (cross-sections at each station), the bottom is a guess, and the bottom sets spray, porpoising and landing loads.
2. Shapes scale, structure does not. Doubling every dimension makes about 4x the area but 8x the volume and weight, so stress roughly doubles. Resize the outside, then design the inside new.
3. Hull behaviour depends on *beam loading* (weight divided by beam cubed) and speed scaling. Resizing at a different weight changes water behaviour even when the shape is identical.

### Airfoils (wing sections)

From the [UIUC Incomplete Guide to Airfoil Usage](https://m-selig.ae.illinois.edu/ads/aircraft.html) [O], a volunteer-compiled list. Confirm before use.

| Aircraft | Root | Tip |
|---|---|---|
| Goose | NACA 23015 | NACA 23009 |
| Mallard | NACA 23021 | NACA 23012 |
| Albatross | NACA 23017 | NACA 23017 (NASA gives 23012 for the UF-XS conversion) |
| PBY | NACA 21 | NACA 21 |
| C-82, C-119 | NACA 2418 | NACA 4409 |
| CL-215/415 | NACA 4417 modified | same |
| Seastar | NACA 23015 | same |
| Arava | NACA 63-215 | NACA 63-417 |
| Noratlas | NACA 23018 | NACA 23012 |
| OV-10 | NACA 64A315 | same |
| S-38 | Sikorsky GS-1 | same |
| PS-1, US-1 | NACA 63A221 (marked "?") | NACA 63A109 (marked "?") |

BV 138, US-2 and Gweduck: not in the list. NACA sections are published formulas and free to use; "modified" ones need the maker's data.

### Existing 3D models

- **OpenVSP Airshow**, which [replaced the closed VSP Hangar](https://openvsp.org/blogs/?p=739) [O]. I checked the titles of all 436 models listed on the day. Pages I read showed no licence, so ask before reuse.
  - [OV-10G Bronco](https://airshow.openvsp.org/vsp/eKcqpbiQy20I8R0aVkBc.html) [O]: built from scaled three-views and photos. Outside-shape grade; author says the propeller blades are not accurate.
  - [CL415 firefighter](https://airshow.openvsp.org/vsp/4nGCt3670aWhQNUs0nVM.html) [O]: author says for games, movies and hobby. **Visual only.**
  - [Planing-tail hull](https://airshow.openvsp.org/vsp/z5q3rz18UkC0qkaJB15q.html) [O]: scaled from NACA hull lines, no offsets. A useful parametric hull example.
  - No Goose, PBY, Albatross, S-38, C-119, Arava, Seastar or BV 138 airframe found there.
- **FlightGear add-on aircraft** ([source tree](https://sourceforge.net/p/flightgear/fgaddon/HEAD/tree/trunk/Aircraft/) [O]) include PBY, HU-16A, CL-415, C-119 and Noratlas. **Visual only.** The FlightGear wiki [N] is reported to give GPLv2+ as the licence; derivative models would inherit it.

## 3. Aircraft by aircraft

### 3.1 Sikorsky S-38 (1928)

- **Offers:** the closest real ancestor. Hull carries people, booms carry the tail clear of the water, two engines above. The upper wing and booms brace each other with struts.
- **Lesson (inference):** copy the layout, not the bracing. Strut drag ruins range.
- **Best source:** [NACA Aircraft Circular 79](https://ntrs.nasa.gov/api/citations/19930090672/downloads/19930090672.pdf) [O], free, public use permitted. Holds a dimensioned three-view (span 71 ft 8 in, length 40 ft 3 in), a component weight breakdown, hull and float construction, and compartment buoyancy (hull in six compartments, each float in three).
- **Archives:** the [Sikorsky Historical Archives](https://sikorskyarchives.com/) [O] open to qualified researchers. [NEDCC](https://nedcc.org/about/nedcc-stories/sikorsky-archives) [O] conserved original Sikorsky drawings; it does not say S-38 sheets are among them. NASM has [Sikorsky reference files](https://sirismm.si.edu/EADpdfs/NASM.2022.0052.pdf) [O].
- **Not public:** hull lines, stress analysis. I could not confirm its type certificate numbers.

### 3.2 Blohm & Voss BV 138

- **Offers:** a production twin-boom military flying boat with a short hull and high tail.
- **Lesson (fact):** the first prototype was unstable on water and in the air. The hull was lengthened and reshaped, and the tail surfaces and booms were redesigned: [Wikipedia](https://en.wikipedia.org/wiki/Blohm_%26_Voss_BV_138) [O], a secondary source.
- **Sources:** [scanned BV 138B manuals](https://flight-manuals-online.com/?p=22716) [O], paid, German: brief flight and maintenance instructions Dr.138/005-134/3 (about 70 pages) and a weapons manual. Rights status unclear.
- **Physical evidence:** one wreck, [raised off Denmark in 2000](https://www.vragguiden.dk/api/WreckPdf/1598) [O], intended for the museum at Helsingør. Measuring or scanning it may be the only route to true hull lines.
- **Not public:** drawings, hull lines, tank tests, structural reports. None located.

### 3.3 Grumman HU-16 / G-111 Albatross

- **Offers:** hull, wing floats, landing gear in the hull sides, open-sea operation, and a military-to-civil certification precedent.
- **Geometry, free, public use permitted:**
  - [NACA RM L6J10](https://ntrs.nasa.gov/api/citations/20050019370/downloads/20050019370.pdf) [O]: three-view and full-size table for the XJR2F-1 prototype. Beam 95.0 in, forebody 312 in, afterbody 252 in, step depth 6.8 in, deadrise 22.5° (19.5° with chine flare), sternpost angle 8.0°, wing 80 ft span and 822 sq ft.
  - Caution: later SA-16B/HU-16B aircraft have a longer wing (96 ft 8 in for the G-111). Do not mix the two.
- **Water loads:** [NACA RM L7E14](https://ntrs.nasa.gov/api/citations/20050019391/downloads/20050019391.pdf) [O]: about 6.5 g in 2.5 ft waves and 8.5 g in 4.7 ft waves (full-size heights, measured on a model).
- **Flap effect on take-off stability:** [NACA RM L7A07](https://ntrs.nasa.gov/citations/20050019367) [O, abstract record].
- **Certification:** [the current holder's page](https://www.amphibaircraft.com/albatross-2-0) [O] gives FAA **A22SO** for the G-111 and **A33SO** for the restricted-category HU-16. A separate sheet, **A23NM**, for the Buehn HU-16C appeared only in search [N]. I could not open any of the three sheets themselves.
- **Civil rebuild details:** [G-111 brochure](https://www.antillesairboats.com/_files/ugd/82271a_7d9e9c181d3a460e8e48cde913d161ad.pdf) [O], copyrighted.
- **Manuals:** [HU-16B flight manual TO 1-U-16(H)B-1](https://www.flight-manuals-online.com/product/grumman-hu-16-albatross/) [O], paid, about 342 pages. [AirCorps Library](https://app.aircorpslibrary.com/aircraft/grumman-hu-16-albatross) [O] lists illustrated parts breakdowns, by subscription.
- **Not public:** structural drawings, G-111 stress and fatigue reports. A live company holds the type certificate.

### 3.4 Grumman Goose (G-21 / JRF / OA-9) and Mallard (G-73)

- **Goose offers:** a well-documented small hull (about 8,000 lb) with strut-mounted floats.
- **Goose geometry, free, public use permitted:**
  - [NACA WR L-475](https://ntrs.nasa.gov/api/citations/19930093028/downloads/19930093028.pdf) [O]: full-size table for the Army OA-9 version. Forebody 175 in, afterbody 148.25 in, length 460 in, main step 3 in, plus propeller, balance and inertia data.
  - [NACA RM L51E21](https://ntrs.nasa.gov/api/citations/19930086708/downloads/19930086708.pdf) [O]: three-view with full-size dimensions. [RM L9K29](https://ntrs.nasa.gov/api/citations/19930086089/downloads/19930086089.pdf) [O]: hydro-ski shapes with offset tables (the skis, not the hull).
- **Goose structure:** [AirCorps Library](https://app.aircorpslibrary.com/aircraft/jrf-grumman-goose-g-21) [O]: 1,535 drawings and 25 documents including structural repair manual NAVAER 01-85VA-3. $9 a month or $75 a year. Read its terms before reusing drawings.
- **Goose type certificate:** No. 654, from a search excerpt [N].
- **Mallard offers:** mainly the wing-fatigue lesson in section 5. The NTSB report describes the wing box in detail.
- **Mallard sources:** Grumman bulletins on tank sealing and wing inspection: [89](https://www.faa.gov/sites/faa.gov/files/2023-08/Grumman_Mallard_Bulletin_89.pdf) [O] and [90](https://www.faa.gov/sites/faa.gov/files/2023-08/Grumman_Mallard_Bulletin_90.pdf) [O], free on the FAA site. A TCDS number of 783 came only from a low-quality source, so treat it as unconfirmed.
- **Not public:** Mallard drawings and repair manual (none located).

### 3.5 Consolidated PBY Catalina

- **Offers:** high wing on a pylon (engines far from spray), floats that fold to become wingtips, long range.
- **Structure and shape:** [AirCorps Library](https://app.aircorpslibrary.com/aircraft/pby-catalina) [O]: 7,967 drawings and 20 documents, including PBY-5A preliminary structural repair and erection and maintenance instructions. Subscription.
- **Hull proportions:** [NACA WR L-731](https://ntrs.nasa.gov/api/citations/19930093018/downloads/19930093018.pdf) [O], free: PBY-5 beam 10.21 ft, afterbody 15.46 ft, sternpost angle 8.5°, beside eleven other flying boats.
- **Certification:** FAA TCDS **785** Rev. 1 (2009) and Transport Canada **A-24** Issue 9 (2014), as stated by the [certificate holder](https://catalinaaircrafttrust.com/usa%2Ffaa-airworthiness) [O] and its [Canadian page](https://catalinaaircrafttrust.com/canadian-airworthiness) [O]. The sheets themselves: [N].
- **Not public:** free hull lines. NACA tank tests of the PBY itself: none located.

### 3.6 Canadair CL-215 / CL-415 (now De Havilland Canada)

- **Offers:** the best modern precedent. Twin-engine, high-wing amphibian, 17-20 t, still supported.
- **Certification:** [EASA.IM.A.643, Issue 02, 15 Dec 2024](https://www.easa.europa.eu/en/downloads/23419/en) [O], free. **Read this first.** It gives:
  - Basis: FAR Part 25 (1965 issue plus amendments) with recorded deviations; the certificate is a *restricted* one.
  - Water take-off limit 17,168 kg against 19,890 kg on land for the CL-415. Water operation costs payload.
  - Cargo floor limit 150 lb/sq ft, and 500 lb per running foot.
  - An extra buoyancy compartment (Service Bulletin CL215-124) was tied to a higher water weight.
  - Flight into known icing is prohibited.
- Parent sheet: Transport Canada **A-86**, cited there [N]. I found no FAA sheet number that I could confirm.
- **Dimensions:** [DHC-515 spec sheet](https://dehavilland.com/wp-content/uploads/2025/01/DHC-515_Spec_Sheet_v14_DIGITAL.pdf) [O], copyrighted.
- **Not public:** hull lines, structural manuals, and report RAO-215-100, which lists the deviations. Actively protected by the manufacturer; ask, do not copy.

### 3.7 Fairchild C-82 and C-119

- **Offers:** rear loading between booms, and a full set of twin-boom mistakes and fixes.
- **Certification:** [TCDS A21WE Rev. 5](https://www.ruudleeuw.com/c119-datasheet-a21we.pdf) [O], third-party copy. Restricted category only, based on military manuals, so it is **not** a civil transport precedent. One condition: the aft cargo door must be on the aircraft for one approved use. A second sheet, **A24WE** (C-119G-3E), appeared in search only [N]. No C-82 sheet found.
- **Manuals:** [C-119 set](https://flight-manuals-online.com/?p=5417) [O], paid, includes the 760-page maintenance handbook NAVAIR 01-115CCB-2. [C-82 set](https://www.flight-manuals-online.com/?p=5406) [O], paid: AN 01-115CB-1 and T.O. 1C-82A-1. [Free C-119B/C handbook AN 01-115CCA-1](https://usaf-sig.org/index.php/references/downloads/4-technical-orders/38-type-specific/71-c-119-flying-boxcar-fairchild) [O], hobby host.
- **Not public:** boom stress reports, structural repair manual, wind-tunnel reports. None located.

### 3.8 Gweduck

- **Offers:** a modern composite re-think of the Grumman Widgeon, with floats that retract to the wingtips. The maker says there is no salt corrosion and little spray in the engines.
- **Sources:** [maker's site](https://www.gweduck.com) [O] and [Kitplanes flight report](https://www.kitplanes.com/nothing-small-about-it/) [O], both copyrighted. Related: [TCDS A-734 for the Widgeon](https://mail.enginehistory.org/Operations/MagnumWidgeon/A-734_Rev_19.pdf) [O], which records approved step vents, a step extension and reshaped floats.
- **Caution:** sold as an experimental kit, so its data is not certification evidence.
- **Not public:** hull lines, laminate design, test data. A small company; a direct conversation may work.

### 3.9 Dornier Seastar

- **Offers:** the only certified all-composite amphibian here. Engines in tandem above the wing, sponsons instead of wing floats.
- **Certification:** [EASA.A.640 Issue 1, 18 Apr 2017](https://www.easa.europa.eu/en/downloads/22412/en) [O], free. FAR 23 commuter category; German certificate 2065 (1990). It gives:
  - Special conditions for fatigue and damage tolerance, lightning, propeller ice and exhaust, **hull water detectors**, emergency flotation, birdstrike, and reinforcement near propellers. This is close to a checklist for us.
  - Water-landing inertia load factor: +4.96 g.
- **Not public:** drawings, laminate data, hull lines. No FAA sheet found.

### 3.10 ShinMaywa US-2 (and PS-1, US-1)

- **Offers:** slow rough-water landing using blown flaps, and a groove along the bow that traps spray.
- **Best source is its test-bed:** the UF-XS, a rebuilt Grumman Albatross. [NASA TN D-2966](https://ntrs.nasa.gov/api/citations/19650023751/downloads/19650023751.pdf) [O], free, public use permitted: three-view, geometry table, and a cross-section of the spray groove. Water take-offs and landings at 50 knots, but handling was unsatisfactory with automatic stabilisation off.
- US Navy evaluation of the UF-XS: DTIC [AD0625722](https://apps.dtic.mil/sti/pdfs/AD0625722.pdf) [N]. DTIC blocked my requests; it should open in a normal browser.
- Overview: [Sasakawa Peace Foundation paper](https://www.spf.org/oceans/wp/wp-content/uploads/2014/04/US-2-The-JMSDF-Air-Sea-Rescue-Flying-Boat.pdf) [O]: stays airborne near 50 knots, handles 3 m waves.
- **Not public:** US-2 drawings and manuals. Expect defence-export controls.

### 3.11 Three added twin-boom aircraft

**IAI Arava: closest in weight.** The whole tail end of the cabin is hinged and swings open: [Wikipedia](https://en.wikipedia.org/wiki/IAI_Arava) [O]. FAA-certified in April 1972 according to search excerpts, but I could not find its TCDS number, manuals or drawings. **Request the TCDS from the FAA.** Rights: IAI.

**Nord Noratlas: about 20 t.** Clamshell rear doors, long service. [Paid French manuals](https://www.flight-manuals-online.com/?p=3960) [O] include descriptive volumes with separate illustration books (NCD 101-1-2 and 101-2-2), plus a parachute and cargo-drop manual.

**North American OV-10 Bronco: twin turboprop twin-boom.** The best free NASA data on a twin-boom tail near our lower weight:
- [NASA TM X-1602](https://ntrs.nasa.gov/api/citations/19690025610/downloads/19690025610.pdf) [O]: spin tests, three-view, dimension table. The report does not name the aircraft; matching it to the OV-10 is my inference.
- [NASA TM-109168](https://ntrs.nasa.gov/citations/19950019961) [O, abstract record]: flight flutter tests, free of flutter to 330 knots at 5,000 ft with added instrument booms.

**Considered and dropped:** Armstrong Whitworth Argosy (much heavier). No suitable Noorduyn twin-boom type was found.

## 4. Read these ten reports first

All free on NASA NTRS, marked public use permitted, and all [O].

| # | Report | Why |
|---|---|---|
| 1 | [NACA RM L6J10](https://ntrs.nasa.gov/api/citations/20050019370/downloads/20050019370.pdf) | Albatross prototype: geometry, spray, porpoising limits |
| 2 | [NACA RM L7E14](https://ntrs.nasa.gov/api/citations/20050019391/downloads/20050019391.pdf) | Same hull landing in waves: g-loads |
| 3 | [NACA WR L-475](https://ntrs.nasa.gov/api/citations/19930093028/downloads/19930093028.pdf) | Goose geometry and tank tests with working propellers |
| 4 | [NACA WR L-731](https://ntrs.nasa.gov/api/citations/19930093018/downloads/19930093018.pdf) | One-page comparison of 12 flying-boat hulls; ideal for sizing ours |
| 5 | [NACA TR 543](https://ntrs.nasa.gov/api/citations/19930091618/downloads/19930091618.pdf) | Hull family for *small* flying boats and amphibians; includes a **short pointed afterbody with a separate tail extension** |
| 6 | [NACA WR L-282](https://ntrs.nasa.gov/api/citations/19930093019/downloads/19930093019.pdf) | How to balance air drag against water behaviour |
| 7 | [NACA TR 1103](https://ntrs.nasa.gov/api/citations/19930092141/downloads/19930092141.pdf) | Theory of water-impact loads |
| 8 | [NACA TN 923](https://ntrs.nasa.gov/api/citations/19930081652/downloads/19930081652.pdf) | Porpoising and skipping from the pilot's side; needed for automatic landing |
| 9 | [NACA TN 1649](https://ntrs.nasa.gov/api/citations/19930082266/downloads/19930082266.pdf) | Twin-boom stability in a wind tunnel |
| 10 | [NASA TM X-1602](https://ntrs.nasa.gov/api/citations/19690025610/downloads/19690025610.pdf) | Twin-boom spin behaviour |

**Warning on report 9 (fact):** the twin-boom model had low directional stability, and its rudders could hold only 8.5° of yaw in the landing condition. It represents a 90-ton aircraft with no central fuselage, so use the trend, not the numbers. **Inference:** size our twin fins generously and check engine-out control early.

**Gap in this literature:** I found no NACA or NASA report on rear cargo doors between booms, or on a twin-boom flying boat.

## 5. What service history says a new design must address

### 5.1 Wing-root fatigue: the dominant killer in this group

- **Mallard, 2005, 20 killed.** The right wing came off in normal flight. Cracks started at a fuel-flow ("slosh") hole in an internal stiffener, then spread to the skin and rear spar cap. Repeated fuel leaks were the warning. Fatigue and damage tolerance were not part of its original certification. [NTSB AAR-07/04](https://www.faa.gov/sites/faa.gov/files/2023-08/Chalk_Ocean_Accident_Report.pdf) [O], [FAA lessons page](https://www.faa.gov/lessons_learned/transport_airplane/accidents/grumman-turbo-mallard-g-73t) [O].
- **Albatross, 1960s.** Holes drilled in the spar during a wing-lengthening programme were found to risk catastrophic failure. After a full-scale fatigue test the Coast Guard set an 11,000-hour life: [CG Aviation History](https://cgaviationhistory.org/1951-coast-guard-acquires-the-uf-1g2g-albatross-aircraft/) [O]. The civil G-111 got titanium spar caps (brochure, 3.3). **This is a direct warning for anyone stretching an existing wing.**
- **CL-215.** Cracks near wing station 50 spread through the spar cap *and* the backup straps, unseen from outside. Inspections are counted in hours **or water drops** (first at 2,500 h or 8,000 drops, then every 600 h or 2,000 drops): [CF-1992-26R2](https://ad.easa.europa.eu/blob/CF199226_R2_English.pdf/AD_CF-1992-26R2_1) [O]. Later US rule: [2019 AD](https://www.govinfo.gov/content/pkg/FR-2019-02-15/html/2019-02162.htm) [O]. The CL-415 was found [not subject to the earlier condition](https://www.govinfo.gov/content/pkg/FR-2012-06-04/pdf/2012-12911.pdf) [O].
- **C-119 air tankers.** Wing failures in 1979 and 1987, then a Forest Service ban: [Deseret News](https://www.deseret.com/2002/12/8/19692809/2-firefighting-plane-types-are-grounded/) [O]. In 1987 the right wing, left wingtip **and tail booms** separated: [Wildfire Lessons](https://lessons.wildfire.gov/incident/whalen-fire-air-tanker-accident-fatalities-1987) [O].

**Design rules (inference):** design for damage tolerance from day one ([AC 25.571-1D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25_571-1D_.pdf) [O]); count water landings, not just hours; make the wing root inspectable; keep holes out of highly stressed lower spar caps; treat any fuel leak as a crack until disproved.

### 5.2 Booms, tail and flutter

- **C-82:** a crew member's account says it was structurally weak and booms failed; the C-119B's booms were also weak and were reworked: [ruudleeuw.com](https://www.ruudleeuw.com/c119-info.htm) [O]. Anecdotal; I found no official report.
- **Arava:** the first prototype was lost in 1970 when a wing strut failed, attributed to flutter ([Wikipedia](https://en.wikipedia.org/wiki/IAI_Arava) [O]). I found no official report.
- **Goose:** tail-strut fittings have a 3,200-hour life and 1,000-hour inspections: [CASA AD/G21/2](https://services.casa.gov.au/airworth/airwd/ADfiles/UNDER/G21/G21-002.pdf) [O]. Under-floor control tubes are checked for corrosion: [AD/G21/1](https://services.casa.gov.au/airworth/airwd/ADfiles/UNDER/G21/G21-001.pdf) [O].

**Design rule (inference):** booms carry tail loads, engine loads and water-landing shock together. Analyse boom bending, twisting and flutter as one system, with the cargo door open, closed and removed.

### 5.3 Doors below the waterline: critical if we want a ramp

- **Catalina, 1998, Southampton:** a nose-gear door mechanism, badly corroded inside a closed tube, let go on the water and the hull flooded: [UK AAIB](https://assets.publishing.service.gov.uk/media/542301c4ed915d1374000ad5/dft_avsafety_pdf_501040.pdf) [O].
- **Catalina, 1997, California:** an unlocked nose door imploded and the forward hull broke up: [NTSB](https://asn.flightsafety.org/reports/1997/19970801_CAT_N322FA.pdf) [O].
- **Catalina, 1962, Greenland:** doors not fully closed, a bulkhead failed, the aircraft sank: [Wikipedia](https://en.wikipedia.org/wiki/1962_Godthab_Catalina_crash) [O].

**Design rules (inference):** keep any ramp sill above the loaded waterline; put a watertight bulkhead ahead of it; sense door locks directly; allow no hidden closed tubes that trap salt water.

**Buoyancy rules:** 80% spare buoyancy for Part 23 ([23.2310](https://www.law.cornell.edu/cfr/text/14/23.2310) [O]). For Part 25 hulls, stay upright with any two adjacent compartments flooded ([25.755](https://www.law.cornell.edu/cfr/text/14/25.755) [O]). A large open cargo hold makes the second one hard.

### 5.4 Water handling

- **CL-415, 2013:** overloaded with scooped water, it failed to fly and was destroyed: [CTV News](https://atlantic.ctvnews.ca/water-bomber-that-crashed-on-lake-during-forest-fire-was-overloaded-tsb-report-1.1980643) [O]. The TSB report **A13A0075** [N] is reported to describe a float breaking off and the nose digging in.
- **US-2, 2015:** a major accident at sea in training: [FlightGlobal](https://flightglobal.com/shinmaywa-us-2-involved-in-major-accident-at-sea/116674.article) [O]. I found no published cause.
- Water-load rules: [25.527 load factors](https://www.law.cornell.edu/cfr/text/14/25.527) [O], [25.533 bottom pressures](https://www.law.cornell.edu/cfr/text/14/25.533) [O].

**Design rule (inference):** treat float strength, float break-away behaviour and weight sensing as safety-critical, above all with automatic landing.

## 6. Rights: what is safe to reuse

This is a caution list, not legal advice.

- **Lowest risk:** NACA/NASA reports marked public use permitted, and NACA airfoil formulas.
- **Check first:** old US military manuals. They are often public domain, but contractor content and a seller's or library's terms may still apply.
- **Do not copy without permission:** current manufacturers' manuals, drawings and brochures (De Havilland Canada, Dornier Seawings, ShinMaywa, IAI, Gweduck).
- **Type certificates belong to their holders.** Rebuilding a shape does not carry over any approval; a new aircraft needs its own.
- The Sea Duck name and appearance belong to a media company. Get legal advice before any public or commercial use.

## 7. Get these five first

1. **NACA RM L6J10 with RM L7E14** (free): Albatross hull numbers, spray, stability and wave loads. Start the 3D hull here.
2. **EASA.IM.A.643, CL-215/415 TCDS** (free): how an amphibian this size was actually certified.
3. **NTSB AAR-07/04, Mallard** (free): how an old amphibian wing fails, in detail.
4. **AirCorps Library membership** (from $9 a month): Goose and PBY structural drawings and repair manuals.
5. **EASA.A.640, Seastar TCDS** (free): the special-conditions list for a composite amphibian.

## 8. Biggest gaps

1. **No donor for a rear ramp in a flying-boat hull.** Needs our own tank and wind-tunnel work.
2. **No free station-by-station hull lines** for any of these aircraft. Check whether the Goose or PBY drawing sets contain a lines or loft drawing before paying for more.
3. **No public boom structural data**, and no official report on C-82/C-119 boom failures.
4. **FAA data sheets not opened.** The FAA's DRS site needs a browser, so A22SO, A33SO, A23NM, A24WE, 654 and 785 must be pulled by hand. The Arava, Mallard and C-82 numbers still need finding.
5. **Fatigue test reports** (Albatross 1966-68, G-111, CL-215) are not public. Try a Freedom of Information request to the US Navy and Coast Guard, and ask the certificate holders.
6. **BV 138** engineering data is close to nil. Ask the Danish museum about scanning the wreck, and the Bundesarchiv and Deutsches Museum about drawings.
