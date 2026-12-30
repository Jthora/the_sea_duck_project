# AP-025: when would hydrogen beat kerosene?

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI &nbsp; **Checked by:** nobody yet

[AP-026](../AP-026_breakthrough-sea-duck/README.md) designs a lighter tank and pod than this study assumes, which changes the answer.

On the trip from Ecuador to the Galápagos and back, hydrogen does not work with today's hardware. If the main targets for 2032 are all met, fuel cells carry about 1,600 kg, and a kerosene version of the same date carries about 2,400 kg. Fuel cells win only when both the tank and the fuel cells do better than those targets. The tank matters most.

![Chart of the tank and fuel cell quality needed to carry 1,000 kg, and to match kerosene](results/crossover.png)

The two lines keep every other value at its 2032 target.

## Results

All results are for the 17-tonne aircraft of [AP-022](../AP-022_generator-2/README.md), 650 nautical miles each way without refuelling. Cargo is in kg on an expected day, landing on the island's runway. The first figure uses our cautious planning weight. The second uses the most likely weight from [AP-023](../AP-023_part-by-part-weight/README.md).

| Power system | Today's hardware | 2032 targets | Breakthrough |
|---|---|---|---|
| Kerosene turboprops | **1,075 / 2,210** | **1,267 / 2,400** | 1,460 / 2,589 |
| Turboprops burning hydrogen | cannot fly it | none / 515 | 1,066 / 2,205 |
| Hydrogen turboprops with a kerosene reserve | cannot fly it | none / 540 | 933 / 2,075 |
| Fuel cells, a full set for each propeller | cannot fly it | 28 / 1,197 | 1,999 / 3,131 |
| Fuel cells shared by both propellers | cannot fly it | 452 / 1,623 | **2,258 / 3,391** |
| Shared fuel cells and a takeoff battery | cannot fly it | 441 / 1,614 | 2,260 / 3,394 |
| Shared fuel cells, superconducting motors | cannot fly it | 691 / 1,844 | 2,385 / 3,516 |

"Cannot fly it" means 3 to 6 tonnes too heavy. "None" means that it is too heavy even when empty. Strict and bad-day results are in `results/crossover.json`.

"Today" is our estimate for complete systems. "2032 targets" are goals that nobody has shown in a complete aircraft system. "Breakthrough" needs several advances at once. Each value and its kind of evidence is in [technology.json](technology.json).

## Why the tank matters so much

Kerosene burns off during the trip, so the aircraft reaches home more than 3 tonnes lighter. Hydrogen weighs little, but its tank stays. With 2032 targets, the fuel cell aircraft loads only 970 kg of hydrogen, in a tank of 1,800 kg. It then leaves the island about 1,500 kg heavier than the kerosene aircraft.

That also affects water takeoffs. The hull may lift off at up to 14,400 kg. The fuel cell aircraft leaves at about 14,240 kg, so it just fits. When it must also land on water with its cargo, it carries about 900 kg. The turboprops burning hydrogen are too heavy to use the water at all until tanks improve.

## How good each part must become

These are for shared fuel cells, the most likely weight and an expected day.

| Fuel cell system | Tank share needed for 1,000 kg | Tank share needed to match 2032 kerosene |
|---|---|---|
| 1.0 kW/kg | 45% | not possible |
| 1.5 kW/kg | 34% | 60% |
| 2.0 kW/kg | 30% | 49% |
| 3.0 kW/kg | 27% | 40% |
| 4.0 kW/kg | 25% | 38% |

*Tank share* is the hydrogen's part of the full tank's weight, with pipes, pumps, pod and supports. At our planning weight, 2.0 kW/kg needs 44% for 1,000 kg. Turboprops burning hydrogen need 39% for 1,000 kg and 57% to match kerosene.

Starting from the 2032 targets, changing one value alone gives:

| Change | Cargo, kg |
|---|---|
| Tank share from 35% to 50% | +880 |
| Tank share stays at today's 21% | -2,137 |
| Fuel cells from 2 to 3 kW/kg | +434 |
| Fuel cells stay at 1 kW/kg | -1,298 |
| Hydrogen pod with half the drag | +424 |
| Motors stay at 3.4 kW/kg | -512 |
| Motors from 8 to 12 kW/kg | +125 |
| Coolant at 160 °C, not 90 °C | +145 |
| Fuel cells 2 points more efficient | +127 |

## What this suggests

