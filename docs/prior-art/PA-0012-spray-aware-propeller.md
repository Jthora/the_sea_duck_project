# Flying boat propeller that turns more slowly while sea spray is hitting it

| | |
|---|---|
| Disclosure number and version | PA-0012, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| Technical field | Flying boats, propeller control, erosion |
| Classification codes, to be confirmed | B64C 11/30, B64C 35/00, B64D 31/00, B64D 45/00 |
| Search words | propeller erosion, sea spray, water ingestion, constant-speed propeller, blade pitch, rpm, vibration, torque, taxiing, seaplane |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

## 1. Summary

Water drops wear a propeller much faster when its blades move faster. While a flying boat taxis or slows after landing, it needs little power, so the propeller can make the same push with fewer turns and more blade angle. A controller hears spray as rough noise on the gearbox, lowers the turns while the noise lasts, and adds up the wear. Full power is always returned at once when the pilot asks.

## 2. The problem

Bow spray can pass through the propellers during taxiing and landing. Salt drops roughen the front edges, which costs thrust and adds inspections. Pilots already use low propeller speed on water by habit, but they cannot measure the spray or its wear.

## 3. What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| [Slowing wind turbines in heavy rain](https://wes.copernicus.org/articles/3/729/2018/), 2018 | Lower blade speed during short, severe rain extends edge life | An aircraft propeller, with thrust, torque and takeoff rules |
| Rain sensors on wind turbines | Vibration can show rain | Tones from engine and gears are removed; hull speed is used |
| Seaplane handling practice | Low power and speed near spray | A measured score, automatic limits and a wear count |

## 4. Drawings

![Side view with propeller, spray path, sensors and controller](PA-0012-fig1.svg)

![Chart of wear rate against propeller speed for three exponents](PA-0012-fig2.svg)

![Three time strips showing hull speed, spray score and propeller speed on one trip](PA-0012-fig3.svg)

| Number | Part | Job |
|---|---|---|
| 10 | Constant-speed propeller | Changes blade angle to hold the chosen turns |
| 12 | Gearbox | Carries blade noise to the sensor |
| 14 | Accelerometer, or microphone, on the gearbox | Hears drops |
| 16 | Torque sensor | Second evidence |
| 18 | Controller | Scores spray and sets the target |
| 20 | Hull speed and water contact sensors | Show the phase of operation |
| 22 | Bow spray | |
| 24 | Wire to the propeller governor | Carries the target speed |

## 5. How it is built and how it works

**Parts.** A stud-mounted accelerometer (14) that reads to at least 20 kHz sits on the front of the gearbox (12). The engine's own torque signal (16) is used. The controller (18) changes only the target given to the normal governor, and only inside the engine and propeller makers' permitted ranges. Overspeed protection and feathering stay separate and always win.

**Making the dry map.** On a dry, calm day the crew runs the engine through a grid of propeller speeds and torques. At each point the controller stores the vibration energy between 0.5 and 20 kHz after removing steady tones. Tones are found by averaging the signal over many turns, using the shaft pulse; what remains is the rough part.

**Spray score.** Five to ten times a second, the controller compares the rough part with the dry map at the same speed and torque. The score is 10 × log₁₀(energy now ÷ dry energy), limited to between 0 and 10. A score counts as spray only if hull speed is 1 to 20 m/s, water contact is shown, and torque is also rougher or slightly higher than the map. Without that agreement, the controller reports a possible gearbox fault and does nothing.

**Lowering the turns.** When the score stays above 3 for one second:

1. Check that the present power is below the limit for the new speed. With a fixed torque limit, 80% speed allows at most 80% power. Keep at least 10% in hand.
2. Check that average blade lift coefficient stays below 0.7, so the blades do not stall at the larger angle.
3. Lower the target in steps of 2 to 5%, no faster than 5% a second, to a floor of 80 to 95%.
4. Pass quickly through any speed band that the maker prohibits. Never stay there.
5. Return in the same way after the score has been below 2 for five seconds.

**When it cannot act.** The controller is locked out above 70% power, during takeoff, in the air, while an engine has failed, and whenever reverse thrust is selected. Moving the power lever quickly forward cancels it. The governor then returns to full speed first and torque follows, so the limit is respected.

**Wear count.** Every second, the controller adds score × (blade tip speed ÷ full tip speed)^m. The exponent m starts at 7 and is corrected by weighing soft test strips bonded near the blade tip. Inspection is due at a chosen count, as well as at the maker's normal interval.

**Speeds to avoid.** The controller stores scores against hull speed, weight and wind direction. The display marks taxi speeds with high scores, so the pilot can go slightly slower or faster. A version for unmodified engines uses only this map and a suggested lever setting.

