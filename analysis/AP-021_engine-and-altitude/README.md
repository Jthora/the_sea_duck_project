# AP-021: real engines, and is it worth flying high?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 22:30 to 22:52 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**A certified engine can replace the invented one, and flying higher really does save fuel.** The best we found is the GE CT7-9C, a turboprop family used on the Saab 340 and CN-235. On the 650 nm trip to the Galápagos and back without refuelling, two of them deliver about 1,290 kg of cargo at 15 tonnes and 1,940 kg at 17 tonnes. Cruise is at 5,400 m, in expected conditions. The 17-tonne figure needs a wing 2.7 m longer than the one in [AP-018](../AP-018_aircraft-generator/README.md).

Climbing from 3,000 m to 5,400 m adds 500 to 720 kg of cargo with the first eight engines below. AP-018's estimate for 6,000 m was about 600 kg. For 6,000 m we now find 600 to 870 kg.

There is a cost to this news: **AP-018's fuel formula is too kind to the PT6A.** At the same power, a real one burns 20% more at 3,000 m and 14% more at 6,000 m. Earlier packages that share the formula are affected too.

## The engines, ranked

Cargo in kg at 5,400 m, for the better of two wings. "Strict", "expected" and "adverse" are AP-018's reserves and winds. Every engine must meet the one-engine climb slopes of [14 CFR 25.121](https://www.ecfr.gov/current/title-14/section-25.121) on a 30 °C day. Where it cannot, the aircraft takes off lighter.

| Engine | Takeoff power, held up to | Weight each | 15 t: strict / expected / adverse | 17 t: strict / expected / adverse |
|---|---|---|---|---|
| **1. GE CT7-9C** | 1,394 kW, 35 °C | 365 kg | **854 / 1,286 / 752** | **1,485 / 1,940 / 1,374** (long wing) |
| **2. GE CT7-9C3** | 1,305 kW, 38.5 °C | 366 kg | 843 / 1,258 / 740 (long wing) | 857 / 1,301 / 746 (long wing, 16.2 t) |
| **3. PW121** | 1,603 kW, 26 °C | 423 kg | 60 / 540 / -57 | 831 / 1,341 / 709 |
| 4. PT6A-67F | 1,268 kW, 32 °C | 259 kg | 657 / 1,134 / 540 (long wing) | 209 / 712 / 85 (long wing, 15.7 t) |
| 5. PW120A | 1,491 kW, 28 °C | 423 kg | 232 / 699 / 120 | 850 / 1,343 / 728 (long wing) |
| 6. PW119C | 1,625 kW, 36 °C | 411 kg | -41 / 452 / -155 | 734 / 1,258 / 609 |
| 7. PW118A | 1,342 kW, 42 °C | 393 kg | 410 / 876 / 297 | 617 / 1,106 / 495 (long wing, 16.6 t) |
| 8. PW123AF | 1,775 kW, 35 °C | 450 kg | -215 / 270 / -324 | 568 / 1,087 / 449 |
| 9. TPE331-14GR | 1,230 kW, not found | 287 kg | 367 / 826 / 257 (long wing, 14.7 t) | too small |
| 10. PW127XT-M | 2,051 kW, 39 °C | 495 kg | -618 / -123 / -727 | 178 / 697 / 60 |

A negative number means the trip fails even when empty. The order weighs both sizes. Differences under about 200 kg are smaller than our uncertainty.

