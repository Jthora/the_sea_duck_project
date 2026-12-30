# Does it all work in one aircraft?

*Research report. Started 2026-12-29 16:50 CST, finished 2026-12-29 17:21 CST. Later corrections are in [decisions](../../decisions.md).*

**No. The concept misses 14 of 32 checks, and no shape we tried carries 1,000 kg over 600 nm.** The best nearby design carries about 500 kg over 200 nm (370 km). It floats, balances and takes off on paper, but its rear ramp no longer reaches the ground. If the aircraft comes out at the heavy end of our weight range, even that trip fails.

We also found a fault that nobody had seen: **the concept would sit about 9 degrees tail-down in the water**, with its rear ramp seal 0.66 m under the surface.

In [AP-005](../../../analysis/AP-005_closure/README.md), one file describes the aircraft and one command runs every check in 15 seconds.

![Cargo against distance. The concept and the best candidate both fall below zero cargo before 500 nautical miles. The goal lies far above both.](../../../analysis/AP-005_closure/results/cargo-range.png)

## The two aircraft side by side

The candidate's mission is cut to 500 kg over 200 nm. That is what it can carry.

| Check | Target | Concept | Best candidate |
|---|---|---|---|
| Empty weight, best estimate | | 7,220 kg | 7,059 kg |
| Takeoff weight for its mission | 8,618 kg | **10,213 kg, miss** | 8,617 kg |
| Cargo over 600 nm | 1,000 kg | **-445 kg, miss** | **-300 kg, miss** |
| Its mission at the heavy end | full cargo | **-1,461 kg, miss** | **-516 kg, miss** |
| Balance, two sets of part positions | inside limits | pass | pass |
| Balance point ahead of the unstable point | 10% of wing chord | 41% | 43% |
| Climb on one engine | 2% | 2.2% | 2.4% |
| Rest angle in water | none set | **9° tail-down** | 6° tail-down |
| Rear opening above calm water | 0.30 m | **-0.66 m, miss** | 0.30 m |
| Two flooded spaces | all pairs float | **10 of 12, miss** | 16 of 16 |
| Least spare thrust before liftoff | 25% | **3%, miss** | 31% |
| Built-in ramp slope | 15° | **27°, miss** | **too short, miss** |
| Batteries, with loads 25% higher | 120 min | **94 min, miss** | 147 min |
| **Total** | | **18 pass, 14 miss** | **29 pass, 4 miss** |

The candidate's fourth miss is small: it is 0.85 degrees past a guide for tipping sideways on its wheels. Negative cargo means too heavy even with none aboard. See the [full table](../../../analysis/AP-005_closure/results/best_candidate.txt).

**Unknown for both:** spray and waves, whole-aircraft flutter, strength at this weight, and icing, noise and stall.

**Confidence.** We varied the uncertain inputs 300 times. The candidate did its small mission in 52% of the mixes. It passed cargo, takeoff thrust and climb together in 40%.

## Why it sits tail-down

The hull's lift from the water acts 5.6 m from the nose when level. The loaded aircraft balances at about 8.1 m. The rear hull is short and rises steeply, so it cannot hold the tail up.

A longer, lower rear hull cuts the angle to 6 degrees, and every flooded pair floats. It costs about 300 kg of cargo and pushes the ramp hinge so far back that only 1.7 m of ramp is left. The floor is 1.9 m above the ground, so a 15 degree ramp must be 7.2 m long.

**This is the main design choice ahead: a hull that floats level, or a short built-in ramp.** We may get both with a ramp that folds in sections and is stored in the hold.

## What the search found

We tried 3,456 combinations of wing, span, hull width, struts, tail, engine and propeller at the 8,618 kg limit.

- **None carries 1,000 kg over 600 nm** at the best-estimate weight. The highest was 398 kg, and that design cannot take off.
- Five carry 1,000 kg over 200 nm with enough takeoff thrust and climb. All five keep the short rear hull, so expect them to sit tail-down.
- A narrower hull with the wing set 4 degrees higher fixes takeoff, even with the 783 kW engine used so far and the smaller 2.69 m propeller.
- The full mission needs an empty weight near 5,760 kg. Otherwise the candidate would have to grow to about 11,600 kg, beyond the small-aircraft rules.

### What the candidate changes, and gives up

| Change from the concept | What it costs |
|---|---|
| Hull 2.88 m wide instead of 3.39 m | No 463L military pallet. It takes three Euro pallets in a row |
| Rear hull 2.4 m longer and lower, front 0.6 m shorter | Drive-on ramp, and about 300 kg of cargo |
| Hull and wing 15% higher | About 100 kg. Taller and boxier than the *TaleSpin* look |
| Wing struts, 25 m span | Drag, and a wider parking space |
| Rear opening starts above the floor, with a 0.10 m lip | A step to load over |
| Mission 500 kg over 200 nm | Half the cargo and a third of the distance |

## Where members disagree

| Question | Answers | Effect |
|---|---|---|
| Propeller | 3.32 m (concept), 3.0 m (member 2), 2.69 m (member 1) | Spare thrust 3%, 0%, 0%. Climb 2.2%, 2.0%, 1.6% |
| Rear balance limit | 27% (2), 30% (1), 52% (3) | Tipping on the wheels decides, at 27-29% |
| Electrical weight | 291 kg (2), 136 kg of parts found so far (4) | Up to 155 kg; member 4's list is incomplete |
| Engine-out climb | An earlier study passed it; we get 2.2% | Depends on propeller data nobody has |

Member 2's four changes save weight as claimed. Together they fail elsewhere: the 2.6 x 2.8 m hull fails 12 of member 1's 25 fit checks, the aircraft does not lift off, and one-engine climb is 0.7%.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| Too heavy for the goal | Replace weight formulas with calculated hull, wing and gear. Agree a smaller first mission meanwhile | Rebuild the PBY-5A hull weight within 10% |
| Sits tail-down | Longer, lower rear hull | Float a 1:10 model with weights and measure its angle against our 5.6° |
| Ramp too short | Folding ramp in sections, or side-door loading on water | Load a full-size plywood mock-up |
| Water reaches 0.27 m above the inner-door sill in the worst flooded case | Door that seals against water, higher sill | Flood the model two spaces at a time |

We ran no patent search.

## Is the proposed threshold right?

It is useful: joining the results exposed the floating fault. We suggest two changes. A design should close **at the heavy end of the weight range**, as [member 5](5-credibility.md) proposes. The mission should also be fixed first, so nobody can shrink it until it passes, as we did here. **By that standard we have not reached the threshold.**

## Corrections other files need

| File | Correction |
|---|---|
| [1, shape](1-shape-and-drawings.md) | Ramp, floor and flooding heights assume level floating. The ramp cut is 0.66 m under water, not 0.10 m |
| [2, weight](2-weight-and-balance.md) | Mark the four-change design as failing fit, takeoff and climb. Use member 1's hold |
| [3, simulation](3-simulation.md) | Add one-engine climb. Use one propeller quality; its scripts use 0.70 and 0.74 |
| [4, avionics](4-avionics.md) | Add a third main battery. Plan pumps for up to nine hull spaces, not six |
| [Problem list](../../problems.md) | Add "sits tail-down" and "ramp against rear hull" |
| [Decisions](../../decisions.md) | The owner needs to choose a first mission |

## Not verified

- Drag changes, strut drag and the new stern's water behaviour are estimates.
- Part positions are good to about 4% of chord. The candidate's margins are 2 to 6%.
- The sideways-tipping and side-float guides are rules of thumb.
- Nobody has checked this work.