**What could go wrong.** A loose sensor reads low, so a tap test runs at start-up. Lower turns can change the push on one side, so both propellers move together unless the crew selects otherwise. Ice or rain can sound like spray, so the water-contact and speed checks remain active.

## 6. Sizes and settings

| Quantity | Unit | From | To | Preferred | Example | Basis |
|---|---|---|---|---|---|---|
| Reduction in turns | % | 2 | 35 | 5 to 20 | 20 | Estimate |
| Frequency band | kHz | 0.1 | 100 | 0.5 to 20 | 0.5 to 20 | Estimate |
| Updates | per second | 1 | 50 | 5 to 10 | 10 | Estimate |
| Score to act, score to stop | points | 1, 0.5 | 8, 7 | 3, 2 | 3, 2 | Estimate |
| Rate of change | % per second | 0.5 | 20 | 2 to 5 | 5 | Estimate |
| Hull speed when active | m/s | 0.5 | 25 | 1 to 20 | 1 to 20 | Estimate |
| Wear exponent m | none | 3 | 12 | 5 to 9 | 7 | Estimate, to be measured |
| Power lock-out | % | 40 | 95 | 60 to 80 | 70 | Estimate |

## 7. Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Sensing | Camera facing the propeller, with a lamp | Counts bright streaks; useful in daylight and dark |
| Sensing | Thin film that measures drops on a fixed strut behind the propeller | Its count replaces the vibration score |
| Sensing | Conductivity patch on the engine housing | Detects salt water but not rain |
| Control | Advice light only | The pilot moves the propeller lever |
| Control | Two or three fixed speeds instead of small steps | Simpler to approve |
| Drive | Electric propeller | Motor current replaces torque; changes can be faster |
| Drive | Helper propellers that stop and fold while the score is high | Main propellers supply the taxi push |
| Two engines | Slower propeller on the side the spray blows toward | Rudder limit is checked first |
| Blade | Replaceable edge strip | The count tells when to change it |
| Use | Rain in cruise | A separate map and a smaller reduction |
| Use | Hovercraft, airboats, large drones | New speed limits |

**Combinations that suit each other.** The score, turn reduction and wear count share one sensor. The avoided-speed map lowers exposure, and slower turns lower the damage from what remains.

## 8. Worked examples

The propeller is 3.32 m across with six blades averaging 0.25 m wide. Full speed is 1,360 turns a minute, so tip speed is π × 3.32 × 22.67 = 236 m/s. The engine limit is 783 kW (1,050 hp).

**Example 1 [calculated]. Taxiing at 6 m/s.** Our hull estimate needs 8.9 kN, or 4.45 kN from each propeller. Ideal power is 79 kW, and dividing by an assumed 70% gives 113 kW. Torque is 794 N·m at full speed and 993 N·m at 80%. The limit is 5,498 N·m, so there is ample room. Average blade lift coefficient rises from 0.16 to 0.24, well below 0.7. The slower tip moves at 189 m/s, and the wear rate falls to 0.8⁷ = 21%. If the exponent is 5 or 9, it falls to 33% or 13%.

**Example 2 [calculated]. Can spray be heard?** Assume 1 gram of water in each cubic metre, in 1 mm drops. About 154 m³ of air passes the propeller each second, carrying 0.15 kg of water, or 290,000 drops. Blade-pass tone is only 136 Hz. Throwing this water at the speed of the blade two-thirds of the way out takes about 3.8 kW, or 3% of the power. A torque sensor could show that, while drop noise fills a wide band.

**Example 3 [calculated from assumed scores]. One trip.** Taxi for five minutes each way at score 4, spend ten seconds of the takeoff at score 10, and fifteen seconds after landing at score 8. The unreduced count is 1,200 + 100 + 120 + 1,200 = 2,620. With 80% speed everywhere except takeoff, it is 0.21 × 2,520 + 100 = 629, a fall of 76%. Exponents of 5 and 9 give 65% and 83%.

## 9. Test results

No tests have been done. The first would run a drone propeller in water mist, compare sound with a dry run, and weigh soft strips on its blades.

## 10. Summary statements

1. A craft that moves on water may have a variable-pitch air propeller, a sensor whose signal shows water drops striking it, and a controller that lowers propeller speed and raises blade angle while drops are present and power demand is below a limit.
2. In statement 1, the signal may be vibration left after engine, gear and blade tones are removed.
3. In statement 1 or 2, water contact and hull speed may be needed before the controller acts.
4. In any earlier statement, reduction may be prevented during takeoff, in the air, after an engine failure or during a demand for high power.
5. In any earlier statement, a wear count may combine the drop signal with a power of blade speed between 3 and 12.
6. A method may comprise mapping the drop signal against hull speed, weight and wind, and showing taxi speeds to avoid.

## 11. Use of AI

AI tools searched, calculated, drew and drafted this text. A person has not yet checked it.

## 12. Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
