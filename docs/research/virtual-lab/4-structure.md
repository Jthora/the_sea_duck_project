# Can we predict when a thin metal beam breaks?

Started 2026-12-29 19:10 CST. Finished 2026-12-30 00:22 CST. One AI agent; no person has checked it.

**Not with our simulation, when the weak part is a stiffener.** We predicted the strength of 34 old test beams, saved the answers, and then looked. The computer model promised up to 68% too much. A 1950s hand method did better. A separate test of our weight method on one small twin passed.

> **Correction, 2026-12-30.** See the [skeptic's report](5-skeptic.md).
> - "Either method" for a web that tears is not usable advice, because nobody knows beforehand what will fail. In the 27 beams where CalculiX itself said "web", it was between 10% low and 68% high. Use the hand formulas, with the load divided by 1.25.
> - The small-twin pass had a loose mark: 4% of takeoff weight is 18% of the three parts. The parts were 12% too light together, and the body 16%.

## 1. Thin-web beams (case V-05)

A wing spar or hull frame is often a thin sheet, called the web, between two strong edges. Small posts called uprights hold the edges apart. NACA broke 34 such beams and published the results in 1952.

| | Practice, 22 beams | Held back, 12 beams | Pass mark |
|---|---|---|---|
| CalculiX model, average size of error | 18.5% | 32.4% | 10% |
| CalculiX, right failure named | 7 | 6 | three in four |
| Hand formulas, average size of error | 11.7% | 8.5% | 10% |
| Hand formulas, right failure named | 13 | 11 | three in four |

The hand formulas are not a fair test, because NACA partly fitted them to these beams.

![Dot chart of the errors for 34 beams, split by whether the web or an upright failed first.](../../../validation/V-05_thin-web-beams/comparison.png)

| If the beam fails by | CalculiX is | Use |
|---|---|---|
| Tearing of the web | 10% low to 19% high | Either method |
| Bending or crushing of an upright | 9% low to 68% high | Hand formulas only, with the load divided by 1.25 |

**Why it missed.** Finer meshes changed the load by 3.5% or less, so the mesh is not the cause. The model glues parts together that were riveted. Three beams with the same sizes and different rivets broke at 135, 143 and 159 kN, and our model cannot tell them apart. It was also too short to show some slanting bows. Most of the gap is still unexplained.

These results hold for flat, riveted aluminium webs 0.26 to 3.1 mm thick under one steady load. They say nothing about curved, bonded, carbon or printed parts. The [case page](../../../validation/V-05_thin-web-beams/README.md) has every beam and every check.

## 2. What this changes for our aircraft

Our structure weights in [AP-008](../../../analysis/AP-008_structure-weight/README.md) let every stiffened web carry 125 MPa. **Ten of the 34 beams failed below that,** at 77 to 122 MPa, mostly because their uprights were light or thin. Webs whose uprights were at least 3.1 times as thick as the web, with at least 0.3 of its area, all reached 129 MPa. We chose those two limits after seeing the data, so treat them as a first guess.

## 3. Weights of a small twin

We predicted the parts of a Cessna 414A from its outside shape, then opened a NASA table of real weights.

| Part | Predicted, kg | Published, kg | Miss, share of takeoff weight |
|---|---|---|---|
| Wing | 256 | 291 | -1.2% |
| Body | 260 | 308 | -1.6% |
| Tail | 76 | 73 | +0.1% |
| **Together** | **592** | **673** | **-2.7%** (target: 4%) |

Three limits apply:

- This covers three of sixteen groups. We found no free weight list for a whole small twin, so the plan's step 3 stays open. Predictions for a Tecnam P2006T, an Islander and a Cessna 404 are saved in case one turns up.
- The AI may have met the 414A's weights in a textbook during training.
- Three more twins, run after their weights had been seen, missed by -4.9%, -1.3% and -5.2%. Two of those are outside the target.

Our newer wing method was 11 to 26% too light on four of five small twins. The older formula was 18 to 31% too heavy on all five. Adding about 15% to the newer one is a reasonable allowance until it is tested. The [weight page](../../../validation/V-05_thin-web-beams/small-twin-weight/README.md) has the details.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| The model hides weak uprights | Join parts at the rivets and model four bays | Predict another published beam series, unseen |
| AP-008 has no upright check | Add NACA's formulas to size spar and frame uprights | Rerun AP-008 and report the added weight |
| Stress in the uprights is not compared | Type figures 11 to 15 of TN 2662 | Save our stresses first; pass mark 10% |
| No full weight list for a small twin | Look for a scanned military weight report | All groups within 4% of takeoff weight |

## Not verified

Metal strengths are book values recalled by the AI, and so are NACA's formulas. The large beams' flanges are estimated. V-06 (stiffened panel) and V-08 (landing loads) were not attempted. Printed metal has not been tested at all.
