# Solar on the Sea Duck's upper surfaces

*Research report. Last edited 2026-12-29 14:56 CST. Later corrections are in [decisions](../../decisions.md).*

Compiled 2026-12-29. Question: how much upward-facing area is there, and is solar useful for trickle charging, making hydrogen, or power in flight?

**Labels.** Linked text = I opened the page and it says this. **[claim]** = the seller's own figure. **[calc]** = arithmetic from stated inputs. **[est]** = my engineering judgement, not measured. **[N]** = I saw it only in a search excerpt; check before use.

## 1. The short answer
1. **There is room for about 19, 26 or 34 m² of panels** on a 4.6, 6.5 or 8.6 t aircraft [est]. That is about 28% of the total upward-facing area.
2. **Parked in the Galapagos, that makes about 13, 18 or 23 kWh a day.** In a St. Louis December, about 4, 6 or 8. In a dark northern December, under 1.
3. **That runs everything a parked aircraft needs**, plus drinking water for a village. It is worth having.
4. **It cannot move the aircraft.** In daytime cruise it supplies about 0.5% of engine power.
5. **Ordinary flexible panels cost more power to carry than they make in cruise.** They earn their place only while parked. Very light panels reverse this but are scarce and costly.
6. **As a hydrogen source it is far too small.** One hour of hydrogen cruise needs roughly 160 days of tropical sun on the panels.
7. **Recommendation:** fit about 8 m² (roughly 24 kg), and carry a fold-out shore or floating kit when a mission needs more. Do not cover the wing.

## 2. How much area is there?
### 2.1 Wing area from real aircraft
Wing loading is takeoff weight divided by wing area. Weights and areas are from the linked pages; loadings are [calc].