1. **Build the first aircraft around kerosene turboprops.** Keep the space above the wing clear, so that a hydrogen pod could be fitted later.
2. **Let both propellers share the fuel cells.** Two full sets need about 3,120 kW, and a shared set about 2,380 kW. That is worth about 430 kg of cargo. One fault must then never stop both propellers, so the power network needs separated halves with a safe link. Test: list every single failure and show that enough power remains to climb.
3. **Leave the takeoff battery out for now.** It gives less than 170 kg in every case tried, because the fuel cells must also be large enough to climb and cruise. It pays only when the pack gives about as many kW per kg as the fuel cells it replaces.
4. **Work on the pod's shape.** It costs nothing to study, and halving its drag is worth as much as raising the fuel cells from 2 to 3 kW/kg. Test: predict a published wing-and-pod drag measurement first, then compare.
5. **Consider hydrogen on the island.** With 2032 targets and refuelling there, fuel cells carry about 3,070 kg. Kerosene refuelled on the island carries 3,950 kg.

Smaller aircraft change the order slightly. At 10.5 tonnes, fuel cells with 2032 targets carry about 270 kg and kerosene carries none. At 12 tonnes they are level, and from 14 tonnes kerosene leads. The engine we use below 14 tonnes is larger than needed, so this may partly come from our short engine list. All sizes from 10.5 to 20 tonnes are in `results/sizes.json`.

## What would make us look again

[triggers.json](results/triggers.json) lists five developments with a threshold, the evidence needed, and what to run again. The first is a tank for 100 kg or more of hydrogen, weighed complete by someone independent, with a share of at least 30%.

## What we found about today's hardware

- No independent weight was found for a complete aircraft fuel cell system, or for a complete liquid hydrogen tank of this size.
- ZeroAvia now aims to certify its fuel cell system [in 2027, and its whole 600 kW powertrain up to two years later](https://www.flightglobal.com/aerospace/zeroavia-eyes-certification-goals-in-2027-as-it-gains-eu-innovation-fund-boost/165220.article).
- GTL claims [more than 55%](https://compositesworld.com/news/gtl-validates-lh2-composite-dewar-tanks-for-use-in-aviation) for a small test tank. A [study with 62%](https://eng.famu.fsu.edu/node/15546) is a calculation.
- H3X's published figures give [10.7 kW/kg for a 200 kW motor](https://www.emobility-engineering.com/h3x/). Its 1.5 MW motor was still in development.
- Airbus and Toshiba plan a [2 MW superconducting motor](https://www.ainonline.com/aviation-news/aerospace/2026-12-10/airbus-and-toshiba-extend-superconducting-propulsion-work). Airbus expects hydrogen airliners at the end of the 2030s.

## Method

The airframe, weather, climb rules and trip come from AP-022. For each power system the program removes the turboprops and their fuel system, then adds the new parts. The tank's weight and the pod's drag depend on the hydrogen loaded, so the sum repeats until they agree. Fuel cells become more efficient at part load and lose some power at height. Each shared design tries four fuel cell sizes and keeps the best.

**Known-answer check:** with kerosene, the program repeats AP-022 within 1 kg in all six cases.

**Estimates that matter:** pod drag from [AP-012](../AP-012_hydrogen-flotation/README.md), scaled up from 210 kg of hydrogen; 100 kg of extra wing metal, because hydrogen above the body does not ease the wing's bending as fuel in the wing does; 4% of the hydrogen lost or left as gas; radiators of 6 to 8 kg per kW and °C. A radiator at 12 costs another 196 kg.

## Limits

- No part of the hydrogen model has been compared with a real aircraft. Differences between systems are more useful than the cargo figures.
- It is a list of steady points. It cannot show warm-up, sudden power changes or heat building up.
- It does not check crash loads on the tank, balance as fuel is used, burst propeller blades near the pod, or hydrogen fire safety. Each could rule a design out.
- It compares cargo only. Cost, emissions and the supply of hydrogen are left out.
- The airframe is the same in all three columns. Better materials would help every power system.

**Run it again:** the first two commands take a few seconds each, and the thresholds about half a minute.

```bash
source tools/setup/activate.sh
python analysis/AP-025_propulsion-crossover/crossover.py --check
python analysis/AP-025_propulsion-crossover/crossover.py
python analysis/AP-025_propulsion-crossover/crossover.py --size
python analysis/AP-025_propulsion-crossover/crossover.py --thresholds
python analysis/AP-025_propulsion-crossover/report.py
```
