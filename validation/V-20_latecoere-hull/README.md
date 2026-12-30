# V-20: the Latécoère 521 hull, predicted before looking

*Prediction written 2026-12-30, before any drag figure was opened. Prepared by AI; no person has checked it.*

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

- A script (`hide.py`, below) hid lines about drag. One half-hidden sentence in the summary still showed that the rear hull and tail interfere with the water at high speed. We already expected a wet rear from the drawing.
- The offsets table, the drawing on page 15 and the test conditions were read in full. No page with a drag graph was opened.
- An AI may have met this public report in training. We do not recall any of its values.
