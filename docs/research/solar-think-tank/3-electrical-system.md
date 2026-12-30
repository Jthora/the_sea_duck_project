# Sharing the electrical work between sun, batteries, generators and fuel cells

*Research report. Started 2026-12-29 16:40 CST, finished 2026-12-29 16:49 CST. Later corrections are in [decisions](../../decisions.md).*

**Fit a small set of panels, about 8 m², to keep the emergency and survival batteries full.** If every generator stops in tropical daylight, it can stretch instrument power from about 2 hours until sunset. It saves no useful fuel: with today's panels every version comes out slightly behind. A separate battery for all "house loads" (everything except the propellers) adds independence, but built from today's approved batteries it burns more hydrogen than it saves.

```bash
python3 models/energy/electrical_system.py             # every table, and the drawing
python3 models/energy/electrical_system.py --hours S    # one flight, hour by hour
python3 models/energy/electrical_system.py --failures S # every single and double failure
```

Results are estimates, given as low / middle / high; low is worst for solar. The [script](../../../models/energy/electrical_system.py) reads the shared inputs and the [load list](../../../models/systems/electrical_loads.csv).

## The three aircraft

| | Main power | House loads run from |
|---|---|---|
| **T** | Two turboprops | Two engine-driven generators |
| **H** | Hydrogen fuel cells and motors | The same fuel cells, through converters |
| **S** | As H | Their own solar-charged batteries |

House loads average 1.3 kW in a day cruise and 4.2 kW at night in ice, plus about 0.5 kW of hydrogen controls on H and S. Cruise at 120 knots takes about 520 kW of shaft power.

## Four kinds of energy

| | 8 m² | 34 m² |
|---|---|---|
| Panel weight, kg | 14 / 24 / 7 | 77 / 102 / 33 |
| Average power in daytime cruise, kW | 0.2 / 0.9 / 3.1 | 1.2 / 3.8 / 14.2 |
| One tropical day parked, kWh | 2 / 5 / 15 | 11 / 22 / 69 |
| Collected in a 30-minute daytime emergency, kWh | 0.1 / 0.4 / 1.5 | 0.6 / 1.9 / 7.1 |

Areas range over 4 to 12 and 22 to 55 m². Three approved batteries store only 2.6 usable kWh. S stores about 15.6 kWh.

**Generators against sun.** Two 200-amp generators give 11.2 kW at any hour, and one alone can carry night and ice after some loads are switched off. The full panel set averages 3.8 kW by day and nothing at night. Day loads cost T only about 0.65 kg of fuel an hour.

## Fuel saved on a 300 nm (556 km) day flight

| Middle case, kg | Saved | Cost of weight | Cost of drag | Net | Net range, km (low / middle / high) |
|---|---|---|---|---|---|
| T, 8 m² | 1.71 | 1.19 | 0.58 | -0.06 | -1.9 / -0.1 / +3.6 |
| T, 34 m² | 2.73 | 5.05 | 2.48 | -4.79 | -11 / -6 / +2 |
| H, 8 m² | 0.22 | 0.22 | 0.11 | -0.11 | -1.9 / -0.7 / +4.8 |
| H, 34 m² | 0.86 | 0.92 | 0.45 | -0.52 | -11 / -3 / +20 |
| S, 8 m², approved batteries | 0.41 | 3.59 | 0.11 | -3.29 | -20 / -22 / -22 |
| S, 8 m², light battery | 0.41 | 0.86 | 0.11 | -0.56 | -4 / -4 / -2 |

T burns about 461 kg of jet fuel per flight. H and S burn about 84 kg of hydrogen. Over a year of 200 flights, a fifth at night, 8 m² costs T 81 kg of jet fuel and H 30 kg of hydrogen. S loses 111 kg with a light battery, 657 kg with approved ones. In the high case, 400 daytime flights save T about 1,200 kg and H about 290 kg.

