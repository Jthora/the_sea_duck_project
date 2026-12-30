# Power on the ground

*Research report. Started 2026-12-29 16:40 CST, finished 2026-12-29 16:49 CST. Later corrections are in [decisions](../../decisions.md).*

Fit 4 to 8 m² of built-in panel, because it stops a parked aircraft going flat. For a clinic or base, fold-out panels left on shore do better: they keep working after the aircraft leaves and burn no fuel in flight. Covering the wing pays only if the aircraft seldom flies or replaces a large diesel generator. Keep a small generator.

```bash
python3 models/energy/ground_power.py "mission 1" "mission 2" "worth it"
```

The [script](../../../models/energy/ground_power.py) steps hour by hour through satellite-based daily sunlight and writes [all results and sources](../../../models/energy/ground_results.csv). Results are low / middle / high. Unlinked figures are calculations or estimates.

## Four different amounts of energy

| Question, in the tropics | Result |
|---|---|
| A day parked, 22 / 34 / 55 m² of panels | 9 / 21 / 68 kWh |
| Same energy as electric cruise at 115 knots, if stored | 3.5 / 8 / 26 km |
| Usable in the three proposed aircraft batteries | 2.6 kWh, about 1 km |
| Emergency time on those batteries, at 2,000 / 1,000 / 500 W | 1.3 / 2.6 / 5.2 hours |

The high case assumes panels nearly twice as efficient as today's. The aircraft can store about an eighth of the middle-case harvest, so ground supply needs extra batteries. See the [range report](4-range-and-cruise.md) for flight.

## What each day can run

