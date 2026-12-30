# V-21: can we predict a small centrifugal compressor at several tip gaps?

*Prediction saved and pushed to Git in commit b02f722, before the measured results were opened. Compared 2026-12-30. Prepared by AI; no person has checked it.*

**Result: missed.** Our efficiency was close, 0.7 points off on average and 1.5 at worst. But we predicted that the stage loses 0.45 points for each 1% of extra tip gap, and NASA measured 0.17. Both had to pass.

A **centrifugal compressor** is a wheel that flings air outwards to squeeze it. The **tip gap** is the space between its blades and the casing, given here as a share of the blade height at the exit.

| Tip gap | Predicted efficiency | Measured | Miss, points | Predicted pressure ratio | Measured |
|---|---|---|---|---|---|
| 3.9% | 0.791 | 0.785 | +0.6 | 5.65 | 6.15 |
| 6.4% | 0.780 | 0.779 | +0.1 | 5.60 | 6.03 |
| 8.9% | 0.769 | 0.774 | -0.5 | 5.54 | 5.95 |
| 11.3% | 0.758 | 0.773 | -1.5 | 5.47 | 5.90 |

| Pass mark | Result | |
|---|---|---|
| Efficiency within 2 points on average, 4 at worst | 0.7 and 1.5 | passed |
| Slope with gap within 30% | 0.45 against 0.17. NASA quotes 0.24, leaving out the largest gap | **missed** |
| Pressure ratio within 5% on average (a side mark) | 7% low | **missed** |

## The test

[NASA TM X-3552](https://ntrs.nasa.gov/citations/19770018140) (1977) describes a wheel 161 mm across. It takes in 1.03 kg/s of air and was designed for a pressure ratio of 5.9:1. We followed the air along one average path and subtracted losses with published formulas. A script hid the results while we read the shape and the test method.

## Why the slope missed

- **The wheel alone behaved as predicted.** We expected 0.47 points for each 1% of gap, and NASA measured about 0.5 with an open diffuser, the ring that slows the air after the wheel.
- With vanes in the diffuser, the whole stage felt only half as much. NASA puts a further loss of about 2 points down to air flowing back from diffuser to wheel. We have not shown that this explains the slope.
- A second NASA wheel ([TP-1091](https://ntrs.nasa.gov/citations/19780003059)) shows the same pattern: 0.26 points measured for the stage, 0.47 from our method.

**Until the method is mended, use the measured 0.24 to 0.26 for a stage with a vaned diffuser.**

Part of the pressure miss comes from the airflow. We used the design flow of 1.03 kg/s, but efficiency peaked near 0.98. At that flow we get 5.80, still 6% low.

## What was seen beforehand

- The design figures of TM X-3552, including its efficiency goal of 0.769.
- Scraps of its text about airflow limits, without any efficiency.
- One result of TP-1091, through a careless search: its wheel would reach 0.854 with no gap. That report is therefore not a blind test.
- Results of [NASA's 4:1 wheel CC3](https://ntrs.nasa.gov/citations/19970035037), used openly. On it we chose the friction formula and the share of the exit filled by slow air (10%). The method then gives 0.830 against 0.832 measured. Some CC3 dimensions were recalled or estimated.
- An AI may have met these public reports in training.

Nothing was changed after the first run on the test wheel.

## Limits

- The loss formulas were typed from memory of the open literature, not copied from the papers.
- The measured pressure ratios were read from a crowded graph, to about 0.07. Two of that report's figures label the gaps differently.
- For TP-1091 at a 7.6% gap, the method is 1.9 points low in efficiency and 15% low in pressure. It is weakest for wheels with a very narrow exit.

**Where to use it:** first estimates of efficiency for single wheels of 4:1 to 6:1 and about 1 to 5 kg/s, within 2 points. Do not use it for the effect of tip gap on a stage, or for pressure ratio.

**Run it again:** `python3 validation/V-21_small-compressor/score.py`
