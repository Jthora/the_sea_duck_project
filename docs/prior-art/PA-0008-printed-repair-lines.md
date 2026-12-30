# Structural skin made with its future repair lines, thick edges and fastener marks already in it

| | |
|---|---|
| Disclosure number and version | PA-0008, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Aircraft and boat skins designed for repair |
| Classification codes (to confirm) | B64F 5/40, B64C 1/12, B33Y 80/00 |
| Search words | Skin repair, cut line, replaceable panel, repair grid, doubler, land, fuselage patch, hull patch, router template |
| Licence | Not decided |

## 1. Summary

A skin panel is made with a grid of thicker strips, called lands, that divide it into numbered cells. Lines on the lands show where it may be cut, and shallow dimples show where fasteners go. After damage, a mechanic removes the smallest permitted group of cells and fits a copy of the original skin. The repair joint has been designed and checked before the aircraft is built.

## 2. The problem

Damage rarely happens where a standard patch fits. An engineer may then have to design a patch for that one place, which takes time.

## 3. What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| [Airbus pre-defined repair solutions, 2021](https://aircraft.airbus.com/en/newsroom/news/2021-11-keeping-in-shape) | Kits with parts, tools and instructions for expected damage | The cut lines, joint thickness and fastener marks are in the skin from the start |
| [Riveting guide](https://www.aviationpros.com/home/article/10389028/aircraft-riveting-review) | Usual rivet spacing and edge distances | Those distances are built into the lands |

Patches of set shapes, fitted to holes cut around damage, are also old.

## 4. Drawings

![Skin panel with six cells, lands, damage and the chosen cut](PA-0008-fig1.svg)

![Section across a repaired edge, and a router following a guide round a corner](PA-0008-fig2.svg)

| Number | Part | Material or type | Job |
|---|---|---|---|
| 40 | Cell skin | Metal, composite or plastic | Normal skin |
| 41 | Land | Same material, thicker | Carries fasteners after a repair |
| 42, 44 | Permitted cut line, and the one chosen | Raised or sunk line | Guides the cut |
| 43, 45 | Damage and margin | | Decide the cells |
| 46 | New panel | Copy of the cell with a wider edge | Restores the skin |
| 47 | Filler | Same thickness as the land | Keeps the outside smooth |
| 48, 49 | Fastener rows and seal beads | Rivets or bolts; sealant | Join and seal |
| 50, 51 | Removable guide and router bit | Printed or metal strip; 6 mm cutter | Make the cut |

## 5. How it is built and how it works

**Parts and connections.** Lands run beside frames and chosen stringers (lengthwise stiffeners), with room for a cutter to pass. The cut line is the middle of the land. After a cut, half the land stays on the aircraft with room for two fastener rows. Dimples mark both rows on each side of the line. They are 0.2 to 0.3 mm deep, do not pass through, and are included in the original strength sums.

**How to make it.** Choose one:

- *Printed skin:* print the lands, lines, dimples and cell numbers with the skin.
- *Composite skin on a printed mould:* cut fine grooves and small bumps into the mould tiles. They leave raised lines and dimples in the surface resin without cutting fibres. Add extra layers for the lands.
- *Metal sheet:* start with sheet as thick as the land and mill the cells thinner. Mark lines and dimples with the same machine.

Marks go on the inside, where they cause no drag.

**What is prepared before delivery.** Each cell and each permitted group has a drawing, taken directly from the airframe model. It shows the new panel, fasteners, stringer splices, cutting order, and supports needed while the cell is open. The strength and flooding checks are done once. A chart forbids cuts through frames, through the keel, or through two neighbouring cells that carry the same main load.

**How to repair.**

1. Mark how far cracks, dents or heat damage extend. Add the stated margin on every side.
2. Lay the marked box on the paper chart. Choose the smallest permitted group whose cut lines lie outside it.
3. Fit the supports. Drill through two or more dimples on the side that stays, and pin the removable guide there. The holes later take fasteners.
4. Run a small router along the guide. At each corner the guide is curved, and the bit traces the corner. The bit diameter is well below twice the corner radius.
5. Smooth the edge. Check the remaining land for cracks.
6. Drill through the dimples with a clip-on bush. Fit the filler, seal beads and new panel, with the panel on the inside. Every fastener position is filled, corners included.
7. Splice any cut stringer with a matching channel, using at least four fasteners on each side.
8. Test the space between the seal beads for leaks. Record the cell number.

The new panel carries the same marks, so it can be repaired later.

**If a permanent rail is wanted.** A rail 2 to 12 mm wide and 0.5 to 4 mm high can be made beside each line. Saw and drill guides clip to it, and end stops prevent cutting too far.

**What could go wrong and the remedy.**

| Failure | Sign | Answer |
|---|---|---|
| Damage crosses a frame | Chart shows no permitted group | Use the separate frame repair, or ask the design team |
| Cutter leaves the line | Remaining land narrower than 28 mm | Move out to the next line |
| Hidden damage in a composite | Dull sound or ultrasonic signal | Enlarge the marked box before cutting |

## 6. Sizes and settings

| Quantity | Unit | Works from | Works to | Preferred | Example value | Basis |
|---|---|---|---|---|---|---|
| Cell side | mm | 150 | 1,000 | 300 to 600 | 500 x 450 | Frame spacing |
| Land width | mm | 25 | 80 | 50 to 65 | 60 | Two rows on each side need 60 with 4 mm rivets; narrower lands take one row |
| Extra land thickness | % of skin | 20 | 120 | 30 to 60 | 50 | Calculated |
| Margin round damage | mm | 10 | 75 | 20 to 40 | 25 | Estimated |
| Corner radius | mm | 20 | 100 | 25 to 50 | 30 | Estimated |
| Router bit diameter | mm | 3 | 12 | 4 to 8 | 6 | Estimated |
| Fastener pitch | diameters | 4 | 8 | 4 to 6 | 5 | Common practice |
| Dimple depth | mm | 0.1 | 0.5 | 0.2 to 0.3 | 0.3 | Estimated |

## 7. Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Cell shape | Triangles or hexagons | Suits skins without straight stringers; curve every corner |
| Grid layout | Lands follow the main load paths | Fewer lands; larger cells elsewhere |
| Coverage | Only near doors, floats and the hull's lower edge | Ordinary repairs elsewhere |
| Marking | Colour or texture | Use where raised lines would trap water |
| Joining | Bonded, welded or bolted | Bonded lands need no dimples; allow for weaker metal beside a weld |
| Panel side | Outside, for quick access | No filler, more drag |
| Temporary panel | Bolts with captive nuts | State lower limits for one ferry flight |
| Severe damage | Replace a whole section at its joints | Cell numbers then name the section |
| Cutting tool | Saw on straight lines, router at corners | Stop the saw where the curve begins |
| Other uses | Boats, tanks, vehicle bodies, wind turbine blades | Resize lands for the skin load |

**Combinations that work together:** the channel between the seal beads can join a leak-test line that serves the hull joints. Lands that share metal with existing frame pads add less weight.

## 8. Worked examples

**Example 1 [calculated]. Lower hull side of an 8,618 kg, 22.9 m span amphibious aircraft.** The skin is 0.8 mm aluminium with frames every 500 mm and stringers every 150 mm. A cell spans one frame bay and three stringer bays, so it is 500 x 450 mm. Lands are 60 mm wide and 1.2 mm thick.

*Joint strength.* The skin can carry 0.8 mm x 310 MPa = 248 N per mm of edge. Two rows of 4 mm rivets, each carrying 2.65 kN in shear (handbook value from memory, to be checked), at 20 mm pitch carry 2 x 2,650 / 20 = 265 N per mm. The drilled land carries 1.2 x (20 - 4.1) / 20 x 310 = 296 N per mm. Both exceed the skin. Edge distances of 8 mm and 14 mm between rows fill the remaining 30 mm. Rivet bearing and buckling still need checks.

*Weight.* Each cell owns half of the lands around it: (950 x 60 - 60²) / (500 x 450) = 23.7% of its area. At 50% extra thickness this adds 11.9% to the skin, or 0.26 kg per m². This example protects only the 20 m² most likely to be hit, which adds 5.3 kg. Permanent rails 10 mm wide and 3 mm high would add another 7.0 kg, so the guide is removable.

*Choosing the cut.* Measured from the corner of cell A2, damage covers 410 to 470 mm across and 120 to 200 mm down. With a 25 mm margin, the box covers 385 to 495 and 95 to 225. It lies inside 500 x 450, so only A2 is removed. If the crack reached 480 mm, the box would reach 505 mm, and A2 and A3 would both be removed.

**Example 2 [not yet tried]. Bench panel.** Print a plastic panel with four 150 mm cells, 1.6 mm skin and 50 mm lands 2.4 mm thick. Damage it, repair it by the chart with 3 mm bolts in one row, and compare its stiffness, leaks and failing load with an undamaged panel.

## 9. Test results

No tests have been done.

## 10. Summary statements

1. A structural skin divided into cells by thicker lands, in which permitted cut lines and fastener positions are formed on the lands when the skin is made, before any damage.
2. The skin of statement 1, in which the part of a land left after cutting along its line has room for the fasteners of a replacement panel.
3. The skin of statement 1 or 2, in which cells are 150 to 1,000 mm across, and lands are 25 to 80 mm wide and 20 to 120% thicker than the skin.
4. The skin of any earlier statement, moulded on a printed mould whose surface forms the lines and dimples.
5. The skin of any earlier statement, with dimples or a rail that locate a removable cutting guide with curved corners.
6. A method of repairing the skin of any earlier statement, comprising marking damage and a margin, choosing the smallest permitted group of cells, cutting along the guide with a tool that traces each corner, and fitting a copy of the removed skin to the remaining lands.

## 11. Use of AI

An AI system searched, calculated, drew and wrote this. A named person must check every statement.

## 12. Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
