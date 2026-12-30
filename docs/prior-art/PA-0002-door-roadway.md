# Watertight inner door that folds down to become the cargo roadway of a flying boat

| | |
|---|---|
| Disclosure number and version | PA-0002, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Flying boats, amphibious aircraft, cargo doors |
| Classification codes | B64C 1/14, B64C 1/22, B64C 35/00, B63B 19/00 |
| Search words | inner door, watertight bulkhead door, cargo ramp, loading ramp, tail gate, wet bay, sill, coaming, bridge plate, roadway |
| Licence | Text and drawings CC BY-SA 4.0. The design described, CERN-OHL-S v2 |

## Summary

A flying boat with a rear cargo ramp has a wet space behind a watertight door. The door is hinged along its bottom edge. It stands upright afloat. For loading it swings aft and down, bridges the sill, seal and wet space, and rests on the outer ramp. Wheels never touch the seal.

## The problem

A flying boat's rear ramp sits close to the water, and its long outer seal can leak. A watertight inner door answers that, but adds a raised sill and a gap. Loose bridge plates then have to be carried, and wheels damage exposed seals.

## What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| Land cargo aircraft from the 1980s with a folding pressure bulkhead that also lifts the cargo door | An inner bulkhead, and a traffic plate at the ramp hinge | No wet space, no water-height rule, and the bulkhead is not a bridge |
| [Ship stern ramps and doors](https://www.wartsila.com/encyclopedia/term/stern-ramp-door) | Ramps that also close the hull, some with a second watertight door | Ship equipment. We saw no door that lies down as the bridge over a drained bay |

We found no aircraft with this arrangement. A search cannot show that none exists.

## Drawings

![Side sections with the door closed and open](PA-0002-fig1.svg)

*Figure 1. Side sections, with the floor drawn level and the water line sloped.*

![Detail of the hinge and seal](PA-0002-fig2.svg)

*Figure 2. Bottom edge of the door.*

| Number | Part | Material | Job |
|---|---|---|---|
| 10 | Hull bottom | Any | Keeps water out |
| 11 | Watertight frame with raised sill | Aluminium, composite or printed | Carries the door |
| 12 | Inner door with raised roadway panel | Sandwich panel | Door, bridge and roadway |
| 13 | Bay floor | Sealed panel | Drains aft |
| 14 | Closed-cell foam | Polyethylene or similar | Limits trapped water |
| 15 | Outer ramp | Sandwich or ribbed panel | Outer closure and ramp |
| 16 | Door seal | Hollow rubber | Keeps water out of the hold |
| 17 | Drain with outward flap | Rubber and metal | Empties the bay |
| 18 | Rollers on feet at the free end | Plastic wheels | Rest on the outer ramp |
| 19 | Hinged cover plate | Aluminium, 5 mm | Covers seal and gap |
| 20 | Hold floor | | Carries cargo |
| 21 | Hinge | Stainless pins in slots | Guides the door |
| 22 | Pontoon, dock or boat | | Holds the ramp tip |

## How it is built and how it works

**Parts and connections.** The frame (11) crosses the hull and is sealed to its skin. Its opening has a sill 100 mm above the hold floor (20), with a short wedge on the hold side. The seal (16) runs round the aft face of the opening. The door (12) closes against that face from the wet side, so water in the bay presses it tighter.

The door has two layers. A flange panel, larger than the opening, meets the seal. A smaller roadway panel stands 110 mm forward and sits inside the opening when shut. When the door lies down, this panel is on top, slightly above the sill.

The hinge axis (21) lies in the plane of the seal face, 40 to 100 mm below the seal. Near the seal the door therefore moves almost straight towards the frame, and closes squarely without scraping. The pins sit in slots 3 mm longer than themselves, so side blocks on the frame take the roadway load.

**How to make it.** Bond two 1.5 mm aluminium skins to a 60 mm core of 80 kg/m³ foam or honeycomb, with solid edging. Bond the roadway panel on, using ribs under the wheel tracks. Fit the seal to the frame, close the door against 4 mm spacers, then drill the hinge holes through both parts together. Fill the bay with water and look for leaks.

**How it works in use.**

1. Afloat, both closures are shut. Twelve wedge latches compress the seal by 4 mm.
2. The outer ramp opens to a dock, boat, pontoon or beach.
3. A person looks through the door window and opens a 10 mm test cock at sill height. Water means stop.
4. The latches are blocked until three things are true: the ramp is down, two level sensors show a drained bay, and the sill is at least 150 mm above the predicted highest water.
5. A winch rope lowers the door aft. Its rollers (18) meet the outer ramp and follow it.
6. The cover plate (19) is folded aft over the seal. Cargo crosses.
7. To close, these steps run backwards. The outer ramp shuts last.

A sliding bar between the ramp and latch levers gives the same order without electricity.

**What could go wrong and the remedy.**

| Fault | Sign | Remedy |
|---|---|---|
| Outer ramp leaks | Bay sensor or test cock | Door stays shut. The flooding study counts the bay as full |
| Hull sinks during loading | Sill alarm | Clear the door, then close it. The winch has a hand crank |
| Door jams | Winch stalls | Emergency exits do not depend on this door |

## Sizes and settings

| Quantity | Unit | Works from | Works to | Preferred | Example value | Basis |
|---|---|---|---|---|---|---|
| Door height | m | 1.2 | 2.6 | 1.6 to 2.0 | 1.85 | Hold height |
| Clear width | m | 0.8 | 2.6 | 1.3 to 1.8 | 1.50 | Cargo width |
| Wet bay length | m | 0.3 | 1.8 | 0.6 to 1.0 | 0.80 | Shorter than the door |
| Hinge below seal | mm | 40 | 100 | 50 to 70 | 60 | Geometry |
| Sill above water before release | m | 0.15 | 0.6 | 0.15 to 0.3 | 0.15 | Estimate |
| Roadway panel height | mm | 60 | 180 | 90 to 130 | 110 | Clears the sill |
| Sill above hold floor | mm | 30 | 250 | 75 to 150 | 100 | Estimate |
| Water height on closed door | m | 0.5 | 2.5 | 1.0 to 1.8 | 1.5 | Flooding study sets it |
| Outer ramp angle to floor | degrees | 14 up | 17 down | 12 up to 6 down | 8 up | Calculated |
| Foot height at free end | mm | 30 | 300 | 30 to 100 | 30 | Calculated |
| Foam in unused bay space | % | 20 | 95 | 60 to 90 | 80 | Estimate |

With 30 mm feet, ramp angles below about 6° down bring the door onto the ramp hinge. Feet 300 mm high give clearance at 17° down.

## Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Shape | Two panels with a mid hinge | The first spans the bay on its own feet |
| Shape | Lower half folds down, upper half swings up | A crossbar between halves carries the seal |
| Seal position | Seal on the door | The seal turns to face down when open |
| Support | Free end rests on fold-out legs | Works without the outer ramp |
| Drive | Hand winch, gas springs, electric winch or a hydraulic ram on fixed pins | A fall limiter is needed with gas springs |
| Drain | Pump instead of flaps | Needed if the bay floor is below outside water |
| Material | Glass or carbon skins, ribbed printed plastic, plywood | Skin thickness is recalculated for bending |
| Other uses | Landing craft, ferries, amphibious vehicles | Same hinge rule and order of opening |

**Combination that works together:** a sill height predicted before each item moves can release the latches in step 4.

## Worked examples

**Example 1 [calculated].** The example is a study hull 15.2 m long under a 22.9 m wing. It weighs 8,118 kg afloat before 500 kg of cargo is added, balances 8.78 m from the nose, and rests 5.7° tail-down. Sea water is 1,025 kg/m³. The sill is 1.60 m above the keel and 12.46 m from the nose, where the water stands at 1.19 m. The sill is therefore 0.41 m clear. The bay floor is at 1.38 m and the water at the ramp hinge is at 1.27 m, so the bay drains by itself in calm water.

- *Water load.* Water 1.5 m deep on a 1.5 m wide door gives a force of 0.5 × 1,025 × 9.81 × 1.5² × 1.5 = 17.0 kN. The pressure at the bottom is 15.1 kPa. A strip spanning 1.5 m carries 15.1 × 1.5² ÷ 8 = 4.24 kN·m for each metre, or 46 MPa in 1.5 mm skins 61.5 mm apart.
- *Roadway load.* A 500 kg item at mid-span, with a 1.5 movement allowance, gives 7.36 kN × 1.8 m ÷ 4 = 3.31 kN·m. Over 1.4 m of width this is 26 MPa. Bending is about 3 mm, before core shear.
- *Weight.* About 51 kg of panel and 15 kg of fittings [estimate]. A rope at the free end needs about 340 N.
- *Ramp angle.* With the outer ramp 8° up, the door lies 3.0° up. With the ramp parallel to the floor, it lies 1.4° down.

**Example 2 [not yet tried].** A quarter-size bay would be 375 mm wide with a 460 mm door and a hinge 15 mm below the seal. The test would flood it, cycle the door 500 times and roll 7.8 kg across.

## Test results

No tests have been done.

## Summary statements

1. A flying boat comprising a hold, a watertight frame, a bay behind the frame that may be wetted or flooded, an outer closure behind the bay, and an inner door hinged at the bottom of the frame. The inner door may stand upright to seal the hold, or lie aft across the bay to form a roadway.
2. As statement 1, in which the hinge axis lies in the plane of the seal face, 40 to 100 mm below the seal.
3. As statement 1 or 2, in which a raised panel on the dry side of the door passes through the frame opening when shut and forms the roadway above the sill when open.
4. As any earlier statement, in which a hinged plate covers the seal and the gap beside it while cargo crosses.
5. As any earlier statement, in which the door may be released only when the outer closure is open, the bay is drained and the sill is above the water by a set margin of 0.15 to 0.6 m.
6. As any earlier statement, in which the free end rests on the outer closure through rollers or feet.
7. A method of loading, comprising opening the outer closure, checking that the bay is drained, lowering the door across it, covering the seal, and moving cargo over the door.

## Use of AI

An AI system searched, calculated, drew and wrote this. No person has checked it yet. It was published on 2026-12-30 under the project's prior-art policy.

## Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
