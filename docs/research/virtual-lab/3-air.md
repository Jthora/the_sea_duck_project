# Air, stability and flutter: which tools can we trust?

Started 2026-12-29 19:10 CST. Finished 2026-12-29 19:44 CST.

We replayed three old wind-tunnel experiments on a computer. For two of them we saved our predictions before looking at the measurements.

**Lift and flutter came out well. Drag and balance did not.** This is the project's first reproduced flutter test, which the plan asked for before we study our own booms.

> **Correction, 2026-12-30.** See the [skeptic's report](5-skeptic.md).
> - Lowering flutter speeds by 15% leaves 5 of 86 runs still too high, one by 21%. Use the method to reject a wing, not to clear it.
> - Move the calculated neutral point forward by 6% of the chord, not 5%, because the held-back miss was 5.6 points. For AP-003 that gives 56%, and a rear limit of 46%.
> - The largest memory use is 1.1 GB, in V-04's check with more panels, and the longest single job took 156 seconds.

## Results

| Test | Blind? | What we predicted | Result |
|---|---|---|---|
| [V-11](../../../validation/V-11_twin-boom-wing-tail/README.md): wing, two booms and a tail, 269 readings | Yes | Lift slope within 7% | **Pass:** 1% low |
| | | Tail effect on balance within 15% | 18% low over a small tail movement (**miss**), 1% low over a large one (**pass**) |
| | | Neutral point within 5% of the chord | **Miss:** 4.5 to 5.6 points too far back |
| | | Drag within 15% | **Miss:** 35% too low without propellers, 30% too high with them windmilling |
| | | Extra lift from flaps within 20% | **Pass:** 3 to 18% high |
| [V-04](../../../validation/V-04_weighted-wing-flutter/README.md): wing with weights, 96 runs | Yes | Flutter speed within 15% | **Pass:** 94% of the 86 comparable runs. On average 8% too high |
| [V-03](../../../validation/V-03_agard-445-flutter/README.md): swept AGARD wing, 5 speeds | No, the answers were known | Flutter speed within 10% | **Pass:** within 4% |

*Flutter* is a vibration that feeds on the air and grows until something breaks. The *neutral point* is where extra lift acts when the nose rises. The load must stay ahead of it, or the aircraft is unstable.

![Predicted flutter speeds against measured ones. Most of the 96 dots lie slightly above the line of perfect agreement.](../../../validation/V-04_weighted-wing-flutter/comparison.png)

## Why V-07 missed

[V-07](../../../validation/V-07_naca-0012/README.md) compared two wing-section programs, XFOIL and NeuralFoil, with the NACA 0012 section. **The programs are at fault for lift, and the wind tunnel is not.**

| Evidence at Reynolds number 6 million | Lift slope, per degree | Drag at zero lift, tripped | Drag at zero lift, smooth |
|---|---|---|---|
| Best fit to the most careful tunnels ([NASA TM-100019](https://ntrs.nasa.gov/citations/19880002254)) | 0.1075 | 0.0082 | 0.0061 |
| The tunnel data used in V-07 | 1.0% and 0.5% higher | | |
| NASA's [full flow simulation](https://tmbwg.github.io/turbmodels/naca0012_val_sa.html), no tunnel walls | about 0.109, from lift at 10° | 0.0082 | |
| XFOIL | 0.114 to 0.116, **6 to 8% high** | 0.0079, 4% low | 0.0051, **16% low** |

Different tunnels and a simulation without walls agree with each other, and XFOIL stands apart. NeuralFoil learned from XFOIL and copies the error.

The smooth-surface drag has another cause. The programs assume very calm air, so the flow stays smooth for too long. With NeuralFoil's turbulence setting moved from 9 to 5, its drag rises from 0.0051 to 0.0061, which matches the review.

## What this means for our figures

| Figure | Advice |
|---|---|
| Lift slope from section tools | Keep the 6% reduction. In the blind V-11 test it cut the error from 4% to 1% |
| Drag of a smooth part | Assume a rough, turbulent surface |
| Drag of the whole aircraft | Adding 10% is far too little for a shape with nacelles and booms. Do not lower the 3.2 m² drag area. The 2.6 m² for the slimmer redesign needs an error range that reaches well above it |
| Balance limits | Move the calculated neutral point forward by 5% of the chord. In AP-003 it goes from 62 to 57%, and the rear limit from 52 to 47%. The proposed 12 to 27% loading range still fits |
| Tail angle for level flight | Do not trust it yet. V-11 was wrong by an amount equal to about 5° of tail |
| Flutter speed | Lower every calculated value by 15%. To meet a 276 kt target, a calculation must show at least 325 kt |

[AP-003](../../../analysis/AP-003_stability-and-loads/README.md) found no boom flutter below about 400 kt, using the same air-force formula that V-04 has now tested. **That still does not clear our booms.** AP-003 holds the wing still and leaves out controls, engines and propellers.

## Problems, solutions and tests

| Problem | Solution | Test that would prove it |
|---|---|---|
| Boom flutter with a moving wing is not calculated | Join wing, booms, tail and engines in one beam model with SDPM air forces | Predict a published twin-boom or T-tail flutter test blind, within 15% |
| V-04 missed a mild flutter of the bare wing, 42% too high | List every lightly damped vibration, not only the first to grow | The same run, using a measured vibration shape |
| Steady nose-down error in V-11 is unexplained | Test wing, booms and tail one at a time | Blind prediction of a tail-off test, within 0.01 |
| Drag of junctions, gaps and nacelles is missing | A part-by-part drag count from published measurements | Blind prediction of another nacelle model, within 15% |
| AP-003's AVL file gives no `COMPONENT` numbers, so AVL weakens the tail and fins where they touch | Give tail and fins the same number | Done on a copy: the neutral point stays put, and yaw stability changes from 0.215 to 0.199 |

## What stays unproven

- V-11's drag and balance results come from one reader's measurements of printed graphs.
- V-11's nacelle, boom and fin sizes are partly our estimates, and they may explain some of the misses.
- Every test used a small model. None had a hull, running propellers or moving controls.
- A pass supports a method for similar shapes and speeds. It does not make our aircraft safe.

## Computer use

Everything uses free software and fits the baseline computer. The longest job took 130 seconds, and the largest used 0.43 GB.
