# What solar adds to range at useful speeds

*Research report. Started 2026-12-29 16:40 CST, finished 2026-12-29 16:46 CST. Later corrections are in [decisions](../../decisions.md).*

**Answer: kilometres, not hundreds of kilometres.** A day parked in tropical sun is worth about 8 km (4 nm) of electric cruise. In flight, today's panels cost slightly more range than they give. Very light, efficient panels would turn that into a gain of 5 to 17 km. Solar could give 100 km or more to a much slower, lighter aircraft.

**New warning:** the project's [weight study](../../../analysis/AP-001_empty-weight/README.md) now estimates 7,220 kg empty, not the 5,602 kg used here. At that weight, a battery-electric version carrying 1,000 kg has room for only about 200 kg of battery and flies about 11 km (6 nm). Its weekly solar gain also falls to 11 km. The other versions may not carry their load either.

Everything here is a calculated estimate. Triples are low / middle / high, where "low" is least favourable to solar.

```bash
python3 models/energy/range.py
```

It reads [inputs.json](../../../models/energy/inputs.json), lists extra assumptions at the top, and writes [range_results.csv](../../../models/energy/range_results.csv).

## Four different quantities

| Quantity | Low / middle / high |
|---|---|
| Power in flight | 1.2 / 3.2 / 13.3 kW, against about 540 kW to cruise at 115 knots |
| Energy from one day parked | 9 / 23 / 79 kWh |
| Energy that can be stored | 7 kWh in a 10 kWh separate battery, keeping 1 kWh back; 256 kWh in a battery-electric aircraft (middle) |
| Emergency energy | 8 usable kWh: about 3 km (1.7 nm) of level flight |

## Which speeds can we fly?

At 8,618 kg and 3,000 m, the wing stalls at about 91 knots (88 to 94). **So 90 knots is unflyable there.** The tables show it at 300 m with takeoff flap, where stall is about 68 knots. The best speed for range, 115 knots, is only 27% above stall.

## Gain in one flight

The battery aircraft flies about 100 km (54 nm) with 1,000 kg of cargo and **no reserve**. The others fly 556 km (300 nm). Here the aircraft carries the solar equipment as extra weight.

| Extra km, whole flight | 90 kt | 115 kt | 130 kt | 160 kt |
|---|---|---|---|---|
| Battery-electric | -0.7 / -0.7 / +5.0 | -0.8 / -0.9 / +5.3 | -0.8 / -0.7 / +4.6 | -0.6 / -0.5 / +2.8 |
| Hydrogen-electric | -6 / -5 / +16 | -7 / -5 / +15 | -7 / -4 / +13 | -6 / -3 / +9 |
| Hydrogen, separate solar battery | -10 / -7 / +9 | -10 / -7 / +8 | -9 / -5 / +7 | -7 / -4 / +6 |
| Turboprop, solar for electrics | -6 / -3 / +18 | -7 / -4 / +17 | -6 / -3 / +15 | -6 / -3 / +11 |

If cargo makes way (102 kg, or 159 kg with the separate battery), the middle gains at 115 knots are +0.3, +1.8, +3.6 and +2.9 km, in table order. If hydrogen and its tank make way, the hydrogen-electric aircraft loses about 150 km.

At 115 knots, taking the electrical system off hydrogen saves 0.9 kg per flight. Carrying the panels and battery costs 2.0 kg. Redundancy must justify the separate battery.

## Gain while parked

| 115 knots | Per day | Per week, limited by storage |
|---|---|---|
| Battery-electric | 2 / 8 / 35 km | 17 / 56 / 200 km |
| Hydrogen with separate battery | 3 km | 3 km: battery already full |
| Hydrogen-electric or turboprop | 0 | 0: nowhere to store it |

The separate battery's 3 km is already in the flight table. The electric aircraft's battery starts nearly empty.

## A year of flying

Savings at 115 knots, by flights per year. Minus means solar costs more than it saves.

| Middle case | 50 | 200 | 400 | High case, 400 |
|---|---|---|---|---|
| Battery-electric, kWh | +7,300 | +6,900 | +6,500 | +31,100 |
| Hydrogen-electric, kg hydrogen | -44 | -178 | -356 | +976 |
| Hydrogen, separate battery, kg hydrogen | -56 | -222 | -444 | +518 |
| Turboprop, kg fuel | -178 | -713 | -1,425 | +4,633 |

