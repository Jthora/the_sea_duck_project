# AP-032: how long can the sealed hydrogen tank wait on the island?

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-30 &nbsp; **Prepared by:** AI &nbsp; **Checked by:** nobody yet

**About 20 minutes to an hour if it is simply closed, not 2.5 hours. A full tank gets about 10 to 30 minutes, not 5 hours.** Our earlier figures assumed that the hydrogen stays well mixed. In a still tank, warm hydrogen gathers at the top and drives the pressure up early.

**There is a light way out.** Let a little warm gas from the top of the tank feed one fuel cell. About 5 kg/h should hold the pressure for several hours. If the gas is drawn only once the tank nears its limit, a two-hour stop would use about 1 to 6 kg. This part has not been compared with a test.

![Tank pressure against hours on the island for a half-full tank arriving at 1.5 bar. Closed and still, it reaches the 3 bar limit in about 40 minutes. The well-mixed sum gives 2.6 hours. With 5 kg/h of gas drawn off it stays near 2 bar for five hours](results/wait.png)

## Waiting time until 3 bar

The tank holds 13.8 m³, lies on its side and takes in 1,964 W through its foam ([AP-026](../AP-026_breakthrough-sea-duck/README.md)).

| Tank | Pressure at the start | Well-mixed sum | **Closed and still: plan on** | Range | Stirred by a pump |
|---|---|---|---|---|---|
| Full, before departure (88%) | 1.2 bar | 4.9 h | **0.5 h** | 0.3 to 0.7 | 4.3 h |
| | 1.5 | 3.9 | **0.4** | 0.25 to 0.5 | 3.3 |
| | 2.0 | 2.4 | **0.2** | 0.1 to 0.25 | 1.9 |
| Half full, on the island (46%) | 1.2 bar | 3.3 h | **1.0 h** | 0.6 to 1.3 | 2.8 h |
| | 1.5 | 2.6 | **0.7** | 0.45 to 0.9 | 2.2 |
| | 2.0 | 1.65 | **0.3** | 0.2 to 0.45 | 1.3 |

The planning times are 0.75 of what the program gives, because [V-22](../../validation/V-22_sealed-hydrogen-tank/README.md) showed that real tanks reach a pressure sooner than it says.

## What changes the wait

**Drawing gas for ground power.** The gas at the top is warm, so each kilogram taken carries away more heat than boiling alone would. The surface also boils a little and cools itself.

The table counts gas drawn only after the tank reaches 3 bar, and then just enough to hold it there.

| Hydrogen used from a half-full tank arriving at 1.5 bar | 2 h | 6 h | 12 h |
|---|---|---|---|
| Still water | 2 kg | 16 kg | 62 kg |
| Still water, 30% more heat | 3 kg | 27 kg | 90 kg |
| Well mixed by waves | none | 63 kg | 165 kg |

At 5 kg/h a fuel cell gives about 90 kW. A well-mixed tank would need about 17 kg/h in the end, or about 310 kW. The dock may not want that much, so the aircraft needs a way to turn the rest into heat.

**The boat's rocking.** It can help, but we should not count on it. NASA shook a [1.75 m³ hydrogen tank](https://ntrs.nasa.gov/citations/19940030744). Close to the liquid's own rhythm the pressure collapsed, and away from it there was little effect. Our half-full tank sloshes about every 4 seconds lengthwise and 1.6 seconds sideways (est). Short waves could match the lengthwise rhythm. No data exist for a tank like ours on water.