| Aircraft | Weight | Wing area | kg/m² |
|---|---|---|---|
| [Grumman Goose](https://en.wikipedia.org/wiki/Grumman_G-21_Goose) | 8,000 lb | 375 sq ft | 104 |
| [Grumman Mallard](https://en.wikipedia.org/wiki/Grumman_G-73_Mallard) | 12,750 lb | 444 sq ft | 140 |
| [Dornier Seastar](https://en.wikipedia.org/wiki/Dornier_Seastar) | 4,600 kg | 30.6 m² | 150 |
| [IAI Arava](https://en.wikipedia.org/wiki/IAI_Arava) | 6,804 kg | 43.68 m² | 156 |
| [Albatross HU-16B](https://en.wikipedia.org/wiki/Grumman_HU-16_Albatross) | 37,500 lb | 1,035 sq ft | 177 |
| [PZL M28](https://en.wikipedia.org/wiki/PZL_M28_Skytruck) | 7,500 kg | 39.72 m² | 189 |

I use **140 kg/m²** (Mallard-like). It also matches `../sea-duck-dimensions.md`: its likely aircraft, 75 ft span and 657 sq ft, gives 141 at 8,618 kg (19,000 lb).

### 2.2 Upward-facing area by part
Shape ratios come from `../sea-duck-dimensions.md`, where `b` is span and wing area = 0.117 b².

| Part (m²) | How [calc] | Small 4.6 t | Medium 6.5 t | Large 8.6 t |
|---|---|---|---|---|
| Span | √(wing area / 0.117) | 16.8 m (55 ft) | 19.8 m (65 ft) | 22.8 m (75 ft) |
| Wing | weight / 140 | **33** (31-44) | **46** (40-50) | **61** (52-66) |
| Hull roof outside the wing | 0.55b x 0.168b x 0.75 shape, less 0.13b x 0.168b under the wing | 13 | 19 | 25 |
| Tailplane | 0.22 x wing | 7 | 10 | 13 |
| Two booms behind the wing | 2 x 0.33b x 0.035b | 6.5 | 9 | 12 |
| Two nacelles ahead of the wing | 2 x 0.07b x 0.062b | 2.4 | 3.4 | 4.5 |
| Two floats | 2 x 0.167b x 0.035b x 0.7 | 2.3 | 3.2 | 4.3 |
| **Total** | | **about 65** | **about 90** | **about 120** |

- The tail fraction is [est]. The Albatross prototype has [170 sq ft of tailplane](https://ntrs.nasa.gov/api/citations/20050019370/downloads/20050019370.pdf) to 822 of wing: 0.21. The show drawing implies about 0.32.
- Boom, nacelle and float widths are [est]. An error of 30% in them changes nothing below, because no panels go there.
- The small aircraft's 55 ft span is below the 62 ft that the dimensions file calls the minimum for standing in the hold.

### 2.3 What is usable
Wing deductions, all [est], as a share of wing area:

| Taken by | Share |
|---|---|
| Flaps and ailerons (they move, and flutter margins are tight) | 28% |
| Leading edge: strong curve, de-icing, spray and grit | 10% |
| Nacelle tops, exhaust and oil staining, propeller plane | 10% |
| Walkways, fuel caps, tank access panels, lights, gaps | 10% |
| **Left** | **42%** (range 28-55%) |

Hull roof: 35% usable (range 20-50%) after hatches, windshield, antennas, curvature, and shade from wing and engines. Tail, booms, nacelles and floats: **zero**. They are narrow or curved, the tail needs balance and flutter margin, and the floats sit under the wing.

| Usable m² | Small | Medium | Large |
|---|---|---|---|
| Low | 12 | 17 | 22 |
| **Planning value** | **19** (14 wing + 5 hull) | **26** (19 + 7) | **34** (26 + 9) |
| High (adds 40% of tail, 30% of booms) | 30 | 41 | 55 |

Example, large: 61 x 0.42 = 25.6; 24.7 x 0.35 = 8.7; total 34.3 m².

## 3. Solar cells you could fit, end of 2026
Headline cell efficiency always beats the finished panel. Solbian's cells are "24%", but its [SP144 panel](https://www.mygenerator.com.au/assets/images/resource/pdf/Solbian_SP_Series_solarpanel_brochure.pdf) gives 144 W from 1.49 x 0.546 m: **17.7%** [calc].

| Type | Whole-panel efficiency | Weight | Price | Fit for us |
|---|---|---|---|---|
| **Flexible silicon, marine** ([Solbian SP](https://www.mygenerator.com.au/assets/images/resource/pdf/Solbian_SP_Series_solarpanel_brochure.pdf)) [claim] | 17.7% [calc] | 2.2 kg/m², under 2 mm thick | About $10/W retail [N] | **Best today.** Salt-water rated, IEC 61701 salt-mist certified, 5-year warranty |
| **Thin-film CIGS** ([MiaSolé FLEX-03W](https://midsummerwholesale.co.uk/pdfs/flex-03w-2.6m-datasheet-7--2-.pdf), 2019) [claim] | About 16% of full panel [calc] | 1.7; 2.0 with adhesive | [$0.48/W](https://pv-magazine-usa.com/2021/11/15/costs-for-all-types-of-pv-systems-continue-to-fall-nrel-benchmark-report-says) modeled factory cost, 2021 | Tolerates bending; salt-mist certified. Maker's current supply unconfirmed |
| Ultralight CIGS on plastic ([Ascent](https://semiconductor-today.com/news_items/2018/apr/ascent_030418.shtml), 2018) [claim] | About 9% [calc] | 0.33 | Not found | Light but weak |
| **Gallium arsenide** ([Alta Gen4](https://www.semiconductor-today.com/news_items/2018/may/alta-devices_020518.shtml)) [claim] | [24.1%](https://compoundsemiconductor.net/article/91036/Alta_Devices_enables_unmanned_aircrafts_to_fly_in_the_sun) | 0.17 before covers and glue | [$77/W](https://pv-magazine-usa.com/2021/11/15/costs-for-all-types-of-pv-systems-continue-to-fall-nrel-benchmark-report-says) modeled cost, 2021 | Best in flight. Alta's [equipment was auctioned in 2020](https://pv-magazine-usa.com/2020/11/11/equipment-auction-sounds-the-final-note-for-hanergy-owned-alta-devices-high-efficiency-pv-pioneer); a new source is needed |
| **Perovskite-silicon tandem** ([Trinasolar](https://www.trinasolar.com/en-glb/newsroom202601261109/), January 2026) [claim, TÜV-certified power] | 865 W from 3.1 m²: 28% [calc] | Not stated | Not found | Not a flexible aircraft product. **Wait** |

**For a glued-on aircraft panel I plan on 17% and 3.0 kg/m² installed** (range 2.5-3.5): 2.2 panel, 0.3 adhesive, 0.5 for edge ramps, wiring, controllers and breakers [est]. At retail prices the cells for 34 m² would cost roughly $60,000 before any certification work [est]; at $77/W, gallium arsenide would be roughly $600,000 [calc].

**How they cope:**
- **Lifetime.** A boat-magazine tester says bargain semi-flexible panels can [last 10 years, or fail within two if badly installed](https://www.practical-sailor.com/marine-electronics/solar-panel-self-destruction), and that hidden cracks from bending are the main cause. Panels on a racing solar catamaran [lost 12-13% of power](https://proceedings.ises.org/conference/swc2025/papers/swc2025-0249-Moreira.pdf) through transport and use. Plan for replacement every 5-8 years [est].
- **Tandem life.** The first year-long outdoor test, on the Red Sea coast, [kept over 80%](https://spectrum.ieee.org/encapsulated-perovskite-field-trial) of starting output. That was 2023, and small cells. An aircraft needs far better.
- **Heat.** The Solbian and MiaSolé sheets give a loss of 0.38% per °C. At 65 °C that is 15% less than the label [calc].
- **Hail.** Neither flexible-panel sheet I opened gives a hail rating. Treat as unknown and test.
- **Bending wings.** In one lab test, thin-film cells glued with stiff epoxy lost output at [0.23-0.62% strain; soft silicone glue showed no damage](https://infoscience.epfl.ch/record/272562). That was amorphous silicon under compression, not our case, but soft glue is the right starting point.
- **Smoothness.** A 1.6-2 mm step can upset airflow. I found no measured drag data for panels on a wing like ours. Set panels in a recess or ramp the edges, and stay behind the front spar [est].

## 4. How much energy?
**Sunlight** is from [NASA POWER](https://power.larc.nasa.gov/) through its public data service, on flat ground: 25-year averages (2001-2025) and daily records (2016-2025). PVGIS, the European alternative, was offline until 4 January, so **there is no second-source check yet**.

**Formula:** kWh/day = area x sunlight x 0.17 x performance ratio. The ratio (0.70-0.75) covers heat, salt, dirt, wiring, curvature and ageing [est].

| Parked case | Sun, kWh/m²/day | kWh per m² of panel | Small | Medium | Large |
|---|---|---|---|---|---|
| **Tropical:** Galapagos, average | 5.71 | 0.68 | **13** | **18** | **23** |
| Galapagos, 1 day in 20 is worse | 4.26 | 0.51 | 9 | 13 | 17 |
| **Mid-latitude:** St. Louis, year average | 4.17 | 0.51 | **9** | **13** | **18** |
| St. Louis, June | 6.42 | 0.76 | 14 | 20 | 26 |
| St. Louis, December | 1.81 | 0.23 | 4 | 6 | 8 |
| **Poor weather:** St. Louis, 1 day in 10 is worse | 1.26 | 0.16 | **3** | **4** | **6** |
| St. Louis, worst 7 days in ten years | 0.81 | 0.10 | 2 | 3 | 4 |
| Bergen, Norway, December | 0.14 | 0.02 | 0.3 | 0.4 | 0.6 |

Multiply by about 0.64 for the low area case and 1.6 for the high case. Peak output near noon: about 2.5, 3.5 and 4.7 kW [calc].

**In cruise.** Engine power = weight x 9.81 x speed / (lift-to-drag x propeller efficiency). I used the sizing tool's values: 160 knots, median lift-to-drag 10.7, propeller 0.82. That gives about 420, 600 and 800 kW. Panels averaging 120 W/m² by day [est] give 2.2, 3.1 and 4.1 kW: **about 0.5%**.

## 5. What has really been done
| Example | Facts | Lesson for us |
|---|---|---|
| **Solar Impulse 2** | [269.5 m², 66 kW peak, about 2.3 t](https://en.wikipedia.org/wiki/Solar_Impulse). Made [11,000 kWh over 17 flights and 43,041 km](https://www.militaryaerospace.com/commercial-aerospace/article/14229016/solar-impulse-2-powered-by-kokam-nmc-batteries-in-historic-first-flight-around-the-world-by-zero-fuel-solar-airplane) [claim] | Solar flight needs 8 times our panel area at a quarter of our weight, at about [70 km/h](https://library.e.abb.com/public/afef2cae8399451a8d0dd0c483e628ef/16-19%202m514_EN_72dpi.pdf) |
| Same aircraft, later | Batteries [damaged by heat in 2015](https://www.pv-magazine.com/2015/07/13/solar-impulse-grounded-following-irreversible-battery-damage_100020176). Rebuilt as an uncrewed craft, it [crashed on 4 May 2026 after losing electrical power](https://www.air-journal.fr/en/2026-05-25-solar-impulse-2-crash-in-the-gulf-of-mexico-the-end-of-a-symbol-of-solar-aviation-5283224.html); cause still under investigation | Never let essential systems depend on solar |
| **Certified gliders** | [Schleicher's 2002 bulletin](https://www.alexander-schleicher.de/wp-content/uploads/2015/04/2002_TM01_D.pdf) glues Strobl panels to the fuselage of about 20 types, only to help the battery. Two panels weigh 0.34 kg | **The best precedent.** It treats this as a major change, and requires reinforcement or heat-curing because the skin under the cells gets hotter |
| **Navy Hybrid Tiger drone** | Solar by day, hydrogen by night: [24-hour flight in sub-zero weather](https://flightglobal.com/military-uavs/tactical-drone-powered-by-solar-panels-and-hydrogen-fuel-cell-flies-24h/143358.article) | The solar-hydrogen pairing works at drone scale |
| **Flying Fish seaplane drone** | A [7 ft uncrewed seaplane](https://www.sciencedaily.com/releases/2007/12/071205190838.htm), first flown without panels; a solar version followed [N] | Closest solar seaplane found. I could not open its energy results |
| **Solar airship (Sceye)** | [Over 12 days aloft in 2026](https://aerospaceglobalnews.com/news/sceye-haps-se2-record-flight/) | Works because gas, not power, holds it up |
| **PlanetSolar boat** | [537 m², 93 kW peak, 85 t](https://en.wikipedia.org/wiki/T%C3%BBranor_PlanetSolar), up to 10 knots | Boats need little power; aircraft need a lot |
| **Energy Observer boat** | [130 m², 21 kW peak](https://en.wikipedia.org/wiki/Energy_Observer), plus wind and hydrogen made aboard from seawater | Seawater-to-hydrogen aboard is real, on a full-size ship |
| **Airliner proposal** | [1-2 kW from 5-10 m² on the wings](https://www.flightglobal.com/systems-interiors/2007/05/thin-film-solar-cells-could-power-aircraft-systems/) for cabin electronics, 2007 [claim] | Still only a proposal |

**I found no certified transport or commercial aircraft with a solar wing, and no crewed solar seaplane.** Absence from my search is not proof.

## 6. Does it pay for its weight?
Fuel use of 0.353 kg per kWh of shaft power is the sizing tool's turboprop value. All below are [calc].

**In flight, it does not:**
- Carrying 1 kg in cruise takes 9.81 x 82.3 / (10.7 x 0.82) = **92 W** of engine power.
- At 3.0 kg/m², a panel costs 277 W/m² to carry. It returns about 120 W, worth about 170 W of engine power through a 70%-efficient generator.
- Break-even installed weight is about **1.9 kg/m²**. At a guessed 0.6 kg/m² installed, gallium arsenide would cost only 55 W and win clearly.
- Glued-on silicon burns about 0.10 kg of fuel per m² per flight hour with no credit for its output, day or night.

**Parked, it pays quickly.** I assume a small generator yields 2.4 kWh per kg of fuel and weighs about 21 kg [est].

| | 8 m² fit | Full 34 m² fit (large) |
|---|---|---|
| Weight | 24 kg | 103 kg |
| Tropical output | 5.4 kWh/day | 23 kWh/day |
| Generator fuel avoided, if all is used | 2.3 kg/day | 9.7 kg/day |
| **Days parked to beat a generator plus its fuel** | **about 1.5** | **about 8.5** |
| Same weight as an aircraft battery at 176 Wh/kg | 4.2 kWh: **under 1 day** | 18 kWh: **under 1 day** |
| Fuel to carry it | 0.8 kg per flight hour | 3.3 kg per flight hour |

One used day parked in the tropics repays about **3 flight hours** of carrying; a December day in St. Louis repays about 1. So solar suits an aircraft that sits at remote places for days, not one that flies daily. The full fit pays only if something uses 23 kWh a day.

## 7. More area: fold-out and floating kits
| Product or idea | Power | Weight | Stowed | W/kg [calc] |
|---|---|---|---|---|
| [PowerFilm folding panel](https://www.powerfilmsolar.com/products/foldable-solar-panels/220-watt-foldable-solar-panel-30v) [claim] | 220 W | 6.4 kg | 80 x 45 x 6 cm | 34. Must be dried before folding |
| [P3 rollable, CIGS](https://modernoutpost.com/product/p3-ez-out-200w-rollable-solar-kit) [claim] | 200 W | 3.2 kg | 13 cm x 98 cm roll | 63 |
| [FLINraft+ inflatable floating raft](https://www.yacht.de/en/equipment/electronics/power-supply-flinraft-inflatable-solar-system-for-yachts-with-up-to-780-watts/) [claim] | 600 W (780 with reflected light) | 23.5 kg | 120 x 60 x 30 cm | 26. EUR 3,750. Inflates to 1.7 x 2.3 m |
| MiaSolé panel used as a roll-out sheet (section 3) | 540 W | 5.6 kg | 1.3 m wide; safe roll size not stated | 96, before cables |
| Wing cover with cells sewn in | about 1 kW over 30 m² | about 30 kg | about 0.1 m³ | [est]. No aircraft product found |

**Suggested kits [est].** Tropical output uses 0.75 x 5.71 h.

| Kit | Contents | Weight | Volume | Tropical kWh/day |
|---|---|---|---|---|
| Shore, 2 kW | 10 P3-type rolls plus 10 kg of cable and stakes | about 42 kg | about 0.2 m³ | about 8.5 |
| Floating, 1.2 kW | 2 FLINraft-type rafts, tethered astern | 47 kg | 0.43 m³ | about 5 |

Kits stay home when not needed, can be pointed at the sun, need no aircraft approval beyond safe stowage and a charging socket, and are easy to replace. Weak points: wind, waves, theft, and fouling propellers. Bring rafts in above a light breeze until tested. I found no wave or wind limit for them.

## 8. What should it power?
Ranked by value per kWh. Daily use is [est] unless linked.

| Rank | Load | kWh/day | Note |
|---|---|---|---|
| 1 | **Bilge pumps and leak alarm** | 0.1 normal; 2.3 nonstop | A [2,000 gal/hour pump draws 4 A at 24 V](https://cwrdistribution.com/product/45674/rule-2000-g-p-h-non-automatic-bilge-pump-24v): 96 W. Can save the aircraft |
| 2 | **Battery trickle, anchor light, monitoring** | 0.3-0.5 | Guarantees an engine start |
| 3 | **Communications** | 0.5 | [Starlink Mini 2 averages 19 W](https://starlink.com/public-files/specification_sheet_mini2.pdf) [claim]. Add radio |
| 4 | **Medicine refrigeration** | 0.5-1.2 | One WHO-listed [solar vaccine fridge](https://extranet.who.int/prequal/sites/default/files/immunization_devices/pdf/e003/E003-059e.pdf) lists 0.52 while cooling down at 43 °C, but ships at 194 kg. Aircraft use needs a lighter unit |
| 5 | **Drinking water from the sea** | 1 per 100 litres | Tests of 12-volt units found [35-48 Wh per gallon](https://www.practical-sailor.com/marine-electronics/test-of-six-12-volt-watermakers/): 9-13 Wh per litre [calc]. The test dates from 2000 |
| 6 | Cabin fans, lights, laptops | 0.6-1.5 | Fans also protect the structure from heat |
| 7 | Refilling a takeoff-boost battery | 37 per use | `2-batteries-and-electric.md` proposes 400 kW for 5 minutes. The large full fit refills it in about 1.7 tropical days, or 5 December days |
| 8 | Hydrogen | see below | Last |

Loads 1-6 total about **3-5 kWh/day**, which 8 m² covers in the tropics. In winter, use a kit or generator.

**Why hydrogen comes last.** Splitting water takes [55 kWh/kg in DOE's status figure](https://www.energy.gov/eere/fuelcells/technical-targets-proton-exchange-membrane-electrolysis), and a small remote plant [measured 69.6](https://wa.gov.au/system/files/2024-06/denham_hydrogen_demonstration_project.pdf). Using 70, the large fit's 23 kWh makes **0.33 kg/day** (small 0.18, medium 0.25; at 55, up to 0.42). One hour of large-aircraft cruise needs about 53 kg at 45% efficiency [est]: **about 160 days of sun**. A battery returns about 90% of the same solar energy; hydrogen returns about a quarter. The desalination itself is a trivial cost. Making hydrogen from seawater is sound ashore with a large solar field, not from the aircraft's skin.

## 9. Rules, problems and solutions
**No rule found forbids bonded panels, and none is written for them.** They must pass the ordinary rules. Expect early talks with the FAA. Special conditions are possible if voltage is high.

| Problem | What the rules say | Solution |
|---|---|---|
| **Lightning** punches through cells or follows the wires inside | Must prevent [catastrophic effects](https://www.law.cornell.edu/cfr/text/14/23.2335). FAA composite guidance says [damage to lightning protection must be detected and repaired](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC20-107B.pdf) | Keep the metal mesh; bond panel frames to it; surge arrestors where wires enter; no panels at wing tips or nose; strike-test samples |
| **Fuel tanks under the wing panels** | Prevent [ignition by direct or swept strikes](https://www.law.cornell.edu/cfr/text/14/23.2430). FAA warns that strikes can [heat tank skins and weaken glued joints](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-53C.pdf) | **Start on the hull roof and dry wing bays.** No wire holes through tank skins |
| **Hot, dark skin** weakens composite | Count [heat effects in design strength](https://www.law.cornell.edu/cfr/text/14/23.2260); FAA composite guidance expects limits on paint colours that heat the structure | Heat-resistant resin; test at 90-100 °C [est]; reflective back sheet; white elsewhere |
| **Panels hide cracks and corrosion** | Need [inspections that catch damage](https://www.law.cornell.edu/cfr/text/14/23.2240) | Small removable tiles; keep off joints and fasteners; ultrasonic or tap checks |
| **A panel peels off** into a propeller or tail | General structure and [flutter after failures](https://www.law.cornell.edu/cfr/text/14/23.2245) | Glue plus mechanical edge strip; nothing ahead of propellers; small tiles |
| **Added weight on moving surfaces** | FAA guidance warns that even paint layers matter to flutter | No panels on ailerons, flaps, elevators or rudders |
| **Wing bending cracks cells** | Durability rule above | Soft silicone glue, narrow tiles laid along the span, slack wire loops, flex-test to life |
| **Panels cannot be switched off in daylight** | One failure must not [cut essential power](https://www.law.cornell.edu/cfr/text/14/23.2525) | Cut-off at each tile, crew master switch, covers for maintenance. Solar never counts as an essential source |
| **High-voltage DC:** shock and arcs that do not self-extinguish | Recent [FAA conditions for a hydrogen-electric engine](https://www.govinfo.gov/content/pkg/FR-2026-03-18/html/2026-05281.htm) demand arc-fault protection | Keep each string under 60 V [est] and charge the 28 V system. No high voltage outside the skin |
| **Battery overcharge or fire** | Keep [cell temperatures safe during any likely charging](https://www.law.cornell.edu/cfr/text/14/25.1353) (large-aircraft rule, good practice for us) | Charge controller with temperature cut-off, approved with the battery |
| **Salt, spray, bird mess, slippery surface** | [Suitable, durable materials](https://www.law.cornell.edu/cfr/text/14/23.2260) | Sealed connectors, fresh-water rinse (the watermaker supplies it), non-slip walkways between tiles |
| **Shade from wing, engines, tail** | None | One small controller per tile group, so shade on one does not drag down the rest |

## 10. Verdicts
| Use | Verdict | Why |
|---|---|---|
| Bilge pumps, alarms, battery trickle, communications | **Worthwhile** | Tiny loads, high value, works unattended for weeks |
| Medicine cooling | **Worthwhile** | Fits the humanitarian role; needs a night battery |
| Drinking water while parked | **Worthwhile** | About 100 litres per kWh |
| Fold-out shore or floating kit | **Worthwhile** | More useful power per certification dollar than wing panels |
| Cabin and avionics power in flight | **Marginal** | Loses with 3 kg/m² panels; wins below about 1.9 kg/m² |
| Refilling a takeoff-boost battery | **Marginal** | About 2 days per use in the tropics. Good only if the battery exists anyway |
| Covering the whole wing | **Marginal** | Only for long stays with a real daily use for 15-25 kWh |
| Charging a main propulsion battery | **Not worthwhile** | About 40 tropical days per cruise hour |
| Making hydrogen aboard as fuel | **Not worthwhile** | About 160 tropical days per cruise hour |
| Real-time boost to the engines | **Not worthwhile** | 0.5% of cruise power |

**What would change this:** a flexible 25%-plus panel under 1.0 kg/m² installed, sold for under about $5/W, with a proven 10-year marine life. Review yearly.

## 11. Numbers for the sizing model
| Input | Low | **Use** | High |
|---|---|---|---|
| Usable area, share of wing area (wing plus hull roof) | 0.36 | **0.56** | 0.90 |
| Fitted area for the first aircraft, m² | 4 | **8** | 12 |
| Panel efficiency | 0.15 | **0.17** | 0.19 |
| Performance ratio | 0.60 | **0.70** | 0.75 |
| Installed weight, kg/m² | 2.5 | **3.0** | 3.5 |
| Energy, kWh per m² per day: tropics / mid-latitude year / poor day | 0.51 / 0.23 / 0.02 | **0.68 / 0.51 / 0.16** | 0.76 / 0.76 / 0.23 |
| Daytime cruise output, W/m² | 90 | **120** | 150 |
| Cruise cost of carrying weight, W of engine power per kg | 70 | **92** | 133 |
| Added drag | 0% | **1% if the full wing is covered** | 3% |
| Parked essential load, kWh/day | 1 | **4** | 8 |
| Shore kit, W per kg including cables | 25 | **45** | 60 |
| Hydrogen, kWh per kg made | 55 | **70** | 80 |

The carrying-cost range uses the sizing tool's best and worst lift-to-drag, 14.0 and 7.4. Drag, load and shore-kit rows are [est].

## 12. Still open
- **Second source for sunlight:** rerun PVGIS after 4 January. NASA's grid is coarse and can miss island cloud.
- **Not opened:** the Flying Fish energy paper, a 2018 study of solar for business jets, Energy Observer's production data, current gallium-arsenide prices, Solbian retail prices.
- **Not found:** measured drag of wing panels, a flexible-panel hail rating, lightning tests of bonded panels, any approval for a transport aircraft.
- **First cheap test:** glue three panel types to a painted composite sample, park it by the sea for a year, and log power, skin temperature and bond strength.