The electric aircraft saves about $1,300 to $1,500 a year at an estimated $0.20/kWh. Its $58,000 of panels need about 40 years to repay, and our [earlier report](../future-energy/5-solar-surfaces.md) expects a life of 5 to 8. The high case needs 13 to 19.

## Break-even

Each extra kilogram costs about 63 W at 115 knots and 45 W at 160. The earlier report's 92 W scaled all drag with weight; only the lift-related part grows.

| 17% panel | 90 kt | 115 kt | 130 kt | 160 kt |
|---|---|---|---|---|
| Heaviest panel that pays, perfectly flush | 1.6 kg/m² | 1.5 | 1.7 | 2.1 |
| The same, with our estimated 1% added drag | 1.0 kg/m² | 0.8 | 0.6 | Never pays |

A 3 kg/m² panel would need 41% efficiency at 115 knots (34% if flush). A flush 25% panel at 1 kg/m² gains 2.7 km with hydrogen-electric and 4.4 km with the turboprop.

## Where physics sets the limit

At 115 knots each square metre of wing needs about 8,800 W. Full sunlight brings about 1,000 W/m², and panels deliver 95 (up to 242). **Even perfect cells over the whole wing would supply about 11%.**

Adding surface for more panels also fails. Dragging one more square metre through the air costs about 1,000 W at 115 knots, and pays only below roughly 50 to 70 knots.

## What would give 100 km or more?

| Route | What it takes for 100 km (54 nm) at 115 knots | Verdict |
|---|---|---|
| Wait between trips | 12 tropical days and 1,800 kg of battery | Battery-electric only; too heavy at 7,220 kg empty |
| Gain it live in flight | About 870 m² of panels; we have about 120 m² of upper surface | Impossible |
| Panels ashore | About 420 m² for one day's charge, and the same 1,800 kg battery | Practical ashore; needs a lighter aircraft |
| Fly behind another aircraft | 10% less power gives +62 km on 556 km | Beats solar; needs careful flight testing |
| Tow a solar wing | Its drag exceeds its output above 50 to 70 knots | No |
| Fly it uncrewed at 6,500 kg | Solar share is only 0.8% | No |

For 300 km, triple the days, battery and shore area. The formation figure comes from C-17 tests, seen only in search excerpts of a [NASA paper](https://ntrs.nasa.gov/api/citations/20205006743/downloads/AIAA20124802.pdf); it is unproven at our size.

**Aircraft designed around the sun**, with 24% cells over 80% of the wing. Weights are assumptions, not designs.

| Example | Wing loading | Speed | Solar share | One sunny day in flight | Per day parked |
|---|---|---|---|---|---|
| Our aircraft, wing covered | 141 kg/m² | 106 kt | 1% | 107 km | 17 km |
| Slow version, 36 m wing, 6,000 kg | 50 | 63 kt | 8% | 168 km | 61 km |
| Two-seat flying boat, 900 kg | 22 | 42 kt | 33% | 310 km | 164 km |
| Uncrewed cargo drone, 400 kg | 18 | 38 kt | 54% | 580 km | 241 km |
| Uncrewed watch drone, 120 kg | 9 | 27 kt | 162% | About 770 km | 519 km |

"One sunny day" starts with a full battery, which supplies most of the first two rows' distance. Ordinary wind could stop the slowest ones.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| Panels cost range | Accept only 25% efficient, flush panels under 1 kg/m² installed | Weigh a wired 1 m² sample; measure output hot and curved |
| Panel drag is a guess | Recess panels behind the front spar | Tunnel-test a wing section with and without them |
| Stall margin is thin | More wing or better flaps for slow cruise | Tunnel or flow study of maximum lift |
| Parked energy has nowhere to go | Use it for ground loads | Log one week of loads and battery level |

## Checks and limits

A one-minute step calculation repeats the -4.8 km for hydrogen-electric. The equations give 0.26 kWh/km for Solar Impulse 2, matching its reported total, though we estimated its drag.

Not verified: panel drag, maximum lift, cloud in flight, prices, and whether the "high" panel can be bought. We did not search patents.

**For the refresher.** The new [load table](../../../models/systems/electrical_loads.csv) gives about 1,290 W in day cruise, not 5,000 W. Then 14 m² covers it, but the 115-knot result worsens from -7 to -11 km for hydrogen with a separate battery, and from -4 to -6 km for the turboprop. Panel weight, area, efficiency and drag matter most.
