# Emergencies: what batteries and solar can do when power is lost

*Research report. Started 2026-12-29 16:40 CST, finished 2026-12-29 16:49 CST. Later corrections are in [decisions](../../decisions.md).*

**An engineer must review this before use.** Unlinked figures are estimates from [emergency.py](../../../models/energy/emergency.py) at 8,618 kg. Three values mean low / middle / high; low is a bad day.

## The landing question

**Could solar help us land after losing all fuel? For electricity, yes. For thrust, almost not at all.**

- **Thrust:** level flight needs 565 / 474 / 397 kW from a battery. Panels give 1.1 / 3.2 / 14 kW in sun, adding 60 / 230 / 1,400 m to a glide from 3,000 m.
- **Electricity:** essentials need about 1 kW. In the middle case 34 m² of panels carry them while the sun shines; in the low case, half.
- **A 20 kWh battery** adds 2 / 5.5 / 8.4 km from 3,000 m if motors already turn the propellers. It cannot power a second landing attempt.
- **After a water landing** solar is worth most: radios, pumps and drinking water.

Small gains count: 3 kW is under 1% of flight power but three times the essential load.

## Glide

*Feathering* turns propeller blades edge-on to the wind.

| From | Feathered, still air | Time | After reaction, landing height and wind | Unfeathered |
|---|---|---|---|---|
| 500 m | 5.5 / 6.0 / 6.8 km | 2.0 min | 1.8 / 4.2 / 5.5 km | 2.1 / 2.6 / 4.4 km |
| 1,000 m | 11 / 12 / 14 km | 3.9 min | 6 / 10 / 12 km | 4 / 5 / 9 km |
| 2,000 m | 22 / 24 / 27 km | 7.6 min | 15 / 22 / 26 km | 8 / 10 / 18 km |
| 3,000 m | 33 / 36 / 41 km | 11.2 min | 24 / 34 / 40 km | 12 / 15 / 26 km |

