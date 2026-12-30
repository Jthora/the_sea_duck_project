# What can we rely on?

*Summary of three reports. Started 2026-12-29 18:41 CST, finished 2026-12-29 19:19 CST. Later corrections are in [decisions](../../decisions.md).*

**Rely on the main conclusion: the concept is too heavy and has too much drag for its mission. Do not rely on single figures for the slimmer redesign, which has not been drawn.** AI agents did this check, and no person has reviewed it.

We listed 81 claims in [claims.csv](../../../data/claims/claims.csv). A second agent retraced 30 of them, 20 drawn at random. Nineteen held and eleven were corrected.

## You can rely on these

| Result | Why |
|---|---|
| The aircraft must stay at or below 8,618 kg (19,000 lb) for the small-aircraft rules | Read in the rule |
| The concept cannot carry 1,000 kg over 600 nautical miles (nm) | Even at the light end of our weight range it carries about 550 kg |
| At today's drag figure, the concept carries about 200 kg over 200 nm | Separate sums agree, for 7,220 kg empty |
| The concept floats about 9° tail-down | Separate sums agree |
| Simple planing formulas fail near takeoff speed | 75% too low on 79 tank readings |

## Use these with care

| Result | The doubt |
|---|---|
| Concept weighs 7,220 kg empty | 6,230 to 8,230 kg |
| Drag area of 3.2 m² | 2.1 to 3.9 m², chosen between two methods |
| Slimmer redesign of 6,200 kg | 5,260 to 7,130 kg, using our own past misses |
| It carries about 1,300 kg over 200 nm | Only at that weight and 2.6 m², with every drag fix working |

## Do not rely on these

| Statement | Use this instead |
|---|---|
| The best trial carries 500 kg over 200 nm | About 390 kg at today's drag figure |
| The concept leaves the water with 3% spare thrust, or never leaves it | Too close to call. It misses our 25% target either way |
| The slimmer aircraft meets the one-engine climb rule | 1.6 to 2.7% against a rule of 2% |
| An 81% chance of meeting the first mission | No percentage; the inputs are guesses |
| Our cargo sum is proven on a Twin Otter | The check used a guessed engine power |
| Our flow simulation works for hulls | The ship run did not settle. The flying-boat run had 25.5% too little lift |

## Where the weight goes

The path from 7,220 to 6,200 kg has 741 kg of planned savings, 438 of it carbon parts. Another 381 kg is equipment left out. Corrected estimates add 206 kg, and 107 kg is unexplained.

Without the carbon and the unexplained part, the aircraft weighs about 6,740 kg and would carry about 780 kg over 200 nm at 2.6 m². The 600 nm mission needs 5,690 kg.

## What could sink the project

The [failure story](2-failure-story.md) puts unchecked work first, then weight, then money and customers. The skeptic adds five: drag that stays high, existing aircraft that already do the job, somebody building or flying from our files, printed joints that crack or corrode in salt water, and no written definition of success.

## What to do next

| Step | Who | Done when |
|---|---|---|
| Trace the [five claims](1-claims.md#five-claims-to-trace-by-hand) by hand | Any person | A dated, signed list exists |
| Decide the first mission and whether to patent anything. The first files are already in the online copy | Maintainer | Both are recorded in decisions |
| Draw and weigh the wheel legs, rear door and cover | AI or contributor | Weight and balance are repeated with them |
| Predict a real twin's weight, climb and range unseen | AI, with a person hiding the answers | Predictions and misses are published |
| Repeat takeoff with tank data from a slimmer hull | AI or contributor | One propeller guess no longer decides it |

All of this costs $0, apart from any AI use, and runs on an ordinary laptop.

## The reports

[Claims](1-claims.md), [failure story](2-failure-story.md) and [skeptic](3-skeptic.md). The first was finished before the second check. Where they differ, use this page and the register.
