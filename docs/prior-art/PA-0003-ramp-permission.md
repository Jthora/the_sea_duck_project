# Ramp permission for a floating aircraft from the predicted height of its door sill

| | |
|---|---|
| Disclosure number and version | PA-0003, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Flying boats, cargo loading, stability of floating craft |
| Classification codes | B64C 35/00, B64D 9/00, B63B 43/00, G05D 1/00 |
| Search words | ramp interlock, door sill, freeboard, draught, trim, loading computer, cargo winch, wave allowance, amphibious aircraft |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

## Summary

A controller decides whether the rear ramp and inner door of a floating aircraft may open, and how fast cargo may move across them. It predicts how high the door sill will stand above the water at every step of the next cargo move. It then takes away allowances for waves and sensor error. If the lowest result is too small, the door stays locked and the crew sees a safer loading order.

## The problem

An item on a rear ramp pushes the stern down while the door is open. The sill may be clear when the ramp opens and go under when the item reaches the ramp, or when a boat's wake arrives. A switch that reports "ramp locked" or "ramp open" knows nothing about this.

## What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| Ship loading computers, covered by [class society guidance](https://iacs.s3.af-south-1.amazonaws.com/wp-content/uploads/2022/05/20100040/rec48rev1.pdf) | Draught, tilt and strength worked out for a planned load | They do not lock an aircraft ramp or allow for waves at its sill |
| Cargo door locks that need the ramp and door in the right order | Mechanical safety order | No knowledge of water height |

We found no aircraft system that works this way. A search cannot show that none exists.

## Drawings

![Hull with sensors, sill and cargo](PA-0003-fig1.svg)

*Figure 1. What is measured, and where the item moves.*

![Margin as items move aboard](PA-0003-fig2.svg)

*Figure 2. Calculated margin for the example below, after 110 mm of allowances.*

| Number | Part | Type | Job |
|---|---|---|---|
| 30 | Door sill | Lowest edge of the dry hold's opening | The height that matters |
| 31 | Water pressure sensors | At least three, not in one line | Depth, tilt and roll |
| 32 | Inner door with power-off lock | Spring closes the lock | Shut unless permitted |
| 33 | Item about to move | Weight entered or scanned | |
| 34 | Item already stowed | | |
| 35 | Outer ramp | | |
| 36 | Winch and controller | Small computer, brake on power loss | Moves cargo at a permitted speed |
| 37 | Light strip and number | Beside the door | Shows margin in millimetres |

## How it is built and how it works

**Parts and connections.** Each pressure sensor (31) sits in a tube open to the sea near the keel. Two are near the nose and tail, and one is well to the side. A fourth lets the controller find a faulty one. Two downward distance sensors at the sill corners are an independent check. A float switch at sill level is the last guard.

**The calculation.** A table made once from the hull drawings gives, for each floating weight, the waterline area A, its centre x_f, and the tilt stiffness term K. For an item of mass m at distance x from the nose, the sill at x_s drops by:

`drop = (m / 1025) × [1/A + (x − x_f)(x_s − x_f)/K]`

For an item at sideways distance y, a sill corner at sideways distance c drops by a further `m × y × c / R`. R is the roll stiffness in kg·m, found by moving a known weight sideways and measuring roll. The controller works this out every 0.1 m along the path, including the ramp tip, the sill and the final place. The answer is:

`margin = sill height now − largest drop − wave allowance − sensor error`

*Sill height now* is the average over 60 seconds. *Wave allowance* is the largest rise at the sill in the last 10 to 30 minutes, multiplied by 1.2 to 2.0, so a passing wake counts. If an item's weight is unknown, the heaviest permitted item is assumed.

**What the controller permits.**

| Margin | Door and winch | Light |
|---|---|---|
| Above 150 mm | Door may open. Winch runs up to 0.30 m/s | Green |
| 75 to 150 mm | Door may open. Winch runs at 0.05 m/s or less | Amber |
| Below 75 mm | Door stays locked. If it is open, the winch stops and reverses to the last safe place | Red |

At 0.05 m/s, the example aircraft's sill changes by about 2 mm each second for a 1,000 kg item, so two seconds of delay costs about 4 mm.

**Reverse means towards safety.** Moving an item forward usually raises the stern. The controller compares both directions and takes the one with the larger margin.

**Finding a safer order.** When a plan fails, the controller tries, in this order: load forward items first, split the item, move fuel or water forward, lower support floats, then rest the ramp tip on a pontoon. It shows the first plan that passes.

**Checking itself.** After each item stops, measured and predicted sill drop are compared. A difference above the stop limit pauses loading. The item may be heavier than stated, water may be entering, or the hull may be touching the bottom.

**How to make it.** Fill the table from drawings, then correct it by placing a known weight at three stations and recording depth. Repeat after any change to the hull.

**What could go wrong and the remedy.** A blocked sensor tube shows less movement than the others, so the reading is rejected. With fewer than three good sensors, the lock stays shut and the crew may use a printed card with painted depth marks. The hand release needs a key and a clear view of a float gauge. This system does not replace watertight doors.

