# V-09: the Savoia S-55-X hull, predicted before looking

## Pass marks, written 2026-12-29 before any result was opened

| Quantity, held-back half | Pass | Why this mark |
|---|---|---|
| Drag at set trim | Typical error 10% or less of the average measured drag | We want 25% spare thrust at takeoff (problem P9). A 10% drag error leaves most of it |
| Moment at set trim | Typical error 10 lb ft or less | At 80 lb of load that is a tenth of the hull width in balance position |
| Free-to-pitch drag and trim | 10% or less, and 1.5 degrees or less | Same drag reason. Our best-trim search moves in 2-degree steps |

"Typical" is the root-mean-square error printed by `compare.py`. The method that counts is `1_tank_plus_corrections`. The others are for comparison.
**Our own guess before looking:** it will miss, with about 20% drag error, because the S-40 has a V bottom and the Savoia is flat.

## Saved predictions

Saved 2026-12-29 19:15 CST. SHA-256 fingerprints, recorded before any result was opened:

| File in `predictions/` | SHA-256 |
|---|---|
| 1_tank_plus_corrections.csv | `485293a46beb6b961a991ae3f90cfbc76e6930dbdeb16c89b731a7e852854dbd` |
| 2_plain_tank_scaling.csv | `bc5372c824be23bb9cf3220b39a4e64f1339cfe692f7a40f73d4ca223e9b49fb` |
| 3_planing_formulas_only.csv | `d6f84d1ea0a7096643f6d1d74036314f1bcc6f790b1ffce9faeb48f1fa5f2b1e` |
| 4_free_to_pitch.csv | `e5577bf00caa99454895bc3ee61077a76161c7a82fc487e3e6c1d93399e9da74` |

The time stamp and fingerprint are what we can show. No outside witness holds a copy. `compare.py` prints a different fingerprint, because it reads the line endings another way.

## Result: missed

*Compared 2026-12-29, 19:15 to 19:16 CST. The method was not changed after the practice half was opened.*

| Held-back half | Result | Pass mark | |
|---|---|---|---|
| Drag at set trim, 88 runs | 29% | 10% | Miss |
| Moment, 87 runs | 25 lb ft | 10 lb ft | Miss |
| Free to pitch: drag | 22% | 10% | Miss |
| Free to pitch: trim | 2.3 degrees | 1.5 degrees | Miss |

![Three graphs. Predicted drag follows the tank up to about 30 feet per second, then climbs far above it. In the free-to-pitch run the drag peak is close and the fast part is too high.](comparison.png)

Where the drag error sits (speed coefficient = speed / √(g × hull width)):

| Speed coefficient | S-40 plus corrections: held back / practice | Planing formulas alone, usable runs: held back / practice |
|---|---|---|
| Under 2, still floating | 22% / 16% | too few |
| 2 to 3.5, the hump | 19% / 10% | 15% / 10% |
| 3.5 to 5.5, skimming | 10% / 26% | 18% / 18% |
| Over 5.5, near takeoff | **71% / 108%, too high** | 35% / 38%, too low |

A takeoff sum uses only the best trim at each speed. There the S-40 method was 14% off at the hump (-8% to +33%, 15 cases, loads of 40 lb and over). Above 5.5 it was 104% too high on average (-1% to +166%, 15 cases).

## What we think happened

- **Fast runs.** The S-40 numbers carry the drag of water hitting its rear hull. At 40 lb and over and small trim, up to a speed coefficient of about 6.5, the Savoia needs little more than the formulas give for the front hull alone. Its rear hull is probably dry there. Its step is deeper at the edges: 8.6% of the width, against 6.6%. At larger trim its drag climbs too. This is an explanation, not a measurement.
- **Moment.** One hull's balance does not carry over to another. Do not use either method for trim or porpoising.

## Where the method may be used

| | |
|---|---|
| May be used | Best-trim drag between speed coefficients 2 and 3.5, for one stepped hull with front length 2.6 to 2.8 widths and load coefficient 0.38 to 0.94. Allow ±15%, and up to 33% too high |
| Not for | Moment, speed coefficient over 5.5, waves, spray, two hulls side by side, or full-size promises |

## Run it again

```bash
source tools/setup/activate.sh
python validation/V-09_savoia-hull/check_method.py   # S-40 data only
python validation/V-09_savoia-hull/predict.py        # prints; --save never replaces a saved file
python validation/V-09_savoia-hull/score.py
python validation/V-09_savoia-hull/slim_hull.py      # our own hull, an estimate made afterwards
```

The steps are in `method.py`: match the angle of the front keel, scale the S-40 readings by hull width, add the difference in floating balance below speed coefficient 2, and add the difference between the two bottoms from the planing formulas above it. On S-40 data alone the smoother repeats a left-out curve with a typical error of 4.7%. `openfoam_loads.py` reads the loads from the S-40 flow simulation.

**Next test:** predict the Latécoère 521 hull (NACA TN 836) from both hulls. Pass if its best-trim drag lies between the two predictions at 80% of speeds.
