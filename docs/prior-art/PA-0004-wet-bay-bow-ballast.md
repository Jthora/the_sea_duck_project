# Flooding ramp bay whose water is pumped to the bow to raise the stern

| | |
|---|---|
| Disclosure number and version | PA-0004, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Flying boats, rescue craft, ballast systems |
| Classification codes | B64C 35/00, B63B 27/36, B63B 43/06, B63C 9/00 |
| Search words | wet bay, well dock, stern ramp, float-in, water rescue, ballast pump, trim tank, bow bag, sill height, raft recovery |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

## Summary

A flying boat takes in people, a raft or a small boat by flooding a sealed bay behind a watertight door. After the ramp closes, a pump sends the bay's own water to a bag near the bow. This raises the stern about twice as far as pumping the same water overboard. The rest is emptied, and the inner door can open.

## The problem

Lifting an injured person from the water is slow and hard. Floating them in is easier, but a flooded bay adds about a tonne at the stern, where it lowers the door sill most.

## What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| [Well docks on ships](https://en.wikipedia.org/wiki/Well_dock) | A stern dock floods so that boats float in | The ship takes on ballast to sink, then pumps it out. Dock water is not sent forward as trim weight |
| Ship pumps that move ballast between end tanks | Tilt changed by moving water | Tanks are the source, not a bay that people have just floated into |

We found no aircraft or boat that joins these steps. A search cannot show that none exists.

## Drawings

![Three stages in side view](PA-0004-fig1.svg)

*Figure 1. Float in, lift and carry across. Hull tilt and water heights are calculated.*

![Plan of bay, pump and bow cells](PA-0004-fig2.svg)

*Figure 2. Pipes, valves and bow cells.*

| Number | Part | Material | Job |
|---|---|---|---|
| 40 | Inner door, hinged at the top | Sandwich panel | Keeps the hold dry |
| 41 | Wet bay | Sealed, salt-proof | Holds water and raft |
| 42 | Outer ramp | Sandwich panel | Lets the raft float in, then closes |
| 43 | Raft or stretcher | Foam or inflatable | Carries a person |
| 44 | Bow bag, four cells | Coated fabric in a tray | Trim weight |
| 45 | Two-way pump | Plastic or bronze, electric, with hand crank | Moves water |
| 46 | Hose, 50 mm bore | Plastic | Joins bay to bag |
| 47 | Ramp seal | Hollow rubber | Closes the bay |
| 48 | Lifting cradle | Frame, webbing and four hand winches | Raises the raft to floor height |
| 49 | Cell valves | Quarter-turn, one for each cell | Fill one cell at a time |
| 50 | Strainer | 6 mm mesh | Stops weed |
| 51 | Overboard outlet | One-way valve | Removes the rest |
| 52 | Level sensors | Two, of different types | Prove that the bay is dry |

## How it is built and how it works

**Parts and connections.** The bay lies between a watertight frame and the ramp hinge. Its floor is sealed to the hull sides and lies below the outside water, so the raft can float over the hinge. The inner door closes on the wet side of the frame, and bay water presses it shut. It is hinged at the top and swings aft and up under the tail roof, clear of the raft.

The bow bag sits in a tray on the hull floor. It has four cells in a row along the hull, each the full width of the bag, so filling one does not make the aircraft lean. The tray is bolted to frames and takes the wet weight with a movement allowance of 2. Every cell has its own valve and vent.

**Mode lock.** A sliding bar joins the ramp lever and the inner-door lever. It has three positions: *float in*, with ramp free and door locked, *lift*, with both locked, and *carry across*, with ramp locked and door free. It cannot leave *lift* until the ramp seal is shut and both level sensors read dry.

**How it works in use.**

1. Stop the propellers. Set the bar to *float in*. Check that the bow bag is empty and the inner door is tight.
2. Lower the ramp until its tip is under water. The bay floods to the outside level.
3. Float the raft in over the ramp and clip it to the cradle.
4. Close the ramp and compress its seal. Set the bar to *lift*.
5. Pump bay water into the first bow cell. When it is full, open the next valve and close the first.
6. Pause if roll passes 3°, or if the roll period grows by 15% from its value before pumping. A longer period means less resistance to capsizing. Send the next water overboard until the period recovers.
7. Send the rest overboard.
8. When both sensors read dry, set the bar to *carry across*. Raise the door, wind the cradle up to floor height and roll the raft into the hold.
9. Shut the door. Empty the bow bag where it was filled. The takeoff lever stays blocked until bag and bay read empty.

**Roll.** A narrow hull needs its wing floats to stay upright. The loose water in the bay reduces that help. The flotation study includes a full bay and one damaged wing float.

**What could go wrong and the remedy.**

| Fault | Sign | Remedy |
|---|---|---|
| Pump stops | Level steady | Hand crank. The inner door stays locked |
| Ramp seal leaks | Level rises after pumping | Reopen, clean and close again. Otherwise use a hoist |
| Bow too low | Tilt sensor | Pump back or overboard |

## Sizes and settings