**What disappointed**
- Taking house loads off hydrogen saves only 0.41 kg by day or 0.87 kg on an icy night: 0.5 to 1% of the trip's hydrogen.
- S must carry enough for a dark, icy flight. That adds about 373 kg of [approved batteries](https://www.aircraftspruce.ca/catalog/pdf/TB44_InstructionManual.pdf), or 71 kg if a finished pack reaches 176 Wh/kg.
- S wastes spare sunlight, because its house system cannot feed the motors.
- An assumed 1% drag penalty for full coverage costs 83 W of shaft power per square metre. Panels make about 111 W.

**What would change this:** panels flush with the skin, lighter than about 1.7 kg/m² on H or 2.8 kg/m² on T. A light battery sized for day loads only, charged from shore, already gains 0.26 kg of hydrogen per flight without panels. Night and ice would need a backup supply.

The closest study found, a [calculation for the Beaver seaplane](https://mdpi.com/2226-4310/12/3/164), has solar meeting electrical needs on 86% of flights. It allowed 0 to 5% for drag.

## What still works after failures

| All generation lost, middle case | Night | Tropical day, 8 m² | Day, 34 m² |
|---|---|---|---|
| T | 2.2 h | until sunset | until sunset |
| T, plus the worst other single failure | 1.1 h | 2.0 h | until sunset |
| H, with 5 kWh beside each fuel cell | 9.4 h | until sunset | until sunset |
| S | 17 h | until sunset | until sunset |

In the low case, 8 m² takes T from 2.2 to only 2.8 hours.

- **Any single failure:** one pilot's instruments stay powered. Losing an engine or fuel-cell line leaves half the propulsion.
- **Any two failures:** T and H lose both instrument sets only when the essential and right buses (shared power rails) both fail. S also does so if battery B and the essential bus fail. The standby instrument has its own battery.
- **Fuel gone plus two failures:** without solar, T loses both sets in 4 of 45 combinations. Two crew-operated links cut that to 1.
- **Panels cannot replace a dead battery.** Controllers need one to hold the voltage steady.

**After fuel loss**, a glide from 3,000 m takes about 11 minutes and 0.15 kWh of house energy, which the batteries already hold. As thrust, 34 m² of panels adds about 280 m, and each stored kWh about 0.4 km.

## Benefits to the power plant

| Hoped-for benefit | Finding |
|---|---|
| Smaller generator or fuel cell | **None.** Night and ice set the size |
| Batteries always full | **The best benefit.** Moored, they go flat in about 5 days without sun |
| Bilge pumps | 8 m² runs about two pumps nonstop in the tropics, half of one in a St. Louis December |
| Starting an engine | Both engines need about 0.16 kWh; 8 m² makes that 10 to 33 times a day |
| Warm batteries | Needs about 0.9 kWh a day; December yields 1.7 kWh |
| Less idling | One engine idling for half an hour burns about 23 / 33 / 48 kg. Loading needs only 0.4 kWh, so use batteries and let sunlight refill them |
| Fewer fuel-cell starts | About one avoided every 5 moored days |

Flying every second day for 14 days, 8 m² supplies all of S's loads in the tropics and 42% in December. With night-and-ice flights, those fall to 59% and 19%.

## Recommended layout

![House electrical system with solar, batteries and power sources](../../../models/energy/wiring-diagram.svg)

| Choice | Reason |
|---|---|
| 28 V for house loads | Common equipment; batteries charge at [28.5 V, never above 30 V](https://www.aircraftspruce.ca/catalog/pdf/TB44_InstructionManual.pdf) |
| Panel strings of about 66 cells | 57 V at -40 °C, 33 V hot. Road vehicles treat [over 60 V](https://eur-lex.europa.eu/eli/reg/2015/100/oj) as high voltage (search excerpt) |
| ±270 V for propulsion | Each side stays below air's [327 V minimum breakdown voltage](https://en.wikipedia.org/wiki/Paschen%27s_law) (search excerpt); 540 V between sides still needs care |
| One normally open backup link in S | Hydrogen can rescue the house system |

| Problem | Solution | Test |
|---|---|---|
| Panel faults carry little extra current, so breakers may not trip | Cut-off at each tile, plus arc detection. NASA has [tested detectors at 28 V](https://ntrs.nasa.gov/citations/20250003153) | Make 100 arcs in salty, vibrating wiring |
| One wiring fault defeats [the single-failure rule](https://www.law.cornell.edu/cfr/text/14/23.2525) | Separate buses and routes | Fail each part on a bench |
| Heat or overcharge harms batteries | Mount away from hot skin; temperature cut-off | Stick a controller at full output |
| Flat house batteries stop S's motors | Motor controls also fed from the propulsion supply | Remove 28 V at full power |
| 34 m² at 28 V needs about 25 kg of copper | Raise feeder voltage, or fit 8 m² | Measure voltage drop |

## Unverified, and inputs to change

- The biggest unknowns are panel drag, installed weight, light-battery weight and night loads. Most loads are estimates.
- Shared inputs give 5,000 W for cruise and 1,000 W for emergencies. The load list gives 1,290 W by day, 4,210 W at night in ice and 790 W in an emergency (1,240 W for H and S).
- Takeoff weight is held constant. At the limit, panels displace cargo kilogram for kilogram.
- Faults spreading through a link are not simulated. No patents were searched.
