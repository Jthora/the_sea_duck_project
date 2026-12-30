# V-22: can we predict how fast the pressure rises in a sealed hydrogen tank?

*Prediction saved and pushed to Git in commit 413d03e, before the measured rates were opened. Compared 2026-12-30. Prepared by AI; no person has checked it.*

**Result: passed on NASA's 4.89 m³ tank, missed on small steel spheres.** The pass mark was 25% on average, with no test off by more than a factor of 1.6.

| Tests | Average miss | Worst | Lean | Result |
|---|---|---|---|---|
| 4.89 m³ aluminium tank, 0.35 to 3.5 W/m², 7 tests | 17.8% | factor 1.48 | 9% too slow | **Passed** |
| Spheres 23 and 56 cm across, 53 to 405 W/m², 11 tests | 28.3% | factor 1.69 | 28% too slow | **Missed** |
| The old well-mixed sum, on the 4.89 m³ tank | 40% | factor 3.12 | 40% too slow | Would have missed |

The model says pressure rises more slowly than it really does, in all 11 small tests and in 5 of the 7 larger ones. **Anyone using it for safety should shorten its waiting times.** [AP-032](../../analysis/AP-032_island-stop/README.md) multiplies them by 0.75, with a range of 0.5 to 1.0.

## Why a still tank is different

Heat warms the hydrogen gas and the liquid touching the wall. Both rise, so a warm layer collects at the surface while the liquid below stays cold. The surface sets the pressure. Our program cuts the tank into thin level slices of gas and liquid and follows the warm stream that climbs the wall. It uses textbook formulas, and none was adjusted to these tests.

## The larger tank

Reports: NASA [TM-103804](https://ntrs.nasa.gov/citations/19910011011) (1991) and [TM-105411](https://ntrs.nasa.gov/citations/19920009200) (1992).

| Heat, W/m² | Full | Predicted, kPa/h | Measured | Miss | Well-mixed sum |
|---|---|---|---|---|---|
| 0.35 | 83% | 0.282 | 0.223 | +26% | 0.209 |
| 2.0 | 83% | 2.61 | 3.47 | -25% | 1.38 |
| 3.5 | 83% | 5.49 | 8.14 | -33% | 2.61 |
| 2.0 | 49% | 2.87 | 2.72 | +6% | 1.87 |
| 3.5 | 49% | 5.69 | 6.07 | -6% | 3.65 |
| 2.0 | 29% | 3.40 | 3.82 | -11% | 2.58 |
| 3.5 | 29% | 6.73 | 8.21 | -18% | 4.77 |

NASA could not explain a sudden speed-up in the 83% test at 3.5 W/m², which is our worst miss.

## The small spheres

These were added because our own tank takes about 58 W/m², far more than the larger tank did. The report is NASA [TN D-5196](https://ntrs.nasa.gov/citations/19690014790) (1969), with details from [TN D-4171](https://ntrs.nasa.gov/citations/19670028965). At 53 to 69 W/m², close to our heat flow, the four scored tests missed by 6 to 31%. TM-103804 says that hydrogen boils at the wall above about 100 W/m², which the program leaves out, and the misses grow to 41%.

The 56 cm sphere reached 3 bar in 0.70 to 0.88 of the predicted time in its three scored tests. We read those times from printed graphs, to about 0.7 minutes.

## What was seen beforehand

- The statement that pressure rose several times faster than a well-mixed sum.
- That the warm layer in one test was about 5 cm deep, and that the 29% tests were not quite steady.
- For the spheres, that filling changes the rate only slightly, and that two tests ended early. One measured rate, test 2 of the 56 cm sphere, slipped through a search. It is left out of the score.
- An AI may have met these public reports in training.

## Where to use it

Closed, still tanks from about 0.006 to 5 m³, from 29 to 83% full and up to about 70 W/m². Treat its times as too long.

It has not been tested on a lying cylinder, on moving tanks, or while gas is being drawn off. Larger tanks may do worse. NASA quotes a 208 m³ tank that rose at 3.6 kPa/h, over 10 times the mixed rate. Our program gives about 2 kPa/h for a tank like it, but we do not know how full it was.

**Run it again:** `python3 validation/V-22_sealed-hydrogen-tank/score.py`. To repeat the prediction, run `predict.py`, which needs numpy.
