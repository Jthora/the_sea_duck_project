# V-20: the Latécoère 521 hull, predicted before looking

*Prediction saved and pushed to Git in commit ac451bf, before any drag figure was opened. Compared 2026-12-30. Prepared by AI; no person has checked it.*

**Result: passed, with a warning.** At the hump, the first drag peak of a takeoff, our typical error was 12% against a mark of 15%. Near takeoff it was 5% against 25%, but the report's best-angle curves cover only two of the four speeds we meant to score. The lowest readings at other angles suggest about 20% over all four. Most hump errors were on the unsafe side: the real drag was 12 to 15% higher than we said from a speed coefficient of 2.5 upwards.

![Predicted and measured drag of the Latécoère hull. The prediction runs a little below the tank readings through the hump, crosses them near a speed coefficient of 4.3, and is too low at the very end.](comparison.png)

| Part of the run | Our method | S-40 tank data alone | Planing formulas alone | Pass mark |
|---|---|---|---|---|
| Hump, 7 speeds | **12%**, worst 15% too low | 11% | 15% | 15% |
| Near takeoff, 2 speeds | **5%**, worst 7% too high | 18% | 74% | 25% |
| Near takeoff, adding 2 speeds read from single-angle graphs | 20%, worst 32% too low | not scored | not scored | 25% |

Scaled S-40 data alone would also have passed. What our method adds is the wet rear hull, and the second test below shows where that counts.

## A second test: two long hulls close to ours

The Sea Duck's front hull is 4.1 widths long, and the hulls we had tested our sums on were 2.6 to 2.8. NACA towed a family with fronts of 3.9 and 4.7 widths and loads up to a coefficient of 1.13 ([ARR 3J23](https://ntrs.nasa.gov/citations/19930093036), 1943). We ran the same frozen method on two of them and saved the answers before opening the graphs. This second prediction was not pushed to Git first, so its order rests on our word and the time inside `prediction_long.json`.

| Typical error at the best nose angle | Model 145, front 3.93 widths | Model 146, front 4.72 widths | S-40 data alone |
|---|---|---|---|
| Hump, load coefficient 0.6 and over | 7.0% | 6.3% | 9 to 10% |
| Speed coefficient 3.5 to 5.5 | 3.3% | 5.2% | 9 to 10% |
| Over 5.5 | 7.3% | 4.5% | 33 to 39% |

Single cases ranged from 13% too low to 22% too high. There was no pass mark for this test. Both hulls have the same V angle as the S-40, within 2 degrees, which helps the method.

## The question

Can we work out how hard a flying-boat hull is to pull through the water, from its drawing alone? NASA's predecessor towed a 1:10 model of the Latécoère 521, a large French flying boat ([NACA TN 836](https://ntrs.nasa.gov/citations/19930081590), 1941). We predict its drag at the best nose angle.

## Pass marks, written before the results were opened

The scored line is a takeoff at the design weight. The load on the water starts at a load coefficient of 0.428 and falls to zero at a speed coefficient of 5.5, by 1 - (speed / takeoff speed)². The measured value is read from the report's best-angle curves, between load curves where needed.

| Part of the run | Speeds scored | Pass |
|---|---|---|
| **Hump**, the first drag peak | Speed coefficient 2.0 to 3.5, every 0.25 | Typical error 15% or less |
| **Near takeoff** | Speed coefficient 4.5 to 5.25, every 0.25 | Typical error 25% or less |

"Typical" is the root-mean-square error in percent of the measured drag. Both must pass. Fixed loads of 0.1 and over, at speed coefficients of 5 and over, are reported beside this but do not decide it. If the report has no reading at a speed, we leave that speed out and say so.

**Speed coefficient** is speed / √(g × hull width). **Load coefficient** is load / (weight of a cube of water one hull width wide).

## The method, and why

| Part | Method | Reason |
|---|---|---|
| Hump | The mean of scaled S-40 tank data and planing formulas | On earlier hulls the two were close, and erred in different directions |
| Faster | Planing formulas for the front hull, plus friction on a wet rear hull | S-40 data alone was twice too high for the Savoia, and formulas alone were too low. The difference is the rear hull |

The S-40's extra drag at speed matches friction on 0.5 to 0.8 square hull widths of its rear bottom. The Savoia's matches about 0.2. The Latécoère has the shallowest step of the three (2.1% of the width) and the flattest rear (2.2 degrees), so water should cling to it more. **We assume 1.05 square widths, halfway between the S-40 and fully wet.** That is a judgement, and it decides the fast part of this test.

**Our guess before looking:** the hump passes. The fast part is about an even chance.

## What was seen beforehand

- A script (`hide.py`) hid lines about drag. One half-hidden sentence in the summary still showed that the rear hull and tail interfere with the water at high speed. We already expected a wet rear from the drawing.
- The offsets table, the drawing on page 15 and the test conditions were read in full. No page with a drag graph was opened.
- An AI may have met this public report in training. We do not recall any of its values.
- Before the second test we had read that report's text, which describes trends between its hulls in words and percentages. We had not opened its drag graphs.

## Where to use it

| | |
|---|---|
| May be used | Drag at the best nose angle for one stepped hull with a V bottom near 20 degrees, a front 2.8 to 4.7 widths long and a load coefficient up to 1.1. Allow ±15%, and 30% below a load coefficient of 0.08 |
| Not for | Flat bottoms, nose angle, balance, bouncing, spray, waves, two hulls side by side or full-size promises |

For our own hull, use the readings of model 145 directly. They are in `measured_long.csv`.

**Reading the graphs.** One reader took the points by eye. We estimate 0.001 in drag coefficient for the Latécoère and 0.1 lb for the long hulls, about 2%.

**Run it again**

```bash
source tools/setup/activate.sh
python validation/V-20_latecoere-hull/score.py        # Latécoère
python validation/V-20_latecoere-hull/score_long.py   # the two long hulls
shasum -a 256 -c validation/V-20_latecoere-hull/prediction.sha256
```
