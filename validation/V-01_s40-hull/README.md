# V-01: planing formulas against a 1933 hull test

*Run 2026-12-29. OpenPlaning, which uses Savitsky's planing formulas.*

**Result: the formulas are useful near the hump and wrong at high speed.** With speed coefficient 2 to 3, drag is within 15% at 38 of 45 usable points. Near takeoff speed the formulas give only about a quarter of the measured drag. Do not use them alone to predict our takeoff.

```bash
source tools/setup/activate.sh && python validation/V-01_s40-hull/run.py      # 2 seconds, 0.15 GB
```

![Graphs of drag against speed. Lines from the formulas follow the tank points up to about 30 feet per second, then fall while the measured drag climbs.](comparison.png)

The **hump** is the speed where water drag first peaks, before the hull rises and skims. **Speed coefficient** is speed divided by the square root of gravity times hull width. **Trim** is the nose-up angle.

| Speed range | Usable points | Average drag error | Within 15% |
|---|---|---|---|
| Below the hump (under 2) | 11 of 85 | +25% | 5 |
| Hump (2 to 3) | 45 of 67 | **-2.5%** | 38 |
| Skimming (3 to 5) | 80 of 88 | -39% | 26 |
| Near takeoff (5 and over) | 79 of 79 | **-75%** | 1 |

"Usable" means the formula's own limits hold and the wet length fits on the front part of the hull. Two of the 321 readings had no solution.

**Pitching moment fails too.** At the hump the formulas give 38 lb ft too much nose-up moment on the model, because they do not know that the rear hull is also carrying load. They usually pick the same best trim as the tank: 4 of 6 cases agree, and the others are one 2-degree step away.

## Why the drag is wrong at speed

The formulas describe a plain V-shaped bottom that ends at the step. The real hull continues behind it. NACA's report says that water thrown up by the step hits the rear hull and that this friction explains the high drag (page 5). The missing drag matches 0.5 to 0.7 sq ft of extra wet surface, out of about 3.8 sq ft of rear bottom, so that explanation is plausible. We have not seen the wet area itself.

**What we do instead.** [AP-002](../../analysis/AP-002_hull-and-takeoff/README.md) scales the measured drag directly.

**Next tests**
1. Repeat with a second NACA hull that has a deeper step, to see how much the step saves.
2. Repeat with a plain V-bottom (V-02), where the formulas should work.
3. Run the same hull in OpenFOAM at three grids. The [cases are ready](../../compute/README.md), and need no rented computer.

## Data

`tn512_table2.csv` holds all 321 readings of Table II of [NACA TN 512](https://ntrs.nasa.gov/citations/19930081307), typed from page images. `moment_on_stop` marks readings where the measuring spring hit its stop. It has been typed once. Two indirect checks: the values match Figure 11 at the hump, and AP-002 uses them to repeat NACA's own takeoff result. A second person should still type it independently.

Nothing was fitted. Tank accuracy is stated as 0.1 lb of drag and 0.1 degree of trim.