## Sizes and settings

| Quantity | Unit | Works from | Works to | Preferred | Example value | Basis |
|---|---|---|---|---|---|---|
| Lower margin limit | mm | 50 | 300 | 75 to 150 | 75 | Estimate |
| Fast-winch limit | mm | 100 | 500 | 150 to 250 | 150 | Estimate |
| Slow winch speed | m/s | 0.01 | 0.10 | 0.03 to 0.05 | 0.05 | Calculated |
| Fast winch speed | m/s | 0.05 | 0.50 | 0.2 to 0.3 | 0.30 | Estimate |
| Wave record | min | 5 | 60 | 10 to 30 | 10 | Estimate |
| Wave factor | ratio | 1.2 | 2.5 | 1.4 to 1.8 | 1.5 | Estimate |
| Calculation step | m | 0.05 | 0.5 | 0.1 | 0.1 | Estimate |
| Stop limit on extra drop | mm | 10 | 50 | 10 to 30 | 20 | Sensor error plus one person |
| Sensors | number | 3 | 8 | 4 to 5 | 4 | One spare |

## Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Sensing | Distance sensors, cameras on painted marks, or a float in a tube | Same formula, with a new sensor error |
| Calculation | Full flotation sum, or a formula corrected by past loadings | The simple formula stays as a cross-check |
| Weight source | Floor scale, winch pull, pallet tag or crane rope | Winch pull is corrected for ramp slope |
| Support | Ramp tip on a pontoon or beach | Weight is shared by distance from the hinge. Contact shows as a change of tilt |
| Trim help | Water, fuel or a weight moved forward before a heavy item | Its effect is added as a second moving item |
| Sill | Inflatable or folding sill raised when margin is low | Raised height is added only after a sensor confirms it |
| Opening | Side door or bow door | x_s and c take the new position |
| Paper version | Card with weight across and position down | Made for the heaviest permitted aircraft and roughest permitted water |
| Other uses | Landing craft, ferries, people boarding | New table for each hull |

**Combination that works together:** a drained bay with a raised inner sill, which the controller guards while waves may wet the outer edge.

## Worked examples

**Example 1 [calculated].** The example is a study hull 15.2 m long under a 22.9 m wing. It weighs 8,118 kg afloat before 500 kg of cargo is added, balances 8.78 m from the nose, and rests 5.7° tail-down. The water cuts it in an area A = 17.6 m² centred 8.43 m from the nose, with a tilt stiffness term K = 97.7 m⁴. K is the second moment of that area minus floating volume times the height of the balance point above the centre of lift. Sea water is 1,025 kg/m³. The sill is 1.60 m above the keel at 12.46 m, and stands 409 mm above the water. The highest rise in ten minutes was assumed to be 60 mm, so the wave allowance is 90 mm. Sensor error is 20 mm.

For 300 kg at the ramp tip, 15.3 m from the nose:

`drop = 0.293 × [0.0567 + (6.87 × 4.03)/97.7] = 0.0996 m`

A full flotation sum gave 101 mm.

| Item at the ramp tip | Drop, full sum | Margin after 110 mm of allowances | Answer |
|---|---|---|---|
| 300 kg | 101 mm | 198 mm | Open, fast winch |
| 500 kg | 169 mm | 130 mm | Open, slow winch |
| 1,000 kg | 341 mm | -42 mm | Refuse |
| Second 500 kg, after a first is stowed at 6.6 m | 163 mm more | 141 mm | Open, slow winch |

**Example 2 [not yet tried].** A 1:10 hull would weigh 7.9 kg in fresh water. A 0.29 kg item stands for 300 kg and should lower the sill by about 10 mm. Weights would slide along the floor in small waves, and the first water over the sill would be compared with the red light.

## Test results

No tests have been done.

## Summary statements

1. A floating aircraft comprising an opening with a sill, sensors that show the sill's height above the water, and a controller that may permit a closure to open only when the predicted lowest sill height during the next cargo move exceeds a limit.
2. As statement 1, in which the prediction includes the item on the ramp, at the sill and at its final place.
3. As statement 1 or 2, in which an allowance of 1.2 to 2.5 times the largest measured rise over 5 to 60 minutes is taken away.
4. As any earlier statement, in which a winch may move cargo quickly above a first margin, slowly between two margins, and stop and reverse below the second.
5. As any earlier statement, in which the controller offers another loading order when the first fails.
6. As any earlier statement, in which loading pauses when measured drop exceeds predicted drop by 10 to 50 mm.
7. A method of loading a floating aircraft, comprising measuring sill height, predicting the drop for each position of an item, taking away wave and sensor allowances, and releasing the door only if the result stays above a limit.

## Use of AI

An AI system searched, calculated, drew and wrote this. No person has checked it yet. It was published on 2026-12-30 under the project's prior-art policy.

## Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
