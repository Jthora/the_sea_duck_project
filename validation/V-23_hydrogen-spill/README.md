# V-23: can we predict where spilled liquid hydrogen goes?

*Prediction saved and pushed to Git in commit a2c7506, before the measurements were opened. Compared 2026-12-30. Prepared by AI; no person has checked it.*

**Result: missed. The distance part passed and the time part could not be tested.** Our distance to the edge of the burnable cloud agreed with all five spills without fire. Where the sensors could locate that edge, we were within a factor of 1.4. Our mark also asked for a match in time. The report we chose for that stops its graph at 6.5 seconds, while the cloud could still burn, so we have no evidence for our times.

## Distance: seven large spills in Norway's test series

[FFI report 20/03101](https://www.ffi.no/en/publications-archive/large-scale-leakage-of-liquid-hydrogen-lh2-tests-related-to-bunkering-and-maritime-use-of-liquid-hydrogen) describes liquid hydrogen released from a road tanker onto concrete. Sensors stood 30, 50 and 100 m away, up to 1.8 m high. Hydrogen burns in air above 4% by volume.

| Test | Release | Wind | Edge of 4%, predicted | Measured |
|---|---|---|---|---|
| 1 | 0.23 kg/s, down | 3.2 m/s | 27 m | under 30 m |
| 2 | 0.47 kg/s, down | 4.1 | 43 | about 31 |
| 3 | 0.73 kg/s, down | 5.8 | 56 | 43 |
| 4 | 0.83 kg/s, level | 6.7 | 61 | 60 |
| 7 | 0.16 kg/s, down | 6.5 | 29 | under 30 |
| 5, before it was lit | 0.72 kg/s, down | 5.2 | 55 | 40 |
| 6, before it was lit | 0.83 kg/s, level | 2.7 | 40 | 42 |

The measured edge lies between two sensor rows, so it is an estimate too.

**That pass mark was loose.** Guessing 42 m every time would also have passed. A harder check, chosen afterwards, compares the highest hydrogen share in each sensor row. Our typical error over 15 readings is a factor of 1.6, against 2.4 for the best constant guess. The worst is a factor of 3 too low, for the level jet in light wind.

## Other comparisons

| | Predicted | Measured | |
|---|---|---|---|
| Three litres on a road surface, still air: time until safe | 28 s | [still 22% near the ground at 6 s](https://www.osti.gov/servlets/purl/5206437) | Not settled |
| Pool radius on water, 5 litres/s | 1.0 m | [0.4 to 0.6 m](https://hysafe.info/wp-content/uploads/sites/3/2021/04/D39_2021-01-PRESLHY_ChapterLH2-v3.pdf) | Too large by about 2 |
| NASA's 5.1 m³ spill on sand: time to boil off | 90 s | 43 s | Too slow by 2.1. Not blind |

## What was seen beforehand

- The lowest air temperatures at 30 m in tests 1 to 3 slipped past the hiding script. They hint at the hydrogen share there. Tests 4 to 7 stayed hidden.
- We remembered parts of NASA's White Sands result, so that spill was never counted. Its original papers are not free, which is why the main test uses the Norwegian report.
- An AI may have met these public reports in training.

## Where to use it

- **Distance near the ground:** releases up to about 1 kg/s in wind of 3 to 7 m/s and cool, damp air. Allow a factor of 2.
- **Never tested:** hundreds of kilograms at once, light wind, warm air, buildings or aircraft in the way, and how long a cloud lasts.

**A useful finding.** The tests, and our sums, show a cloud that stays low. Hydrogen gas is light, but this cloud is cold, and in cool air the two nearly cancel. FFI saw no clear lift-off.

**Run it again:** `python3 validation/V-23_hydrogen-spill/score.py`. To repeat the prediction, run `predict.py` after `source tools/setup/activate.sh`.
