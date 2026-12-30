# Can we predict water drag before looking?

Started 2026-12-29 19:10 CST. Finished 2026-12-29 19:22 CST. One AI agent; no person has checked it.

**Partly.** We predicted two old towing-tank tests, saved the answers, and then looked. Both missed their pass marks. The drag peak early in a takeoff, called the **hump**, came out within about 15% at the best trim (nose-up angle). Drag close to takeoff speed came out about twice too high, and balance was wrong throughout.

> **Correction, 2026-12-30.** See the [skeptic's report](5-skeptic.md).
> - At the hump and the best nose angle, the plain planing formulas did better than the corrected S-40 data: 8% typical error against 15%, in the same 14 cases. This was noticed afterwards. Show both until a blind test decides.
> - The errors in the table below are typical sizes, not limits.
> - The slim hull below weighs 8.6 tonnes. The main design now weighs 14.3 tonnes on the water. Its front hull is 4.1 widths long and its load coefficient at rest is 1.04. Both are outside the two tests.
> - The Latécoère mark ("80% of speeds fall between them") is too easy, because S-40 predictions near takeoff reach 2.6 times the Savoia's measured drag. Predict one number, within 15% at the hump and 25% near takeoff.

## The two tests

| Test | Method | Typical error, held-back half | Pass mark | |
|---|---|---|---|---|
| [V-09 Savoia hull](../../../validation/V-09_savoia-hull/README.md), drag | Another hull's tank data (Sikorsky S-40), corrected by floating sums and planing formulas | 29% | 10% | Miss |
| V-09, turning moment | Same | 25 lb ft | 10 lb ft | Miss |
| V-09, free to pitch | Same | drag 22%, trim 2.3° | 10%, 1.5° | Miss |
| [V-10 V-shaped plate](../../../validation/V-10_planing-plate/README.md), drag | OpenPlaning | 10.1% | 10% | Narrow miss |
| V-10, lift | OpenPlaning | 22% | 15% | Miss |
| V-10, balance point | OpenPlaning | 39% | 15% | Miss |

V-10 scores cover runs inside the formulas' own limits. "Typical" means root-mean-square. V-10 drag leaves out readings that the source contradicts.

V-10 settles open case V-02. From memory, OpenPlaning's formulas were partly fitted to this plate, so it is not fully blind.

## Which method to trust, and where

Speed coefficient is speed divided by √(gravity × hull width). The best-trim errors were worked out afterwards, from both halves of the Savoia data.

| Speed coefficient | Use | Error to assume |
|---|---|---|
| Under 2, still floating | S-40 tank data, scaled | ±20%, usually too low |
| 2 to 3.5, the hump | S-40 tank data, scaled, at the best trim | ±15%, and up to 33% too high |
| 3.5 to 5.5 | Tank data from two hulls | ±40% |
| Over 5.5, near takeoff | Two measured hulls as a range. **No method predicts this yet** | S-40 data was 104% too high on average |
| Any speed: balance and trim | None | |

## What this means for our slim hull

We ran the takeoff sum of [AP-010](../../../analysis/AP-010_light-airframe/README.md) with each hull's measured drag. This estimate was made after seeing the results.

| Drag taken from | Spare thrust at the hump | Least spare thrust | Water run |
|---|---|---|---|
| S-40, 2.50 m equivalent width | 55% | 35%, near 67 knots | 764 m |
| Savoia, 2.67 m equivalent width | 99% | 99% | 440 m |
| Savoia, real 2.01 m width | 59% | 59% | 449 m |

Aircraft: 8,618 kg, 2.6 m² drag area. In the last row a third of the look-ups fall outside the Savoia data, because our hull is heavier for its width.

**Decision:** keep the S-40 sum for planning, and show the Savoia result beside it. The hump passes our 25% target either way. The tight spot near takeoff may belong to the S-40 rather than to our hull.

Reasons for caution:
- Our bottom is V-shaped like the S-40's. The Savoia's is flat, which lowers drag.
- Our front hull is 4.0 widths long. Both tested hulls are 2.6 to 2.8, so the rule that converts widths is untested here.

## The flow simulation of the S-40

The coarse run (265,510 cells) gave drag within 3.3% and lift 25.5% too low. **The drag match is a coincidence.** Drag from the lean of the load should be 23 N, and the simulation had only 17 N of it. The rest of its drag was 31 N, where the tank implies 23 N.

| Finding | Value | Meaning |
|---|---|---|
| Step height, against cell size | 14.5 mm against 12 mm | The step is about one cell tall |
| Bottom just behind the step | -303 Pa, 13 N downward | The grid may be blocking the air that should fill this gap |
| Last 10 cm ahead of the step | -220 Pa, 9 N downward | The suction reaches forward |
| Planing formulas at the tank's measured depth | 163 N, against 267 N | They also fall short, so the depth reading may not mean what we assumed |

The suspects are grid and depth. Test them one at a time.

| Order | Run | Changes | What it tells us |
|---|---|---|---|
| 1 | `s40-hump-medium`, 21 ft/s | Grid only: 8.5 mm. About 1.5 hours (estimate) | Lift rises by over 34 N: the grid was the main fault |
| 2 | Coarse grid, hull 12 and 25 mm deeper. New job | Depth only. About 35 minutes each | Finds the depth that carries 267 N. Compare drag and moment there |
| 3 | Coarse grid, 3 mm cells at the step. New job | Step detail | Whether air reaches the gap |

Leave `s40-fast` until lift at the hump is within 15%.

## Problems, fixes and tests

| Problem | Fix | Test |
|---|---|---|
| Fast drag depends on whether the rear hull stays dry | Compare our step depth and rear angle with both hulls | Predict the Latécoère 521 hull (TN 836) from both. Pass if 80% of speeds fall between them |
| Our front hull is slimmer than either | Add NACA's narrow-hull family | Slimmest hull predicted from the widest within 15% |
| OpenPlaning gives too little lift | Check Shuford's formula against its paper | The 40-degree plate, lift within 15% |

## Unverified

- One reader took the Savoia readings from graphs.
- Water temperature is assumed. Whether air drag was removed is unknown.
- That the Savoia's rear hull stays dry is inferred from drag.
- Shuford's formula is recalled, not looked up.
- Spray, waves and bouncing were not tested.
