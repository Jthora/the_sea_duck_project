# Make or buy: cargo gear, cabin and ground equipment

*Research report. Started 2026-12-29 20:54 CST, finished 2026-12-29 21:04 CST. Last edited 2026-12-29 21:04 CST. Later corrections are in [decisions](../../decisions.md).*

This is a screening study by an AI agent, not checked by a person. Every patent route below **needs a patent lawyer's check**. "Our estimate" means a hand sum with the inputs shown.

> **Corrected by the [skeptic](8-skeptic.md):** buy plastic pallets instead of designing cargo boards, after checking how they burn. The empty aircraft could tip with 990 to 1,160 kg at the rear edge, so the tail prop is essential. The net patent has a third main claim, 9.

## Short answer

**Design what touches the cargo: boards, net, ramps, load planner and insulated box. Buy what saves lives or cleans fuel: fire extinguishers, life rafts, life jackets, fuel filters and the first crew seats.**

- **Pallets eat cargo.** Three wooden Euro pallets weigh [about 25 kg each](https://cn.epal-pallets.org/fileadmin/user_upload/ntg_package/images/Produktdownloads/Produktdatenbla__tter/GB/EPAL-DS_Europalette_QR-Code_GB.pdf), so 75 kg flies as packaging. Three thin boards of our own could weigh about 18 kg. **That leaves about 57 kg more for goods on each trip that would have carried pallets.**
- **The floor track shape is free.** The usual slot and stud for aircraft floors are drawn in [MS33601B](https://everyspec.com/MS-Specs/MS3/MS33000-MS33999/MS33601B_14242/), a US military sheet marked "approved for public release; distribution is unlimited". We need not buy the newer paid version to draw a fitting.
- **Our own parts can be approved with the aircraft.** US rules let a part be approved [together with the aircraft's type certificate](https://www.law.cornell.edu/cfr/text/14/21.8). It still has to be tested and shown to be safe.

A **type certificate** is the authority's approval of an aircraft design. **9 g** means a force nine times the weight of the load.

## The items

Cargo effects are changes in useful goods, likely value first, low to high in brackets. All are our estimates.

| Item | What we would bypass | What we would design | Cargo effect | Verdict |
|---|---|---|---|---|
| **1. Cargo boards** | EPAL pallets, made only [under licence](https://cn.epal-pallets.org/fileadmin/user_upload/ntg_package/images/Produktdownloads/Produktdatenbla__tter/GB/EPAL-DS_Europalette_QR-Code_GB.pdf); military pallets of [132 kg, or 161 kg with nets](https://imlive.s3.amazonaws.com/Federal%20Government/ID84844954230288099213901399989055516490/MIL-STD-1791C%281%29.pdf) | A flat 0.8 × 1.2 m sandwich board with skids, edge slots for straps and room for forks | +57 kg (45 to 60) per three-pallet trip | **Design it now** |
| **2. Crash net and light straps** | Barrier net patent [US 8,475,097](https://patents.google.com/patent/US8475097B2/en), active to 2031 | One 9 g net ahead of the cargo, so straps on each load need less strength | 0 kg (-10 to +5); fewer straps to fit | **Design it now** |
| **3. Load planner** | Paid load planning software | A small offline tool: weights and positions in, balance, floor load and strap count out | None direct; it prevents overloads | **Design it now** |
| **4. Loose ramps** | Multi-stand ramps in [US 8,448,278](https://patents.google.com/patent/US8448278B1/en), active | Two 4.4 m tracks, each in two halves, with hooks, a tail prop and a hand winch | 0 to +50 kg, depending on whether they fly | **Design it now** |
| **5. Floor track and rings** | Paid SAE edition of the track sheet; branded fittings | Track layout and open ring drawings to MS33601B; buy the metal profile | None; inside the present floor weight | **Design it now** |
| **6. Insulated cargo box** | A heated hold, or a heater kit of about 20 kg | A box on our board, with wax or water packs that hold the temperature | About 0 against the kit; keeps the 60 kg saved by having no hold heating | **Share the work** |
| **7. Weighing afloat** | Commercial onboard weighing systems | Small tubes in the hull that read water depth at three places | None direct | Design it later |
| **8. Edge hoist** | Cranes and dock equipment | A folding frame at the deck edge that lifts 250 kg lots from a boat, dock or truck | Unknown (-25 to +35) | Design it later |
| **9. Stretcher and bench frames** | Branded medical interiors | Posts that lock into the floor track and hold standard stretchers | None when removed | Design it later |
| **10. Crew seats** | Certified seats and their paid test standard | Seats with S-shaped legs that bend in a crash | Unknown | Buy first, design later |
| **11. Certified containers, pallets and nets** | Nothing worth bypassing | Only a drawing that shows which sizes fit | -86 kg or worse per military pallet with nets, against three Euro pallets | Buy only if a customer insists |
| **12. Fuel pump, filter, hose** | Nothing worth bypassing | A carrying frame, drip tray and checklist | -20 to -40 kg if carried | **Buy it** |
| **13. Fire gear** | Nothing worth bypassing | Clear access paths and battery limits | None | **Buy it** |
| **14. Rafts, jackets, beacons** | Nothing worth bypassing | Stowage and quick release | None; already needed | **Buy it** |

## Best three opportunities

### 1. Boards and one net

The board sum: two 0.5 mm aluminium skins on 20 mm of foam come to 4.7 kg. We allow 6 kg with edges and skids. Lifting 400 kg on two forks at 2 g stresses the skins to 41 MPa, which is low. Dents and corner damage will probably decide the weight, and we have not checked them.

The net sum: 1,000 kg at 9 g pulls with 88 kN. A common [22 kN strap weighs 1.5 kg](https://kinedyne.com/content/catalogs/cgu%20strap%20brochure%20pdf.pdf). The military guide counts [about three quarters of its strength](https://imlive.s3.amazonaws.com/Federal%20Government/ID84844954230288099213901399989055516490/MIL-STD-1791C%281%29.pdf) once it is angled. That takes six straps for forward pull alone. At 3 g it takes two. The same military standard allows 3 g on cargo when something else protects the people, and asks for 9 g when cargo sits behind them with no such protection. Our own requirement AC-13 starts at 9 g forward, so the net and its anchor frame must carry that.

**Open route:** two older barrier nets, [US 6,244,803](https://patents.google.com/patent/US6244803B1/en) and [US 6,123,294](https://patents.google.com/patent/US6123294A/en), show as expired. Leave out the webbing that tears step by step, which both independent claims of the active patent (1 and 10) require.

**First free test:** model one board on forks and on our floor beams, and the net as cables. *Pass:* board at most 7 kg with no yielding at 4.5 g down, net and fittings at most 15 kg for 1,100 kg at 9 g, and stretch of at most 0.5 m. If the net fails, keep 9 g straps.

### 2. Ramps for a high deck

The rear edge stands 1.8 m up, and [ramps of about 4.4 m](../../../analysis/AP-011_slim-aircraft/README.md) are planned. Our sum for a pair that carries 1,000 kg gives 40 kg, or about 50 kg with hooks and joints. It uses 120 mm deep aluminium beams at 160 MPa and 25% extra for bumps. The beams sag 61 mm, so stiffness needs work. The earlier estimate was 50 to 75 kg.

- At 15° a 1,000 kg load on rollers needs a pull of 2.7 kN, which is winch work. A hand winch with a pulley will do.
- **The aircraft could sit on its tail.** With the AP-011 weights, about 1,190 kg at the very rear edge lifts the nose of the empty aircraft. A 1,000 kg load leaves too little margin, so a tail prop must be part of the ramp kit.
- Afloat, 500 kg on that edge lowers it about 0.11 m, and 1,000 kg about 0.22 m. The edge has 0.36 m to spare. The proposed limit of 500 kg is sensible.

**Open route:** two single tracks with no ramp stands. All three independent claims of the active patent (1, 8 and 15) need at least one ramp stand and two or more ramps in a row.

**First free test:** calculate bending, sideways buckling and tail tipping. *Pass:* pair at most 55 kg, sag at most 45 mm, and 1.5 times the load at yield with the prop fitted.

### 3. Load planner, then weighing afloat

Start with the balance figures already in AP-011. [TippingPoint](https://github.com/CAP-CalebNewville/tipping-point) is an active open balance calculator. [SourceForge lists it under GPLv3](https://sourceforge.net/projects/tippingpoint/), so study it, and copy its code only if we accept that licence. We found no open tool that also plans floor loads and straps.

A flying boat cannot use wheel scales on the water. Glenn L. Martin's [1945 patent](https://patents.google.com/patent/US2409310A/en), long expired, reads weight and balance from the water level in narrow tubes in the hull. For our hull, 100 kg changes the depth by about 5 mm. A 1% shift in balance changes the difference between front and rear by about 9 mm. Moving from fresh to sea water looks like 215 kg, so the tool must also measure water density.

**First free test:** simulate the tubes in small waves for 60 seconds. *Pass:* weight within 86 kg (1%) and balance within 1% of the wing chord, in 95% of 200 runs with waves of 0.1 m. If it fails, use it only as a warning. For the planner: reproduce all 24 loadings that the AP-011 script checks within 5 kg and 0.1% of chord.

## Notes on the other items

- **Insulated box.** PATH, a health charity, put its [freeze-safe vaccine carrier design](https://www.path.org/media-center/first-vaccine-carrier-approved-by-world-health-organization-to-prevent-vaccine-freezing-during-transport-commercially-available/) in the public domain. Our sum for a 1 m tall box with 50 mm of foam: 19 kg, and about 3 kg of water ice for 3 hours at a 25 °C difference. The [WHO test](https://extranet.who.int/prequal/sites/default/files/document_files/WHO_PQS_E004_CB05.3.pdf) for cold boxes is free to read. Dry ice gives off carbon dioxide, and the [FAA method](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-76A.pdf) limits it by fresh air flow.
- **Edge hoist.** Boeing's [overhead rail](https://patents.google.com/patent/US3051419A/en) (1959) and a [hanging platform](https://patents.google.com/patent/US4586684A/en) (1983) show as expired. *Test:* frame at most 35 kg, and the aircraft tilts under 1° with 250 kg hanging 1.2 m behind the edge. A first sum gives 0.5°.
- **Dock and beach.** An inflatable landing float could protect the hull. Garrett's [inflatable boarding ramp](https://patents.google.com/patent/US2914779A/en) (1955) is expired. We found no published loads for this use.
- **Seats.** NASA tested [S-leg seats from a mission aviation group](https://ntrs.nasa.gov/citations/19820025857) and advised making them give way at about 12 g instead of 20 or more. That is a free starting point and a good case for our crash model.

## What to keep buying, and why

- **Fire gear.** The rules for our size ask for a [visible or detected fire, and a way to put it out](https://www.law.cornell.edu/cfr/text/14/23.2325). For battery fire bags, the FAA said in 2017 that there are [no FAA test standards and no approval route](https://www.faa.gov/sites/faa.gov/files/other_visit/aviation_industry/airline_operators/airline_safety/InFO17021.pdf). A homemade one would have nothing to be judged against.
- **Rafts and jackets.** Commercial flights far over water need [approved](https://www.law.cornell.edu/cfr/text/14/135.167) ones. A four-person raft with kit weighs about 10 to 13 kg (maker's list, seen in search results only), so there is little to save.
- **Fuel filters.** The US Interior Department's [fuel handbook](https://www.doi.gov/sites/default/files/documents/2024-09/doi-aviation-fuel-management-handbook-sept-2024.pdf) bans fuel that has not passed an aviation-grade filter. Its drum chapter is a free basis for our checklist.
- **Crew seats** for the first aircraft, because crash tests cost far more than a few kilograms are worth.

## Sizes and standards we depend on

| Item | Standard | Can we use it freely? |
|---|---|---|
| Floor track and studs | MS33601B: 25.4 mm pitch, 19.9 mm holes, tracks 508 mm apart | Yes. Inactive for new military designs; the SAE edition is paid |
| Pallet footprint | 800 × 1,200 × 144 mm | The size, yes. The EPAL mark, no |
| Certified pallets, nets, containers | TSO-C90, which points to NAS 3610 and SAE AS36100 | Approval text yes, SAE text paid |
| Certified straps | TSO-C172, with SAE AS5385 or ISO 16049-1 | Same |
| Stretchers | [NATO AMedP-2.1](https://coemed.org/files/stanags/03_AMEDP/AMedP-2.1_EDA_V1_E_2040.pdf) | Free to read, but it forbids adapting the text. Use [US Army sizes](https://armymedical.tpub.com/backup/MD0001/MD00010066.htm): 2.29 m long |
| Fuel filters | EI 1581 and 1583 | Paid; buy filters already marked |

The FAA's cargo guide says a load [strapped to a pallet is not a certified "unit load device"](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_120-85B.pdf). Our boards would therefore be packing, and the aircraft's approved loading manual must say how to tie them down. The authority would want strength tests of the net, track, floor and door frame, flammability tests, and that manual.

## Not checked

- SAE, ISO, NAS and EI texts were not opened. EASA's approval sheets and a [2024 FAA battery bag report](https://rosap.ntl.bts.gov/view/dot/79580) refused automated access, and so did two military reports on 9 g nets.
- We read the 2017 edition of the military cargo standard. A newer one exists, and we did not open it.
- Patent status comes from Google Patents. We read the independent claims of the two active patents, and little more than the first claim or the drawings' description of the expired ones. Patents on boards, boxes and stretcher frames were not searched.
- Weights of bought roller floors, small-aircraft barrier nets and pump kits were not found. The net, hoist and pump figures are guesses to be replaced.
- Our sums used the AP-010 and AP-011 models in fresh, calm water. No loading trial, fatigue or salt check has been done.
