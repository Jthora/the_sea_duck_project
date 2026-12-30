# Bolted section joint with a water-filled ring that measures clamp force and test-loads the bolts

| | |
|---|---|
| Disclosure number and version | PA-0006, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Bolted joints between structural sections, such as aircraft booms |
| Classification codes (to confirm) | F16B 31/02, G01L 5/24, B64F 5/60 |
| Search words | Flange joint, bolt preload, clamp force, proof test, flat jack, joint separation, hydraulic ring, tail boom |
| Licence | Not decided |

## 1. Summary

Two flanges are held together by bolts. Flat hoses in grooves in one flange face are filled with water by a hand pump, and push the flanges apart with a known force. Pressure is plotted against the water pumped in, and the line bends when the push equals the total bolt clamp force. Pumping a little further test-loads every bolt at once, without a rig or bolt sensors.

## 2. The problem

An aircraft assembled from many sections has many bolted joints. Tightening torque is a poor guide to clamp force, because friction varies. A normal load test needs a large rig, which small workshops do not have.

## 3. What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| [Flat jack test of masonry](https://www.structuremag.org/article/investigating-masonry-structures/) | A thin jack in a slot; the pressure that restores the gap shows the stress in the wall | The jack is built into a bolted joint, and the bend in the curve shows clamp force |
| [Hydraulic locking nuts](https://www.offshore-technology.com/products/hydraulically-installed-locking-nuts/) | A combined nut and tensioner that stays in place | One ring loads all the bolts and tests the joint later |

## 4. Drawings

![Section through the joint, showing a groove and hose on each side of the bolt](PA-0006-fig1.svg)

![Flange face with four hose sectors, and the calculated pressure curve](PA-0006-fig2.svg)

| Number | Part | Material or type | Job |
|---|---|---|---|
| 10, 11 | Flanges A and B | Metal, composite or plastic | Join the sections |
| 12 | Skin | As the section | Carries load to the flange |
| 13 | Bolts | M8 steel in Example 1 | Clamp the flanges |
| 14, 15 | Inner and outer grooves | Machined or printed, then machined | Hold the hoses |
| 16 | Flat hose | Fabric-reinforced nitrile or polyurethane, or folded thin metal | Turns pressure into force |
| 17 | Port and bleed | Threaded fitting | Fills the hose and lets air out |
| 18 | Stop bolt | Shouldered bolt with 0.3 mm free play | Limits opening |

## 5. How it is built and how it works

**Parts and connections.** The grooves lie on opposite sides of the bolt circle. Their widths satisfy *r1 w1 (rb - r1) = r2 w2 (r2 - rb)*, where *r* is mean radius, *w* is width and *rb* is the bolt circle radius. The two pushes then balance about the bolts, so the flange is not levered open on one side. A drilled link joins both hoses to one port. The groove corners have a radius of at least 0.5 mm to limit cracking. A nylon strip over each hose stops it squeezing into the gap.

**Why the curve bends.** The hose pushes in the same plane where the flanges touch. At first the push only replaces contact force, so bolt tension hardly changes and little water goes in. When contact force reaches zero, more pressure must stretch the bolts. The flanges part and the hose takes in water several times faster.

**How to test a joint.**

1. Tighten the bolts normally. Connect a screw pump: a 6 mm plunger on a 1 mm pitch screw moves 0.028 mL per turn.
2. Open the bleed at the top, fill slowly until no bubbles appear, then close it. Keep temperature within 2 °C.
3. Raise pressure in steps of 5% of the expected bend. Wait 30 seconds and record pressure and turns.
4. Fit one straight line below 80% of the expected bend and another above it. Their crossing is the total clamp force divided by the effective hose area.
5. Stop at 110% of the bend, or at the agreed proof load. Release, then repeat. Accept if the two bends agree within 3%.
6. Empty the hose, vent it, and store both curves in the build record.

Find the effective area once per hose design by pressing a sample ring in a testing machine. Round hose edges make it a little smaller than the groove (estimate: 85 to 100%).

**How to tighten the bolts with the same ring.** Use bolts with at least 100 mm of free length, on spacer sleeves. Make the nuts snug. Pump to 1.1 times the wanted clamp force. The bolts stretch and a gap opens. Slide solid shims, matched to the gap within 0.01 mm, between the flanges beside each bolt. Release the pressure, so that the stretched bolts clamp the shims. Test again and change the shims if the bend is more than 5% from the target. Fine-threaded stop screws turned finger-tight against the other flange can replace the shims.

**What could go wrong and the remedy.**

| Failure | Sign | Answer |
|---|---|---|
| Trapped air | Curved start to the line | Bleed again |
| One slack bolt among 24 | Bend about 4% low | Use sectors; a slack bolt lowers a six-bolt sector by about 17% |
| Cracked flange or loose insert | Softer line or poor repeat | Take the joint apart and inspect |
| Hose leak | Pressure falls during the wait | Replace the hose |

**Limit of the test.** The load runs from hose to flange to bolt and back. It does not fully load the corner between flange and skin, and it does not test shear or compression. Those need separate evidence.

## 6. Sizes and settings

| Quantity | Unit | Works from | Works to | Preferred | Example value | Basis |
|---|---|---|---|---|---|---|
| Ring mean radius | mm | 40 | 1,500 | 150 to 600 | 241 and 269 | Model rings to hull frames |
| Total ring width | mm | 8 | 40 | 12 to 25 | 20.1 | Calculated from force |
| Groove depth | mm | 1.5 | 6 | 2.5 to 4 | 3 | Estimated |
| Pressure at the bend | MPa | 0.3 | 35 | 5 to 20 | 11.2 | Calculated |
| Test pressure, share of bend | % | 60 | 120 | 100 to 110 | 110 | Estimated |
| Stop bolt free play | mm | 0.1 | 1.0 | 0.2 to 0.4 | 0.3 | Estimated |
| Sectors | count | 1 | 12 | 1 to 4 | 1 | Load directions wanted |

## 7. Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Ring position | One groove inside or outside the bolt circle | Lighter, but add the levering force to the bolt and flange sums |
| Ring shape | Short pads between the bolts, on the bolt circle | Links join the pads; flange is narrower and thicker |
| Ring type | Folded metal ring, or bare groove with two O-rings | Metal suits heat; O-rings need a smoother face |
| Sectors | Two to twelve, each with a port | Pump the top alone to copy the tension side of bending |
| Fluid | Air, glycol mix, oil or grease | Use air only at low pressure in small plastic models, behind a guard |
| Filler that sets | Resin cured under pressure | Keeps the bolts stretched; the ring cannot be used again |
| Measurement | Dial gauges across the flanges | Plot opening against pressure |
| Fasteners | Wedge keys or clamps in place of bolts | Use their combined stiffness to predict the second line |
| Installation | Removable ring slid in through a slot | One ring serves many joints |
| Other uses | Wind turbine blades, masts, boats, robot arms | Resize from the clamp force |

**Combinations that work together:** a sector ring with dial gauges finds a slack bolt's position. A ring with long bolts and shims tightens the joint and then checks it.

## 8. Worked examples

**Example 1 [calculated]. Tail boom joint on a twin-boom amphibious aircraft of 8,618 kg and 22.9 m span.** The skin radius is 285 mm, and 24 M8 bolts sit at 255 mm. A tail load of 15.9 kN acts 1.82 m behind the joint, giving 28.9 kNm. The most loaded bolt carries 2 x 28.9 / (24 x 0.255) = 9.5 kN. Each bolt is tightened to 15 kN, for a total of 360 kN.

The grooves are 10.6 mm wide at 241 mm and 9.5 mm wide at 269 mm. Their area is 2π x (0.241 x 0.0106 + 0.269 x 0.0095) = 0.0321 m². The bend is therefore expected at 360 kN / 0.0321 m² = 11.2 MPa, and the test stops at 12.3 MPa, or 16.5 kN per bolt. Matching the worst bolt's flight load needs only 7.1 MPa.

The pump supplies about 0.06 mL per MPa before the bend (half is an estimate for hose stretch) and 0.30 after it. From the bend to 12.3 MPa, the flanges open about 0.008 mm. Bending stress in a 12 mm flange is about 65 MPa at the bend, before allowing for holes and grooves. The wider, thicker flanges add about 2.1 kg to an aluminium joint compared with a plain 40 mm wide, 10 mm thick pair.

If the ring is split into four sectors with 6° gaps, 6.7% of its length is lost and the bend rises to 12.0 MPa.

**Example 2 [not yet tried]. Bench model.** Two printed plastic rings, eight M4 bolts and one 8 mm groove at 40 mm mean radius give an area of 0.00201 m². A spring under each nut is set to 125 N, or 1,000 N in total. The bend should appear at 0.50 MPa. Use a bicycle pump with a gauge, a dial gauge for the opening, and a guard.

## 9. Test results

No tests have been done.

## 10. Summary statements

1. A joint comprising two flanges, fasteners that clamp them, and an expandable ring between the flanges, in which fluid pressure in the ring pushes the flanges apart and a change of slope of pressure against fluid volume or flange opening shows the total clamp force.
2. The joint of statement 1, in which two rings lie on opposite sides of the fastener circle and their pushes balance about it.
3. The joint of statement 1 or 2, in which the ring is divided into 2 to 12 separately filled sectors.
4. The joint of any earlier statement, in which the ring is 8 to 40 mm wide in total and the slope changes between 0.3 and 35 MPa, with stops that limit opening to 0.1 to 1.0 mm.
5. A method of testing the joint of any earlier statement, comprising bleeding the ring, raising the pressure in steps past the change of slope, releasing it and repeating.
6. A method of tightening the joint of any earlier statement, comprising pumping to above the wanted clamp force, filling the gap with solid shims or stop screws, and releasing the pressure.

## 11. Use of AI

An AI system searched, calculated, drew and wrote this. A named person must check every statement.

## 12. Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
