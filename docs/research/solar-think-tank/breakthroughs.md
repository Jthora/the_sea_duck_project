# What if solar, batteries, engines and airframes all leap forward?

*Research report. Started 2026-12-29 17:03 CST, finished 2026-12-29 17:06 CST. Later corrections are in [decisions](../../decisions.md).*

**Answer: together they would change the aircraft completely, but solar would not be the main reason.** A lighter, slicker airframe helps every version most. Engines come next for long range, and batteries for electric flight. Solar's big prize is an aircraft that can recharge itself at a remote beach.

These are what-if cases, not forecasts. We chose the values in the first table.

```bash
python3 models/energy/breakthrough.py
```

## What our earlier studies assumed

| Technology | Best case studied | What was missing |
|---|---|---|
| Solar | 25% cells at 0.8 kg/m² | Laboratory cells already reach 35.5% |
| Batteries | 350 Wh/kg packs by 2032, plus one 490 Wh/kg example | Not combined with better solar and engines |
| Engines | Mostly today's turboprops | Engine breakthroughs had little attention |
| Together | Not studied | This report fills that gap |

## The cases

| | Today | Good 2032 | Breakthroughs | Radical |
|---|---|---|---|---|
| Empty weight, kg | 7,220 | 6,240 | 5,200 | 4,500 |
| Drag area, m² | 2.1 | 1.78 | 1.5 | 1.2 |
| Wingspan, m | 22.9 | 22.9 | 22.9 | 28 |
| Battery pack, Wh/kg | 176 | 350 | 500 | 800 |
| Engine efficiency in cruise | 20% | 25% | 40% | 50% |
| Solar cells | 17%, 27 m² | 25%, 54 m² | 35%, 80 m² | 45%, 100 m² |
| Solar skin, kg/m² | 2.9 | 0.8 | 0.3 | 0.1 |

## Results with 1,000 kg of cargo

All at 8,618 kg and 115 knots.

| | Today | Good 2032 | Breakthroughs | Radical |
|---|---|---|---|---|
| Fuel-powered range, full reserves | None | 1,020 km (550 nm) | 4,530 km (2,440 nm) | 11,200 km (6,070 nm) |
| Battery range, 30-minute reserve | None | 30 km (16 nm) | 310 km (167 nm) | 1,170 km (633 nm) |
| Solar share of cruise power | 0.5% | 1.5% | 3.4% | 7.6% |
| Electric distance from one tropical day parked | 6 km | 19 km | 43 km | 96 km |

In the breakthrough case, about nine tropical days would refill an empty battery with no fuel and no charger.

## Which breakthrough matters most?

Start from "Good 2032" and give it one breakthrough at a time.

| Breakthrough | Battery range | Fuel-powered range |
|---|---|---|
| None | 30 km | 1,020 km |
| Solar | 33 km | 1,025 km |
| Battery | 90 km | No change |
| Engine | No change | 1,830 km |
| Lighter, slicker airframe | 178 km | 2,690 km |
| All four | 310 km | 4,650 km |

The gains multiply. Weight saved in the airframe becomes room for a better battery or fuel for a better engine.

## Where solar breakthroughs help

- **Weight.** Laboratory cells have reached [44 W per gram](https://www.nature.com/articles/s41560-024-01500-2) at 20.1% efficiency. At that figure, 100 m² of bare cells would weigh about half a kilogram. Wiring, weatherproofing and glue then set the weight. A light skin turns solar's small range loss into a gain.
- **Efficiency.** A silicon and perovskite cell is [certified at 35.5%](https://lssf.cas.cn/en/news/rh/202607/t20260731_5117751.html), about twice our working value. It is a laboratory cell, not a flexible aircraft skin.
- **Life.** Cells must survive salt, heat, bending and spray. This is the breakthrough to watch most closely.

**The limit is the sunlight.** Theory caps an ordinary, unfocused solar cell at about 68.7%. Even that, on 100 m² of the radical aircraft, gives about 12% of cruise power and 147 km for each day parked. A slower, lighter aircraft could go further on sunlight, as [report 4](4-range-and-cruise.md) shows.

## How close are the other two?

- **Batteries.** A crewed aircraft [flew on solid-state batteries](https://newatlas.com/aircraft/helios-horizon-first-crewed-solid-state-flight-aviation/) in June 2026. Sources disagree on whether its 410 Wh/kg describes the pack or only the cells. A drone pack was [reported at 364 Wh/kg](https://sionpower.com/2026/06/sion-power-deploys-licerion-strike-battery-with-140-percent-higher-energy-density-in-head-to-head-drone-tests/) by its maker. Our 500 Wh/kg case is ahead of both.
- **Engines.** The 40% case already exists in a heavier form. The RED A03 aircraft diesel is [listed at 210 g/kWh](https://en.wikipedia.org/wiki/RED_A03), which is about 40%. It weighs 363 kg for 368 kW, so the breakthrough we need is the same efficiency at turboprop weight.
- **Part power.** Our two turboprops would cruise at under half power, where the weight study estimates they burn about 20% more for the same energy. Smaller engines with electric help at takeoff could recover some of that without any new science.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| We cannot know which breakthrough arrives first | Design standard, replaceable bays for engines, batteries and roof tiles | Swap a mock-up unit using only its drawing |
| Better parts could upset balance | Reserve space, weight and cooling near the balance point | Rerun AP-001 with each future part |
| Laboratory records may not last at sea | Test samples on our own salt-spray rack | 12 months outdoors with under 10% power loss |
| Engines waste fuel at part power | Study smaller engines with electric takeoff help | Fuel-flow map from an engine maker, then AP-001 again |
| Every upgrade needs approval | Certify the first aircraft with proven parts, then approve upgrades one by one | Early written advice from the regulator |

**Signals that should make us act:** a flexible cell above 30% that lasts a year at sea; an independently weighed aircraft pack above 400 Wh/kg that passes a fire test; an aircraft engine near 40% at turboprop weight.

## Checks and limits

- A separate hand calculation repeats the 310 km battery result.
- At the weight study's speed and settings, this script gives 323 nm where that study gives about 341 nm. My first version was over 50% too generous because it ignored part-power fuel burn, climb and full reserves.
- The battery rows are kinder than the fuel rows: smaller reserve, no wind and no climb.
- "None" means the fuel or battery left after the cargo does not cover the reserve.
- No case adds weight for new engines, motors or fuel tanks beyond the empty weight shown. We have not checked that the tanks fit.
- The empty weights are targets. No design here reaches 5,200 or 4,500 kg.
- Web facts came from search summaries, not from reading each source in full. The 68.7% limit is from general knowledge. We did not search patents.
