# Avionics and electrical power

*Research report. Started 2026-12-29 16:33 CST, finished 2026-12-29 16:50 CST. Later corrections are in [decisions](../../decisions.md).*

**We now have an electrical system that someone else can recalculate, and a simulated cockpit that shows our warnings working. They are first proposals, and most of the watts are guesses.** The first aircraft should buy its certified flight displays, radios and autopilot. Our own work belongs in warnings for the wheels, hull flooding and ramp.

Open the [cockpit replay](../../../models/systems/cockpit_replay.html), or see [how to run everything](../../../models/systems/README.md). **The aircraft flying is a Twin Otter stand-in** with fixed wheels and no hull.

## How much power it needs

The [load table](../../../models/systems/electrical_loads.csv) lists 60 electrical users.

| Situation | Average power |
|---|---|
| Day cruise | 1,288 W |
| Night cruise in ice | 4,213 W |
| Same, one generator lost, less important items off | 2,735 W |
| Both generators lost, essentials only | 786 W |
| Afloat after an emergency landing, no pumps | 82 W |
| Moored | 21 W, or 504 Wh a day |
| Parked | 9 W, or 213 Wh a day |

**Generators.** One must carry 122 A at 28 V with 25% growth. A 200 A unit would do, but the ice-protection loads are weak guesses. We propose 300 A, since doubling every load would need 195 A.

**Batteries.** We propose two main batteries and a survival battery high in the cabin roof, each 26 V and 44 Ah. Together they weigh 70.5 kg (155 lb). We count on 75% of their capacity.

- One main battery runs the essentials for 54 minutes if the crew takes five minutes to switch things off. That meets the 30 minutes in the 2016 US small-aircraft rules, section 23.1353(h).
- Both run them for 121 minutes. **If our loads are 25% low, that falls to 94 minutes and misses our own proposed two-hour target for flights over the sea.** Solution: larger batteries or a third power source. Test: discharge a cold, aged battery.
- The survival battery runs radios, lights and detectors for 10.7 hours, or 4.9 hours with one bilge pump.

One pump keeps up with a hole 32 mm wide, half a metre down. Watertight compartments must handle a torn hull. Test: flood each one in a model, then in a tank.

## The wiring proposal

![Power diagram with two main buses, two essential buses and a survival bus](../../../models/systems/one_line_power.svg)

A bus is a shared connection that feeds many circuits. Our first drawing had one essential bus, and our own hazard review showed that a single short circuit could darken both main screens and stop both warning computers. The new drawing splits it. Test: short each bus on a bench rig.

There is also a [system diagram](../../../models/systems/system_diagram.svg) and a [hazard list](../../../models/systems/hazards.csv). We rate 10 of its 26 failures catastrophic. **No engineer has reviewed them.**

## What the cockpit showed

In the main scenario, both generators fail at night and the pilot then lowers the wheels for a water landing.

| Height | What happened |
|---|---|
| 1,000 ft (305 m) | The computer asks: land or water? |
| 800 ft (244 m) | Amber caution: wheels are down |
| 500 ft (152 m) | Red warning: go around |
| About 380 ft (116 m) | Wheels are up and the warning clears |

We assumed five seconds to react and 12 for the wheels to move. Other scenarios cover an ignored warning, a normal landing and a failed ramp lock. All 20 automatic tests pass, including a check that reproduces NASA's essential-load total for its [X-57 aircraft](https://ntrs.nasa.gov/citations/20230015691) within 0.3 Wh.

This hazard kills people. In a [2019 Alaska accident](https://data.ntsb.gov/carol-repgen/api/Aviation/ReportMain/GenerateNewestReport/99461/pdf), an amphibious Cessna landed on water with its wheels down and a passenger drowned. Its warning had been out of adjustment for years, so ours needs a self-test before each flight.

**Patents.** An active patent ([US 9,586,694](https://patents.google.com/patent/US9586694B2/en)) senses the surface using two transceivers of different wavelengths. Our open alternative leaves both out: the pilot chooses land or water, and the computer compares that with the wheels. An [expired 1982 filing](https://patents.google.com/patent/US4516124A/en) describes this method. A lawyer should check.

## Buy, adapt or make

See the [full table](../../../models/systems/buy_adapt_make.csv) of 16 items.

| Choice | Items | Cost found |
|---|---|---|
| Buy | Displays, sensors, navigator, autopilot, generators, batteries | One navigator: [$19,070](https://www8.garmin.com/aviation/brochures/Experimental%20Pricing%20Sheet%20072024.pdf), the 2024 price for experimental aircraft. King Air display retrofit: from about $200,000, undated, search text only |
| Adapt | Wheels-and-water warning | $4,995 plus $1,300 to $1,500 fitting in 2017, search text only |
| Make | Hull and ramp warnings, wiring harness, simulator | Prototype parts: $500 to $2,000 (our estimate) |

Small uncrewed test aircraft can use open software: PX4 (BSD licence), ArduPilot (GPL) and pyEfis displays (GPL). Under GPL, anyone who receives the program must be able to get its source.

**Writing certified software** means tracing every requirement to code and tests, with independent checks for serious functions. One [published set of productivity figures](https://betterembsw.blogspot.com/2018/10/cost-of-highly-safety-critical-software.html) suggests 50 to 130 person-days for 2,000 lines at the "major" level, and 170 to 670 at the "catastrophic" level. The line count is our guess. Hardware and approval cost extra.

## How far from a serious conversation?

A partner can already repeat our sums. These gaps remain:

| Gap | Solution | Proof |
|---|---|---|
| Only 25% of emergency watts, and 6% in night ice, come from measurements or data sheets | Ask suppliers, once the owner approves contact | At least 80% of watts sourced |
| Hazards unreviewed | Pay a systems safety engineer | Signed comments on every row |
| Cockpit flies the wrong aircraft | Add our own flight and hull model | Match published seaplane data |
| Warning heights are guesses | Pilots try them in the simulator | Response times and false alarms recorded |
| No hardware | Bench rig with real sensors and batteries | Salt, cold and short-circuit results |

The first, third and fourth are mostly computer work, plus supplier and pilot time. Closing them and getting the hazard review would pass the "pipe dream" test for this subject. The equipment would still be far from approval.

**These steps cannot be digital:** vibration, salt, lightning, radio-interference and battery-fire tests, installation inspection, and flight tests.

## Requirements we suggest

1. The crew shall confirm land or water before every landing.
2. A single electrical fault shall leave one main display, one radio and one warning computer working.
3. Essential loads shall run for 30 minutes on one main battery, and two hours on both.
4. Survival loads without pumps shall run for eight hours afloat.
5. The aircraft shall warn before takeoff if the ramp lock sensors disagree.

## What we could not confirm

- Generator and battery ratings for similar aircraft, and several certified equipment prices.
- The X-57 takeoff weight used to scale wheel and flap power.
- Patent status, taken from Google Patents.
- One Australian accident report, which refused access.
- Wire heating. Our sizes cover voltage drop only and list about 37 kg of main copper.
