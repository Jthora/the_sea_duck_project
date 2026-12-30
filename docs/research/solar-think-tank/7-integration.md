# What solar skin is worth, all results together

*Research report. Started 2026-12-29 16:53 CST, finished 2026-12-29 17:01 CST. Later corrections are in [decisions](../../decisions.md).*

**Kilometres, not hundreds.** With today's panels, every version loses slightly in flight. The best use is about 8 m² of panels that keep the emergency and survival batteries full. Solar can power the instruments after fuel loss, but cannot hold the aircraft up.

**The new weight estimate matters more than solar.** At 7,220 kg empty, with 1,000 kg of cargo and two crew, only 198 kg is left for all fuel, hydrogen or batteries. The full panel set weighs 79 kg.

Everything here is an estimate. Three values mean low / middle / high, where low is worst for solar. High means gallium-arsenide panels at about $21,000 per square metre.

```bash
source tools/setup/activate.sh
python models/energy/run_all.py --compare
```

[How the scripts work and their known faults](../../../models/energy/README.md)

## What was refreshed

| Shared input | Before | Now | From |
|---|---|---|---|
| Empty weight | 5,602 kg | 7,220 kg (80% range 6,230 to 8,230) | [Credibility group](../../../analysis/AP-001_empty-weight/README.md), draft |
| Daytime cruise load | 5,000 W | 1,288 W | [Load list](../../../models/systems/electrical_loads.csv) |
| Night cruise in ice | not listed | 4,213 W | Load list |
| Emergency load | 1,000 W | 786 W; 1,240 W with hydrogen | Load list, [report 3](3-electrical-system.md) |
| Panel area | 22 / 34 / 55 m² | 15.4 / 27.3 / 53.7 m² | [Report 1](1-sun-and-surfaces.md) |
| Share of parked sunlight kept | 60 / 70 / 75% | 59 / 65 / 74% | Report 1 |
| Panel weight, light to heavy | 0.6 / 3.0 / 3.5 kg/m² | 0.8 / 2.9 / 4.0 kg/m² | [Report 2](2-skin-and-structure.md) |
| Panel efficiency | 16 / 17 / 30% | 16 / 17 / 25% | Report 2 |

**Still provisional:** drag area, 2.1 m². The whole-aircraft check, AP-005, was unfinished when we read it. It gives 7,181 kg empty, close to our figure, but takes 2.1 m² as an input, so it cannot confirm it.

## Answers for each aircraft

Range is at 115 knots with the panels carried as extra weight. Except for the battery-electric aircraft, flights are 556 km (300 nautical miles). 

| | Battery-electric | Hydrogen-electric | Hydrogen, separate battery | Turboprop |
|---|---|---|---|---|
| **One flight, all panels, km:** before | -0.8 / -0.9 / +5.3 | -6.9 / -4.8 / +14.6 | -10.4 / -6.7 / +7.7 | -6.6 / -3.6 / +16.7 |
| Now | -0.1 / -0.1 / +0.4 | -5.4 / -3.7 / +11.0 | -9.8 / -8.8 / -3.6 | -5.1 / -4.6 / +0.1 |
| **One flight, 8 m², km:** before | -0.3 / -0.2 / +0.7 | -2.5 / -1.1 / +2.1 | -5.3 / -2.1 / +2.8 | -2.4 / -0.9 / +3.2 |
| Now | 0 / 0 / +0.1 | -2.8 / -1.1 / +1.6 | -6.9 / -4.3 / -1.0 | -2.7 / -0.8 / +2.6 |
| **One week parked, km:** before | 17 / 56 / 200 | 0, no storage | 2.3 / 2.8 / 3.3 | 0, no storage |
| Now | 7 / 11 / 22 | 0 | 2.3 / 2.9 / 3.7 | 0 |
| **400 flights a year, all panels:** before, middle | +6,461 kWh | -356 kg hydrogen | -444 kg hydrogen | -1,425 kg fuel |
| Now, middle | +5,413 kWh | -274 kg | -584 kg | -1,512 kg |
| **Instruments after all generation stops** (unchanged) | Not modelled | 9.4 h at night | 16.5 h at night | 2.2 h at night |
| With 8 m² in average tropical daylight | Not modelled | Until sunset | Until sunset | Until sunset |

The battery-electric figures are small because that aircraft now flies only 11 km. The separate battery's parked gain is already counted in its flight result.

These answers apply to all versions:

