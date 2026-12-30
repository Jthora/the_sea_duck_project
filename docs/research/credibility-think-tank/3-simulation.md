# How much effort do useful simulations take?

*Research report. Started 2026-12-29 16:33 CST, finished 2026-12-29 16:50 CST. Later corrections are in [decisions](../../decisions.md).*

**Early simulations are cheap. Believing them is the hard part.** We wrote and ran first versions of six on one laptop in about 20 minutes, and each finishes in under 30 seconds. They already found one serious design problem: our aircraft has plenty of thrust in the middle of its water run and almost none to spare just before it lifts off.

None of these results is ready for design decisions. We compared two tools with real tests, and both failed at least part of the comparison.

## The main finding: takeoff from water

![Thrust and drag against speed. The gap is wide at 25 knots and nearly closes at 70 knots.](../../../analysis/AP-002_hull-and-takeoff/takeoff.png)

Water drag peaks early, at the **hump**, before the hull rises and skims. Our problem list asks for 25% spare thrust there.

| At 8,618 kg with two 1,050 hp engines | Spare thrust |
|---|---|
| Hump, 26 knots | **91%** |
| Tightest point, about 70 knots | **3%** |

The base case takes 59 seconds and 1,780 m. We also tried 300 mixes of the uncertain inputs. In 63, the aircraft never lifted off. The middle 80% of the others needed 590 to 1,530 m.

Drag comes from a [1933 tank test](https://ntrs.nasa.gov/citations/19930081307) of the Sikorsky S-40, whose hull has proportions close to ours in front of the step. The same script repeats NACA's S-40 takeoff time and distance within 1%, and comes within 5% of the real aircraft's average time. Our rear hull is different, so its drag could be better or worse.

**This clashes with two other proposals.** With the 2.69 m propeller suggested by [member 1](1-shape-and-drawings.md), or the 50 m² wing studied by [member 2](2-weight-and-balance.md), the base case does not lift off. Member 2's narrower hull helps.

## What we ran

| Simulation | Time, memory | Main result | Trust |
|---|---|---|---|
| [V-07](../../../validation/V-07_naca-0012/README.md): wing section against a wind tunnel | 2 s, 0.13 GB | With a rough surface, drag is within 10% but lift slope is 6% too high. With a smooth one, lift passes and drag is 13% low on average | Compared with a test. **Two of four checks missed** |
| [V-01](../../../validation/V-01_s40-hull/README.md): S-40 water drag | 2 s, 0.15 GB | Formulas are 2.5% low on average at the hump and **75% low near takeoff speed** | Compared with 321 readings. Usable near the hump only |
| [AP-002](../../../analysis/AP-002_hull-and-takeoff/README.md): our takeoff | 9 s, 0.34 GB | Above | Method checked on one real aircraft |
| [AP-003](../../../analysis/AP-003_stability-and-loads/README.md): stability | 25 s, 0.61 GB | Stable. Balance may go back to 52% of the wing chord. One stopped engine needs about 14° of rudder at 74 knots | Ran, with hand checks |
| AP-003: wing and boom strength | 6 s, 0.29 GB | Wing stress is about 105 MPa. A plain 1.6 mm boom skin would wrinkle at 67% of limit load | Ran; hand and computer agree within 7% |
| AP-003: boom flutter | 6 s, 0.32 GB | None found below about 400 knots, but wing, controls and engines are left out | Ran; **not evidence of safety** |

**Limit load** is the highest load expected in service. **Flutter** is a vibration that air can feed until something breaks.

The formulas failed in V-01 because water thrown up by the step wets the rear hull. NACA said so in 1934, and the missing drag is about the right size. Anyone relying on the formulas alone would think our takeoff was easy.

The strength work gave a warning too. The computed wrinkling load fell from 3.16 to 2.36 times limit load as we made the model finer, and it was still falling. The finest model took 44 seconds and 2.3 GB.

## What a baseline laptop cannot do

Detailed water and air flow needs a rented computer. Costs come from our [earlier study](../toolchain/3-air-and-water-simulation.md). We rechecked its machine price today: [$1.642 an hour, or $0.682 at the interruptible rate](https://instances.vantage.sh/aws/ec2/c7a.8xlarge), for 32 processors and 64 GB.

| Rented job | Estimated cost |
|---|---|
| Repeat the S-40 test in detailed water flow | $600-3,400 |
| Our hull at four speeds, three levels of detail, free to move | $600-3,360 |
| Air flow round the whole aircraft, 12 points | $300-1,260 |
| **Total** | **about $1,500-8,000** |

Failed runs could double this. Published fixed-hull runs needed 300 to 1,080 processor-core hours each.

## The full list

The [simulation list](../../../analysis/AP-003_stability-and-loads/simulation-list.csv) has 21 entries, each with its tool, inputs, time, memory, effort, checking test and whether a baseline laptop can do it.

| Stage | Entries | Effort still needed (our estimates) |
|---|---|---|
| Reach the threshold | 11, of which 10 suit a baseline laptop | A few weeks of AI and volunteer work, about 70 to 100 hours from qualified engineers, and the rented jobs above |
| Reach a crewed prototype | 10, mostly beyond a baseline laptop | One to three years with paid specialists, plus tank, wind-tunnel, vibration and strength tests |

Computer time is a small part of either stage. Checking inputs, comparing with tests and getting a qualified person to agree take longer.

## Is the proposed threshold right?

I would add three conditions:

1. Takeoff thrust must be shown **all the way to liftoff**. A check at the hump alone would have passed this design.
2. Every result carries a label: *compared with a test*, *ran only*, or *not done*.
3. One design file feeds every calculation. Today members use different propellers, hulls and wings.

By that standard the aircraft does not close yet. It is stable on paper, but its takeoff margin is too thin.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| Almost no spare thrust near liftoff | Set the wing 4° higher (18% spare). Also try a narrower planing surface, a drier rear hull, less weight and more power | Rerun AP-002 with a second NACA hull, then tow a scale model |
| Formulas miss rear-hull drag | Use measured tank data, then detailed water flow | Repeat the S-40 readings above 40 ft/s within 15% |
| Smaller propellers lose thrust | Compare real propeller data at 0, 25 and 70 knots | Maker's thrust table against AP-002 |
| Bare booms wrinkle | Frames and lengthwise stiffeners | Model one bay, then crush a printed plastic one |
| Booms bend, leaving 63% of the tail's effect at 230 knots with 1.6 mm skin | Stiffer booms | Repeat the stability sum with flexible booms |
| Flutter tools are unproven on our layout | Finish V-03 and V-04, then add wing, engines and controls | A flexible model in a wind tunnel |

I made no patent search. All methods used here are published, and nothing here needed a patented design.

## Not verified

- The tank table has been typed once. Someone else should type it independently.
- Propeller efficiency, hull penalty, flap lift, masses and skin sizes are estimates.
- The hull stability formulas, the 2.93 load factor and one flutter check value are recalled, not reopened.
- Spray, bouncing on the water, waves, stall, propeller wash and tilted flooding were not simulated.
- No person has reviewed this work.