- **CT7-9C.** It wins because it wastes little fuel at part power and is light for its power. The published fuel figure belongs to its sister, the CT7-9D. **We could not confirm that new ones are still made.**
- **PT6A-67F.** The lightest choice, and good up to about 15 tonnes. It burns the most fuel per kilowatt.
- **PW123AF.** The engine named for the [DHC-515 firefighting amphibian](https://dehavilland.com/?p=3928), so its maker already supports it on a flying boat. It is too big for 17 tonnes. At 20 tonnes our sums give it 2,310 kg.
- **GE Catalyst does not fit.** It gives 969 kW, enough for about 11 tonnes with two (estimate). Europe approved it this month for [single-engine aircraft only](https://www.flightglobal.com/business-general-aviation/2026/12/easa-approves-catalyst-and-pt9a-turboprop-engines/).

All 34 engine versions, with each figure marked sourced, derived or not found, are in [engines.csv](inputs/engines.csv).

**Against the invented engine:** at 15 tonnes and 6,000 m, in the same trip sum, it delivers 1,349 kg and the CT7-9C 1,392 kg.

## Does flying high pay?

A turbine burns fuel just to keep turning, even before it drives the propeller. Thin air shrinks that part. We fitted this to the published cruise tables of the [PC-12 handbook](https://www.antennahouse.com/hubfs/PDFS/PDF%20Samples/aircraftmanual-SVG-CGM.pdf).

| Height | Fuel per hour for 390 kW, PT6A-67P | AP-018's formula | Cargo, CT7-9C at 15 t | Cargo, CT7-9C at 17 t, long wing |
|---|---|---|---|---|
| 3,000 m | 175 kg | 146 kg | 768 kg | 1,404 kg |
| 4,500 m | 161 kg | | 1,105 kg | 1,755 kg |
| 5,400 m | 154 kg | | 1,286 kg | 1,940 kg |
| 6,000 m | 149 kg | 131 kg | 1,392 kg | 2,049 kg |

These sums include the climb. At 17 tonnes it takes 200 kg of fuel to reach 5,400 m and 95 kg to reach 3,000 m, and part of that comes back as distance flown. They also include air 14.5 °C hotter than the standard tables assume, which is what balloons measure over San Cristóbal. The hot air costs only about 20 kg of cargo.

**We suggest 5,400 m (17,700 ft) as the limit.** The FAA finds very little evidence of decompression sickness below [18,000 ft](https://www.faa.gov/pilots/safety/pilotsafetybrochures/Altitude-Induced_Decompression_Sickness.pdf) and calls it a risk on every unpressurised flight above that. The last 600 m would add about 105 kg.

### Oxygen

| Rule | What it asks of an unpressurised cargo aircraft |
|---|---|
| [91.211](https://www.ecfr.gov/current/title-14/section-91.211), private flights | Crew oxygen above 12,500 ft after 30 minutes, and always above 14,000 ft |
| [135.89](https://www.ecfr.gov/current/title-14/section-135.89), paid flights | Pilots use oxygen above 10,000 ft after 30 minutes, and always above 12,000 ft |
| [135.157](https://www.ecfr.gov/current/title-14/section-135.157) | Pilots can see how much is left and whether it is flowing |
| [25.1441](https://www.ecfr.gov/current/title-14/section-25.1441) and [25.1443](https://www.ecfr.gov/current/title-14/section-25.1443) | A safe system, a gauge, and a minimum flow |

By that minimum flow, two pilots need about 1,860 litres for nine hours at 5,400 m, which weighs 2.7 kg. We allow 25 kg for bottles, masks and spare gas (estimate). At this economical speed the round trip takes over nine hours, so wearing masks all day is the real burden.

### Wind on the way home

| Pressure level | Height | Average | One day in ten above |
|---|---|---|---|
| 700 hPa | about 3,000 m | 8.2 knots | 17.0 knots |
| 500 hPa | about 5,600 m | 6.5 knots | 19.6 knots |
| 400 hPa | about 7,200 m | 4.4 knots | 20.8 knots |

These are headwinds from about 3,500 [NOAA balloon flights](https://www.ncei.noaa.gov/data/integrated-global-radiosonde-archive/access/data-por/ECM00084008-data.txt.zip) at each level, 1967 to 2018. Wind neither helps nor spoils the case for height: using these values changes cargo by less than 50 kg.

## Resting one engine instead

| Option, expected conditions | CT7-9C, 15 t | PW123AF, 17 t |
|---|---|---|
| Both engines, 3,000 m | 768 kg | 389 kg |
| One resting, 3,000 m | 1,261 kg | 1,078 kg |
| One resting, 4,500 m | not enough power | 1,314 kg |
| Both engines, 5,400 m | **1,286 kg** | 1,087 kg |

**Fly high first.** For the right-sized engine it earns the same as resting one, and both engines stay running over the ocean. Resting an engine only wins with engines that are too big. The two methods hardly combine, because one CT7 cannot hold 4,500 m.

- **Rules.** We found no US rule that plainly allows or forbids it. [25.903](https://www.ecfr.gov/current/title-14/section-25.903) requires a proven way to restart in flight, and one engine's failure must not need immediate action by the crew. That second point is hard to meet with the other engine stopped. Airlines must head for the nearest suitable airport after [stopping an engine to prevent damage](https://www.ecfr.gov/current/title-14/section-121.565), which is a different case.
- **Practice.** Pilots on a [forum](https://www.pprune.org/pacific-general-aviation-questions/536998-p3-orion-ops-2.html) describe P-3 patrol aircraft doing it, but those have four engines. Airbus is preparing it for a twin helicopter, with a [battery restart in 5 to 7 seconds](https://www.flightglobal.com/helicopters/2024/12/airbus-prepares-the-ground-for-eco-mode-introduction-with-automated-safety-systems/).
- **Patents.** A [Textron patent](https://patents.google.com/patent/US12214870B2/en) covers fast restart after reduced-engine flight. We have not read its claims. The open route is flying high with both engines running. **Needs a patent lawyer's check.**

## Problems, solutions and free tests

| Problem | Solution | Free test |
|---|---|---|
| Fuel use in AP-018 and earlier packages is too low | Use `engine.py` in the generator | Predict the fuel of a second published trip before looking it up. Pass: within 5% |
| The CT7-9C may be out of production | Keep a standard mounting that also takes the PW121 or PW123AF | Ask the maker, once a maintainer approves the contact |
| We assume the CT7-9C burns what the CT7-9D does | Find the CT7-9C's own part-power figures | Our rule already predicts the CT7-9D at 15,000 ft within 1%. Repeat for the CT7-9C |
| At 17 tonnes the CT7-9C just climbs with the 32.5 m wing at 16.1 tonnes | Lengthen the wing to 35.2 m | Check bending and flutter of the longer wing |
| Nine hours on oxygen masks | A small pressurised cockpit, or cruise at 3,000 m on the outbound leg | Weigh a cockpit capsule on paper. Drop it above 200 kg |
| After an engine failure at full weight, a 17-tonne CT7 aircraft holds only about 1,300 m | Plan the route over water, and drift down | Step through a failure at every point of the route |
| Large engines idle wastefully | Match engine to size. Do not buy spare power | Done here. The PW127XT-M loses to smaller engines at both sizes |

## What the generator needs

1. Replace `burn` with fuel from `engine.py`: a keep-turning part that shrinks with pressure, plus a part that follows power.
2. Use air 14.5 °C hotter than standard for this route.
3. Take each engine's own temperature limit. Today every engine loses 5% at 30 °C.
4. Limit cruise power by height and temperature.
5. Fly the climb and descent, and keep reserves at 3,000 m.
6. Add 25 kg of oxygen only above 3,048 m, and stop at 5,400 m.
7. Use the CT7-9C as the default, with a wing aspect ratio of 12 at 17 tonnes.

## The package

1. **Claim.** A certified engine delivers at least as much cargo as AP-018's invented one, and cruise at 5,400 m beats 3,000 m by at least 400 kg. **Supported by calculation only.**
2. **Decision.** Engine class, aircraft size and cruise height. If wrong, the first aircraft carries several hundred kilograms less.
3. **Requirement.** GOAL-4.
4. **Design.** AP-018's PACKAGE kit without its engine gain: smoother skin, and a water weight limit at 80% of the runway limit. Wing loading 165 kg/m². Aspect ratio (length against width) 10.25, or 12 for "long wing". The generator as first published.
5. **Method.** [engine.py](engine.py) fits fuel and power. [trips.py](trips.py) steps through taxi, climb, cruise, descent, unloading, the flight home and reserves. [winds.py](winds.py) reads the balloon records.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Power, temperature limits, weights | see [engines.csv](inputs/engines.csv) | kW, °C, kg | EASA certificates IM.E.008, 010 and 041 | certified |
   | CT7 fuel at takeoff | 0.461 | lb/hp/h | [university table](https://engineering.purdue.edu/~propulsi/propulsion/jets/tprops/ct7.html) | ±5% est |
   | PW100 fuel at takeoff | 0.459 to 0.498 | lb/hp/h | encyclopedia and university tables | ±5% est |
   | Keep-turning share of full fuel flow | PT6A 28%, CT7 23.5%, PW100 26% | | PC-12 handbook, [NASA TM-100991](https://ntrs.nasa.gov/citations/19880016994), estimate | 21 to 28% |
   | Fuel lost to inlet, bleed air and generator | 5 | % | estimate | 0 to 10% |
   | Oxygen system | 25 | kg | estimate | 15 to 40 kg |

7. **Assumptions.** All engines lose power and fuel flow with height as the PT6A-67P does. The PW121 burns what the PW120 does. Taxi and takeoff use 0.3% of weight (estimate). Propeller size follows power, as in AP-018.
8. **Verification.** With AP-018's own fuel formula and standard air, our trip sum gives 1,349 kg at 6,000 m. AP-018 gives 1,238 kg. **Our sum is about 110 kg kinder,** at least partly because it flies the climb and keeps reserves lower down. The wind script repeats [AP-016](../AP-016_galapagos-benchmark/README.md)'s 8 knots.
9. **Validation.**

   | Check, not used in the fit | Predicted | Published |
   |---|---|---|
   | CT7-9D at 15,000 ft | 0.416 lb/hp/h | 0.413 |
   | US Army RC-12N handbook, PT6A-67, 465 cruise points | 2.0% high on average, 5.6% at worst | |
   | [Dash 8-100](https://aircraft-commerce.com/wp-content/uploads/aircraft-commerce-docs/Aircraft%20guides/DASH%208%20&%20Q%20SERIES/ISSUE63_DASH8FUEL.pdf), 390 nm | 801 to 896 kg | about 863 kg |

   The fit itself is within 1.5% at all 52 points. The Dash 8 check is weak, because we had to guess its drag. We did not save the RC-12N table, because we could not see that manual's distribution notice. Nobody can repeat that check from these files alone. No PW100 part-power data was found.
10. **Result.** [trips.json](results/trips.json), [engine_check.json](results/engine_check.json) and [winds.json](results/winds.json).
11. **Sensitivity**, 17 tonnes, expected, 5,400 m. Installation loss of 0 or 10%: 2,118 or 1,763 kg. Keep-turning share of 21 or 28%: 1,335 or 1,153 kg with the shorter wing. Each kilogram of empty weight costs a kilogram of cargo.
12. **Limits.** AP-018's weight and drag estimates carry over, and they matter more than the engine. No sums for noise, salt, cost, spare parts or propeller approval. Climb checks are screening, not compliance. Not for flight planning, building or flying.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-021_engine-and-altitude/engine.py    # 2 s
python analysis/AP-021_engine-and-altitude/trips.py     # 32 s
```

The wind script needs a 3 MB download. Its first lines give the commands.
