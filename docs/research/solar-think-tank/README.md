# What solar skin is worth, and what to fit

*Research report. Started 2026-12-29 17:08 CST, finished 2026-12-29 17:12 CST. Later corrections are in [decisions](../../decisions.md).*

**Solar is worth kilometres, not hundreds.** Its best use is keeping emergency batteries full at anchor. Plan for 1 m², offer 8 m² as a kit, and leave the wing bare.

All figures are estimates: low / middle / high for solar, or the middle case alone.

## The owner's questions

**Kilometres or hundreds?** A tropical day parked makes 8 / 17 / 57 kWh, worth 2 / 6 / 22 km of electric cruise if a battery can hold it. In flight, 27 m² of panels makes about 2.6 kW; cruise needs 540 kW.

**At which speeds?** Today's panels lose slightly at all of them. Extra km per flight, all panels:

| Knots | Electric | Hydrogen-electric | Hydrogen, separate battery | Turboprop |
|---|---|---|---|---|
| 90, low | -0.1 | -3.5 | -9.1 | -4.5 |
| **115** | **-0.1** | **-3.7** | **-8.8** | **-4.6** |
| 130 | -0.1 | -3.1 | -7.1 | -3.9 |
| 160 | 0 | -2.5 | -4.9 | -3.1 |
| 115, 8 m² only | 0 | -1.1 | -4.3 | -0.8 |

Flights are 556 km (300 nm), or 11 km for electric. The long ones do not yet work with 1,000 kg of cargo: at 7,220 kg empty, only 198 kg remains for energy. If panels use that allowance, range falls sharply:

| Range, no reserve | No panels | 8 m² | All panels |
|---|---|---|---|
| Hydrogen-electric | 294 km | 259 km | 177 km |
| Turboprop | 239 km | 211 km | 143 km |

**Each powertrain**
- **Electric:** a week parked adds about 7 to 11 km, then the battery is full.
- **Hydrogen-electric, turboprop:** nowhere to store parked energy for travel.

**Hydrogen with a separate solar battery?** Fit it for independence. It saves about 0.4 kg of the 84 kg of hydrogen burned per flight, but carrying it costs more.

**Redundancy?** Any single failure leaves one pilot's instruments powered, with or without solar. If all generation stops at night, they last 2.2 hours on the turboprop, 9.4 on hydrogen-electric and about 17 with the separate battery. In average tropical sun, 8 m² stretches each to sunset; the turboprop's low case is 2.8 hours. All-electric was not modelled.

**A safe landing after fuel loss?** Solar can help power instruments, radios and pumps, but not useful thrust. Sunlight adds 186 m to a 36 km glide from 3,000 m, but panel drag removes 33 to 269 m.
- **Hybrid or electric:** an independent 20 kWh battery (114 kg) adds 2 / 5.5 / 8.4 km. A second landing attempt needs about 800 kg.
- **Turboprop:** no motor can use that power.
- **Better help:** turning stopped propeller blades edge-on (*feathering*) saves about 20 km. So does 20 kg of protected kerosene, if an engine runs.

**Do small gains matter?** Yes, at anchor. Batteries go flat in about five days; 1 m² prevents that in the tropics. At a tropical base, 8 m² saves about 257 kg of fuel over 500 flight hours a year. Without parked use, repetition multiplies losses.

## What to fit

| When | Item | Weight | Cost before approval |
|---|---|---|---|
| **First** | Automatic feathering, independent fuel warning | Unknown | Unknown |
| **First** | 1 m² removable roof tile | 4 kg | $1,700 |
| **When weight allows** | 5 kWh separate emergency battery | 102 kg approved type; 28 kg light, unapproved | No price found |
| **Optional** | 8 m² on the roof | 23 kg glued, 33 kg tiles | $14,000 |
| **Optional** | 2 kW fold-out shore panels | 42 to 79 kg | $2,300 to $16,000 |
| **Later** | 8 m², flush, 25% efficient | Under 8 kg | $170,000 today |
| **Never** | Full coverage, today's panels | 79 kg | $46,000 |

Keep panels off fuel tanks. Never count solar as required backup. The skeptic wants the battery everywhere. We agree, but 102 kg takes half the energy allowance, so reserve space until the airframe is lighter.

## What to prove next

| # | Test | Pass mark | Cost |
|---|---|---|---|
| 1 | Fix the scripts; reproduce the [Beaver seaplane study](https://www.mdpi.com/2226-4310/12/3/164), where solar saved fuel | Difference explained | $0 |
| 2 | Bend, heat and soak 12 cells | Under 5% power loss | $245 |
| 3 | Weigh 1 m² wired; moor it for a month | Under 3 kg; battery stays above half | $2,000, our guess |
| 4 | Tiles by the sea for a year | Under 5% loss | $1,000 to $3,000 |
| 5 | Small uncrewed seaplane, one wing tiled | No loose edges; drag measured | $3,000 to $8,000 |
| 6 | Hail, lightning, fire | No hole or flame | $5,000 to $20,000 |
| 7 | Emergency battery, cold, aged, dark | Full load for its rated time | Needs a quote |
| 8 | Roof section in a wind tunnel | No measurable added drag | Needs a quote |

**What would change our mind:** affordable flush panels under 1.5 kg/m² that last a year at sea. A [lighter airframe](breakthroughs.md) helps more.

## Answering the skeptic

We accept all [eight faults](8-skeptic.md). Energy weight and glide drag are corrected above.

- **Range of outcomes:** 20,000 random draws gave hydrogen -6.5 / -3.5 / -1.2 km (1 in 10, middle, 9 in 10). None reached the "high" +11.
- **Best-case price:** $1.1 million, not $134,000.
- **Report 3** counts climb sunlight but not climb weight. Corrected, 8 m² costs the turboprop 0.6 km, not 0.2.
- **Separate battery:** compared fairly, a 0.26 kg hydrogen gain becomes a 0.05 kg loss.
- **Afloat:** say "days", not "no limit".
- **Less engine idling** is the battery's benefit.

Small drones are solar's strongest case; study them separately. The scripts still contain these faults, which test 1 covers.

**Added 17:16 CST:** the skeptic's random-draw script was not saved, so it was rebuilt separately as [random_draws.py](../../../models/energy/random_draws.py). With 5,000 draws it gives hydrogen -6.5 / -3.6 / -1.3 km, close to the skeptic's result. Two draws in 100 gained range. Eight square metres on the turboprop gained range in 12 of 100.

## Provisional inputs and rerunning

Provisional: drag area, empty weight, panel weight and drag, most electrical loads. Edit [inputs.json](../../../models/energy/inputs.json), then:

```bash
source tools/setup/activate.sh
python models/energy/run_all.py --compare
```

## Corrections to older documents

| File, lines | Now |
|---|---|
| [decisions](../../decisions.md), 53 | 27 m² (15 to 54), not 34 |
| [Solar surfaces](../future-energy/5-solar-surfaces.md), 10, 11, 67, 100 | Large aircraft: 27 m², 17 kWh a day |
| Same, 132, 230 | 1 kg costs 63 W at 115 knots, not 92 |
| Same, 134, 211 | Electric-drive break-even: 0.8 kg/m², or 1.5 flush |
| [Plan](../next-think-tanks.md), 55, 56 | 0.8 / 2.6 / 11 kW; 6 km |
| Same, 58 | 320 kWh weighs 1,800 kg; we have 198 |
| Same, 61, 65 | 10 kWh supplies about 45 kW, not 300 |

## Open questions

- Can the hull be lighter?
- Do panels survive a water landing?
- Do four unread solar-skin patents affect us? Our routes need a lawyer's check.
