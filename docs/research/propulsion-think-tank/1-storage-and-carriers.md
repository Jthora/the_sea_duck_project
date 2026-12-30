# Storing hydrogen on a Sea Duck: attacking the tank problem

*Research report. Last edited 2026-12-29 15:22 CST. Later corrections are in [decisions](../../decisions.md).*

Compiled 2026-12-29. Builds on [report 1, hydrogen](../future-energy/1-hydrogen.md), [report 3, fuels](../future-energy/3-hybrids-fuels-efficiency.md) and [report 7, solar hydrogen](../future-energy/7-solar-hydrogen-and-boost.md). It covers what they missed or judged narrowly.

**Labels.** [measured] test or weighed hardware. [claim] company or press. [model] someone's calculation. [target] a goal. [est] our arithmetic. [N] seen only in a search excerpt, not opened.

**Terms.** *Tank fraction* = hydrogen weight / (hydrogen + tank weight). *Vessel* = tank with insulation and mounts. *All-in* = vessel plus valves, pipes, pumps, pod and supports. *LH2* = liquid hydrogen at -253°C.

## 1. Short answer

1. **The tank blocks the 695 nm leg. By weight, it does not block 120 or 300 nm.** With 1,000 kg of cargo at 8,618 kg takeoff weight, we need an all-in fraction of about **15%** for 120 nm, **22%** for 300 nm and **40%** for 695 nm (32% with report 3's low-drag shape) [est].
2. **Good enough tanks flew decades ago.** Each Space Shuttle hydrogen tank held 42 kg in a vessel of about 100 kg: **29-30%** [measured]. Report 1 uses 16% as "today".
3. **At small size the valves weigh more than the tank.** In the only crewed LH2 airplane tank with a published breakdown, the vessel alone was 23% but the full system was 11%. That is a good target for 3D printing.
4. **Two operating ideas shrink the tank by about half:** burn hydrogen for the trip and keep *reserves* in kerosene; and fill just before takeoff, so the tank need not hold liquid for days.
5. **For 50-120 nm hops, plain compressed gas may work** if we keep kerosene reserves. That removes the liquefier, the hardest part of island supply.
6. **Methanol deserves a second look.** It is a hydrogen carrier that needs no special tank. Turbines have run on it.
7. **What still blocks us:** no crash-rated, certified aircraft tank exists at our size, and islands have no supply. Those are engineering and supply problems, not physics.

## 2. What tank fraction do we need?

**Method [est].** Takeoff weight fixed at 8,618 kg. Empty weight 5,567 kg from our [calculator](../../../tools/sizing/sea_duck_sizing.py), people 200 kg, cargo 1,000 kg. That leaves **1,851 kg for fuel and tanks together**. Turbine efficiency is the same on both fuels (23.7%, from 0.58 lb/hp/hr). Hydrogen cases carry 6% extra drag for a pod. Reserves are the calculator's: 10% extra distance, a 100 nm alternate and 45 minutes of holding.

| Leg | Kerosene, total | Hydrogen, total | Of which trip only | **All-in fraction needed** | Same, kerosene reserves | Needed with low-drag shape |
|---|---|---|---|---|---|---|
| 60 nm | 585 kg | 228 kg | 74 kg | **12%** | 5% | 10% |
| 120 nm | 699 kg | 274 kg | 117 kg | **15%** | 8% | 12% |
| 300 nm | 1,031 kg | 411 kg | 243 kg | **22%** | 17% | 18% |
| 695 nm | 1,781 kg | 731 kg | 544 kg | **40%** | 39% | 32% |

**On a 120 nm hop, 57% of the fuel is reserve that is rarely burned.** Carrying it as hydrogen means carrying a tank for it every day.

**Why kerosene reserves help.** One kilogram of hydrogen replaces 2.76 kg of kerosene, so hydrogen beats kerosene on weight only above 36% (1 / 2.76). Below that, any fuel we do not expect to burn should be kerosene.

### Cargo we could carry, using real and claimed tanks

Vessel fraction as shown, plus **150 kg fixed** for valves, pipes, pumps, pod shell and mounts [est]. Each cell is *all-hydrogen / hydrogen with kerosene reserves*, in kg of cargo.

| Vessel | Fraction | 120 nm | 300 nm | 695 nm |
|---|---|---|---|---|
| Kerosene, for comparison | n/a | 2,152 | 1,820 | 1,070 |
| Car-type gas, 350 bar | 5.4% [model] | no / 116 | no / no | no / no |
| Aerospace-type gas, 350 bar | 12% [measured at 0.5 kg only] | 418 / **1,308** | no / 244 | no / no |
| Shuttle-type LH2, metal, vacuum | 29% [measured at 42 kg] | 1,750 / 1,877 | **1,274 / 1,425** | 163 / 360 |
| Foam-insulated aluminium LH2 | 50% [est, see 3.2] | 2,153 / 2,049 | 1,879 / 1,783 | **1,239 / 1,161** |
| Ultra-thin composite LH2 | 56% [claim] | 2,212 / 2,074 | 1,967 / 1,835 | 1,396 / 1,278 |

**Read this with care.** The vessels were built for other uses, at other sizes, without our crash loads. Report 1, section 6 shows less cargo partly because it fixed takeoff weight at 7,580 kg. At 8,618 kg we have no growth margin left.

## 3. Who is closest today

| Tank | Hydrogen | Empty weight | Fraction | Status |
|---|---|---|---|---|
| **Space Shuttle fuel-cell tank** (Ball/Beech) | [42 kg](https://iopscience.iop.org/article/10.1088/1757-899X/101/1/012086/pdf) | [103 kg](https://iopscience.iop.org/article/10.1088/1757-899X/101/1/012086/pdf); NASA lists [98 kg](https://web.archive.org/web/2010id_/http://science.ksc.nasa.gov/shuttle/technology/sts-newsref/sts-eps.html) | **29-30%** [measured] | Flew with crews. 34 built. Designed for 100 missions and ±5 g. Heat leak 2.5 W, so about 1.2% lost a day [est] |
| **Boeing Phantom Eye** (Ball) | [862 kg in two tanks](https://futuristicnews.com/phantom-eye-by-boeing-drone-on-hydrogen/) [claim, weak source] | [279.5 kg each](https://iopscience.iop.org/article/10.1088/1757-899X/101/1/012086/pdf) [measured] | **about 61%** [est] | Uncrewed aircraft, nine flights, 2012-2014. Aluminium sphere with about 13 cm of foam and no vacuum. Leaks 620 W |
| **HEAVEN / HY4** (Air Liquide) | [16 kg usable](https://indico.cern.ch/event/1296489/contributions/5881464/attachments/2902099/5090000/JEUNESSE%20-%20Wed-Or8.pdf) | Vessel 54 kg; about 75 kg of valve box and other parts [est from 11%] | **11%**; vessel alone 23% [measured] | Flew with a pilot, September 2023 |
| **GTL composite** (US) | [19 kg](https://www.compositesworld.com/news/gtl-validates-lh2-composite-dewar-tanks-for-use-in-aviation) | [15 kg](https://www.compositesworld.com/news/gtl-validates-lh2-composite-dewar-tanks-for-use-in-aviation) | **56%** [claim] | Subscale tank held LH2 for 21 hours. The maker hopes to [fly on a helicopter and a drone in 2027](https://www.hysky.org/post/hydrogen-aviation-flying-hy-2026-recap) |
| **Truck tank study** (US labs) | 87 kg | | [22.8% total, 19.6% usable](https://www.osti.gov/pages/servlets/purl/1985749) [model] | Not built |
| **Regional aircraft study** | about 316 kg [est] | [319 kg](https://www.mdpi.com/2226-4310/13/9/850) | 45-47% [model] | Not built |

**Nobody has all of it:** right size, light, crash-rated and approved. Ball's Shuttle tank is closest on proven crewed use. GTL is closest on weight, but its figures are its own.

### 3.1 The valve box problem
HEAVEN's engineers say the [valve box "will not be much bigger"](https://indico.cern.ch/event/1296489/contributions/5881464/attachments/2902099/5090000/JEUNESSE%20-%20Wed-Or8.pdf) on larger tanks. So size alone fixes much of the problem [est]:

- GTL's 19 kg tank with HEAVEN-weight fittings: 19 / (34 + 75) = **17%**, not 56%.
- A 411 kg load in Shuttle-quality vessels with our 150 kg allowance: 411 / (1,417 + 150) = **26%**. That passes at 300 nm.

**Fix:** one printed manifold that combines valves, pressure relief, heat exchanger and pipe joints. Fewer joints also means fewer leaks. We found no published example made for flight.

### 3.2 Fill and fly: why the tank can be simpler
Airliner projects ask for 24 hours without venting. That forces a vacuum jacket. A short-hop aircraft with fuel at the dock can fill minutes before takeoff.

| Foam tank, scaled from Phantom Eye's heat leak [est] | 117 kg | 411 kg |
|---|---|---|
| Boil-off | 2.2 kg/h | 4.9 kg/h |
| Engines burn in cruise | 102 kg/h | 102 kg/h |
| Lost if left for a day | 45% | 28% |

- In cruise the engines burn 20-45 times more than boils off. A small fuel cell could use the vapour for aircraft power.
- **Counter-evidence:** a [NASA study](https://indico.cern.ch/event/1168385/contributions/5355864/attachments/2684109/4656609/CEC_AircraftINS_Pres_rev6.pdf) simulated a foam tank that vented through the whole flight. With 2.5 cm of insulation, vacuum tanks cut fuel use by at least 10% [model]. We need thick foam (10-13 cm) or a light vacuum shell.
- **Our 50% is an estimate,** set below Phantom Eye's 61% to allow for smaller size, a longer shape and stronger mounts.
- **Salt water:** foam soaks up moisture and cracks. Air can also freeze or liquefy on bare cold metal, which can concentrate oxygen. The foam needs a sealed outer skin with dry gas behind it.
- **Bad fit:** any mission that moors overnight with fuel aboard. Those need the vacuum tank, or fuel drained ashore.

## 4. All options compared

*Shaft energy* is what reaches the propeller per kilogram of the all-in system, for the 300 nm mission with reserves (2,920 kWh) [est]. Kerosene scores 2.75.

| Option | Shaft kWh/kg | Volume, 300 nm | Balance and salt water | Island supply | Main safety issue | Maturity | Verdict |
|---|---|---|---|---|---|---|---|
| **LH2, metal vacuum tank** | **1.9** | 8-10 m³ | Pod over wing: good. Sealed metal shell suits salt | Needs a liquefier or a ship | Fire, frostbite, lost vacuum | Flown (space) | **Pursue** |
| **LH2, foam, fill and fly** | **3.0** | 9-11 m³ | Same; foam needs a sealed skin | Must fill at departure | Venting if delayed | Flown (uncrewed) | **Test cheaply** |
| **LH2, thin composite** | **3.3** | about 10 m³ | Light, so less balance shift. Impact damage may be hidden | Same as LH2 | Leaks into the vacuum gap | Ground-tested | **Test cheaply** |
| Subcooled LH2 (pumped in at higher pressure) | About as LH2; [ranked just below it](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/review23/st001_ahluwalia_2023_p-pdf.pdf) | Slightly less | Same | Fast truck-style filling | As LH2 | On the road in [trucks, two 44 kg tanks](https://spectrum.ieee.org/hydrogen-truck) | Use the filling method |
| Cryo-compressed | Below LH2 [model] | Smallest: [32-45 g/L system](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/review23/st001_ahluwalia_2023_p-pdf.pdf) | Heavy | Can fill from cold gas | High pressure and cold together | Ground demo | Watch |
| Slush (part frozen) | About as LH2 | [16% denser](https://ntrs.nasa.gov/api/citations/19950017766/downloads/19950017766.pdf) [measured] | Same | Harder than LH2 | Air leaking in | Ground, 1990s | Drop |
| **Gas, 350 bar, with kerosene reserves** | 0.8 all-gas, but fine for hops | 6 m³ for 120 nm | Many small cylinders; easy to place | **Easiest: no liquefier** | Burst, jet fire | Flown (small) | **Pursue for hops** |
| **Methanol, burned directly** | **1.25** | 2.8 m³ | Normal tanks. Mixes with water | Ship it like diesel | Toxic; hard-to-see flame; corrosive | Turbines tested | **Test cheaply** |
| Methanol, reformed, fuel cell | Under 1 [est] | About 2 m³ | Heavy equipment | Same | Hot reactor, carbon monoxide | A [6 x 6.7 kW aircraft](https://en.wikipedia.org/wiki/Lange_Aviation) was built around it; no flight confirmed | Watch |
| Ammonia, cracked | 1.0 | 3.5 m³ plus reactor | Pressure tank | Shipped worldwide | **Toxic cloud over a harbour; kills fish** | Small drone [claim] | Drop on board |
| Liquid organic carrier | Under 0.4 | 7+ m³, spent oil stays aboard | Heavy both ways | Ships like diesel | Hot oil | kW-scale lab | Drop on board; watch ashore |
| Borohydride | About 1 with fuel cell | Small | Gets heavier in flight; caustic | Recycling plant needed | Caustic; reacts with water | Small drones | Drop |
| Magnesium hydride paste | About 1; [1.6 before motor and hardware](https://www.ifam.fraunhofer.de/content/dam/ifam/en/documents/dd/h2/powerpaste_for_aviation_energy_supplies_fraunhofer_ifam_dresden.pdf) [claim] | Small | Gets heavier in flight | Cartridges by boat | Releases gas when wet | 300 W drone unit | Radios and emergency power only |
| Aluminium and water | About 0.6 | Small | Gets heavier; needs water | **Excellent ashore** | Heat, hydrogen if wet | Bench | **Test ashore** |

### Why the chemical carriers fail in the air but not ashore
- **Liquid organic carrier.** Holds [6.2% hydrogen, 6.0% usable](https://en.wikipedia.org/wiki/Liquid_organic_hydrogen_carriers). A 120 nm flight would need about 4,600 kg. A lab reactor released [about 0.5 kW per litre](https://cris.fau.de/publications/309901260) [measured]; cruise needs 3,400 kW of hydrogen, so about **6,700 litres of reactor** [est]. Turbine exhaust could supply the heat. Reactor size is what kills it.
- **Magnesium and aluminium.** Both react with water and give off heat. Standard reaction energies show about 140 kJ (magnesium) and 280 kJ (aluminium) of heat per 242 kJ of hydrogen [est]. At 800 kW of propeller power that is megawatts to throw away. The solid waste also stays aboard and weighs more than the fuel.
- **Aluminium ashore is different.** About 9 kg of metal gives 1 kg of hydrogen, with water added on site. It ships as ordinary pallets and keeps for years. MIT reports [1.45 kg of CO2 and about $9 per kg of hydrogen](https://news.mit.edu/2025/study-shows-making-hydrogen-soda-cans-seawater-scalable-sustainable-0603) with recycled metal and seawater [model]. One 117 kg gas hop would use about one tonne of aluminium.

### Methanol: dismissed too fast
Report 3, section 3 gave it a 2% chance and a "poor" fit because it doubles fuel weight. But so does every hydrogen tank below 18%.

- Three Siemens Energy aircraft-derived turbines ran on methanol. They [started, stopped and changed load without faults, with about 80% less nitrogen oxide](https://www.e3s-conferences.org/articles/e3sconf/pdf/2025/63/e3sconf_igtc2025_01008.pdf) [measured, maker's own test]. One gained [4% in efficiency](https://www.netzerotc.com/wp-content/uploads/2023/09/1130-REP-047-R1-SGT-A20-Bio-methanol-demonstration-test-summary-report.pdf) [claim]. One used a 3D-printed fuel injector.
- Our cargo [est]: 1,261 kg at 120 nm and 515 kg at 300 nm. With kerosene reserves, 1,002 kg at 300 nm. With the low-drag shape alone, 949 kg. At 695 nm it does not work.
- **It still emits CO2.** It is climate-neutral only if made from captured carbon and clean hydrogen. It suits "no fossil fuel", not "no carbon in the exhaust".

## 5. Where the tanks go on a flying boat

A 300 nm load in Shuttle-type tanks weighs about 1,570 kg all-in. Position matters more than report 1 showed [est]:

| Place | Effect on balance | Verdict |
|---|---|---|
| **Pod over the wing centre** | Almost none fore and aft; burning 411 kg moves balance under 1% of wing chord per 0.5 m of offset. Raises the centre of gravity about 25 cm | **Main tank** |
| Hull bay behind the cargo | Moves balance aft by about 0.5 m, or 19% of chord. Too much | Drop for LH2 |
| Tail booms | 2.3 m³ in total holds only about 45 kg as gas | **Use as sealed floats, not tanks** |
| Cargo-bay module | Near the balance point. Takes cargo volume; needs a sealed, vented wall from people | Ferry flights and test aircraft |
| Two pods beside the nacelles | Neutral; short pipes; easy to lift off | Best layout for swapping |
| Shaped (conformal) tanks | Flat sides need more structure at pressure. [EU work](https://cordis.europa.eu/project/id/101101404/reporting) aims at this; no weight result found | Watch |
| Tank carrying airframe loads | A frozen tank shrinks while the airframe does not. [H2ELIOS](https://cordis.europa.eu/project/id/101102003/reporting) is studying it for fuselages | Watch; let the *outer* shell carry the pod's own loads first |

### Can the tank help us float?
**Yes, in a capsize or flooding. Not for normal floating.**
- US rules require buoyancy [80% above maximum weight, and staying afloat without capsizing after likely flooding](https://www.law.cornell.edu/cfr/text/14/23.2310). At 8,618 kg that is 15.5 m³ of sealed volume.
- A 10 m³ pod pushes up with about 10 tonnes if submerged. High on the aircraft, it would resist rolling fully upside down, like a lifeboat's cabin.
- **A useful coincidence:** a vacuum shell must already resist one atmosphere of outside pressure. That equals about 10 m of water.
- **Booms do the everyday work.** One boom half under water gives about 0.6 tonnes of lift, 3.5 m from the centreline. That is roughly 20 kN·m of righting effort, far more than the few kN·m the high pod takes away at 10° of heel.
- **Limit:** cold water on a cracked shell means fast venting. The vent must stay above water at any angle.

### Swappable pods
- Swapping removes the filling time and the need for skilled LH2 handling on each island. A failed tank is replaced in one lift.
- **Weight per lift:** a 60 kg half-load weighs about 280 kg in Shuttle-type tanks, or about 560 kg as gas [est]. A dockside crane can handle either.
- Universal Hydrogen's swappable module is the precedent; the company closed (report 1, section 5). Its logistics idea was not disproved.
- **Main risk:** connections in salt air. Use dry-break couplings, a sealed fairing and a helium leak check at each swap.

## 6. Island supply changes the choice

| Load | Hydrogen per flight | What supplies it |
|---|---|---|
| 60 nm gas hop | 74 kg | Two days of Denham's 35 kg/day (report 1, section 7) |
| 120 nm gas hop | 117 kg | 3.3 days of the same plant |
| 300 nm LH2 | 411 kg | About 14% of one ferry fill, below |

- **Report 7 sized a base for one 400 kg flight a week.** The same 400 kg gives **three 120 nm gas hops**, without the liquefier.
- **Ships already handle LH2.** The Norwegian ferry *MF Hydra* has taken on [about three tonnes an hour, roughly 100 times](https://www.rivieramm.com/news-content-hub/news-content-hub/shipping-demand-outpaces-supply-of-liquid-hydrogen-fuel-90791) [claim]. A flying boat can go to such a ship or pier. A land plane cannot.
- **A natural first route.** Bodø to Lofoten is about 50 nm over water [est]. Hydrogen ferries and a plant in Bodø are [due in 2027, after long delays](https://www.bairdmaritime.com/passenger/ferry/torghatten-nord-hydrogen-ferries-delayed).
- **Small liquefiers are improving.** A 2024 design study shows [45 kWh/kg at 8.4 kg a day](https://indico.cern.ch/event/1296489/contributions/5881517/attachments/2901563/5088457/WedOr11_4pm_ID390_Derking%20-%20Hydrogen%20Liquefier.pdf) [model], against 80-155 in report 7. It is still about four times worse than industrial plants.

## 7. What 3D printing and AI really change

- **A printed LH2 tank has flown.** Washington State University's polymer tank powered a small Insitu drone in 2022, filled from a [liquefier and fuelling station in one small container](https://news.wsu.edu/?p=227607). Reports 1 and 7 missed this. No weight was published.
- **Printed metal ends, wound thin-ply body, no liner.** A Swedish 58-litre vessel passed [20 cold cycles at 4 bar without leaks and burst near 30 bar](https://research.chalmers.se/publication/540516/file/540516_Fulltext.pdf) [measured, liquid nitrogen, not hydrogen]. This suits many small printers: print the ends, wind the middle.
- **Best use of printing: the valve box,** not the tank wall. It is small, complex, heavy today and sold in low volume.
- **Best use of AI:** choosing which tank shapes to build, and spotting early leaks from sensor data. It cannot replace cold-cycle, drop and fire tests.
- **For the owner's forecast:** a jump in 2027-2032 needs no new physics. It needs one weighed, independently tested 100-400 kg tank. **Against it:** the claim of light tanks has been made since at least 2023 without a published full-size weighing.

## 8. Problems, solutions and cheap tests

| Problem | Solution | Test that settles it |
|---|---|---|
| Nobody has weighed a light tank at our size | Print and wind a 50-litre tank; buy no large tank yet | Weigh it. Cycle it 100 times in liquid nitrogen, then have a qualified lab repeat with LH2. **Kill if it leaks or the vessel is under 25% when scaled** |
| Valve box too heavy | One printed manifold | Print it, leak-test it with helium at -196°C, weigh against bought parts. **Kill if it saves under 40%** |
| Foam soaks up salt water | Sealed skin, dry gas purge | Foam panel on a liquid-nitrogen plate, salt spray, 50 cycles. **Kill if heat leak doubles** |
| Two fuels in one engine | Separate injectors in one combustor, or one engine per fuel on a test aircraft | Start with a burner rig: switch fuels 100 times without flame-out |
| High pod makes the hull tippy | Boom floats; lower pod | Weighted 1/10 model in a pool: heel, flood one compartment, capsize |
| Hard water landing | Crash-rated mounts, breakaway valves, tank clear of cabin | Drop a water-filled dummy pod on its mounts at the design crash load |
| Lost vacuum on the water | Large relief paths, several smaller vessels, high vent | Break the vacuum on a small liquid-nitrogen tank and measure the vent rate |
| Large light gas cylinders unproven | Ask makers for approved cylinder data | Two real quotes with weights. **Kill gas hops if the vessel is under 9%** |
| Methanol attacks seals and metals | Compatible seals, coated tanks | Soak engine fuel-system parts, then run a small turbine for 50 hours |

**First three to do:** the pool model, the cylinder quotes and the printed manifold. None needs hydrogen.

## 9. Corrections suggested to earlier reports

| Where | Now says | Should say |
|---|---|---|
| Report 1, sections 3 and 6 | Liquid tank fraction today: 16% | 29% vessel [measured, 42 kg], plus a fixed weight for fittings. Add HEAVEN's 11% complete system at 16 kg |
| Report 1, section 1 | "A tank, not an engine, is what stops us" | True at 695 nm. At 300 nm and below, approval, crash safety and supply stop us |
| Report 1, section 9 | Hull bay behind cargo is second choice for liquid | Not workable without ballast: about 19% of chord |
| Report 1, section 10 | Printed tanks: early, no cold test | Add the 2022 printed-tank flight and the Swedish cold cycles |
| Report 3, section 3 | Methanol: 2%, poor fit | Re-rate for legs up to 300 nm |
| Report 7, section 9 | Base sized for one 400 kg flight | Add three 120 nm gas hops as an option |
| Report 4, forecast | Odds given only for 300 and 695 nm | Add 50-120 nm, where the bar is far lower |

## 10. Combinations worth exploring

1. **Gas pods + kerosene reserves + 50-120 nm hops.** The lowest-risk hydrogen Sea Duck.
2. **Foam LH2 tank + boil-off fuel cell + cold fuel to cool motors.** Waste vapour runs the aircraft systems.
3. **Low-drag twin-boom hull + 50% tank.** Together they reach 695 nm with about 1,500 kg of cargo [est]. Neither is proven.
4. **LH2 ferry pier + swappable pods.** Use fuel someone else already delivers.
5. **Aluminium pallets + gas pods.** Emergency hydrogen on an island with no power plant.
6. **One dual-fuel engine family:** methanol first, hydrogen later, kerosene always as backup. A 2026 study of a 40-seat aircraft also found that [hydrogen for typical trips with kerosene reserves](https://assets-eu.researchsquare.com/files/rs-9823955/v1_covered_1627a805-eb55-4d5d-a447-f88da0f55c55.pdf) carried the most payload with today's tank technology [model, not yet peer reviewed]. It lists in-flight fuel switching as an open risk.

## 11. Not verified

- **Phantom Eye's hydrogen load.** It comes from one minor news site, so 61% is only as good as that figure. Tank weights are from the tank maker.
- **GTL's weights.** No independent weighing found. It is unclear whether valves and pressure relief are included.
- **Scaling.** Shuttle tanks were 42 kg spheres. We assume the same fraction in larger or longer tanks. Aircraft crash loads could add weight.
- **12% gas cylinders** rest on a [0.5 kg tank with a reduced safety factor](https://www.energy.gov/sites/prod/files/2016/05/f32/fcto_webinarslides_h2_fc_small_unmanned_air_vehicles_052616.pdf). A crewed aircraft may not be allowed that factor.
- **Our own allowances:** 150 kg for fittings, 6% pod drag, 50% foam tank, equal engine efficiency on every fuel, and all balance and stability figures.
- **Borohydride, ammonia and metal-water figures** use textbook reaction data and our arithmetic, not a tested aircraft system.
- **Looked for and not found:** any hydrogen flying boat study using tanks for buoyancy; hydrogen tanks in twin booms; a tank weight for China's AEP100, Joby, Fabrum or Verne; final weights from the COCOLIH2T and H2ELIOS projects; a methanol-fuelled turboprop flight; an ammonia aircraft near our size; water-impact tests of LH2 tanks; an AI-designed flight valve box.
