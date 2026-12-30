# Sunlight on the aircraft's real shape

*Research report. Started 2026-12-29 16:40 CST, finished 2026-12-29 16:52 CST. Later corrections are in [decisions](../../decisions.md).*

About **27 m²** of the skin can sensibly carry solar cells (range 15 to 54 m²). Parked in the Galapagos, that makes about **17 kWh a day**. In daytime tropical cruise it makes about **3 kW**, which can run the instruments and radios but is only 0.6% of the power needed to fly. At today's panel weight and our drag guess, carrying the panels costs more power than they make.

Run it with `python models/energy/sun.py` after `source tools/setup/activate.sh`. It takes about 40 seconds and writes [9,200 result rows](../../../models/energy/sun_results.csv).

## How it works

The script cuts the [concept model](../../../models/concept/concept.py) into 12.5 cm squares. It removes unsuitable places, then follows the sun every half hour through an average day of each month, for eight headings. Sunlight comes from [NASA POWER](https://power.larc.nasa.gov/). Direct and scattered light are kept separate and always add up to NASA's total, so nothing is counted twice.

"Low" and "high" change four things together: layout, cell efficiency, losses and wiring. High assumes 30% cells at 0.6 kg/m², covering parts of the tail and booms. We have not found a product like that.

## Where the cells can go

All cuts are our estimates, applied in this order. Areas are m² of actual skin.

| Upward-facing skin | Low | Middle | High |
|---|---|---|---|
| **Wing found in the model** | 54.1 | 54.1 | 54.1 |
| Tips | -5.0 | -2.9 | -1.9 |
| Leading edge, front 20 / 15 / 10% | -10.3 | -8.3 | -5.2 |
| Flaps and ailerons | -14.9 | -14.8 | -13.3 |
| Beside engines; low case removes all propeller wash | -5.8 | -2.5 | -2.1 |
| Walkways | -1.1 | -2.5 | -1.5 |
| Caps, doors, lights, gaps | -3.4 | -3.5 | -2.4 |
| **Wing left** | **13.6** | **19.7** | **27.7** |
| **Hull roof found** | 35.1 | 35.1 | 35.1 |
| Under the wing | -4.0 | -4.0 | -4.0 |
| Walkway | -5.2 | -5.2 | -2.6 |
| Nose, windows, cockpit | -9.8 | -8.7 | -8.5 |
| Near the propeller plane | -6.2 | -3.2 | -2.2 |
| Over the ramp machinery; steep edges | -7.1 | -4.5 | -1.0 |
| Hatches, antennas, vents | -1.0 | -1.9 | -2.0 |
| **Hull roof left** | **1.8** | **7.7** | **14.9** |
| Tailplane, of 13.9 | 0 | 0 | 6.0 |
| Booms, of 11.4 | 0 | 0 | 5.0 |
| Engine covers, fins, floats | 0 | 0 | 0 |
| **Total** | **15.4** | **27.3** | **53.7** |

Engine covers hide most of the other 8 m² of the 61 m² wing.

## Energy from a day parked

Average weather, kWh per day.

| Place | Low | Middle | High | Middle, 1-in-10 poor day |
|---|---|---|---|---|
| Galapagos, year | 8.3 | **17.2** | 68 | 14.5 |
| St. Louis, year | 6.3 | **12.9** | 52 | 6.7 |
| St. Louis, December | 2.8 | 5.6 | 24 | 2.5 |
| Bergen, Norway, year | 3.7 | 7.6 | 30 | 4.2 |
| Bergen, December | 0.2 | **0.5** | 1.9 | 0.3 |

Moored, allow 2% less for salt film (estimate). Rocking is not modelled. Parking direction barely matters in the tropics. In a St. Louis December, nose north gains 6%.

This is energy made. Keeping it needs a battery with room.

## Power by hour

Middle case, average weather, in kW. Hours are solar time, with the sun highest at 12.

| Hour starting | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|
| Galapagos, March, parked | 0.2 | 1.5 | 2.5 | 2.7 | 2.1 | 0.8 |
| Same, cruising at 3,000 m | 0.3 | 2.1 | 3.6 | 3.9 | 2.9 | 1.1 |
| St. Louis, December, parked | 0 | 0.3 | 0.9 | 1.0 | 0.6 | 0 |
| Same, cruising | 0 | 0.4 | 1.3 | 1.5 | 0.9 | 0.1 |

Cruise wins because the air above is thinner and the cells stay near 17 °C. A parked cell reaches 79 °C on a good March day in the Galapagos. Our middle cruise case assumes sunlight halfway between the cloudy ground average and a clear sky at 3,000 m (an estimate).

Turning matters when the sun is low. At noon on a clear St. Louis December day, level flight gives about 1.8 kW. A 25° bank gives 3.5 kW leaning toward the sun and 0.3 kW leaning away.

## What it means in flight

At 115 knots, electric cruise takes about 537 kW with the shared inputs. These figures are tropical, 09:00 to 15:00.

| | Low, cloudy | Middle | High, clear |
|---|---|---|---|
| Solar power | 1.2 kW | 3.2 kW | 14.6 kW |
| Panel weight | 54 kg | 82 kg | 32 kg |
| Power to carry that weight | 3.4 kW | 5.2 kW | 2.0 kW |
| Power for added drag (guess) | 7.3 kW | 4.3 kW | 0 |
| **Left over** | **-9.4 kW** | **-6.3 kW** | **+12.5 kW** |
| Change over a 1,000 km daytime flight | -18 km | -12 km | +23 km |
| Electric distance from one average parked day | 3 km | 6 km | 24 km |

The last row assumes the battery returns 90% and ignores panel weight and drag. The answer to "kilometres or hundreds?" is kilometres.

With no added drag, panels break even in the middle case at about 1.8 kg/m². With 1% extra drag they lose at any weight. **Drag has never been measured for our case, and it decides the result.**

The electrical system is a better match. The new [load estimate](../../../models/systems/electrical_results.json) gives 1.3 kW in day cruise and 0.8 kW for essentials in an emergency. About 11 m² covers the cruise load on an average tropical day, or 15 m² at St. Louis over the year.

## Where the energy goes

Galapagos, parked, middle case, kWh per day:

| Step | Left |
|---|---|
| Flat, unshaded, at 17% | 26.5 |
| Curved and sloping skin | 26.0 |
| Shade from wing, engines, fins and booms | 25.4 |
| Reflection at shallow angles | 24.5 |
| Hot cells | 21.9 |
| Weakest cell in each row | 20.5 |
| Dirt, wiring, controllers, ageing (estimate) | **17.2** |

Wiring choice matters more than shade. One long string per half wing would drop the result to 12.6 kWh, a 27% loss. Small tiles avoid that.

## Difference from the earlier report

The [earlier report](../future-energy/5-solar-surfaces.md) gave 34 m² and 23 kWh.

- **Area, about 4.7 kWh less.** The engine covers hide more wing than allowed for.
- **Losses, about 1.4 kWh less.** We keep 65% of label output instead of 70%, because shade, reflection and weakest cells are now counted one by one.
- **Sunlight** comes from the same source.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| Panel edges add drag | Sink cells flush, behind the front 15% of the wing | Tow or tunnel test of one wing section, with and without tiles |
| 79 °C skin | Pale surroundings, air gap or heat-resistant resin | One tile on painted composite in full sun, logged for a week |
| One dark cell limits a row | Tiles of about 0.5 x 1.25 m, each with a bypass and controller | Shade one cell and record power |
| Little winter sun | Shore power or a small generator | Winter log of one tile |

We did not search patents on tile controllers.

## Checks and doubts

- **Wing area:** the model gives 60.9 m² by hand. The scan finds 52.6 m² in plan, and the engine covers explain most of the gap.
- **Shade:** an exact ray test agreed for 98% of 720 cells. The quick method gives about 2% too little light.
- **Sunlight sum:** our hourly direct plus scattered light missed NASA's total by up to 11% in a month, so we scaled the direct part to fit.
- **No independent sunlight source yet.** PVGIS was reported offline until 4 January. A search excerpt puts Norway's west coast at 700 to 800 kWh/m² a year; NASA gives 864, so Bergen may be 8 to 23% too high.
- **Formulas:** [clear-sky light by height](https://www.pveducation.org/pvcdrom/properties-of-sunlight/air-mass) and [cell heating](https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/module-temperature/sandia-module-temperature-model/). The second was made for ground panels.

**Suggested change to the shared inputs:** usable panel area 27 m², low 15, high 54.
