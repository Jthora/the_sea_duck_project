# Finding which compartment of a floating aircraft is leaking, and how long the crew has

| | |
|---|---|
| Disclosure number and version | PA-0011, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| Technical field | Flying boats, seaplanes, moored boats, flood detection |
| Classification codes, to be confirmed | B64C 35/00, B63B 43/00, B63B 79/00, G01M 3/00 |
| Search words | bilge alarm, flooding detection, leak location, draught, trim, heel, compartment, mooring, wing float, time to flood |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

## 1. Summary

A moored aircraft records how it floats, then watches for small changes. Water in each compartment sinks and tilts it in a different direction, so the change points to the compartment and to the weight of water. Simple wet strips give a second opinion. The system then forecasts when a door sill will reach its limit, and a planned tilt can estimate the height of the hole.

## 2. The problem

A slow leak overnight can go unseen. Bilge switches foul or fail, and a wet switch does not say how much water has entered or how much time remains.

## 3. What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| [Machine learning on ship flooding](https://arts.units.it/bitstream/11368/3024815/3/3024815_2021_MARSTRUCT_MachineLearning-Post_print.pdf) (search summary read) | Flooded compartments and time to flood estimated from heel, trim and sinking after damage | Slow leaks in a moored aircraft, mooring and wing-float corrections, a second sensor type and a tilt test |
| [Combined flood sensors on ships](https://strathprints.strath.ac.uk/72383/1/Karolius_etal_SOS_2020_Risk_based_sensor_fused_detection_of_flooding_casualties_for_emergency.pdf) (search summary read) | Several sensor types used together | The four-way comparison and actions below |
| Ship stability monitors from the 1980s | Draught and tilt measured continuously | They do not name a leaking space |

Finding flooded spaces from floating position is therefore known for ships. This text adds the details for a light moored aircraft.

## 4. Drawings

![Side and plan views of a hull with seven hull compartments and two floats](PA-0011-fig1.svg)

![Chart showing the direction of tilt for each flooded hull compartment](PA-0011-fig2.svg)

| Number | Part | Job |
|---|---|---|
| 10 | Bow compartment | |
| 12L, 12R | Front bottom compartments | |
| 14L, 14R | Rear bottom compartments | |
| 16, 18 | Front and rear stern compartments | |
| 20, 22 | Left and right wing floats | Keep the aircraft upright |
| 24 | Pressure sensors, three or more | Give depth, pitch and roll |
| 26 | Wet strips at two heights | Second evidence |
| 28 | Controller with tilt sensor and battery | Compares, decides and warns |
| 30 | Load pin in the mooring fitting | Measures mooring pull |

## 5. How it is built and how it works

**Parts.** Watertight walls divide the hull. Pressure sensors (24) sit behind holes in the hull bottom. The controller (28) contains a two-axis tilt sensor fixed near the balance point, away from engine heat. Each wet strip (26) is a pair of stainless contacts on an insulating plate, one 10 to 40 mm above the lowest point and one at 100 to 200 mm. Each compartment has a small pump that counts its strokes.

**Table of directions.** For 25, 50, 100, 200 and 400 kg of water in each compartment, a flotation program stores the changes in depth, pitch and roll. It includes the movement of water in part-filled spaces. The table is corrected once by placing a known weight, such as 100 kg, above each compartment.

**Starting reading.** After mooring, the controller averages for 10 to 60 minutes and stores the result. Pressure sensors measure depth from the water surface, so tide has no direct effect. The controller then removes:

- the downward pull of the mooring line, from load pin (30) and line angle;
- fuel used and cargo moved;
- wind tilt, from a small table of wind speed and direction;
- rain on the deck, by comparing readings before and after a shower;
- water density, if the aircraft moves between salt and fresh water.

**Finding the compartment.** Every 0.5 to 5 minutes the controller divides each remaining change by its normal error. For every compartment it finds the water weight whose stored changes fit best, then adds the misfit to a running score. A compartment is named when its score has beaten the others for a set time.

| Floating position | Wet strip | Meaning | Action |
|---|---|---|---|
| Changed | Wet, same place | Leak | Name the place, start its pump and warn |
| Changed | Dry | Blocked strip or unlisted load | Ask for an inspection; test the strip |
| Unchanged | Wet | Spray, rain or a small leak | Pump once and see whether it returns |
| Unchanged | Dry | Normal | Record |

**Time left.** Water flows through a hole at about *0.6 × area × √(2 × gravity × depth)*. The controller fits the area to the measured gain, steps forward 1 to 10 minutes at a time, updates the floating position and depth, and reports the time until a sill, door or float reaches its limit.

**Height of the hole.** Tilt the hull in 0.5° steps by moving water, fuel or people. Hold each step until the pump-stroke count gives a steady inflow. Inflow varies with √depth, so its square plotted against the change of depth is a straight line. The line reaches zero at the hole's height. Three readings check the straightness. The inside water must stay below the hole, or the difference in level is used instead.

**What could go wrong.** Sensor drift looks like a slow leak, so a weekly check compares the tilt sensor with the pressure sensors. Two leaks can imitate a third place. If two compartments fit almost equally well, both are shown and inspected.

## 6. Sizes and settings

| Quantity | Unit | From | To | Preferred | Example | Basis |
|---|---|---|---|---|---|---|
| Hull compartments | count | 3 | 20 | 6 to 14 | 7 | Layout |
| Depth error after averaging | mm | 0.2 | 5 | below 1 | 1 | Estimate |
| Tilt error after averaging | degrees | 0.002 | 0.1 | 0.01 to 0.03 | 0.02 | Estimate |
| Averaging time | min | 1 | 120 | 10 to 60 | 30 | Estimate |
| Update time | min | 0.1 | 30 | 0.5 to 5 | 1 | Estimate |
| Smallest leak named in the hull | kg | 25 | 400 | 100 to 200 | 100 | Calculated below |
| Planned tilt | degrees | 0.2 | 3 | 0.5 to 1.5 | 1.0 | Calculated below |

## 7. Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Sensors | Tilt sensors only | The weight is less certain; strips choose between similar places |
| Sensors | Sound sensor for dripping, or small sonar level gauges | They replace the wet strips |
| Extra evidence | Natural roll period | Loose water lengthens it; time ten small rolls |
| Extra evidence | Low air pressure in each compartment | Pump to 1 to 5 kPa and time its fall |
| Structure | Printed channels leading each compartment to one visible drain | One strip per drain |
| Power | Small solar panel and battery | Wakes once a minute while aircraft power is off |
| Decision | Nearest direction, weighted fit, running score or trained classifier | All use the same table |
| Warning | Light, horn, phone message or radio | The message gives place, weight, rate and time |
| Action | Move cargo or bow water to lift the leak above the surface | The flotation program chooses the direction |
| Vehicle | Boat, pontoon, floating dock or fuel barge | New table |

**Combinations that suit each other.** The compartment finder and tilt test work together because the first says which pump to count. The finder and forecast share one flotation program.

## 8. Worked examples

The aircraft weighs 7,300 kg and rests lightly on its right float. The model includes hull and floats in calm sea water.

**Example 1 [calculated]. Changes caused by 100 kg of water.**

| Compartment | Sinks, mm | Pitch, degrees | Roll, degrees |
|---|---|---|---|
| Bow (10) | 4.9 | −0.188 | −0.005 |
| Front left (12L) | 5.2 | −0.069 | −0.072 |
| Front right (12R) | 4.6 | −0.074 | +0.019 |
| Rear left (14L) | 5.1 | +0.006 | −0.084 |
| Rear right (14R) | 4.5 | +0.002 | +0.007 |
| Stern front (16) | 4.7 | +0.080 | −0.048 |
| Stern rear (18) | 4.6 | +0.148 | −0.058 |

Positive pitch is tail-down and positive roll is right side down.

*Hand check for the stern rear:* 1,025 kg/m³ × 20.4 m² × 0.0046 m = 96 kg. The distance behind the tilt centre is 180,000 kg·m per radian × 0.00258 radians ÷ 100 kg = 4.6 m. Added to 7.56 m, this gives 12.2 m from the nose, which is where the water was placed.

**Example 2 [calculated]. How often the place is right.** We added random errors of 1 mm and 0.02° and repeated each case 400 times. With 200 kg, the correct hull compartment was named in 98 to 100% of cases. With 100 kg it was 82 to 99%, and with 50 kg only 48 to 86%. Smaller hull leaks therefore need the wet strips. For 25 kg in either wing float, every case was correct.

A leaking float has a second sign. With 40 kg in the raised left float, the aircraft no longer rested on the right float and tipped to the left.

**Example 3 [calculated]. Time left.** A 20 mm² hole lies 0.23 m under water in the stern rear compartment. The sum gives 400 kg after 4 hours and 849 kg after 8 hours. The sill falls from 387 to 200 mm above still water after about 9.5 hours. A 5 mm² hole takes about 38 hours. The rising inside water was ignored, which shortens the forecast.

**Example 4 [calculated]. Height of a hole.** Inflow is 107 kg an hour. Tilting by 1.0° puts a hole 5 m behind the tilt centre 87 mm deeper, and inflow rises to 122 kg an hour. Depth = 87 ÷ ((122 ÷ 107.4)² − 1) = 300 mm. An error of 2% in each inflow changes this by about 80 mm, so larger tilts and longer counts help.

## 9. Test results

No tests have been done. The first would add measured water to chosen compartments of a 1:10 hull.

## 10. Summary statements

1. A floating aircraft may have watertight compartments, sensors giving its floating position, and a controller that compares changes since mooring with stored changes for each compartment, and names a compartment and a weight of water.
2. In statement 1, the controller may first remove changes caused by mooring pull, wind, fuel, cargo or rain.
3. In statement 1 or 2, wet sensors may give an independent answer, and different actions may follow when the two agree or disagree.
4. In any earlier statement, the controller may forecast when a sill, door or float will reach a limit.
5. A method may comprise measuring inflow at two or more tilts and calculating the height of a hole from the squares of the inflows.

## 11. Use of AI

AI tools searched, calculated, drew and drafted this text. A person has not yet checked it.

## 12. Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
