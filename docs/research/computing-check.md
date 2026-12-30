# Do we need a big computer?

*Checked 2026-12-29, 18:00 to 18:40 CST, by one AI agent: published sources, package contents and three test runs on an 8 GB laptop. S-40 result added at 19:06 CST.*

**No, not for the work planned now.** A coarse simulation of a ship model ran in 11 minutes on four laptop cores and came within 7% of the towing-tank drag. Finer grids will take longer, but nothing so far points to a supercomputer. **The method is not yet accurate enough for a flying-boat hull:** our first try got the drag within 4% and the lift 25% too low.

To run the simulations, follow [the guide](../../compute/README.md).

## Why our earlier estimate was too high

We had quoted 300 to 1,080 processor-core hours for each hull run. That figure is real, but it describes one study's choices: [about 20 million cells in a commercial program](https://www.mdpi.com/2077-1312/8/7/516). The same study shows how much the extra detail bought:

| Cells in that study | Estimated grid error in drag |
|---|---|
| 18.7 million | 8.9% |
| 9.0 million | 11.5% |
| 4.4 million | 15.4% |

Its drag results were 4.6 to 19.7% away from the tank, 12.4% on average, even on the finest grid. A run with a quarter of the cells is therefore still useful for many questions. Its turning-moment results failed the authors' own test.

Our case also uses a cheaper method, which steps straight towards the steady answer instead of following every moment in time.

## What we ran

| Run | Cells | Time, 4 cores | Memory | Result |
|---|---|---|---|---|
| Water collapsing in a tank | 2,268 | 10 seconds | 0.1 GB | Passed. Water amount constant to 0.001% until the splash left the open top |
| Container-ship model, coarse | 114,199 | 11 minutes | 0.6 GB | 33.9 N against [31.83 N measured](https://www.uni-due.de/imperia/md/content/ist/dtc_str_vol50no3.pdf). **Not a pass:** drag was still drifting by 2.7%, and our limit is 2% |
| S-40 flying-boat hull, coarse | 265,510 | 34 minutes | 0.9 GB | **Missed.** Lift 198.9 N against 266.9 N in the 1933 tank, 25.5% too low. Our limit is 15%. Drag 48.3 N against 46.7 N (3.3% high) and turning moment 42.3 against 40.7 N·m. Settled |

**Why the S-40 lift is low.** In the saved pressures, the last 2 cm ahead of the hull's step shows strong suction, about −3.4 kPa on average, where the pressure should fade to nearly zero. A hand estimate puts that at 20 to 25 N of the missing 68 N. The cells there are 12 mm wide, so the edge is only one or two cells across. Behind the step the hull is mostly dry, as it should be. The medium and full grids test this explanation. The rest of the gap is unexplained.

Two cautions on the ship. Our simulated hull is held still, while the tank model could rise and tilt, so a perfect match is not expected. One coarse grid can also be close by luck, which is why the guide asks for three.

**What went wrong.** Our first water check failed by 2.2%, because it counted splash that had left the tank. We changed the check to stop at 0.3 seconds and tightened its limit from 1% to 0.1%. The first S-40 grid could not be built, because the grid tool cannot refine these cells twice. It now starts with smaller cells.

## Claims we were asked to check

The claims came from a ChatGPT analysis of running these simulations on a small NVIDIA ARM computer.

| Claim | Verdict |
|---|---|
| No supercomputer is needed to begin | **Supported** by the runs above |
| Core hours are not waiting hours | **Correct.** 1,080 core hours on 12 cores is 90 hours at best, and more in practice |
| Halving the detail cuts the work to about 1/16 | **Correct as arithmetic**, for runs that follow time. Ours should save less, about 1/8 for each step |
| Runs of three to seven days are acceptable | **Not where a computer is shared.** The runner works in short sessions, estimates the total first and skips long jobs |
| Certification asks for a class of computer | **It does not.** [14 CFR 23.2010](https://www.ecfr.gov/current/title-14/section-23.2010) asks for a method the authority accepts |
| OpenFOAM works on ARM Linux | **Packages exist** for Ubuntu 20.04, 22.04 and 24.04. We unpacked one and found every program we call. Not run yet. The 2606 packages are labelled "rc2", a release candidate |
| OpenFOAM can use the graphics card | **Unproven for us.** [Version 2612](https://www.openfoam.com/news/main-news/openfoam-v2612) moves some work to the card, but not yet the water-surface step. Its source has settings for large ARM servers. [PhysForge](https://github.com/Jthora/PhysForge/blob/main/docs/openfoam-source-map.md) lists what is missing |
| NVIDIA Warp runs on these computers | **Supported by NVIDIA's documents**, on Ubuntu 22.04 or newer. Our test passed on a laptop processor, not yet on a graphics card |
| DualSPHysics would run on the graphics card | **Possible, not shown.** We found no ARM instructions |

## The rule we now follow

Find the least detail that can answer each question, and show whether an ordinary computer reaches it, before asking for a larger one. The guide has [a table of questions and starting methods](../../compute/README.md#how-much-detail-does-each-question-need).

**This would change the answer:** the three S-40 grids still disagree by more than 15% at the finest one, or a moving-hull run proves necessary and takes hundreds of hours.
