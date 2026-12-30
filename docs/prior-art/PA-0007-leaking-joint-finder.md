# Finding which hull joint leaks by comparing air flow at the two ends of one line

| | |
|---|---|
| Disclosure number and version | PA-0007, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Leak testing of sectional hulls |
| Classification codes (to confirm) | G01M 3/28, B64F 5/60, B64C 35/00 |
| Search words | Leak location, double seal, seal groove, test port, flying boat hull, boat hull joint, flow restrictor |
| Licence | Not decided |

## 1. Summary

Each hull joint has two seals with a small open groove between them. The grooves are joined in a chain through equal narrow tubes, called restrictors. A pump draws gentle suction at both ends, and two flow meters show how the leaking air divides. The ratio names the leaking joint, whatever the leak's size. Extra taps separate two leaks.

## 2. The problem

A hull made from printed sections has many joints. A sensor and wire at every joint would add weight and faults. A single pressure test does not show where the leak is.

## 3. What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| [Murray loop](https://en.wikipedia.org/wiki/Murray_loop_bridge) | A ratio of electrical resistances locates a cable fault | Air flow through equal restrictors, giving a joint number |
| [NASA seal check](https://www.techbriefs.com/component/content/article/19913-msc-24680-1) | The space between two seal beads of a spacecraft hatch has a leak test port | Many joints share one line and two meters |

Locating a pipeline leak from both ends is also old.

## 4. Drawings

![Chain of twelve joints with restrictors, end meters and two taps](PA-0007-fig1.svg)

![Section through one hull joint, with two seals and the groove between them](PA-0007-fig2.svg)

| Number | Part | Material or type | Job |
|---|---|---|---|
| 20, 21 | Outer and inner seals | Rubber cord or lip seal | Keep water and air out of the groove |
| 22 | Groove | 4 x 2.5 mm, open face | Collects any leak around the joint |
| 23 | Restrictor | Fine steel or plastic tube, drilled jet or printed channel | Sets equal resistance between joints |
| 24 | Tap | T-piece with a shut-off valve on each side | Splits the chain |
| 25 | End station | Suction pump, regulator, flow meter | Measures flow A or B |
| 26 | Port | Threaded, with filter | Connects groove and line |
| 27 | Bolt | On the dry side of the inner seal | Keeps bolt holes out of the leak path |
| 28, 29, 30 | Flanges and hull skin | As the hull | Form the joint |

## 5. How it is built and how it works

**Parts and connections.** The groove runs right round the hull and is open to the line. It is formed between two separate parts, not sealed inside either one. One port is at the top and the other at the bottom, so air reaches any point by two routes. The line leaves joint 1 at the bottom port, passes through a restrictor, and enters joint 2 at the top port, and so on. One restrictor also sits at each end. A chain of *N* joints therefore has *N* + 1 restrictors.

**How the joint is named.** Air entering at joint *k* divides between the two directions. The end with fewer restrictors gets more. With equal restrictors:

*k = (N + 1) x flow B / (flow A + flow B)*, counted from end A.

If the restrictors differ, measure each once. The leak is then at the joint where (resistance from A to the joint) / (total resistance) is nearest to flow B / (flow A + flow B). The sum of the flows shows how big the leak is.

**How to test the hull.**

1. Open the low drains, then blow dry air through at 5 kPa until the meters steady. A water plug in a 0.3 mm tube needs about 1 kPa to move.
2. Close the drains. Apply 10 kPa suction at A, B and every tap together, with all chain valves open.
3. Wait until readings change by less than 2% in 30 seconds.
4. Subtract the flows recorded when the hull was known to be tight.
5. If only two neighbouring stations show flow, the leak lies between them. Apply the same formula to that part of the chain, counting its own restrictors. If one tap alone shows flow, the leak is at its own joint.
6. Flow in two separate parts means at least two leaks. Work out each part by itself.
7. To check for two leaks inside one part, close its valves, then connect a hand-held meter to each joint's spare port in turn.
8. Open a small calibrated leak at a known joint. The system passes if it names that joint.

With only two meters, move one from tap to tap while the other stations stay at the same suction.

**Why the taps are needed.** Two equal leaks at joints 3 and 9 give end readings that point to joint 6, where nothing is wrong. Taps separate them (Example 2). They also save time, because the grooves empty through fewer restrictors.

**What could go wrong and the remedy.**

| Failure | Sign | Answer |
|---|---|---|
| Water in a restrictor | Almost no flow on one side, slow settling | Blow dry and repeat |
| Blocked restrictor | Known test leak is misplaced | Clean or replace, then measure it |
| All seals seep slightly | Middle joint is always named | Subtract the tight-hull readings |
| Leak in a tube between joints | Result falls between two whole numbers | Soap the tube and fittings |

In use, the line is closed at both ends and low points drain into the hold through valves.

**Two small leaks in one part.** Fit a tap at every fourth joint and apply suction at each tap in turn. In our sum, the end readings for two small leaks differed by only 1% from those for one larger leak, so the taps, not the end readings, tell them apart.

## 6. Sizes and settings

| Quantity | Unit | Works from | Works to | Preferred | Example value | Basis |
|---|---|---|---|---|---|---|
| Joints per chain | count | 4 | 40 | 6 to 16 | 12 | Position error grows with number |
| Joints between taps | count | 2 | 10 | 3 to 5 | 4 | Calculated |
| Restrictor bore | mm | 0.2 | 0.5 | 0.25 to 0.4 | 0.3 | Smooth flow, calculated |
| Restrictor length | mm | 50 | 300 | 80 to 150 | 100 | Same |
| Suction or pressure | kPa | 2 | 20 | 5 to 12 | 10 | Gentle on seals, estimated |
| Groove section | mm² | 3 | 30 | 6 to 15 | 10 | At least 50 times easier to flow through than a restrictor |
| Flow meter error | % | 1 | 5 | 1 to 3 | 3 | Estimated |

## 7. Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Direction | Pressure in place of suction | Soap water then confirms the place; keep below the seals' lifting pressure |
| Restrictors | Unequal, in a known pattern | Use measured resistances; put larger steps near likely leaks |
| Meter | Bubble counter or floating ball | Lower cost; use longer settling times |
| Fluid | Water, dyed water or helium | Water needs wider tubes; helium needs a detector at each station |
| Layout | Ring chain with both ends at one panel | Add one return tube wider than 3 mm |
| Layout | Separate chains for bow, middle and stern | One panel switches between them |
| Joints covered | Windows, wheel wells, hatches and ramp seals | Each needs two seals and a port |
| Tap type | Self-sealing push-in ports with a pinch clamp | Saves permanent valves |
| Making | Restrictors printed in a replaceable cartridge | Measure each cartridge and mark its resistance |
| Control | Timed daily check while moored | A small pump runs the steps and stores the ratio |
| Other uses | Boats, tanks, pontoons, pipelines with double seals | Resize restrictors for the groove volume |

**Combinations that work together:** a daily check with taps gives each joint a history, so a worsening seal is seen early. A pressure test with soap water then finds the spot on that joint.

## 8. Worked examples

**Example 1 [calculated]. Hull of an 8,618 kg, 22.9 m span amphibious aircraft with 12 joints.** Each groove runs about 10 m round the hull (estimate). A restrictor of 0.3 mm bore and 100 mm length passes 66 mL per minute at 10 kPa. The Reynolds number is 309, so the flow is smooth. A 10 mm² groove is about 800 times easier to flow through, so position around the hull has little effect.

The meters show 8.0 mL per minute at A and 5.0 at B. The joint is 13 x 5.0 / 13.0 = 5. The same small leak would pass about 13 / 55 = 0.24 mL of water per minute, because water is about 55 times thicker than air.

Each groove holds about 100 mL. Slowest settling time is about 155 seconds with suction at the ends only, and about 24 seconds with taps at joints 4 and 8. Waiting five times as long takes about 13 or 2 minutes.

In 4,000 simulated single leaks, with 3% meter error and 10% variation between restrictors, the formula named the right joint 98.7% of the time. With measured restrictors, it was always right.

**Example 2 [calculated]. Two equal leaks, at joints 3 and 9.** Each leak has 20 times the resistance of a restrictor. The ends alone show 3.04 and 2.58 mL per minute, giving 13 x 2.58 / 5.62 = 6.0, which is wrong. With suction at the taps, the readings are A 0.79, T4 2.38, T8 2.54 and B 0.63. The first part has four restrictors: 4 x 2.38 / 3.17 = 3.0. The last has five: 8 + 5 x 0.63 / 3.17 = 9.0. Both joints are found.

**Example 3 [not yet tried]. Bench model.** Join eight T-pieces with nine equal syringe needles. Cap the side arms. Open a pinhole in one cap at a time, then in two, and count bubbles at each end.

## 9. Test results

No physical tests have been done. The simulation uses fixed resistances and ignores water, temperature change and losses at tube ends.

## 10. Summary statements

1. A leak finder comprising joints that each have two seals and a groove between them, restrictors that connect the grooves in a chain, and flow measurement at both ends, in which the ratio of the two flows identifies the leaking joint.
2. The leak finder of statement 1, with a tap at every second to tenth joint, held at the same suction or pressure as the ends, so that flow in separate parts of the chain shows more than one leak.
3. The leak finder of statement 1 or 2, in which the restrictors have a bore of 0.2 to 0.5 mm and a length of 50 to 300 mm, and the suction is 2 to 20 kPa.
4. The leak finder of any earlier statement, in which each restrictor is measured once and its resistance is used to find the joint.
5. A method of testing a hull with the leak finder of any earlier statement, comprising drying the chain, applying suction at the ends and taps, comparing flows in each part, and naming the leaking joint.

## 11. Use of AI

An AI system searched, calculated, drew and wrote this. A named person must check every statement.

## 12. Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
