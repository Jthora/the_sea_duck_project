# What aircraft like the Sea Duck can really do

*Research report. Last edited 2026-12-29 14:54 CST. Later corrections are in [decisions](../decisions.md).*

Compiled 2026-12-29. Purpose: set realistic capabilities for a practical twin-engine, twin-boom, high-wing amphibious cargo flying boat.

- **Data:** [comparable-aircraft.csv](../../data/comparable-aircraft.csv), 31 aircraft variants, SI units, with sources and conflicts on every row. Blank means not found.
- **Manuals, drawings and accident lessons** are in [reference-aircraft.md](reference-aircraft.md) and are not repeated here.
- **Fact** = in a linked source or the CSV. **Inference** = my engineering judgement.
- "t" is metric tonnes. "Empty fraction" is empty weight divided by maximum take-off weight; lower is better.

## 1. The short answer

1. **The layout is real.** Twin-boom flying boats were built (S-38, S.55, BV 138), and twin-boom rear-loading freighters were built (C-82, C-119, Noratlas, Argosy, Arava).
2. **The combination is unproven.** I found no aircraft ever built that had twin booms, a flying-boat hull *and* a rear cargo opening. One is proposed today: the [Mallard Enterprises ME-1A](https://mallard.enterprises/), a composite twin turboprop with a rear ramp.
3. **Expect to carry less than a landplane.** Modern amphibians here are 65-75% empty weight. Comparable landplane freighters are mostly 53-64%.
4. **Best practical target: about 8.6 t** (medium). Expect roughly 1.6-2.3 t of cargo over 500 km. It fits the 22.9 m working span and stays at the US small-aircraft weight limit of 19,000 lb.
5. **Waves limit the mission more than range does.** Plan for about 0.6 m waves when small and 1-2 m when large. Only the four-engine, 43-48 t US-2 claims 3 m.

## 2. The comparison

Full data and sources are in the CSV. Range is shown only where the source states the payload.

| Aircraft | Max take-off, land / water (t) | Empty fraction | Wing loading (kg/m²) | Cruise (km/h) | Stall (km/h) | Range with payload | Take-off on water (m) |
|---|---|---|---|---|---|---|---|
| **Amphibians and flying boats** | | | | | | | |
| Sikorsky S-38 (twin boom) | 4.5 | 0.59 | 67 | 169 | 89 | 805 km with 1.06 t | 16 seconds |
| Grumman Goose | 3.6 | 0.68 | 104 | 307 | - | - | - |
| Turbo Goose G-21G (one weak source) | 5.7 | 0.53 | 162 | 322 | 135 | 2,095 km with 0.70 t | - |
| Dornier Seastar, new version | 5.1 | **0.75** | 167 | 333 | 122 | - | 1,050 |
| Grumman Mallard | 5.8 | 0.73 | 140 | 290 | 114 | 2,221 km with 0.37 t | - |
| G-111 Albatross (civil) | 13.9 / 14.2 | 0.72 | - | 300 | - | 2,222 km with 2.3 t | - |
| HU-16B Albatross (military) | 17.0 | 0.61 | 177 | 200 | 119 | - | - |
| PBY-5A Catalina | 16.1 / 15.6 | 0.59 | 124 | 200 | 117 | - | - |
| BV 138 (twin boom) | - / 17.7 | 0.67 | 158 | 235 | - | - | - |
| Canadair CL-215 | 19.7 / 17.1 | 0.62 | 197 | 291 | 123 | 2,094 km with 1.6 t | - |
| DHC-515 (new CL-415) | 19.9 / 17.2 | 0.65 | 198 | 333 | 126 | - | 814 |
| Beriev Be-12 | 36.0 | 0.67 | 364 | 320 | - | - | - |
| ShinMaywa US-2 | 47.7 / 43.0 | 0.54 | 351 | 480 | 90 | - | 280 |
| **Twin-boom freighters** | | | | | | | |
| IAI Arava 201 | 6.8 | 0.59 | 156 | 311 | 115 | 280 km with 2.35 t | |
| Noratlas | 20.6 | 0.64 | 204 | 324 | - | - | |
| C-82 Packet | 24.5 | 0.60 | 188 | 351 | 137 | - | |
| C-119C | 33.6 | 0.54 | 250 | 322 | 164 | 2,849 km with 2.5 t | |
| Argosy C.1 | 47.6 | 0.53 | 352 | 407 | - | - | |
| **Practical freighters** | | | | | | | |
| Twin Otter, amphibious floats | 5.7 | **0.75** | 145 | 309 | - | 463 km with 0.90 t | 599 |
| Skyvan | 5.7 | 0.59 | 161 | 278 | 111 | - | |
| CASA C-212-300 | 8.0 | 0.47 (doubtful) | 195 | 354 | 145 | 835 km with 2.8 t | |
| SkyCourier | 8.6 | 0.59 | 210 | 389 | 137 | - | |

Not in this table but in the CSV: Gweduck, CL-415, older Seastar, Twin Otter on straight floats, Arava 202, S.55, Privateer, YC-134A and ME-1A. I left out the Transall: at 51 t it adds nothing at our size.

**Do not compare range columns carelessly.** Many published ranges are ferry figures with no cargo. The Arava shows the effect: 1,056 km on maximum fuel, but 280 km at full payload.

## 3. Patterns that matter

**P1. Useful load is the hidden cost of landing on water.**
- The maker lists the new [Seastar](https://antillesairboats.com/_files/ugd/82271a_642eddb2082549f7ac045c3af3ca8ce4.pdf) at 3,800 kg empty of 5,100 kg. All-composite construction did not save it.
- A [Twin Otter on amphibious floats](https://dehavillandfield.com/wp-content/uploads/2022/08/Twin_Otter_FLOAT_Spec_Sheet_web.pdf) carries 903 kg over 463 km. On straight floats it carries 1,117 kg. Wheels in the floats cost 309 kg.
- Older military aircraft look better partly because "empty" was counted differently and safety rules were lighter (inference).

**P2. The water weight limit is often lower than the land limit.**
- CL-215 and CL-415: 13-14% less from water ([EASA data sheet](https://www.easa.europa.eu/en/downloads/23419/en)). Extra buoyancy raised the CL-215 limit by 771 kg.
- [PBY-5A](https://pbycatalina.com/specifications/): 15.6 t from smooth water but only **12.4 t from rough water**. That 3.3 t cut is as large as a whole cargo load.
- Exception: the [G-111 Albatross](https://www.antillesairboats.com/_files/ugd/82271a_7d9e9c181d3a460e8e48cde913d161ad.pdf) is allowed slightly *more* from water.
- **Rule:** quote three payloads for the Sea Duck: runway, calm water, rough water.

**P3. There is a gap at 7-9 t.** No built hull amphibian in this set falls between the Mallard (5.8 t) and the Albatross (about 14 t). The ME-1A aims there at [19,000 lb (8.6 t)](https://sourcehere.com/resource/24540). It may be an open market, or a warning; the data cannot say which.

**P4. Practical aircraft of this type are slow and land slowly.** Cruise is mostly 280-350 km/h and stall 110-137 km/h. Low stall speed matters more on water because impact loads rise steeply with speed.

**P5. Wing loading is about 140-210 kg/m² for the practical post-war types.** Older ones are lighter (S-38, Goose, PBY). The heavier exceptions are large military types; the US-2 needs powered lift.

**P6. Water take-off runs of 600-1,050 m are normal.** The [US-2](https://migflug.com/aircraft/us-2/) needs about 280 m because a separate engine blows air over its flaps. That is a complex and expensive answer.

**P7. Wave ability grows with size and slow touchdown.**

| Aircraft | Published wave figure | What it means |
|---|---|---|
| Seastar | 0.6 m | Demonstrated |
| Albatross | [1.2 m](https://en.wikipedia.org/wiki/Grumman_HU-16_Albatross) | Design optimum; needed rockets to leave 8-10 ft seas |
| DHC-515 | [up to 2 m](https://dehavilland.com/dhc-515-firefighter/) | Maker's claim, loading not stated |
| US-2 | [3 m](https://www.spf.org/oceans/wp/wp-content/uploads/2014/04/US-2-The-JMSDF-Air-Sea-Rescue-Flying-Boat.pdf) | In service |

**P8. Rear loading is a volume and access advantage, not a weight advantage.**
- C-119 hold: about 11.3 x 2.8 x 2.4 m, with doors opening its [full width](https://migflug.com/aircraft/c-119-flying-boxcar/). The size is a [forum quotation](https://www.warbirdinformationexchange.org/phpBB3/viewtopic.php?p=72670) of the flight manual.
- Rear opening on the [CASA 212](https://chiaviation.com/wp-content/uploads/CHI-spec_sheet-CASA-212-OCT25.pdf): 1.70 x 1.80 m.
- [Arava](https://migflug.com/aircraft/iai-arava/): the tail cone swings aside, and one secondary source says a jeep fits.
- [SkyCourier](https://cessna.txtav.com/en/turboprop/skycourier-freighter): a 2.2 x 1.75 m *side* door takes standard LD3 containers. **A big side door is the serious rival to a ramp.**

**P9. Prototypes gain weight.** The twin-boom [Privateer](https://www.aopa.org/news-and-media/all-news/2025/july/31/twin-hull-turboprop-for-sale-to-new-builder) amphibian was planned at about 3,500 lb empty and came out near 5,500 lb. The team blames too many carbon-fibre layers.

## 4. Realistic capability envelopes (ALL INFERENCE)

These are not measurements. They are ranges I consider believable for a competent design using current turboprops.

| | Small | **Medium (recommended)** | Large |
|---|---|---|---|
| Maximum weight from calm water | 5.5 t | **8.6 t** | 16 t |
| Empty fraction assumed | 0.68-0.74 | 0.63-0.70 | 0.62-0.70 |
| Wing area / span | 35 m² / 18 m | 49 m² / 21-23 m | 88 m² / 28-30 m |
| Two engines, each about | 480-550 kW | 750-850 kW | 1,300-1,600 kW |
| Cruise | 280-330 km/h | 290-350 km/h | 290-335 km/h |
| Stall, landing flap | 110-122 km/h | 112-125 km/h | 117-126 km/h |
| **Cargo over 300 km** | 0.9-1.2 t | **1.8-2.5 t** | 3.6-5.0 t |
| **Cargo over 500 km** | 0.7-1.1 t | **1.6-2.3 t** | 3.1-4.6 t |
| **Cargo over 1,000 km** | 0.3-0.7 t | **0.9-1.7 t** | 2.0-3.6 t |
| Range with no cargo | 1,400-1,900 km | 1,700-2,600 km | 1,900-2,900 km |
| Take-off on calm water | 650-1,050 m | 700-1,050 m | 800-1,100 m |
| Runway needed, basic | 500-700 m | 600-850 m | 750-1,000 m |
| Waves for routine use | 0.3-0.6 m | 0.5-0.9 m | 1.0-1.5 m |
| Cargo bay, width x height | 1.6 x 1.5 m | 1.9 x 1.8 m | 2.4 x 2.0 m |
| Realistic large item | Crates, stretchers | Quad bike, small utility vehicle, LD3-size loads | Small 4x4, if the floor and door allow |
| Crew | 1-2 | 2 | 2-3 |

**How the payloads were calculated**

- Cargo = maximum weight - empty weight - 180 kg for two crew - fuel.
- Fuel = maximum weight x (distance in nautical miles / K + 0.024). The 0.024 is about 45 minutes of reserve.
- K is a distance constant in nautical miles: 3,700-4,000 small, 3,700-4,300 medium, 3,900-4,600 large.
- **Check:** with K = 3,700 the fuel formula gives the amphibious Twin Otter 1,115 kg at 100 nm (published 1,134) and 885 kg at 250 nm (published 903). That is within 2%. It overstates the straight-float version by 7% at 250 nm.
- No-cargo range assumes tanks big enough to hold the fuel.

**What to subtract**

- **Rough water:** take 10-20% off maximum weight. For medium that is 0.9-1.7 t, which can remove most or all of the cargo at 500 km. This is the most important caution here.
- **A rear ramp that seals:** I allowed for it by using the higher end of the empty-weight range. No real aircraft gives a figure.
- **Hot weather, high lakes and engine failure** are not covered. They will reduce these numbers.

**Which size suits which goal?**

- **Small:** cheapest to build and fly. A demonstrator, not a useful freighter.
- **Medium:** the first size that carries paying cargo. It matches the project's 22.9 m working span and stays inside the 19,000 lb limit the [ME-1A also targets](https://sourcehere.com/resource/24540).
- **Large:** the first size suited to open coasts and a small vehicle. It means transport-category certification and a far larger programme.

## 5. Best real template at each size

| Size | Best overall template | Take from it | Do not copy |
|---|---|---|---|
| Small | **Dornier Seastar** | Composite hull, engines above the wing, sponsons, honest modern weights | Small cabin with no freight access |
| Medium | **IAI Arava 201** for everything above the waterline | Booms, short pod, swing tail, wing area, two PT6A engines, payload of 2.35 t | Landplane belly, fixed gear, braced wing |
| Large | **Grumman Albatross (HU-16B / G-111)** | Deep-V hull, wing, real open-sea record | Single tail that blocks rear loading, old wing-spar design |

- **Overall choice (inference):** Arava top half on an Albatross-style hull, scaled to about 8.6 t. The Arava is the closest match to our weight, span, power and layout. It has no hull, so the hull must be new.
- **Watch the ME-1A.** It is the only direct equivalent, and its makers claim [250 knots](https://mallard.enterprises/me-1a/) and [350 nm with 19 passengers](https://www.businessairnews.com/mag_story.html?ident=31493). I found no evidence it has flown. Nothing public explains how the ramp is sealed.
- **Runner-up for large:** CL-215/415. It is better documented for certification, but built around water tanks.

## 6. Known weaknesses, and what real aircraft did about them

### 6.1 Weight

- **Retractable floats that become wingtips:** [PBY](https://en.wikipedia.org/wiki/Consolidated_PBY_Catalina) and [Gweduck](https://www.gweduck.com). This mainly saves drag, at some cost in mechanism.
- **Use the booms twice:** on the [Arava](https://en.wikipedia.org/wiki/IAI_Arava) the booms grow straight out of the engine nacelles. On the Privateer the booms are also the floats.
- **Composites:** Seastar and Gweduck gained freedom from corrosion. The Seastar's 0.75 empty fraction shows composites do not guarantee low weight.

### 6.2 Drag

- **Sponsons instead of wing floats:** Seastar. They also hold [fuel and the main wheels](https://antillesairboats.com/_files/ugd/82271a_642eddb2082549f7ac045c3af3ca8ce4.pdf).
- **Turboprops plus retracting floats:** the [Turbo Goose](https://all-aero.com/2025/01/11/grumman-g-21-jrf-goose) conversion did both.
- **Accept modest speed:** the twin-boom Arava, with fixed wheels, cruises at 311 km/h on two 750 hp engines. That is no worse than its conventional rivals.

### 6.3 Spray

- **Thin vertical strips under the front chines:** [NACA tests on the Boeing XPBB-1](https://ntrs.nasa.gov/api/citations/19930093024/downloads/19930093024.pdf) found them very effective at keeping spray off the propellers. Smoothing the corner behind the strip ruined the effect.
- **Longer front hull relative to rear hull:** the same tests found less spray in the propellers.
- **Bow spray groove:** US-2 family. **Bow suppressor:** [Be-12](https://all-aero.com/2024/01/03/beriev-be-12-m-12). **Side skirts:** Gweduck.
- The same report warns that spray can set the maximum weight at which a flying boat can take off, and that working propellers pull in extra spray. Test models **with powered propellers**.

### 6.4 Propeller clearance

| Solution | Aircraft |
|---|---|
| Engines between or above the wings | S-38, S.55, Seastar |
| Wing on a pylon | PBY (still only 1.2 m from propeller tip to water) |
| Bent "gull" wing lifting the engines | Be-12 |
| High wing with forward spray control | CL-415, US-2, Gweduck |

- The [S-38 report](https://ntrs.nasa.gov/api/citations/19930090672/downloads/19930090672.pdf) says practically no spray reached its propellers.
- **For us (inference):** the Sea Duck look needs wing-mounted engines in line with the booms. Use a high wing, a deep hull and chine strips first. A slight gull wing is the fallback. Aim for more than the PBY's 1.2 m.

### 6.5 Water in the ramp

No aircraft here proves a rear ramp in a flying-boat hull. The nearest evidence:

| Aircraft | What it did | Lesson |
|---|---|---|
| [Stroukoff YC-123E and YC-134A](https://en.wikipedia.org/wiki/Stroukoff_YC-134) | Rear-loading freighter with sealed fuselage, water skis and wingtip floats | Closest precedent. A sealed freighter can use water. I found no detail of the ramp seal |
| [Be-12](https://all-aero.com/2024/01/03/beriev-be-12-m-12) | Loads afloat through large *side* hatches; watertight doors in the hull bottom aft of the step | Watertight doors aft of the step are possible |
| [CL-415](https://www.flightglobal.com/systems-interiors/2009/08/flight-test-bombardier-415-the-superscooper/) | Nose-wheel doors do *not* seal; the bay floods and drains | Decide what may get wet, and wall it off |
| [Convair R3Y-2](https://en.wikipedia.org/wiki/Convair_R3Y_Tradewind) | Opening nose for beach unloading | Failed in use: pilots could not hold it steady against the beach |
| Seastar | [Certification required](https://www.easa.europa.eu/en/downloads/22412/en) water detectors in hull compartments | Expect the same |

**Recommended approach (inference):**
1. Put the door sill well above the loaded waterline, on a raised, upswept rear fuselage behind the hull step.
2. Fit a watertight bulkhead and drained space between the door and the hold.
3. Open the ramp only on land, on a slipway or at a dock. Add a large side door for loading afloat.
4. Consider an Arava-style swinging tail cone. It has one simple ring-shaped seal, where a ramp has several joints.

### 6.6 Flutter, weak booms and poor stability

- **[Arava](https://en.wikipedia.org/wiki/IAI_Arava):** the first prototype was destroyed in 1970 when a wing strut failed through flutter in a high-speed test. The type was grounded for [about a year](https://migflug.com/aircraft/iai-arava/). I could not find the engineering fix.
- **[BV 138](https://www.historyofwar.org/articles/weapons_blohm_und_voss_bv_138.html):** unstable in the air and on water. It needed a full redesign: longer hull, larger tail, stronger booms. Later propeller changes cured vibration.
- **[C-119](https://www.ruudleeuw.com/c119-info.htm):** a crew account calls the early booms weak. Dorsal fins were added and the tail reworked; later models got ventral fins.
- **Rear openings weaken the fuselage:** a [Boeing patent](https://patents.google.com/patent/US8720817B1/en) proposes two closed tubes joined by a bridge to restore stiffness around a cargo opening. It is a proposal, not a flown solution.
- **For us (inference):** use closed-section booms, generous fins, and a wing without struts if weight allows. Run flutter analysis with the door open and closed before freezing the shape.

## 7. Search for twin-boom amphibians with rear loading

| Found | Status | Rear loading? |
|---|---|---|
| Mallard ME-1A | Proposed; claims orders and letters of intent | **Yes, ramp planned** |
| Sikorsky S-38, BV 138, Savoia-Marchetti S.55 | Built in numbers | No |
| Privateer | Prototype flown, project for sale | No |
| [US6592073](https://patents.google.com/patent/US6592073) twin-hull amphibian | Patent, light aircraft | No |

I ran about six English-language web searches covering patents and unbuilt Fairchild, Beriev, Antonov, Blohm & Voss, Dornier and Shin Meiwa projects. No other match appeared. **This is not proof that none exists.** A patent-office search by class (B64C 35, flying boats) and searches in Russian, German and Japanese are still needed.

## 8. Conflicts and weak points

- **Seastar empty weight:** Wikipedia's 2,900 kg matches the *minimum design weight* in the [EASA sheet](https://www.easa.europa.eu/en/downloads/22412/en), not an empty weight. The maker says 3,800 kg for the newer version. `tools/sizing/sea_duck_sizing.py` used 2,900 kg and has now been corrected to the maker's 3,800 kg at 5,100 kg.
- **Noratlas:** the published 8,458 kg payload exceeds what its own weights allow (7,528 kg).
- **Twin Otter floats:** the maker's stated useful load (2,111 kg) does not match its own weights (1,713 kg).
- **Be-12:** sources differ by 6.5 t on maximum weight and about 1,000 kW per engine. Use only as a rough guide.
- **C-212:** the 3,780 kg empty weight looks too low for a ready-to-fly aircraft.
- **G-21G and G-111:** the best range figures come from one secondary page and a sales brochure. Reserves are not stated.
- **Mostly secondary data:** C-82, C-119, Arava, Argosy, Noratlas, BV 138, HU-16B, Goose and Mallard. The US Air Force museum site refused my requests.
- **Not found in a source I could open:** inside bay size for the Arava, C-82, Noratlas and Skyvan; water distances for the Goose, Mallard, Albatross and PBY; a certified wave limit for any aircraft.

**Best next checks:** the Arava type-certificate sheet and loading manual, the HU-16B flight manual (water distances and sea-state limits), and a direct question to Mallard Enterprises about ramp sealing and empty weight.
