# AP-027: is a heat-saving turboprop worth it?

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-30 &nbsp; **Prepared by:** AI &nbsp; **Checked by:** nobody yet

A turboprop throws hot gas away. A heat exchanger called a **recuperator** can use that heat to warm the air before it is burned, which saves fuel. We expected it to be the largest single gain for the kerosene aircraft.

**It is not. Better engine parts matter more.** With today's parts, a recuperator changes cargo by between -260 and +320 kg, depending on how heavy it is. A better compressor and turbine add about 840 kg with no recuperator at all.

![Cargo against the weight of the heat exchangers. Better engine parts lift the whole line by about 800 kg, while the exchanger only pays when it is light](results/weight.png)

## Results

Ecuador to the Galápagos and back without refuelling, 17-tonne aircraft of [AP-022](../AP-022_generator-2/README.md), expected day, most likely weight. Today's engine carries 2,210 kg.

| Engine | Fuel saved | Cargo without a recuperator | Cargo with a light one, 70% heat recovery |
|---|---|---|---|
| Today's parts | | 2,210 kg | 2,452 kg |
| Turbine 220 °C hotter, more cooling air | 4% | 2,358 | 2,584 |
| Turbine 220 °C hotter, no cooling needed | 10% | 2,575 | 2,917 |
| Better shaped turbine | 8% | 2,520 | 2,641 |
| **Better compressor** | **15%** | **2,790** | 2,783 |
| Better compressor and turbine shape | 22% | **3,048** | 2,945 |
| All of these | 27% | **3,232** | 3,296 |

"Fuel saved" is for the engine without a recuperator. "Better" means what NASA's study of 1986 expected by the year 2000.

[AP-031](../AP-031_small-compressor/README.md) finds that about half of the compressor's gain is within reach by today's tests.

**That forecast has not come true.** The study's final engine, with a recuperator, was to burn 0.30 lb/hp-h. The best certified engine in our [engine list](../AP-021_engine-and-altitude/README.md) burns about 0.445 at takeoff, 40 years later. The physics allows the gain, but something has made it hard to reach in a small engine.

## The weight question

| | Both exchangers together, 70% heat recovery | Cargo, today's parts |
|---|---|---|
| Trend in [NASA CR-145112](https://ntrs.nasa.gov/citations/19770011211), 1976 | 215 kg | 2,452 kg |
| Break-even | **447 kg** | 2,210 kg |
| Scaled from the detailed design in [NASA CR-175077](https://ntrs.nasa.gov/citations/19910014891), 1986 | 575 kg | 2,076 kg |

The two sources differ by a factor of 2.7. A recuperator pays only below about **38 kg for each kg/s of air**. For our engine that is 220 kg each.

The exchanger competes with a better compressor. A recuperator needs hot exhaust and cool compressed air. A high pressure ratio gives the opposite. With every part improved, the engine without a recuperator works best at 25:1, and the one with it at 11:1. The two carry nearly the same cargo.

That is one point in the recuperator's favour. A 25:1 compressor this small has very short last blades, which are hard to make efficient. The recuperated engine reaches the same fuel use at a pressure ratio that is easier to build.

## What is the real breakthrough?

**A small compressor that wastes little.** In our sum, today's engine loses about 17% of the effort in each small step of compression, and NASA's goal was about 11%. In a small engine the gap between blade tip and wall is a larger share of the blade, and air leaks back through it.

| Way to get there | Test that would show it |
|---|---|
| Hold the tip gap constant with a case that shrinks and grows with the rotor | Compare a published tip-gap test with our loss sum |
| Replace the last short blades with one centrifugal wheel | Predict a published NASA centrifugal compressor test before reading it |
| Shape blades with free optimisation software | Rebuild a published NASA rotor test on a laptop, then improve it |
| Print blade and disc as one piece, so that nothing leaks at the joints | Compare published roughness tests, because printed surfaces are rough |

## What we suggest

1. **Keep the bought engine for the first aircraft.** Nothing here can be bought today.
2. **Put compressor efficiency at the head of our engine research.** It gives twice the gain of a light recuperator and needs no hot materials.
3. **Keep the recuperator as the second route.** Look again when somebody weighs one below 38 kg for each kg/s of air, with its casing.
4. **Hydrogen turboprops gain in the same way.** With today's parts and a middle-weight recuperator, H1 stays level: 2,683 against 2,727 kg. With better parts it carries about 3,450 kg.

## Method and checks

The engine sums are those of [V-18](../../validation/V-18_heat-saving-turboprop/README.md), which passed its sealed test. The aircraft, weather and trip are AP-022's.

- **Setting the starting point.** Compressor quality was chosen so that a 17:1 engine burns the CT7-9C's published 0.461 lb/hp-h at takeoff. The model then gives 0.278 kg/kWh in cruise, against 0.280 in AP-021 from other data.
- **Known answer.** With today's engine the trip gives 2,210 kg, the same as AP-022.
- **Two errors were found and corrected** before these results: a wrong wing area, which made the climb limit too low, and a first guess of today's engine that was 12% too efficient.

## Limits

- V-18 compared our sums with another calculation, not with a measured engine.
- The best plain engine works at 25:1, outside the range that V-18 tested.
- The cooling air of the hot turbine, the loss in small compressors and the fatter engine housings (0.06 m² for both) are estimates. No drag at all adds 73 kg, and 0.15 m² takes away 111.
- A smaller, better engine would also weigh less. That gain is not counted.
- Life, cost, starting and exhaust noise are left out. Foil exchangers have cracked from repeated heating.
- At the cautious planning weight, today's engine carries 1,075 kg and the best recuperated one about 2,090.

**Run it again:** a few seconds.

```bash
source tools/setup/activate.sh
python analysis/AP-027_heat-saving-turboprop/recup.py
```
