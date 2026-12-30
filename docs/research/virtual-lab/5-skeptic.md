# Can we believe the virtual test laboratory?

Started 2026-12-30 01:01 CST. Finished 2026-12-30 01:33 CST. One AI agent; no person has checked it.

> **Later, 2026-12-30:** the Latécoère test proposed below was [passed](../../../validation/V-20_latecoere-hull/README.md). A NACA hull close to ours was also found, so [takeoff from calm water](../../../analysis/AP-029_leaving-the-water/README.md) is now likely by calculation.

**The records can be trusted. Some of the advice was too generous.** The old data were typed correctly, the saved predictions are intact, and all 15 cases gave the same results again. But most "usable ranges" do not cover our 17-tonne aircraft. This folder's other reports now carry correction notes.

## What each method may decide

| Decision about the Sea Duck | Method | May we use it? |
|---|---|---|
| Compare hulls by drag at the hump, the first drag peak of a takeoff | Planing formulas and S-40 tank data, side by side | **For comparing only.** Our hull is outside both tests |
| Show that it can leave the water | The same | **No.** Near takeoff speed one is up to 165% high and the other up to 48% low |
| Nose angle, bouncing or balance on water | None | **No** |
| Choose engine size from climb thrust | NASA propeller method (V-13) | **For planning,** with the range 0.74 to 0.88. Our 5 blades and fast tips are untested |
| Reject a wing that flutters too early | V-04's method, speed lowered by 15% | **Yes, to reject.** Passing clears nothing |
| Clear the booms, tail or strut-braced wing of flutter | None | **No** |
| Wing lift before the stall | V-11's method, 6% off the slope | **Yes** |
| Rear loading limit | V-11's method | **With 6 points of margin,** not 5 |
| Cruise drag, fuel, range, one-engine climb | V-11, V-15, V-16 | **No single figure.** Errors go both ways |
| Thickness of webs and their stiffeners | NACA hand formulas, load divided by 1.25 | **First sizing** of flat riveted aluminium |
| The same | CalculiX model (V-05) | **No,** not even for webs. See below |
| Promise an empty weight or cargo | V-05b, V-14, V-17 | **No.** Use a range |
| Design an electric motor | V-12 | **No** |

## Checks that came out well

| Check | Result |
|---|---|
| Retype a random fifth of the tables in four reports, from page images | 867 values, **none wrong**. The true error rate is probably below 0.4% |
| Read 39 drag points again from two Savoia graphs | 0.16 lb apart at most |
| Units, and fingerprints of five source reports | No errors |
| Run everything in a clean copy | 15 of 15 ran in 761 seconds, with every score the same and no saved file changed |
| Simulate four more beams, drawn by lot | Same loads and same failures |
| Look for retuning | None found. V-05's program changed after saving, but still gives the saved loads for the six beams tried |

**Were predictions saved first?** File times agree with every report, though some gaps are short: 10 seconds for V-04 and 23 for V-17. Only V-12 was in Git before its answers were opened, though the fingerprint of its sealed measurements matches no file. The others rest on their agents' word, and V-05's are still not in Git.

## Our own hull prediction

We [saved a short formula sum](skeptic-checks/hull_prediction.txt) for the Savoia hull before opening any single result. We had read V-09's summary, so it was not fully blind.

| Run, 60 lb at 5° | Ours | V-09's main method | Tank |
|---|---|---|---|
| Hump, 17.2 ft/s | 10.7 lb | 11.6 lb | **10.8 lb** |
| Fast, 34.8 ft/s | 9.6 lb | 14.4 lb | **13.5 lb** |

The hump match flatters the formula. About 85% of the drag there comes from the backward lean of the load, which follows from the nose angle. No method here predicts that angle.

## Corrections

| What was said | What we found |
|---|---|
| Use scaled S-40 data at the hump (V-09) | The simpler planing formulas did better at the best nose angle: typical error 8% against 15%, in the same 14 cases. Seen afterwards, so test it blind |
| "Allow 15%" there | That is a typical error. Three of 14 cases were worse, up to 33% |
| V-09's usable range, without saying that ours is outside it | Our front hull is 4.1 widths long; the tested ones are 2.6 to 2.8. Our load coefficient at rest is 1.04 at 14.3 tonnes; the heaviest test was 0.94 |
| Use CalculiX "when the web fails before its stiffeners" | Nobody knows that beforehand. In the 27 beams where the model itself said "web", it ranged from 10% low to 68% high |
| Use flutter speeds after taking off 15% | Five of 86 were still too high, one by 21% |
| V-05b passed | Its mark was loose: 4% of takeoff weight is 18% of the parts. By V-17's marks it would miss, with the body 16% light and the total 12% |
| V-13 passed | True (3.4%), but always guessing 0.80 of ideal thrust would have scored 5.5% against a mark of 5% |
| Move the neutral point by 5% of the chord | The held-back miss was 5.6 points |
| Range and climb are "so far too pessimistic" | On average. Fuel was also up to 23% too low, and the Saab's range 15% too long |

## May Wave 2 start?

No tank test met its mark, and V-10's 10.1% stays a miss. The plan's other route is to write down where a method fails, and the limits above complete that. The project lead decides. Wave 2 should make no promise about water takeoff.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| The next test passes too easily: near takeoff, S-40 predictions reach 2.6 times the Savoia's drag | Predict one number for the Latécoère 521 (TN 836) | Drag within 15% at the hump and 25% near takeoff, at best nose angle |
| Our hull is longer and more heavily loaded than any tested | Add a long, narrow NACA hull to the library | Predict it from the shorter ones within 15% |
| Blindness rests on trust | Commit each prediction before opening the answers, as V-12 did | The commit is older than the first file with answers |

## Not verified

- We did not retype the propeller charts, twin-boom graphs or V-14 to V-17's figures.
- 28 beams were not simulated again, and nothing ran on Linux or Windows.
- We cannot test whether an AI remembered old results from training.

Repeat our checks: [typing](skeptic-checks/check_typing.py), [scores](skeptic-checks/recompute.py), [our prediction](skeptic-checks/hull_prediction.py), [our hull](skeptic-checks/our_hull.py).
