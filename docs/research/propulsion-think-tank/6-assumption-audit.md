# Audit of our own energy research: what was assumed, copied or missed

*Research report. Last edited 2026-12-29 15:16 CST. Later corrections are in [decisions](../../decisions.md).*

Checked 2026-12-29. I read all seven [future-energy](../future-energy/) reports, [comparable-performance.md](../comparable-performance.md), [sea-duck-dimensions.md](../sea-duck-dimensions.md) and the [sizing script](../../../tools/sizing/sea_duck_sizing.py). "R1" to "R7" mean the seven reports.

**Labels.** [measured], [claim] (company or press), [model] (someone's calculation), [target], [est] (my arithmetic), [N] (seen only in a search excerpt).
**Method.** I first reproduced the old results, then changed one assumption at a time. My copy of R1's 300 nm table gives 1,661 / 1,210 / 519 kg; R1 prints 1,660 / 1,210 / 520. So differences below come from the assumptions, not from a different method.

## 1. Short answer

1. **The biggest weakness is not about hydrogen or batteries. It is empty weight.** The kerosene aircraft itself only just fits. One extra percentage point of empty weight pushes the 695 nm design over 19,000 lb. Every comparison rests on this.
2. **The reports never combined their own good ideas.** R3 found a sleeker shape. R2 found that fuel should cover the reserve. R1 used neither. Put together, plus a direct route, a liquid-hydrogen turboprop with a 25% tank carries **about 900 kg over 589 nm** [est]. R1's table shows 150 kg over 695 nm.
3. **That result is fragile.** It falls to about 500 kg if empty weight is 5 points worse, and to about 190 kg with a 16% tank. It is a reason to test, not a promise.
4. **Batteries do not get the same rescue.** Fairer reserve rules and the better shape help, but the 1,000 kg electric aircraft still reaches only about 20 nm beyond its reserve in the likely 2032 case, unless the empty weight falls a lot.
5. **The 695 nm leg is a routing choice.** Flying Guayaquil to San Cristobal first is 589 nm.
6. **Our "hydrogen-ready" provisions are too small** for the hydrogen version we recommend.

## 2. Weaknesses ranked by how much the conclusion changes

| Rank | Weakness | Effect | Helped or hurt new energy? |
|---|---|---|---|
| 1 | Empty-weight trend is weak | +1 point adds about 480 kg takeoff weight; +5 points cuts cargo by 430 kg | Too kind to everything |
| 2 | Good ideas never combined | Hydrogen cargo at long range: 150 becomes about 900 kg | Hurt hydrogen |
| 3 | Reserves carried in the heaviest way | 40% of R1's 300 nm fuel is reserve | Hurt hydrogen and batteries |
| 4 | 695 nm leg treated as fixed | 15% shorter leg cuts takeoff weight 14% | Hurt all, hydrogen most |
| 5 | Tank fraction rests on unfinished hardware | 16% to 25% is worth about 720 kg of cargo at 589 nm | Unknown both ways |
| 6 | Fuel cell sized for takeoff *and* charged full-power efficiency | Up to about 300 kg at 300 nm | Hurt fuel cells |
| 7 | Lift-to-drag 10.7 used at the wrong speed | Cruise power may be 855 kW, not 760 | Too kind to everything |
| 8 | Takeoff thrust checked at standstill, with small propellers | Margin is near zero as computed; larger propellers restore it | Hurt electric drive |
| 9 | Provisions do not match the recommended version | Pod is about half the needed weight and volume | Too kind |
| 10 | Battery wear cost never carried through | About $970 per 100 nm hop against about $190 of fuel | Too kind to batteries |
| 11 | Matching forecasts read as agreement | Four probabilities are identical in R1 and R4 | False confidence |

## 3. The findings in detail

### 3.1 Empty weight: the number under everything
The script fits 11 aircraft from the 1920s to today, including a landplane. Its typical miss is ±4.6% of takeoff weight. At 8,618 kg it predicts 64.6% empty. Our own comparison says modern amphibians are 65-75% and gives 63-70% for this size (comparable-performance, sections 1 and 4).

| Change from trend | Takeoff weight, 695 nm, 1,000 kg [est] | Cargo at 8,618 kg: 300 / 589 / 695 nm |
|---|---|---|
| Trend | 8,249 kg | 1,818 / 1,313 / 1,067 kg |
| +1 point | **8,728 kg (over the limit)** | |
| +3 points | 9,860 kg | 1,560 / 1,055 / 809 kg |
| +5 points | 11,282 kg | 1,387 / 882 / 636 kg |

- **R4's switching rule 3** asks a new energy system to carry 1,000 kg over 695 nm under 19,000 lb. Kerosene fails that same test at +1 point. The gate should compare against kerosene *in the same airframe*.
- **R2's "stretch" airframe is 50% empty.** R2 does call it a goal. It is still the only one that makes electric hops work, so R2's best case hangs on it.
- **Fix:** a parts-based weight estimate for hull, wing, booms, gear and ramp. **Cheap test:** apply it blind to the Arava, Twin Otter and Seastar. If it misses by over 3 points, no energy ranking here is safe.

### 3.2 The combined case nobody ran
All at 8,249 kg takeoff, 160 kt, 10 kt headwind, with R1's fuel ratio. Figures are cargo in kg [est]. "Shape" is R3's lift-to-drag, which I back out as 14.2, plus its extra weight.

| Step | Tank 16% | 19.6% | 25% | 35% |
|---|---|---|---|---|
| A. R1's case, 695 nm, new baseline | none | none | 154 | 883 |
| B. Fly 589 nm direct | none | none | 506 | 1,135 |
| C. Add R3's shape | none | 398 | 873 | 1,365 |
| D. Carry the reserve as kerosene | 334 | 690 | 1,032 | 1,387 |
| **E. Charge 4% pod drag and 70 kg for a second fuel system** | **186** | **554** | **908** | **1,275** |
| E with empty weight 5 points worse | none | 142 | 496 | 863 |
| E at 300 nm | 1,073 | 1,282 | 1,483 | 1,692 |
| E at 300 nm, 5 points worse | 661 | 870 | 1,071 | 1,279 |

Kerosene in the same sleek airframe carries 1,444 kg over 589 nm. So hydrogen still costs about 540 kg of cargo at a 25% tank.

- **R3 says shape changes "help equally with kerosene, hydrogen or batteries." That is wrong.** Each kilogram of hydrogen brings 3-5 kg of tank. At 589 nm, C over B adds about 210 kg of cargo on kerosene and about 370 kg on hydrogen. Shape is *part of* the hydrogen programme.
- **Step D matters most with poor tanks.** It is worth about 430 kg at 16% and only 20 kg at 35%.
- **Limits.** Step E uses 321 kg of hydrogen, about 8 m³ outside volume. A lift-to-drag of 14.2 is above every flying boat in our data (best 14.0). With half the shape gain, D at 25% falls from 1,032 to 838 kg.
- **Cheap test:** add hydrogen, dual-fuel and battery modes to the script and publish the table with error bars.

### 3.3 Reserves
- R1 puts the alternate, hold and contingency in hydrogen. At 300 nm that is 40% of the load, at 100 nm 59%.
- R2 found the answer for batteries (fuel for the reserve) but R1 never tried it.
- **The rule is softer than R2 implies.** The alternate airport is [not required](https://www.law.cornell.edu/cfr/text/14/91.167) if the destination has an instrument approach and the forecast is at least 2,000 ft ceiling and 3 miles visibility. Open-water sites usually have no such approach, so this helps airports, not lagoons. Charter rules (Part 135) were not checked.
- **R2 counts the battery reserve twice.** It leaves 20% of the pack unused *and* subtracts 30 minutes. A rarely used reserve could dip into that 20%, if the maker and regulator agree. R2 also charges the climb but gives nothing back for the descent (about 9-11 nm).
- **Supply was overstated.** R1 says a 300 nm trip takes ten days of the Denham plant's output, and R7 sizes its station at 400 kg per flight. Both include reserves that stay in the tank after a normal flight. Burned fuel is about 205 of R1's 340 kg, or six days, before boil-off.

### 3.4 Batteries, recalculated
Distance left after a 30-minute reserve, 8,618 kg, 1,000 kg cargo, 140 kt [est]. "Fairer" uses 95% depth, 90% aged capacity and descent credit. It needs the maker's approval.

| Airframe | 260 Wh/kg, R2 method / fairer | 350 Wh/kg | 500 Wh/kg |
|---|---|---|---|
| Today's trend, 64.6% empty | none / 3 nm | 6 / 30 | 43 / 74 |
| Trend plus R3 shape | none / 18 | 21 / 50 | 66 / 104 |
| 70% empty plus shape | none / none | 0 / 25 | 36 / 68 |
| 58% empty plus shape | 25 / 55 | 63 / 100 | 126 / 175 |
| R2 stretch, 50% empty | 54 / 89 | 102 / 146 | 182 / 241 |

- **R2's direction survives.** Weight, not the cell alone, decides this. Each saved kilogram of structure becomes battery.
- **R2's growth rates start from one pack.** It uses Beta's [45 kWh at 255 kg](https://spectrum.ieee.org/beta-technologies-electric-aircraft), 176 Wh/kg. Joby [claims 235](https://www.emobility-engineering.com/content/uploads/magazines/EME025/7/) in a flown aircraft. From 235, reaching 350 by 2032 needs 6.9% a year, not 12%, and 500 needs 13%, not 19%. R2's "likely" 260 is then only 1.7% a year above a flown claim. **260 may be too low; the weak point is that neither pack was independently weighed.**
- **The 4.8% a year comes from [average car packs](https://www.iea.org/reports/ultra-fast-charging-batteries).** That average also reflects which chemistry sells most, so it is a poor guide to the best aircraft pack.
- **Wear cost, from R2's own table:** 3,109 kg at 260 Wh/kg and $1,200/kWh, over 1,000 cycles, is **about $970 a flight**. The 100 nm trip replaces about 153 kg of fuel, about $190 at the 2026 price in R4. R2's high case gives about $270. Cycle life and price matter as much as Wh/kg.

### 3.5 Fuel cells were charged twice
R1 installs 0.18 kW per kg, full takeoff power, in fuel cells. It then uses 43% efficiency for the whole flight, which is the *full-power* value. A cell big enough for takeoff would cruise at about half power, where it is more efficient. The same [datasheet](https://www.intelligent-energy.com/wp-content/uploads/2025/02/FLIGHT-300.pdf) R1 cites lists 57% peak at 20-25 kW [claim]. R1's own section 12 says to size for cruise and add a battery. The table never tried it.

| Fuel cell 1.0 kW/kg, 25% tank, 300 nm, 8,249 kg | Cargo [est] |
|---|---|
| R1's method | 517 kg |
| Full size, 50% efficiency at part load | 634 kg |
| Cruise size, 45%, battery at 1 kW/kg | 554 kg |
| Cruise size, 45%, battery at 2 kW/kg | 823 kg |
| Same, with R3's shape | 1,000 kg |

- **A battery only helps if it beats the fuel cell in kW/kg.** At 1 kW/kg each there is no weight gain.
- **How good are power batteries?** EcoPulse flew a pack of [about 350 kg giving up to 350 kW](https://www.airbus.com/en/newsroom/news/2022-03-airbus-high-voltage-battery-technology-prepares-for-ecopulse-flight-test) [claim]: 1.0 kW/kg. A Formula E race pack is [284 kg behind a 350 kW motor, with 600 kW regeneration](https://en.wikipedia.org/wiki/Formula_E_Gen3): 1.2 out, 2.1 in, not built to aircraft fire rules. So R7's "1-2 kW/kg, not verified" now has a flown lower end.
- **R7's 0.4 kW/kg warning is wrong.** It divides the Velis motor's power by its pack weight. That shows what the motor asks for, not what the pack can give.
- **The turbine still wins at 300 nm** with near-term parts (1,229 kg on R1's method). R1's ranking stands; the gap is smaller.

### 3.6 Tank weight: one number, two weak sources
- R1's 16% comes from a [57 kg demonstrator](https://reports.nlr.nl/bitstreams/e383b1fc-6199-425c-bd72-a4fbf9ff1970/download). The paper calls it an estimate, says the inner tank leaked too much for hydrogen testing, and says larger tanks should do better. It is a first prototype, not "today's value". R1's 19.6% is a truck-tank model.
- **R1 missed a much lighter claim.** Gloyer-Taylor (US) described a tank of [67 kg with skirt and vacuum shell, holding over 150 kg](https://www.airframer.com/news/story/hypoint-harnesses-composite-cryotanks-to-boost-range) in 2022 [claim]. That is 69% by weight [est], before valves, mounts and crash structure. A subscale tank reportedly [held liquid hydrogen for 21 hours](https://compositesworld.com/news/gtl-validates-lh2-composite-dewar-tanks-for-use-in-aviation) [N, page refused me]. I found no independent weighing and no flight.
- **So the honest range is 16% to over 50%, all unproven.** This single number decides hydrogen. **Cheapest test:** fill one complete 50 kg-class tank with liquid nitrogen, weigh it with every valve and bracket, and measure boil-off. A qualified cryogenic laboratory must do it.

### 3.7 The 695 nm leg
The script sends the aircraft Guayaquil, Floreana (no fuel), San Cristobal: 639 + 57 nm. San Cristobal is assumed to have fuel. Going there first is **589 nm**, and Floreana becomes a short round trip. Takeoff weight falls from 8,249 to **7,105 kg** [est]. From Manta it is 537 nm, giving 6,738 kg. Baltra is 48 nm from San Cristobal, so the 100 nm alternate may also be generous. Fuel and runway status were not checked. The README calls the route an example, yet R1, R3, R4 and R7 all judge new energy by it.

### 3.8 Lift-to-drag and speed
- 10.7 is the median of five aircraft, and the middle one is a water bomber, the CL-415. It is back-calculated from published ranges, which are usually flown slowly. The script then uses it at 160 kt.
- R3 says best efficiency is near 125 kt. If 10.7 belongs there, 160 kt is nearer 9.5 [est]. Cruise power becomes about 855 kW and takeoff weight about 9,300 kg.
- Speeds also differ: R1 and R3 use 160 kt, R2 uses 140 kt. Hydrogen and batteries were never compared at the same speed.
- The script assumes 0.58 lb/hp/hr for the CL-415. Its engine family is listed at [0.47 at takeoff](https://en.wikipedia.org/wiki/Pratt_%26_Whitney_Canada_PW100). With that, its lift-to-drag would be 8.7. Kerosene results hide this error because it cancels. Electric results do not.
- **Fix:** a drag curve against speed. **Test:** match one aircraft with a published flight-manual cruise table.

### 3.9 Takeoff thrust: the propeller clue
R3 compares about 26 kN needed with 26 kN from two 750 hp engines and 32 kN from two 1,050 hp, using 2.6 m propellers. My momentum estimate gives 26 and 33 kN **at standstill**. The hump is at roughly 15 m/s, where thrust is lower. The new weight also needs 27.9 kN.

| Thrust at 15 m/s, kN [est] | 2.6 m propeller | 3.3 m | 3.9 m |
|---|---|---|---|
| Two 750 hp | 22.1 | 25.1 | 27.3 |
| Two 750 hp plus 300 kW boost | 26.2 | 29.9 | 32.6 |
| Two 1,050 hp | 28.2 | 32.1 | 35.1 |

- **R3's recommended fix has about 1% margin.** But the dimension study already recommends 10.9 ft (3.3 m) propellers, and the show's shape implies 12.8 ft (3.9 m). Going from 2.6 to 3.3 m gives about 3 kN, similar to 200 kW of boost.
- **Large, slow propellers suit electric motors and geared drives.** Standard engine gearboxes may turn them too fast. That is a real electric advantage nobody credited.
- **Hull data:** the [1949 tank test](https://ntrs.nasa.gov/api/citations/19930085938/downloads/19930085938.pdf) confirms 2.9 for twin booms, against 3.6 for a single boom. It blames small booms set high above the hull, so shape can change it. It also says the model needed more power to take off unaided.
- **Drag data:** R3's 0.0023 is for a [forebody seven times longer than wide](https://ntrs.nasa.gov/api/citations/19930092173/downloads/19930092173.pdf). The ratio-5 hulls gave 0.0028-0.0032. The Sea Duck hull is 3.3. R3's 7.6% drag saving is therefore optimistic unless the hull is slimmed.
- **Test:** tow one hull model with powered propellers of two diameters.

### 3.10 Provisions that fit nothing
| R3 provision | What the recommended version needs |
|---|---|
| Wing pod points: 400 kg, about 3 m³ | R1's 300 nm case: 1,360 kg, 8.5 m³. Best case above: about 730 kg, 4.6 m³ |
| Cooling: 25-50 kW per nacelle | Fuel cell in cruise: about 440 kW per nacelle [est] |
| Battery bays: 600 kg in total | R2's best hybrid: 3,064 kg |

At the new baseline, 120 kg of provisions raises takeoff weight to **8,907 kg, over the limit** [est]. R3 saw 8,240 kg because it started from 7,580. **Fix:** size provisions for one chosen version, about 750 kg and 5 m³ above the wing, or drop them.

## 4. Numbers copied between reports as if confirmed

| Number | Where it started | Where it looks like evidence |
|---|---|---|
| 7,580 kg | Old script run, before the Seastar correction | R1, R3, R7 |
| 1,365 kW installed | R1's assumed 0.18 kW/kg x 7,580 | R7 calls it "our calculator's typical case". The script has no engine-power output |
| 12% / 10% / 3% / under 1% | One shared judgement | R1 and R4 both print them. R4's 12% covers any fuel, R1's only hydrogen, so they should not match |
| 5.5 kg per kg | R3, at 695 nm | R7. Still right there [est], but about 3.4 at 100 nm |
| 69.6 kWh/kg | One plant, Denham | R1, R5, R6, R7. Good data, but one site |

## 5. Contradictions

| Topic | Report says | Another says | Suggested ruling |
|---|---|---|---|
| Fuel-cell efficiency | 43% (R1) | 45% (R5), 50% before the motor (R7) | Use a curve: about 43% full, 50% half power, to be measured |
| Boost need | 400 kW for 5 min, 640 kg (R2) | 300 kW for 2 min, 210-400 kg (R7) | Set it from hull tests |
| Fuel-cell weight | 0.6 today (R1) | 0.38, a car unit (R7) | Same boundary for both |
| Battery aircraft approved by 2032 | 45%, 9-19 seats, anywhere (R2) | 85%, five or more seats, US or EU (R4) | Definitions differ, but 85% clashes with R4's own "0 in 8 years" |
| Jet fuel price | EUR 640 a tonne (R3's fill cost) | Doubled in 2026 (R3, R4) | About $1.27/kg at $162 a barrel [est]. R1's 2035 price already equals this |
| Tanks in booms | Small gas tanks only (R1) | 150 kg battery bays (R3) | Compare together for balance and flutter |

**Correction to this task's brief.** It said liquid organic carriers and metal-air batteries were never mentioned. R1 section 4 has a carrier row. R2 and R3 cover lithium-air and sodium-air. R1 dismisses the carriers in one line, using Wikipedia.

## 6. Clues mentioned once and never followed

| Clue | Where | Why chase it |
|---|---|---|
| **Oversized round cowlings, 6.5 ft wide** | Dimensions, 7, item 6 | Called a drag problem. R1 says heat is the fuel cell's problem. Takeoff needs about 1.4 m² of airflow at 30 m/s; the two cowlings have 6.2 m² of front [est] |
| **Water under the hull** | Nobody | About 2 MW of heat lasts only a minute. Boiling off about 50 kg of fresh water absorbs it [est], and R6's Water Box makes that in an hour. A hull-skin cooler would need 12-25 m² and loses contact as the hull rises |
| **Swappable tanks and packs** | R1 12, R2 8 | We already have a ramp, rails and R6's module idea. Suits an uncrewed cargo version first; people must not share a space with hydrogen |
| **Worn aircraft packs as island storage** | R2 9 | Lowers the wear cost and supplies R2's 400-500 kWh ground buffer |
| **Floating or shore station** | R7 9; funding report 1 | NASA funded a Purdue [seawater-hydrogen station for drones](https://www.nasa.gov/directorates/armd/tacp/ui/usrc/usrc-awards) in 2023. Start at drone scale |
| **Twin-hull hydrogen seaplane** | Missed by R1 | Turin students [designed fuel-cell cooling for an uncrewed S.55 replica](https://www.icas.org/icas_archive/icas2024/data/papers/icas2024_0736_paper.pdf) (2024). A paper study; I found no hydrogen flight |
| **Export control on cells over 350 Wh/kg** | Funding report 7 | An open, worldwide project could lose access to the very cells it needs. Get advice early |
| **Slower cruise** | R3 table | 18% less fuel at 130 kt, never applied to hydrogen or batteries |

## 7. What still stands
- Splitting water in flight never adds net power (R7 5). Making hydrogen from the aircraft's own panels is far too slow (R5 8).
- Batteries beat hydrogen for daily stored energy (R7 3). No battery in R2 flies the long leg.
- First aircraft on certified turboprops, with new energy on uncrewed test aircraft (R1, R4). My results change *what to test next*, not this order.
- Supply, approval and money remain slow. None of my arithmetic shortens them.

## 8. What to do next, cheapest first
1. Rerun R1, R3 and R7 at 8,249 kg with the direct route. Add energy modes and error bars to the script.
2. Replace the empty-weight trend with a parts-based estimate.
3. Choose one future version (I suggest hydrogen trip, kerosene reserve, 300 nm) and size provisions for it.
4. Check propeller diameter against thrust, clearance and gearbox speed on paper, then on a towed model.
5. Get one complete tank weighed and cold-tested.
6. Rewrite R4's rule 3 as "within an agreed cargo loss against kerosene in the same airframe, on the leg it will fly".

## 9. Not verified
- My 14.2 is back-calculated from R3's weights. The 9.5 at 160 kt, part-load efficiencies, 4% pod drag, 70 kg dual-fuel weight and all cooling areas are estimates.
- One turbine burning either fuel in flight: I did not search for a certified example. One hydrogen engine beside one kerosene engine is R1's alternative, but then a single failure changes the fuel plan.
- Balance. A tank above the wing raises the centre of gravity; I did not recheck stability on water.
- No second flight of China's AEP100 turbine and no tank data for it turned up in one search. No independently weighed flight tank turned up either.
- I found no seaplane using hull water to cool a powerplant in one search. That is not proof of absence.
- The federal eCFR site and two trade pages refused access. I read the reserve rule at Cornell's copy.
- I spot-checked about a dozen sources, not every link in the seven reports.