**Feathering is worth 21 km from 3,000 m, almost four times the 20 kWh battery.** Unfeathered drag is worked back from one [Caravan flight](https://www.aopa.org/news-and-media/all-news/2016/september/pilot/glide-performance).

## Energy, power and weight

Middle case; paired values start from 3,000 / 1,000 m. Other cases are in the [results](../../../models/energy/emergency_results.csv).

| Job | Energy | Power | Battery | Motors, if none fitted |
|---|---|---|---|---|
| Stretch 5 km | 13 kWh | 62 / 142 kW | 104 / 177 kg | 36 / 84 kg |
| Stretch 10 km | 26 kWh | 110 / 220 kW | 208 / 274 kg | 65 / 129 kg |
| Stretch 20 km | 52 kWh | 181 / 302 kW | 416 kg | 106 / 178 kg |
| Last 30 m at 150 ft/min | 4 kWh | 388 kW | 484 kg | 228 kg |
| Go around | 41 kWh | 636 kW | 796 kg | 374 kg |
| Taxi, 5 knots | 2 kWh/km | 18 kW | small | 11 kg |

Short jobs are limited by **power**: a soft landing needs little energy but a heavy battery.

## What a separate battery gives

Age, cold, fast discharge and protection limits leave 43 / 72 / 89% usable.

| Label | Weight | Usable kWh | Dependable kW | Essentials, no sun | Glide added from 3,000 m |
|---|---|---|---|---|---|
| 5 kWh | 28 kg | 2.1 / 3.6 / 4.5 | 9 / 23 / 40 | 1.1 / 3.6 / 8.9 h | 0.5 / 1.4 / 2.1 km |
| 10 kWh | 57 kg | 4.3 / 7.2 / 8.9 | 17 / 45 / 81 | 2 / 7 / 18 h | 1 / 2.7 / 4.2 km |
| 20 kWh | 114 kg | 8.6 / 14 / 18 | 34 / 91 / 162 | 4 / 14 / 36 h | 2 / 5.5 / 8.4 km |
| 40 kWh | 227 kg | 17 / 29 / 36 | 69 / 182 / 323 | 9 / 29 / 72 h | 4.3 / 11 / 17 km |

Weights assume a flown 176 Wh/kg pack. Small certified batteries manage about 49, making 5 kWh weigh 100 kg.

**Keeping it ready:** 0.5 m² of panel replaces parked drain. All 34 m² refill 20 kWh in 7.5 / 1.3 / 0.3 days.

**Disappointing:** the panels weigh 102 kg. A battery that heavy runs essentials for 13 hours, so it wins in flight. Afloat, panels overtake it after 4.1 / 1.3 / 0.1 days.

## Days afloat

Radios, satellite tracker, lights, a part-time pump and water for four need about 2.3 kWh a day.

| Battery | Alone | With 8 m² | With 34 m² |
|---|---|---|---|
| 5 kWh | 0.8 / 1.6 / 2.2 days | 0.9 / no limit / no limit | 1.4 / no limit / no limit |
| 10 kWh | 1.6 / 3.1 / 4.4 days | 1.9 / no limit / no limit | 2.8 / no limit / no limit |

"No limit" needs average sun, an intact upright aircraft and 60% of panels working. With 8 m² the middle margin is only 4%.

## Turboprop thrust

**A normal turboprop has no motor that can do this.** Its starter turns the engine core, not the propeller. Level flight needs about 440 kW at the shaft; stretching 10 km from 3,000 m needs about 100 kW. One [certified 114 kW motor](https://www.easa.europa.eu/en/downloads/141556/en) weighs 51.6 kg.

| Option | Problem | Solution and test |
|---|---|---|
| Motor on propeller gearbox | Changes a certified engine; oil may stop | Electric oil pump; engine-stopped rig |
| Two folding wingtip or boom fans | Spray, flutter; taxiing takes triple power | Fold flat; tank and flutter tests |
| Protected kerosene: **20 kg for 20 km** | Useless if both engines fail | Separate tank and gauge; drain test |

## Failure table

Middle case, 20 kWh separate battery, all panels.

| Failure | Turboprop | All-electric | Hydrogen hybrid |
|---|---|---|---|
| Fuel, charge or hydrogen gone or shut off | Glide; 14 h electricity | Glide plus 5.5 km | Glide plus 5.5 km |
| One engine or motor | Flies slower | Same | Same |
| Both | Glide | Glide | Glide |
| Generators | Flies; 14 h, longer in sun | Not fitted | Not fitted |
| Main battery | Flies | **All thrust lost** unless split | Flies on fuel cell |
| All electrics | Flies if fuel control is mechanical | Glide | Glide |

- **Night** removes solar and hides the water. On [glassy water](https://www.aopa.org/news-and-media/all-news/2017/january/flight-training-magazine/technique-glassy-water-landings) pilots use power to descend gently. *Solution:* radio altimeter and landing light on the separate battery. *Test:* simulator.
- **Island:** 20 km is reachable from 3,000 m, not 1,000 m. The battery changes the outcome only between 34 and 40 km.
- **Sea:** 7% of a 524 nm crossing lies within a glide of either end.

## Turbine and parachute

A *ram-air turbine* is a small propeller that makes electricity. At 0.24 m it gives 1 kW day or night for under 1% of glide, but stops on water. Air Transat's needed [140 knots](https://www.faa.gov/sites/faa.gov/files/2022-11/AirTransat236_AccidentReport.pdf); we glide at 98.

A parachute would be about 39 m wide and 130 to 345 kg. The [2,722 kg Cirrus jet](https://www.govinfo.gov/content/pkg/FR-2016-07-15/pdf/2016-16813.pdf) has one; we found none near our weight.

## Past accidents

| Event | What happened | What would have helped |
|---|---|---|
| [ATR 72, 2005](https://flightsafety.org/wp-content/uploads/2016/11/asw_jul09_p26-31.pdf) | Wrong fuel gauge, propellers unfeathered. One of two simulator crews reached the runway | Independent fuel warning, automatic feathering |
| [Air Illinois, 1983](https://libraryonline.erau.edu/online-full-text/ntsb/aircraft-accident-reports/AAR85-03.pdf) | Generators lost; battery lasted about 31 minutes, destination 38 away | Turning back; larger battery |
| [DA62, 2022](https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/106135/pdf) | Electrical failure stopped both engines; backups miswired | Preflight backup test |
| [Hydrogen Piper, 2021](https://assets.publishing.service.gov.uk/media/62a20c39d3bf7f037097be7b/Piper_PA-46-350P__Modified__G-HYZA_08-22.pdf) | Windmilling propeller locked out the motors | Restart tests in that state |
| [Pel-Air, 2009](https://en.wikipedia.org/wiki/2009_Pel-Air_Westwind_ditching) | Night ditching; a torch guided rescuers | Lights that work afloat |

## Rules

US rules require [backup power to land safely](https://www.law.cornell.edu/cfr/text/14/23.2525). An older version: [30 minutes, or 60 above 25,000 ft](https://www.govinfo.gov/content/pkg/CFR-2012-title14-vol1/pdf/CFR-2012-title14-vol1-sec23-1353.pdf). Solar should earn no credit, because it fails at night.

## Recommendation

1. Automatic feathering without electricity, and independent fuel warnings.
2. About 5 kWh of separate battery, load-tested before flight, plus 8 m² of panels. *Test:* real loads, cold, aged and dark.
3. Electric and hydrogen aircraft: independent battery strings that can reach the motors. *Test:* cut each source with propellers windmilling.
4. No emergency thrust motors on the first turboprop.

## Not verified

Weakest inputs: panels surviving a water landing, pack power, propeller drag and taxi drag. The credibility group's load list gives 786 W, against our 1,000 W placeholder. We searched no patents and did not open the Italian or Australian accident reports.