| Quantity | Unit | Works from | Works to | Preferred | Example value | Basis |
|---|---|---|---|---|---|---|
| Bay length | m | 1.5 | 4.0 | 2.0 to 3.0 | 2.2 | Room for a 1.9 m stretcher |
| Bay width | m | 0.8 | 2.4 | 1.3 to 1.8 | 1.5 | Ramp width |
| Mean flooded depth | m | 0.15 | 0.60 | 0.20 to 0.40 | 0.31 | Calculated |
| Water in the bay | m³ | 0.3 | 2.5 | 0.4 to 1.5 | 1.01 | Calculated |
| Bow bag volume | m³ | 0.2 | 1.5 | 0.3 to 0.8 | 0.72 | Nose space |
| Cells | number | 2 | 8 | 3 to 5 | 4 | Estimate |
| Bay to bag | m | 4 | 14 | 7 to 10 | 8.96 | Layout |
| Pump flow | litres/min | 50 | 600 | 100 to 300 | 200 | Estimate |
| Roll pause | degrees | 1 | 5 | 2 to 3 | 3 | Estimate |
| Roll period growth | % | 5 | 30 | 10 to 15 | 15 | Estimate |

## Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Bow store | Fixed tank with baffles | Always takes space. Needs a drain and rinse |
| Side cells | Extra cells along the hull sides | Also correct lean. Valves choose the side |
| Drive | Hand pump, or low air pressure pushing water forward | For air pressure, the bay is sealed and strengthened |
| Bay floor | Floor above outside water | Flap drains empty it as the stern rises. The ramp may stay ajar |
| Flooding | Floor valve before the ramp opens | Levels match first, so there is no rush of water |
| Inner door | Folding, rolling, or lying down as a roadway once the raft is out | The bar keeps the same three positions |
| Order | Bow filled from the sea first | Keeps the hull level while people board |
| Other uses | Rescue boats, landing craft, survey drones, wet storage | Same mode lock |

**Combination that works together:** the sill height can be predicted before the inner door opens, and the controller can keep bow water aboard while a heavy item crosses the stern.

## Worked examples

**Example 1 [calculated].** The example is a study hull 15.2 m long under a 22.9 m wing. It weighs 8,118 kg afloat before 500 kg of cargo is added, balances 8.78 m from the nose, and rests 5.7° tail-down. The water cuts it in an area A = 17.6 m² centred 8.43 m from the nose, with a tilt stiffness term K = 97.7 m⁴. K is the second moment of that area minus floating volume times the height of the balance point above the centre of lift. Sea water is 1,025 kg/m³. The bay runs from 10.46 m to 12.66 m, with its floor 0.95 m above the keel. The bag is centred 2.6 m from the nose. Water heights are measured above the bay floor. The raft's own weight is left out.

| Stage | Tail-down tilt | Water height at the hinge |
|---|---|---|
| Before flooding | 5.7° | 0.26 m |
| Bay flooded, 1,034 kg | 7.5° | 0.45 m |
| 500 kg moved to the bow | 5.1° | 0.27 m |
| 500 kg pumped overboard instead | 6.6° | 0.36 m |
| 600 kg moved, 434 kg still in the bay | 4.7° | 0.24 m |
| 600 kg at the bow, bay dry | 4.0° | 0.16 m |

For 500 kg the fall is 0.18 m by moving it forward and 0.09 m by throwing it overboard. A hand check of the first gives (500 ÷ 1,025) × 8.96 × 4.23 ÷ 97.7 = 0.19 m.

At 200 litres a minute, 600 kg takes 2.9 minutes and the remaining 434 kg takes 2.1 minutes. With 2 m of total pumping height the water needs 67 W, or about 170 W at 40% efficiency. The bay's loose surface takes 6.2 kN·m per radian from roll stiffness. One 0.3 × 1.2 m cell takes 0.4.

**Example 2 [not yet tried].** On a 1:10 model, the bay would be 220 mm long and hold about 1 kg of water. The test would pump 0.6 kg to a balloon at the bow, then overboard, and compare sill height and roll period.

## Test results

No tests have been done.

## Summary statements

1. A floating aircraft comprising a bay that may be flooded through a stern opening, an inner door between bay and hold, a store near the bow, and a pump that may move water from the bay to the store so that the stern rises.
2. As statement 1, in which the store has two to eight cells that fill one at a time.
3. As statement 1 or 2, in which pumping pauses or goes overboard when roll exceeds 1 to 5°, or when roll period grows by 5 to 30%.
4. As any earlier statement, in which one lock has three positions, so that the outer closure and inner door cannot both be free.
5. As any earlier statement, in which the inner door may open only when the outer closure is shut and the bay is dry.
6. As any earlier statement, in which a cradle raises a floated-in raft to the hold floor after the bay is emptied.
7. A method of taking a person or load aboard, comprising flooding the bay, floating the load in, closing the bay, pumping its water towards the bow, emptying the remainder overboard, and opening the inner door.

## Use of AI

An AI system searched, calculated, drew and wrote this. No person has checked it yet. It was published on 2026-12-30 under the project's prior-art policy.

## Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
