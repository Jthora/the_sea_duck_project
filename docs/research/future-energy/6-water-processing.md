# Water processing: hydrogen feed water and drinking water from the sea

*Research report. Last edited 2026-12-29 14:59 CST. Later corrections are in [decisions](../../decisions.md).*
Compiled 2026-12-29. Question: while the Sea Duck floats, can it draw in water, clean it, and supply an electrolyzer and people?

**How to read this file**

- **[O]** = I opened the source and read the relevant part. **[N]** = the site refused or failed, so the fact comes from a search excerpt. Check it before relying on it.
- **[claim]** = a figure from the seller or maker. **[est]** = my estimate or calculation. **Measured** = reported from a test or operation.
- Nothing here is approved for flight or for supplying people. "4 Wh per litre" and "4 kWh per 1,000 L" are the same thing.

## 1. The short answer
1. **Water is not the bottleneck for hydrogen.** Making 1 kg of hydrogen takes about 53-70 kWh, but cleaning its 10 L of water takes about 0.1 kWh [est]. A 45 kWh day needs only about 8 L of pure water.
2. **Drinking water is the more useful product.** The same 45 kWh could make roughly 7,500 L of drinking water from the sea, or about 0.8 kg of hydrogen.
3. **Use reverse osmosis (RO).** It pushes salt water through a very fine membrane. Boat units already do this at about 4 Wh/L [claim]. Every other seawater method checked is heavier, hungrier or unproven at this size.
4. **Make it a removable cargo module, used in the water or on shore.** Keep seawater plumbing out of the airframe.
5. **In fresh water, leave the RO behind.** A gravity-fed filter needs no pump power and gives far more water per kilogram.