| Load | kWh a day |
|---|---|
| Aircraft kept ready, with leak sensors and pump | 0.2 / 0.5 / 0.9 |
| Radio and satellite link | 0.25 / 0.8 / 2.3 |
| Vaccine cooling ([low](https://extranet.who.int/prequal/immunization-devices/e003-069e)) | 0.25 / 0.5 / 1.1 |
| Lighting | 0.2 / 0.5 / 1.5 |
| Drinking water from the sea, 100 / 500 / 1,000 L | 0.4 / 3 / 8.4 |
| Charging 50 / 100 / 200 phones | 1 / 2 / 4 |
| Tools, small printer | 0.5 / 1.3 / 2.9 |
| Small clinic, [including its fridge and lights](https://energypedia.info/wiki/Energy_for_Rural_Health_Centers) | 5 / 7.5 / 10 |
| One oxygen machine | 3.7 / 8.4 / 8.6 |

Average supply, in kWh a day (middle case). Darkest weeks are from 2016 to 2025.

| Place | 8 m² built in | 34 m² built in | 2 kW shore kit | 1.8 kW rafts |
|---|---|---|---|---|
| Tropical atoll | 5.0 | 21 | 7.8 | 7.8 |
| Middle latitude | 3.8 | 16 | 6.8 | 5.9 |
| Tropics, darkest week | 2.3 | 9.7 | 3.5 | 3.6 |
| Middle latitude, darkest week | 0.8 | 3.4 | 1.7 | 1.2 |

The first four loads need 2.3 kWh. Eight square metres covers them on an average tropical day.

## Benefit to the aircraft's batteries

A moored aircraft draws about 21 W. Without panels its batteries are flat in 5 days. In the darkest tropical fortnight, 1 m² (up to 1.5 m²) prevents that. A middle-latitude winter needs about 3 m² (up to 4), and a northern lake 5 m² (up to 7). On a rainy northern coast even 8 m² left 24 days in 2024 with a flat period, so use shore power.

So a few kilograms of panel keep pumps, alarms and engine start available. They also avoid the [permanent damage](https://avweb.com/features_old/battery-basics/) lead batteries suffer when left discharged.

## Built in, folded out or floating

| Equipment | Weight | Area | Set-up, two people | Price | Tropical kWh a day |
|---|---|---|---|---|---|
| Built in, 8 m² | 24 kg | 8 m² | none | $14,000 plus approval | 5.0 |
| Built in, full | 102 kg | 34 m² | none | $58,000 plus approval | 21 |
| [Roll-out sheets](https://modernoutpost.com/product/p3-ez-out-200w-rollable-solar-kit), 2 kW | 42 kg | 17 m² | 45 min | $16,000 | 7.8 |
| Folding suitcases, 2 kW | 79 kg | 12 m² | 30 min | $2,300 | 7.8 |
| [Rafts](https://www.yacht.de/en/equipment/electronics/power-supply-flinraft-inflatable-solar-system-for-yachts-with-up-to-780-watts/), 1.8 kW | 79 kg | 12 m² | 60 min | $13,000 | 7.8 |

A 4 kWh ground battery adds 52 kg and about $3,000. 

## Mission 1: island clinic, 14 days after a storm

The load is 13.8 kWh a day: clinic, aircraft, radio, 500 L of water and 100 phones. Sunlight is satellite data for two islands after a 2017 hurricane; the low case uses the darkest tropical fortnight in ten years. Three ground batteries (155 kg) arrive full.

| Supply | Need met | Petrol saved, of 134 L |
|---|---|---|
| 8 m² built in | 20 / 38 / 71% | 27 / 50 / 95 L |
| Full built-in area, aircraft stays | 46 / 99 / 100% | 62 / 133 / 134 L |
| Same, aircraft away every other day | 28 / 67 / 77% | 37 / 90 / 104 L |
| One roll-out kit | 30 / 58 / 66% | 40 / 78 / 88 L |
| Two roll-out kits | 54 / 99 / 98% | 72 / 132 / 131 L |

The comparison is a small generator charging the same batteries. Against a clinic's own 20 kW diesel running all day, two kits save 117 / 377 / 368 L and 90 / 326 / 317 running hours. After the 2017 hurricane one clinic had [six hours of diesel left](https://www.ctpublic.org/post/uconn-doctor-fuel-and-generators-priorities-puerto-rican-health-clinics).

For 14 days, petrol is lighter. Two kits and batteries weigh 238 kg. They beat a small generator with fuel after about 23 days, and diesel for the large one after about 10. Bring a 21 kg generator too, for oxygen and bad weather.

## Mission 2: remote seaplane base, one year

The load is 4.8 kWh a day without heating. The aircraft is there four days in seven, with three ground batteries.

| Middle-case result | Tropical atoll | Middle latitude | Rainy northern coast |
|---|---|---|---|
| 8 m² built in: need met | 56% | 45% | 27% |
| 2 kW shore kit: need met | 100% | 97% | 79% |
| 8 m² built in: petrol saved | 690 L a year, 13 a week | 552 L, 11 a week | 325 L, 6 a week |
| Shore kit: petrol saved | 1,220 L a year, 23 a week | 1,190 L, 23 a week | 966 L, 18 a week |

At $1.50 to $4 a litre, the folding kit and batteries repay their price in 2.3 to 7.8 years against a small generator, or 0.3 to 1.2 against an all-day diesel.

Built-in panels also have to be flown. In the tropics, at 500 flight hours a year, the full area burns a net 1,020 kg of kerosene and saves 770 kg of petrol, a loss of 255 kg. The 8 m² version gains 274 kg there but loses 59 kg on the northern coast. Both win if they replace a large diesel.

The shore kit's leftovers make 2 to 14 kg of hydrogen a year. One hour of cruise uses about 53 kg in the [earlier solar report](../future-energy/5-solar-surfaces.md).

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| About 10 mA leaking into fresh water can [paralyse a child](https://iaeimagazine.org/2007/july2007/electric-shock-drowning/). Low voltage alone is not protection | Send isolated low-voltage DC ashore. Make mains power there, with its own earth rod and leakage breaker | Submerge a damaged cable; measure current and trip time |
| Rafts reach 72 V, above our 60 V limit | Double insulation, converter on the raft, leak shut-off | Same test in salt and fresh water |
| Earth wires cause hull corrosion | Isolated converter: no metal path ashore | Measure stray current for 30 days |
| Engine started while plugged in, or batteries drained | Start interlock; export stops at a reserved charge | Try both |
| Theft | Local caretaker; [concrete bases](https://nextbillion.net/news/theft-casts-a-shadow-over-solar-programmes/) for long stays | Track losses |
| Storms | Pack kits early. The raft maker claims 40 knots | Timed packing; wind trial |
| Shade | One controller per panel group | Shade one group |

Qualified electrical engineers must approve the design. No patent search was done.

## What is uncertain

- NASA's coarse sunlight grid can miss local cloud. We have no second source.
- Suitcase, ground-battery and oxygen-machine figures came from search results only.
- Shade, set-up times, base loads, fuel price, days at base and battery-life benefit are estimates or unknown.
- Days at base matter most. In mission 1, a week's absence cuts the need met by the full area from 99% to 53%. Half shade cuts it to 77%.
- Panel area is provisional.
