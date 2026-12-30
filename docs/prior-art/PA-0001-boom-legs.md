# Boom legs that carry a crane load straight down into floats, sand or ground

| | |
|---|---|
| Disclosure number and version | PA-0001, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Twin-boom aircraft, flying boats, cargo handling |
| Classification codes | B64C 35/00, B64D 9/00, B64C 1/22, B66C 23/00, B63B 27/00 |
| Search words | twin boom, tail boom, support leg, outrigger float, stern support, rope crane, hoist, load pin, jack, beach leg, seaplane loading |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

## Summary

Two removable legs slide through sockets on the tail booms of a parked or moored aircraft. Each leg is one straight column. A rope pulley is at the top, and a float, sand foot or rubber pad is at the bottom. Crane loads run down the column and largely miss the boom. A jack between leg and boom sets how much of the float's lift the aircraft receives, so the legs can also hold up the stern while cargo crosses the ramp.

## The problem

Cargo on a flying boat's rear ramp pushes the door sill towards the water. Remote places also have no crane. A crane hung from the tail booms would bend them and sink the stern further.

## What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| Tail props that steady cargo aircraft on land | A leg from fuselage to ground | No float, no crane and no control of force at a boom |
| [Hull with booms that touch the water](https://ntrs.nasa.gov/citations/19930085938), NACA 1949 | Booms as part of the moving hull | Here the booms stay dry and the floats are used only at rest |
| [Platform moved by winched cables](https://www.nist.gov/node/442966) | Position set by rope lengths | Not carried on aircraft legs |

We found no aircraft with this load path. A search cannot show that none exists.

## Drawings

![Rear view of legs, floats, strut and ropes](PA-0001-fig1.svg)

*Figure 1. Rear view, afloat.*

![Leg, socket and jack](PA-0001-fig2.svg)

*Figure 2. Leg in its socket, and three heads.*

| Number | Part | Material | Job |
|---|---|---|---|
| 60 | Tail boom | Existing structure | Holds the leg upright |
| 61 | Leg | Aluminium tube, 100 mm by 4 mm wall | Straight column |
| 62 | Float | Foam-filled shell or fabric | Lift from water |
| 63 | Socket, two rings with plastic liners | Aluminium on a strong boom frame | Lets the leg slide |
| 64 | Strut between leg tops | Aluminium tube, 120 mm by 3 mm wall | Resists inward rope pull |
| 65 | Pulley | Stainless and plastic | Turns the rope |
| 66 | Hoist rope | Polyester | Lifts |
| 67 | Lifting frame | Aluminium | Holds cargo |
| 68 | Jack, screw or hydraulic | Self-locking | Sets force into the boom |
| 69 | Leg load pin | Strain-gauged pin | Reads float or ground force |
| 70 | Jack load pin | Strain-gauged pin | Reads force into the boom |
| 71 | Weak link | Notched pin | Fails before the boom frame |
| 72, 73 | Sand foot, rubber pad | Aluminium, rubber | Beach and runway |

## How it is built and how it works

**Parts and connections.** Each socket is bolted to a strong boom frame. Its rings let the leg slide but not lean. The jack is the only part that can push the boom up. Its body is pinned to an arm on the upper ring and its rod to a lug lower on the leg. The strut joins the pulley axles, so inward rope pull does not bend the legs.

**Crane setting.** The jack keeps the upward force on each boom between 0 and 2 kN. A controller reads pin 70 twenty times a second. If force falls towards zero, the jack lengthens and pushes the float deeper. If force passes 2 kN, it shortens. When cargo lifts, the float sinks, the jack lengthens and the boom feels little change. If power fails, the self-locking screw holds its length and the hoist brake closes.

**Stern-support setting.** The jack applies a steady upward force, such as 6 kN on each boom, before the ramp opens.

**How it works in use.**

1. Moor, stop the propellers and lock them.
2. Pass each leg through its socket, fit its head and lower it. Pin the jack.
3. Fit the strut and ropes.
4. Choose the crane setting. Lift with both hoists, keeping the load near the centre.
5. Guide the load over the open ramp with two hand lines.
6. Change to stern support before setting the load on the ramp.
7. Bring the load forward and stow the legs in the hold.

A switch in each socket blocks takeoff until the socket is empty.

**Limits.** The hoist stops if a float is more than 85% under, if either leg carries more than 70% of the load, or if a foot loses ground pressure. On a beach the jack also follows settling sand.

**What could go wrong and the remedy.** A wave lifts a float: the jack shortens, and if it is too slow the weak link (71) lets the leg slide free. A float leaks: foam keeps it afloat, and pin 69 shows the loss. A rope breaks: nobody stands below a load.

## Sizes and settings

| Quantity | Unit | Works from | Works to | Preferred | Example value | Basis |
|---|---|---|---|---|---|---|
| Hoisted load | kg | 50 | 1,000 | 100 to 500 | 500 | Estimate |
| Float volume, each | m³ | 0.3 | 1.8 | 0.6 to 1.2 | 0.8 | Calculated |
| Boom force, crane setting | kN | 0 | 2 | 0.5 to 1.5 | 1.0 | Calculated |
| Boom force, stern support | kN | 1 | 10 | 2 to 6 | 6 | Boom strength not checked |
| Leg position behind balance point | m | 3 | 9 | 4 to 7 | 5.2 | Layout |
| Distance between legs | m | 3 | 9 | 5 to 8 | 6.2 | Boom spacing |
| Leg length | m | 2.5 | 5 | 3 to 4 | 3.5 | Layout |
| Rope drop | m | 1.0 | 3.0 | 1.5 to 2.0 | 1.6 | Rope force |
| Jack stroke | m | 0.1 | 1.0 | 0.3 to 0.6 | 0.5 | Calculated |
| Movement allowance | ratio | 1.2 | 2.5 | 1.5 to 2.0 | 1.5 | Estimate |

If the jack is locked instead of force-controlled, larger floats of 1.0 to 1.8 m³ suit a 500 kg load.

## Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Number | Two legs on each boom, front and rear | Four ropes place the load fore and aft |
| Float | One wide float with a gap for boats | Joined legs, and one jack on each side |
| Float | Inflatable tubes | Lower weight. Pressure is checked before each lift |
| Force control | Gas spring of low stiffness, about 2 kN/m | No power. Force changes by 0.3 kN over 150 mm |
| Force control | Hand screw with a painted force gauge | Load is lifted in steps |
| Inward pull | Legs leaned outward, or tie rope between floats | Strut is left out. Sockets carry some bending |
| Storage | Legs folded along the boom in open clips | A latch and switch hold them for flight |
| Mount | Sockets on nacelles or wing | For aircraft without booms. Wing twist is checked |
| Without crane | Floats and jacks only | Strut and pulleys stay in the hold |

**Combination that works together:** a predicted door-sill height can set the stern-support force before each item moves.

## Worked examples

**Example 1 [calculated].** The example is a study hull 15.2 m long under a 22.9 m wing. It weighs 8,118 kg afloat before 500 kg of cargo is added, balances 8.78 m from the nose, and rests 5.7° tail-down. The water cuts it in an area A = 17.6 m² centred 8.43 m from the nose, with a tilt stiffness term K = 97.7 m⁴. K is the second moment of that area minus floating volume times the height of the balance point above the centre of lift. Sea water is 1,025 kg/m³. The sill is 12.46 m from the nose and 0.41 m above the water. Legs stand 14.0 m from the nose and 3.1 m each side of centre. Each leg and head weighs 60 kg [estimate]. Floats measure 2.0 × 0.8 × 0.5 m.

*Lifting 500 kg.* Each rope side carries 2.45 kN downward. With a 1.6 m drop the inward pull is 2.45 × 3.1 ÷ 1.6 = 4.75 kN, and each rope pulls with 5.35 kN.

| Case | Float lift needed, each | Share of float used |
|---|---|---|
| Still water, equal sharing | 2.45 + 0.59 + 1.0 = 4.04 kN | 50% |
| 70% on one leg, movement allowance 1.5 | 5.15 + 0.59 + 1.0 = 6.74 kN | 84% |

Picking up the load sinks each float 0.15 m. The 6.2 m strut carries 7.1 kN with the allowance. Its calculated buckling load is 34 kN, and it weighs about 18 kg.

*Height of the door sill above water.*

| Case | Sill clear by |
|---|---|
| 500 kg hung from the booms, no legs | 0.27 m |
| 500 kg on the legs, 1 kN into each boom | 0.47 m |
| 500 kg set on the ramp at 14.0 m, 1 kN | 0.33 m |
| Same, 6 kN | 0.61 m |
| 1,000 kg on the ramp at 15.0 m, no legs | 0.08 m |
| Same, 6 kN | 0.44 m |

At 6 kN, each boom bends by about 23 kN·m where it meets the wing, using a 3.8 m arm [estimate]. It also twists by 2.7 kN·m, because the leg stands 0.45 m beside it. Boom stress is unchecked.

*Beach.* With an even share and the 1.5 allowance, a 0.6 × 0.6 m foot presses with 15 kPa.

**Example 2 [not yet tried].** A 1:10 model would use 0.8 litre floats and a 0.5 kg load. Gauges on the booms would compare locked and force-controlled legs.

## Test results

No tests have been done.

## Summary statements

1. An aircraft with two tail booms, comprising a socket on each boom, a leg that may slide in the socket, a hoist pulley at the top of the leg, and a float or foot at the bottom. A hoisted load passes down the leg without passing through the boom.
2. As statement 1, in which a jack between leg and boom sets the upward force that reaches the boom.
3. As statement 2, in which the jack lengthens as the float sinks and keeps that force between 0 and 2 kN while a load is hoisted.
4. As statement 2 or 3, in which the jack may instead apply 1 to 10 kN upward to raise the stern while cargo crosses a ramp.
5. As any earlier statement, in which a strut between the leg tops resists the inward pull of the ropes.
6. As any earlier statement, in which the jack and hoist lock if power fails.
7. As any earlier statement, in which the legs may be removed for flight and a switch prevents takeoff while a leg is fitted.
8. A method of loading, comprising fitting the legs, limiting the force into the booms, hoisting cargo, raising that force, and setting the cargo on the ramp.

## Use of AI

An AI system searched, calculated, drew and wrote this. No person has checked it yet. It was published on 2026-12-30 under the project's prior-art policy.

## Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