## 2. How much water is needed?
### For hydrogen
| Case | Litres per kg of hydrogen | Source |
|---|---|---|
| Theory | 8.9 | Chemistry: 18.015 / 2.016 |
| Whole plant, dry-cooled / hybrid / cooling tower | 9.0 / 10.0 / 30.1 consumed | [US DOE record 25003, Table A8](https://www.energy.gov/documents/record-25003-water-use-hydrogen-production) [O] |
| Enapter EL 4.0, small AEM unit | 9.3 (0.42 L/h for 0.5 Nm³/h) | [datasheet](https://devices.enapter.com/electrolyser/el40/downloads/Enapter_Datasheet_EL40_EN.pdf) [O, claim] |
| Nel S series, small PEM units | 11.1 to 14.5 | [datasheet](https://nelhydrogen.com/wp-content/uploads/2020/03/S-Series_PD-0600-0061-Rev-K.pdf) [O, claim], my division |
| Sungrow, large alkaline | 10.0 (0.90 L/Nm³) | [datasheet](https://info-support.sungrowpower.com/application/pdf/2025/02/28/DS_20250226_ALK%20Electrolyzer_Datasheet_EN.pdf) [O, claim] |

**Plan on 10-15 L of pure water per kg, with air cooling.** Raw water is more: a UK government study's mass balance needs [3.27 kg of seawater per kg of electrolyzer-grade water](https://assets.publishing.service.gov.uk/media/680b9752b0d43971b07f5ba7/water-demand-for-hydrogen-production.pdf) [O]. Small boat units recover less, so allow about 10 L of seawater per litre of product [est].

### For people
From the [Sphere Handbook 2018](https://www.unicef.org/media/61556/file) [O], water supply standards 2.1 and 2.2:

| Need | Litres per person per day |
|---|---|
| Survival: drinking and food | 2.5-3 |
| Total basic need, with hygiene (2-6) and cooking (3-6) | 7.5-15 |
| Normal minimum indicator | 15 |
| Patient in a health centre | 40-60 ([UNHCR](https://susana.org/_resources/documents/default/3-4256-7-1618837745.pdf) [O]) |

UNHCR also warns that 10-35% of supplied water is normally lost to leaks, spills and waste.

## 3. What 10, 45 and 200 kWh per day can make
Assumptions [est]: 6 Wh/L for seawater RO *including* pre-filter pump, flushing, ultraviolet lamp and controls. The RO units alone claim 3.7-4.2 Wh/L. Each row spends **all** the energy on that one product.

| Product | 10 kWh | 45 kWh | 200 kWh |
|---|---|---|---|
| **Drinking water from the sea** (6 Wh/L) | 1,670 L | 7,500 L | 33,300 L |
| Range: 4 Wh/L best to 8.4 Wh/L simple small unit | 1,190-2,500 L | 5,360-11,250 L | 23,800-50,000 L |
| People at 3 L survival | 560 | 2,500 | 11,100 |
| People at 15 L | 110 | 500 | 2,200 |
| **Electrolyzer-grade water** (12 Wh/L, my allowance for a second pass) | 830 L | 3,750 L | 16,700 L |
| **Hydrogen** (55-70 kWh/kg, not compressed) | 0.14-0.18 kg | 0.64-0.82 kg | 2.9-3.6 kg |
| Pure water that hydrogen uses (10 L/kg) | 1.4-1.8 L | 6.4-8.2 L | 29-36 L |
| Energy to clean that water | about 0.02 kWh | about 0.1 kWh | about 0.4 kWh |

- 55 is Enapter's claimed 4.8 kWh/Nm³ (53.4 kWh/kg, new) plus a small allowance. 70 reflects the measured remote plant in [1-hydrogen.md](1-hydrogen.md).
- **Equipment, not energy, sets the limit.** A 30 L/h unit tops out at 720 L/day, using under 3 kWh. Making 7,500 L in 20 hours needs 375 L/h: three 150 L/h units at 62 kg each. Making 33,300 L needs over 1,600 L/h, which is not a sensible aircraft load. Stored water is heavy too: 100 L is 100 kg, or 1-2.5% of a 4-9 t aircraft.

## 4. Getting water in from a floating hull
| Threat | What it does | Solution |
|---|---|---|
| Weed, jellyfish, plastic bags | Blocks the inlet | Large slow-flow cage, coarse bars, then a 50 micron cleanable strainer. Reverse the flow to clear it |
| Sand and silt | Wears pumps, fills filters | Float the inlet below the surface and above the bottom; settle or spin out sand. The US military version uses [screens buried in beach sand](https://www.hdtglobal.com/wp-content/uploads/2024/02/HDT-LWPS_03.pdf) [O, claim] |
| Oil and fuel, including our own | Can foul or ruin membranes | Inlet on a 10-20 m hose, upwind and up-current of the aircraft. Oil sensor or sheen check, then an [oil-removing filter ahead of the 5 micron filter](https://cdn.shopify.com/s/files/1/0614/1843/8849/files/Ventura_150-200T_Deluxe_Manual.pdf) [O]. Stop if oil is visible |
| Algae blooms | Clogs filters, may add toxins | Ultrafiltration removes the cells, but [not toxins already dissolved in the water](https://archimer.ifremer.fr/doc/00407/51836/52437.pdf) [O]. That UNESCO guide assumes RO removes 99% in one pass. Move or stop during a visible bloom |
| Growth in idle pipes | [The leading cause of membrane fouling](https://cdn.shopify.com/s/files/1/0614/1843/8849/files/Ventura_150-200T_Deluxe_Manual.pdf) [O] | Flush with product water after every run |
| Air gulped in waves | Pump loses prime | Weighted inlet about 1 m down, self-priming pump, small buffer tank |

Avoid a permanent hole in the hull. A hose over the side is easier to clean, replace and inspect.

## 5. Ways to clean water, compared
| Method | Measured or claimed energy, kWh per 1,000 L | Verdict |
|---|---|---|
| **Ultrafiltration (UF)** | [0.55 claimed for one military unit's UF pumps](https://archive.epa.gov/research/nrmrl/archive-etv/web/pdf/p100ae8f.pdf) [O]; zero if gravity-fed | **Use.** Removes silt and germs, not salt |
| **Reverse osmosis** | Boat units 3.7-8.4 [claim]; large plants [3-6.7](https://www.frontiersin.org/journals/sustainable-cities/articles/10.3389/frsc.2020.00009/full) [O]. Physical limit [0.78](https://www.nature.com/articles/s41545-021-00114-5) [O] | **Use.** Best for seawater |
| Membrane distillation (large thermal plants: [about 60 heat + 1 electric](https://www.nature.com/articles/s41545-021-00114-5) [O]) | Pilot measured [90-310 as heat](https://pmc.ncbi.nlm.nih.gov/articles/PMC8147227) [O], on brackish water | Only if waste heat is free. Needs pumps and cooling too |
| Electrodialysis | Portable prototype: [28 at 1/3 L/h, 9.4 kg](https://physicstoday.aip.org/news/a-briefcase-sized-device-makes-seawater-drinkable) [O]; MIT's own article says [20](https://news.mit.edu/2022/portable-desalination-drinking-water-0428) [O] | Too slow today. Good for brackish wells: [up to 5,000 L/day on solar without extra batteries](https://news.mit.edu/2024/solar-powered-desalination-system-requires-no-extra-batteries-1008) [O]. [WHO](https://www.who.int/publications/i/item/WHO-HSE-WSH-11.03) [O] says it is no barrier to germs |
| Capacitive deionization | One study: 0.85 against 0.09 for RO on brackish water [N]; [others dispute the 0.85](https://www.osti.gov/biblio/1524301) [O] | Brackish water only. Not for seawater |
| Basin solar still | No electricity; [2-5 L per m² per day](https://ejournal.undip.ac.id/index.php/ijred/article/download/38394/pdf) [O] | Emergency kit only |
| Advanced ten-stage solar still | [5.78 L per m² per hour](https://news.mit.edu/2020/passive-solar-powered-water-desalination-0207) [O] in full sun (hour unit from the paper's abstract [N]) | Lab proof of concept; watch it |
| Water from air | [2,250 average over a year in Sharjah; 350-800 at a Mexican hotel](https://www.mdpi.com/1996-1073/16/13/5201) [O] | 60 to 500 times worse than RO. Only where no water exists |

## 6. Making it pure enough for an electrolyzer
Conductivity shows how much dissolved salt is left. Lower is purer. Seawater is about 50,000 µS/cm.

| Electrolyzer type | Limit | Source |
|---|---|---|
| PEM | Required below 1 µS/cm (ASTM Type II); preferred below 0.1 (Type I) | [Nel S series](https://nelhydrogen.com/wp-content/uploads/2020/03/S-Series_PD-0600-0061-Rev-K.pdf) [O] |
| AEM | Below 1 recommended; under 2 stated as the minimum in one sheet, [under 20 in another](https://handbook.enapter.com/electrolyser/wps20/downloads/Enapter_Datasheet_WPS_EN.pdf) [O] | [Enapter water sheet](https://handbook.enapter.com/assets/Water_Specifications_for_AEM_devices.pdf) [O]. The same maker's documents disagree; ask before buying |
| Alkaline | 5 or below, chloride 0.5 mg/L or below | [Sungrow](https://info-support.sungrowpower.com/application/pdf/2025/02/28/DS_20250226_ALK%20Electrolyzer_Datasheet_EN.pdf) [O] |

Silica, organic carbon, sodium and chloride also have limits. Conductivity alone cannot detect silica or organics well.

**A simple polishing step is enough at our scale** [est]. In the EPA test in section 8, one RO pass left 280-300 mg/L of salts. Nuclear-grade mixed resin holds at least [0.55 equivalents per litre](https://www.lenntech.com/Data-sheets/Lewatit-MonoPlus-SM-1015-KR-EN-L.pdf) [O]. That works out to about 110 L of polished water per litre of resin:

- At 45 kWh/day (about 8 L), one litre of resin lasts about 13 days. At 200 kWh/day (about 36 L) it lasts about 3 days, so add a second RO pass.

These are best-case figures; dissolved carbon dioxide and slow flow will shorten them. Use two bottles in series with a conductivity meter between them. When the first is spent, move the second forward.

**Do not feed seawater straight to the electrolyzer.** Keep the drinking and electrolyzer lines separate after RO. Ultrapure water corrodes metal and picks up contamination, so use suitable plastic pipe and small batches.

### Reusing fuel-cell exhaust water
- 1 kg of hydrogen used in a fuel cell makes 8.9 kg of water, nearly what is needed to make the next kilogram. It contains no sea salt, which removes most of the work.
- One lab study collected [up to 70% of it, and found it needed some treatment to meet US and WHO drinking limits](https://manuscript.isc.ac/Inventory/10/1667775.htm) [N]. At 70%, about 6 of each 10 L is covered; the sea only tops it up. Shuttle crews have already [drunk iodine-treated fuel-cell water](https://saemobilus.sae.org/papers/shuttle-potable-water-quality-sts-26-sts-114-2006-01-2014) [O, abstract]. Those cells were a different, pure-oxygen type.
- **Weight surprise:** keeping all the water makes the aircraft gain about 8 kg for every 1 kg of hydrogen used. In flight, keep only what is needed. Collect the rest when running on the surface. Polish it before reuse, because stray metals harm electrolyzers.

## 7. Real compact units
All figures are maker or seller claims unless noted.

| Unit | Seawater output | Energy per 1,000 L | Mass | Size (cm) | Price seen |
|---|---|---|---|---|---|
| [Katadyn PowerSurvivor 40E](https://cdn.shopify.com/s/files/1/0614/1843/8849/files/8013438_PowerSurvivor_40E_en.pdf) [O] | 5.7 L/h | 8.4 kWh | 11.3 kg | 44.5 x 40.5 x 15 | Not verified |
| Katadyn Survivor 35, hand pumped [N] | 4.5 L/h | Human effort | About 3.2 kg | - | US$3,480 |
| [Schenker Wiki 30](https://www.nauticabasile.it/eng/osculati/schenker-wiki-30-portable-watermaker-46082) [O], portable in a [carry bag](https://www.giornaledellavela.com/2024/01/15/this-portable-watermaker-produces-30-l-h-without-installation/) [O] | 30 L/h | 3.7 kWh | 26 kg | 71 x 31 x 23 | €6,432 |
| [Spectra Ventura 200T](https://cdn.shopify.com/s/files/1/0614/1843/8849/files/Ventura_200T_Fact_Sheet.pdf) [O] | 31 L/h | 4 kWh | 27.7 kg | Three parts | Not verified |
| [Schenker Zen 150](https://maritimo.at/media/c0/a3/29/1705845495/schenkerbrochure2023_en_09_23_web.pdf) [O] | 150 L/h | 4 kWh | 62 kg | - | [€14,950](https://www.nauticabasile.it/eng/osculati/schenker-wiki-30-portable-watermaker-46082) [O] |
| [Schenker Modular 500](https://maritimo.at/media/c0/a3/29/1705845495/schenkerbrochure2023_en_09_23_web.pdf) [O] | 500 L/h | 7 kWh | 180 kg | - | Not found |
| [US Army LWP](https://www.waterworld.com/home/article/16219821/us-armys-new-lightweight-water-purifier-deployed-to-iraq) [O] | 284 L/h | Not given | Under 907 kg with generator and fuel | Fits a Humvee | Not found |
| [HDT LWPS Small](https://www.hdtglobal.com/wp-content/uploads/2024/02/HDT-LWPS_03.pdf) [O] | 568 L/h | Not given | Two-person modules | One pallet or pickup | Not found |
| [SkyHydrant MAX](https://techxlab.org/?p=5305) [O], **fresh water only** | 10,000 L/**day** | None, gravity | From 12 kg | 143 x 25 x 18 | Not found |

**Upkeep**, from the [Schenker](https://www.marinea.fi/files/products/MANUAL-SMART60-12-24V-BASIC.pdf) and [Spectra](https://cdn.shopify.com/s/files/1/0614/1843/8849/files/Ventura_150-200T_Deluxe_Manual.pdf) manuals [O]:

- Clean the strainer every 5 days. Change 5 micron filters about every 100-120 hours, sooner in dirty water.
- Flush with fresh water after every use. One flush uses almost half an hour of production, so short runs waste a lot. A flush protects for 5 days. Storage chemical protects for 6 months, food-grade glycol for a year.
- Membranes last about 7 years on average with good care. **Chlorine destroys these membranes** (tolerance: zero). Add chlorine only after RO.

## 8. What happened when similar systems were deployed?
- **EPA test of a military seawater unit, 2007** ([report](https://archive.epa.gov/research/nrmrl/archive-etv/web/pdf/p100ae8f.pdf) [O], measured). Two skids of about 7 t each ran 28 days in a California port. The RO averaged 17 hours a day, not 24. **The pre-filter, not the RO, was the limit**, because of frequent cleaning. Boron after RO was 1.0-1.5 mg/L. The unit burned about 1.2 L of diesel per 1,000 L of water [est from its totals].
- **Typhoon Haiyan, 2013.** US Marines ran units [rated near 5,700 L/h](https://www.dvidshub.net/news/printable/117116) [O] around the clock. The [best single day handed out was 57,000 L](https://www.stripes.com/news/2013-11-22/marines-providing-clean-water-to-typhoon-haiyan-victims-1838110.html1) [O], about 40% of one unit's rated daily output. Tanks, taps and people limit supply too.
- **Tonga, 2022.** New Zealand navy ships made [more than 500,000 L in the first weeks](https://www.nzdf.mil.nz/media-centre/story-collections/tonga-response-2/) [O]. A ship beats any aircraft once it arrives. **An aircraft is useful for the days before that, and for places a ship cannot serve.**
- **US Marines, Philippines, 2013.** A light UF-and-chlorine unit handled [river water full of volcanic ash](https://www.onr.navy.mil/media-center/news-releases/water-comes-clean-test-marines) [O]. Ash still challenged the intake.

**Lesson:** plan on 50-70% of rated output, and bring bags, taps and containers.

## 9. Drinking-water safety and the limits on supplying people
**Minimum tests** (Sphere [O], WHO [O]):

| Check | Target |
|---|---|
| Germs, no chlorine | Fewer than 10 colony units per 100 mL at delivery (Sphere). UNHCR wants zero faecal coliforms in 95% of tests |
| Chlorine left in the water | At least 0.2-0.5 mg/L at delivery |
| Cloudiness | Below 5 NTU |
| Salts | [Below about 600 mg/L tastes good](https://cdn.who.int/media/docs/default-source/wash-documents/water-safety-and-quality/dwq-guidelines-4/gdwq_4ed_with_third-addenda_acceptability-aspects.pdf) [O] |
| Boron | [2.4 mg/L or below](https://www.who.int/docs/default-source/wash-documents/wash-chemicals/boron-chemical-fact-sheet.pdf) [O] |

Every batch needs cloudiness, salts and chlorine checks. Germs need a daily incubated test. A new source needs lab chemistry as well.

- **RO does not guarantee safe water.** Schenker's own manual says germs may be present if shutdown and cleaning are skipped, and suggests ultraviolet treatment. Add UV and then chlorine.
- **Do not make chlorine from seawater on board.** [WHO](https://www.who.int/publications/i/item/WHO-HSE-WSH-11.03) [O] warns this produces large amounts of bromate, which caused cancer in lab animals. Carry chlorine tablets or solution.
- **Never serve electrolyzer-grade water as drinking water.** It has no minerals or disinfectant and attacks pipes. WHO suggests considering calcium and magnesium for desalinated water used long term.
- WHO notes infants have lower sodium needs and higher risk. Ask medical staff before using this water for baby formula. Dialysis, injections and wound care need separate medical-grade systems.

**Legal limits**

- In the US, a system serving [25 or more people a day for 60 or more days a year](https://www.law.cornell.edu/cfr/text/40/141.2) [O] is a public water system with full duties.
- The US aircraft water rule covers aircraft that [board only finished water](https://www.law.cornell.edu/cfr/text/40/141.800) [O]. Any onboard treatment unit must be [acceptable to both the FAA and FDA](https://www.law.cornell.edu/cfr/text/40/141.809) [O]. Making drinking water from raw seawater in the airframe seems outside what that rule expects [inference]. A cargo module working on shore avoids much of this.
- Abroad, supply people only through the local health authority and the lead water agency. They set standards, sampling and who is responsible.

## 10. Brine, cleaning chemicals and moving organisms
**Brine.** The smallest unit above turns only about [10%](https://cdn.shopify.com/s/files/1/0614/1843/8849/files/8013438_PowerSurvivor_40E_en.pdf) [O] of the seawater into product; I assume the same for the module. The waste is then only about 11% saltier than the sea [est]. A module making 1,200 L/day returns about 11,000 L. Release it near the surface in moving water, away from coral, seagrass and our own intake. In a small lake or closed lagoon, do not assume it is harmless.

**Cleaning chemicals are the bigger issue.** The US ship rule [bans discharging waste from cleaning these systems with toxic or hazardous materials](https://www.govinfo.gov/content/pkg/FR-2024-10-09/html/2024-22013.htm) [O], and bans dosed seawater-pipe discharge in federally protected waters. It is aimed mostly at commercial vessels of 79 ft and up, but it is a good benchmark. **Our rule: no chemical cleaning on site.** Swap the dirty cartridge and clean it at base.

**Galápagos.** A [2008 park rule for tour boats](https://faolex.fao.org/docs/pdf/ecu83219.pdf) [O] requires toxic and maintenance waste to be landed and bans oily discharge above 15 parts per million. A [2018 biosecurity rule](https://faolex.fao.org/docs/pdf/ecu183974.pdf) [O] requires hull-cleaning certificates and inspection for vessels from mainland Ecuador. I found no rule naming brine, and none for flying boats. Assume written permission is needed, and check that these rules are current.

**Moving organisms between waters** is the most serious environmental risk, because an aircraft can visit several water bodies in a day.

- Never fly with raw water. Drain and flush with product water at the source, and return strainer debris there.
- Seaplane guidance from [Minnesota](https://files.dnr.state.mn.us/natural_resources/invasives/ais-seaplane.pdf) and [Idaho](https://invasivespecies.idaho.gov/sea-planes) [O]: pump floats before take-off, remove plants and animals, wash with hot or high-pressure water, and dry for five days or more.
- We cannot dry for five days between stops. So carry **separate, sealed intake hoses and strainers for each water body**, and treat them at base.

## 11. Living inside an aircraft
- **Corrosion.** The FAA calls seawater [extremely corrosive and bilges a common trouble area](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_43-4B.pdf) [O]. One loose hose could wet hidden structure. Keep all salt lines in one sealed tray with a leak alarm, drain overboard, and plastic or titanium parts. Rinse the bay after each use.
- **Pressure.** RO needs [about 55 bar](https://cdn.shopify.com/s/files/1/0614/1843/8849/files/8013438_PowerSurvivor_40E_en.pdf) [O] at the membrane. Do not run it in flight. Shield the high-pressure part.
- **Freezing.** One maker's minimum feed temperature is 2°C and another's storage minimum is 5°C. Standard air at 3,000 m is about -4.5°C, so an unheated bay can freeze a membrane. Drain, use food-grade glycol, or keep it in the heated cabin. Glycol then needs a long flush ([4-6 hours](https://cdn.shopify.com/s/files/1/0614/1843/8849/files/Ventura_150-200T_Deluxe_Manual.pdf) [O]).
- **Balance.** Moving water shifts the balance point. Use small, baffled, strapped tanks near the balance point and empty them before take-off.
- **Hydrogen.** Keep the water module and its electrics apart from any hydrogen equipment. Hydrogen can also travel back through a water line, so fit a check valve and vented break tank.

## 12. Built in, removable, or shore kit?
| | Built into aircraft | **Removable cargo module** | Shore kit |
|---|---|---|---|
| Aircraft approval | Installed equipment; hardest | Secured cargo; easier [inference] | Cargo; easiest |
| Salt leaks near structure | Highest risk | Contained in a tray | None while running |
| Works with no beach | Yes | Yes | No |
| Best use | A future hydrogen aircraft, small electrolyzer supply only | **First choice** | Aid sites, and most fresh water |

The module should slide out and *become* the shore kit. That is one design, not two.

## 13. 3D printing and new membranes: only what is measured
- **Printed spacers** hold the feed channel open beside the membrane. Khalifa University reported [16% more flow with RO, 38% with UF, and up to 91% less biofouling](https://www.ku.ac.ae/?p=28760) [O] than a commercial spacer. This is the university's report of lab work. A different design gave 5-7% *less* flow and up to three times the pressure loss [N]. Shape matters; test each one.
- **Printed (sprayed) membranes.** Connecticut researchers made layers [as thin as 15 nm with 2 nm roughness](https://today.uconn.edu/?p=139302) [O]. The article gives no measured water flow, salt removal or field life. Do not plan on it.
- **Energy cannot fall far.** Boat RO is at about 4 and the physical limit is 0.78. Better membranes help fouling and size more than energy. **Useful printing now:** intake cages, strainer housings, brackets and trays. Do not print 55 bar parts or drinking-water parts without pressure and food-contact approval.

## 14. Recommended module: "Water Box"
Two 30 L/h seawater RO units side by side, so one failure halves output instead of stopping it.

| Part | Mass [est] |
|---|---|
| Two portable RO units (26 kg each, claimed) | 52 kg |
| Floating intake, two hoses, strainers | 10 kg |
| UF pre-filter, pump, oil filter | 15 kg |
| UV lamp and chlorine dosing (5), resin bottles (5), controls, meters and leak alarm (6) | 16 kg |
| Sealed tray, frame, covers | 15 kg |
| Empty tanks and taps (5), test kit (4), spares and consumables (8) | 17 kg |
| **Total dry** | **about 125 kg (range 110-160)** |

- **Power [est]:** 350 W, of which RO is 220 W (claimed).
- **Output [est]:** 60 L/h, or about 1,200 L in a 20-hour day using 7 kWh. Plan on 60% of that after losses: about 720 L/day, enough for 240 people at survival level (3 L) or 48 at 15 L.
- **Electrolyzer line [est]:** up to 20 L/day, enough for over 1 kg of hydrogen.
- **Purchase cost [est]:** about €20,000-25,000, of which RO is about €13,000.

**Break-even against simply carrying water:** the module makes its own weight in water in about two hours. For one short stop, carry bottled water. For two days or more, carry the module.

**For fresh water,** swap the RO units for one or two gravity UF filters. Expect thousands of litres a day with no pump power beyond lifting the raw water above the filter, but no salt or dissolved-chemical removal.

**Spares:** 12 five-micron filters, 3 UF or oil cartridges, 1 feed pump, 1 seal kit, 1 spare membrane, 2 resin refills, hoses and clamps, fuses, UV lamp, storage chemical, chlorine, and test supplies for 30 days.

### Biggest failure modes and their fixes
| Failure | Fixes |
|---|---|
| Pre-filter clogs (the EPA test's real limit) | Oversize UF; automatic backwash; two strainers in parallel; pick a clear intake spot; buffer tank |
| Oil or fuel reaches the membrane | Long hose up-current; no refuelling while running; oil filter; automatic stop; spare membrane |
| Unsafe water reaches people | Salt meter dumps bad water automatically; UV plus chlorine; hold each batch until tested; trained operator |
| Membrane fouls while idle or freezes in flight | Automatic flush; glycol and heated bay for cold flights; chemical storage if idle over 5 days; use-by tag on the module |
| Seawater leaks in the hull | Run it on shore when possible; tray, alarm, auto shut-off; rinse and inspect |
| Organisms carried to a new place | One hose set per water body; sealed bags; hot wash and dry at base |
| Salt slips into the electrolyzer | Two resin bottles, meter between them, automatic valve |
| Plenty of water, no way to hand it out | Carry tanks, taps and containers; agree the site with the local water agency first |

## 15. A small first experiment
**"Dockside ten days."** No aircraft, no hydrogen, and nobody drinks the water.

1. **Get permission** from the dock owner and local water authority. **Buy** one portable 30 L/h RO unit. **Build** the floating intake, strainer, sealed tray and data logger. Print two intake cage shapes.
2. **Run** 8 hours a day for 10 days on a 12 V battery through a ground-fault protected, fused supply. Try one clear and one murky site, using separate hoses.
3. **Log** power, flow, pressure, temperature, salt level in and out, cloudiness, filter life, and cleaning minutes. **Send samples** to a certified lab on days 1, 5 and 10 for germs, boron and salts.
4. **Polish 20 L** through resin and record its conductivity.
5. **Stress the tray** on land: tilt it, leak 5 L of dyed water into it, and check that none escapes.

**Pass marks:** whole system at 6 Wh/L or less; at least 80% of rated output after 10 days; salts below 500 mg/L; polished water below 1 µS/cm for all 20 L; filters lasting 40 hours or more at the clear site; no tray leak.

Safety: never open the 55 bar section; two people near the water; life jackets; electronics above splash height. Keep storage chemicals off the dock and collect them for proper disposal. Rough cost: €9,000-12,000 [est].

**It answers the biggest unknown:** how often does a small intake clog in real harbour water? If filters last under 10 hours, fix the intake before doing anything else.

## 16. Not verified
- Independent tests of the small boat units; nearly all figures are maker claims. SkyHydrant field results and military unit prices.
- Metals, fluoride and conductivity in fuel-cell exhaust water; the key paper did not open.
- Current Galápagos rules on brine, whether vessel rules cover a flying boat, and how the FAA would class a module that runs only while floating.