| Question | Before | Now |
|---|---|---|
| Flight power from all panels, against about 540 kW needed | 1.2 / 3.2 / 13 kW | 0.8 / 2.6 / 11 kW |
| One tropical day parked, all panels | 8.3 / 17 / 68 kWh | 8.3 / 17 / 57 kWh |
| Stored in three approved aircraft batteries | 2.6 kWh | 2.6 kWh |
| Daylight power divided by emergency load, 8 m² | 0.2 / 0.8 / 4.1 | 0.3 / 1.0 / 2.9 |
| Extra glide from 3,000 m on sunlight, if motors are fitted | 58 / 232 / 1,398 m | 41 / 186 / 1,131 m |
| Extra glide from a 20 kWh battery, if motors are fitted | 2.0 / 5.5 / 8.4 km | Same |
| Emergency load on that battery, no sun | 4 / 14 / 36 h | 7 / 18 / 30 h |
| Days afloat, 5 kWh and 8 m² | 0.9 / no limit / no limit | Same |
| Clinic power met for 14 days, all panels | 46 / 99.5 / 100% | 34 / 99 / 100% |
| Yearly fuel gain at a tropical base, 500 flight hours, all panels / 8 m², middle | -255 / +274 kg | -112 / +257 kg |

## Which conclusions changed

1. **A week of parking no longer buys 56 km for the electric aircraft.** It buys 11 km, because a heavier aircraft leaves room for only a small battery.
2. **The separate solar battery no longer gains range with all panels, even in the high case.** The real daytime load is a quarter of the placeholder, so there is less hydrogen to save. Report 3 finds at best +1.3 km, with 8 m² and a smaller battery. Independence is the reason to fit it.
3. **The turboprop's best case fell from +17 km to about zero with all panels.** Its electrical system can use only 1.3 kW by day. Eight square metres now beats full coverage.
4. **Eight square metres now matches the emergency load in average tropical sun.** The margin is zero, so it must not count as a required supply.

**Unchanged:** solar gives kilometres; it adds only metres of thrust-powered glide; feathering the propellers is worth about 21 km from 3,000 m, more than any battery studied; a moored aircraft goes flat in about 5 days without panels.

## Small gains in repeated use

In the middle case, 1 m² keeps moored batteries alive through the darkest tropical fortnight, and about 3 m² does it at middle latitudes. On a rainy northern coast it takes 13 m², so use shore power there.

In flight the repeated effect is a small loss. With 8 m² and 100 / 200 / 400 flights a year, report 3's model gives the turboprop -235 / -101 / +1,115 kg of fuel. Perfectly flush panels turn the middle case into +44 kg, so smoother panels are worth testing.

## Where members disagree

The largest disagreement is the drag of full panels. Four guesses differ about eightfold. One calculator gives:

| Drag guess | Extra power | Hydrogen-electric | Turboprop |
|---|---|---|---|
| Perfectly flush | 0 kW | -2.5 km | -3.4 km |
| Report 2: edge steps only | 0.5 kW | -3.0 km | -3.9 km |
| Report 4: 1% of small-parts drag, scaled by wing area | 1.2 kW | -3.7 km | -4.6 km |
| Report 3: 1% whatever the full area is | 2.7 kW | -5.2 km | -6.1 km |
| Report 1: 1% of all drag at 34 m², scaled | 4.3 kW | -6.9 km | -7.8 km |

All agree on a loss at middle values. Only a tunnel or tow test can choose between them.

| Other difference, middle case | Values | Reason |
|---|---|---|
| Solar power in cruise | Report 1: 3.2 kW; 3: 3.0; 4 and 5: 2.6 | Different hours and cloud |
| Usable battery share | Report 3: 75%; 4: 80%; 5: 72% | Report 5 assumes age and cold |
| Separate-battery range | Report 4: -8.8 km; 3: -9.2 or -27.2 | Report 3 carries enough for a night in ice; -27.2 uses approved batteries |
| Generator | Report 3: 200 A; credibility group: 300 A | The group allows for poorly known ice loads |

Parked energy agrees within 5%, at 17 to 18 kWh a day.

## Does the aircraft still work?

These distances assume 1,000 kg of cargo, 200 kg of crew and **no reserve**. Hydrogen figures include tanks but not the extra weight of fuel cells, so they are too kind.

| Empty weight | Left for energy | Battery | Hydrogen | Turboprop |
|---|---|---|---|---|
| 6,230 kg | 1,188 kg | 66 km | 1,762 km | 1,431 km |
| **7,220 kg** | **198 kg** | **11 km** | **294 km** | **239 km** |
| 8,230 kg | -812 kg | Cannot fly | Cannot fly | Cannot fly |

So the 556 km comparison flights do not close with this cargo today.

## What to do next

| Problem | Solution | Test |
|---|---|---|
| Too heavy to carry its mission | Redraw the hull before adding solar | Rerun AP-001, then `run_all.py` |
| Panel drag unknown | Flush removable tiles on the hull roof | Wing or roof section, with and without tiles |
| Tiles weigh about 4.1 kg/m², not 2.9 | Weigh a wired sample | 1 m², under 3 kg |
| Loads mostly estimated | Replace with supplier or measured figures | 80% of watts sourced |

## Not verified

No person has checked the weight or load results. The weight method missed its own accuracy target. Only 25% of emergency watts and 6% of icing watts come from measurements or data sheets. Panel drag, weights and cloud in flight are estimates, and sunlight has one source. We made no new web or patent search.