**A stirring pump.** In NASA's [jet tests](https://ntrs.nasa.gov/citations/19940029101), on the same tank as V-22, pumping 1.8 m³/h brought an 85% full tank from 187 to 132 kPa in about 25 minutes. Half that flow failed, and the pressure kept rising. The jet must carry more cold liquid to the surface than the walls carry warm. For our tank that means about 13 m³/h through eight 22 mm nozzles, about 70 to 100 W and 15 kg (est). NASA's [spray bar](https://ntrs.nasa.gov/citations/20030106051) also held a hydrogen tank within 7 kPa, at 20 to 50 W of heat.

Stirring has a price. It spends the cold liquid early, and the gas then leaves cold. Over 12 hours a stirred tank loses more hydrogen than a still one.

## What the tank should carry

| Part | Weight (est) | Power |
|---|---|---|
| Gas line from the top of the tank with an automatic pressure valve, plus fans and a heater that use up spare electricity | 15 kg (5 to 40) | Makes 50 to 310 kW |
| Two separate vents of 100 mm, one with a burst disc | 8 kg (4 to 15) | none |
| Row of temperature sensors to show the warm layer | 1 to 2 kg | a few watts |
| Room and mountings for a stirring pump, fitted only if tests call for it | 15 kg if fitted | 70 to 100 W |

**The spare 4%.** For 821 kg of usable fuel that is 33 kg. AP-026 calls it fuel that is never used, while one of our idea cards spends it on the island. It cannot do both. An empty tank at 1.5 bar still holds 8 to 26 kg of gas. Keep the 4%, and add a separate 5 kg (2 to 11) for a planned two-hour stop.

**Effect on cargo.** The hydrogen version F2 loses about **30 kg (15 to 75)**: 23 kg of parts, and 5 kg of fuel with its share of tank. The 20 to 55 kg gain that card HF-007 expected from a closed wait should not be counted. The kerosene version K1 is unchanged.

## What the crew should do

1. **Before landing,** feed the fuel cells with gas until the tank is near 1.2 bar. Card HF-008 describes the valve. Going from 2.0 to 1.2 bar triples the closed wait, from 0.3 to 1.0 hour.
2. **On the dock,** keep one fuel cell idling, so that it is ready when the gas valve opens near 2.8 bar. Do not leave the aircraft closed and unattended.
3. **If the fuel cell cannot run,** vent high above the aircraft from 2.8 bar, with people and flames kept away. Expect 1 to 6 kg in two hours on calm water, and up to 11 if waves stir the tank.
4. **If the wait grows past about six hours,** compare the hydrogen left with the trip home. Cruise uses about 100 kg/h (est), far more than the leak, so flying ends the problem.
5. **Overnight is a different design.** It costs 55 to 180 kg of hydrogen. A vacuum-insulated tank would wait more than 60 hours in our sum, for about 130 kg more tank weight in AP-026.
6. **At the home base,** keep the full tank connected to the ground vent until the fuel cells are running.

## If the insulation is lost

Bare metal at 20 K makes air freeze onto it, which brings in heat very fast.

| Case | Heat | Gas to let out | Smallest opening |
|---|---|---|---|
| All foam gone, 38 kW/m² | 1,290 kW | 3.2 kg/s | 100 mm |
| All foam gone, 20 kW/m² (est) | 680 kW | 1.7 kg/s | 72 mm |
| A fifth of the foam gone, 38 kW/m² | 260 kW | 0.6 kg/s | 45 mm |
| Foam cracked and soaked with air, 4.5 kW/m² (est) | 150 kW | 0.4 kg/s | 34 mm |

The 38 kW/m² comes from [helium tests on bare metal](https://arxiv.org/abs/2303.15309), as quoted in a search summary. We found no hydrogen figure. The 4.5 follows from a standard's 30 kW for a 6.7 m² tank that lost its vacuum, quoted in a [British hydrogen test](https://doi.org/10.58895/hysafe.46). That test measured far less gas. The sums assume cold gas at 30 K and 3.3 bar, and a short pipe. A long pipe, liquid carried out with the gas, or a fire needs a larger opening.

## Checks

- V-22 tested the model on closed tanks. The heat balance closes within 2% here.
- The formula for the warm wall stream gives 20.2 m³/h for NASA's tank, against 20.0 in the report.
- With no layering the program repeats our old sums, 4.9 against "about 5" hours when full.

## Limits

- Our tank lies on its side and is about three times larger than the larger tank in V-22. V-22's tests near our heat flow were on spheres under 0.1 m³.
- **Drawing gas from a still tank has not been compared with a test.** The next step is to predict one from a public report.
- The 3 bar limit is an absolute pressure. At 5,400 m the air outside is thinner, so the wall would feel about 2.5 bar instead of 2. Hold a lower pressure in cruise.
- Heat through pipes and mountings, and cold gas trapped at one end of a tilted pod, are left out.
- Feeding fuel cells from a tank at 1.2 bar may need a small gas compressor. Its weight is not counted.
- We did not search for patents on the gas valve, the ground fuel cell or the stirring jets. Each needs a patent lawyer's check.

**Run it again:** about a minute.

```bash
source tools/setup/activate.sh
python analysis/AP-032_island-stop/hold.py
```
