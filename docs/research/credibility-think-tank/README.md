# What must exist before a serious partner says yes?

> **Added later on 2026-12-29:** the project has no budget. Steps below that need paid engineers, lawyers or a physical model are for later. The [zero-cost plan](../engineering-capability-plan.md) comes first.

*Research report. Started 2026-12-29 17:34 CST, finished 2026-12-29 17:39 CST. Later corrections are in [decisions](../../decisions.md).*

**We score 8 out of 30, and no design we tried does the job yet.** The concept is too heavy to carry 1,000 kg over 600 nautical miles (nm). Its calculations do repeat.

## The owner's questions

**How real is the 3D model?** It reserves space for pilots, cargo, engines, wheels and fuel, but misses three [ramp targets](1-shape-and-drawings.md). It has no detailed structure, latches or folding mechanisms. On paper it floats 9° tail-down, with the ramp opening under water and the fins touching it.

**How many drawings?** Of 79 kinds, 5 exist, 10 are started and 64 are missing. A first review needs five more, all digital: hull lines, structure, tilted flooding, loading and wheel folding.

**How much effort do simulations take?** Computing is quick: 2 to 25 seconds each, 16 for the [whole-aircraft check](7-integration.md), about 8 minutes for the 3,456-design search. Trust takes 70 to 100 engineer hours and $1,500 to $8,000 of rented computing ([estimates](3-simulation.md)). Both tools compared with real tests partly failed.

**How much planning before partners?** Little more: one fixed version, one responsible person and one clear request. Allow two to six part-time weeks (estimate), besides the engineering below. Better than one organization is an [open commons](6-partners-and-ownership.md): files no company owns, with accountable bodies attached when needed.

**What do real avionics take?** Buy certified displays, radios and autopilot. Make the wheel, hull and ramp warnings. We have [60 electrical loads, a power diagram and a simulated cockpit](4-avionics.md) flying a stand-in aircraft. Only 25% of emergency watts come from measurements or data sheets. Writing 2,000 certified lines could take 50 to 670 person-days (estimate).

## How far is the threshold?

We adopt this:

> A named lead gives an outside engineer one fixed, licensed version. The engineer repeats the main results and confirms in writing that one design meets a mission chosen beforehand, even at the heavy end of its weight range, with 25% spare thrust until liftoff. An operator confirms the need. The lead asks for one priced test, with its prediction already published.

| Score out of 2 | Items ([full list](5-credibility.md)) |
|---|---|
| 0 | Lead, adviser, licence and name, design that works when heavy, outside review, physical test, operator |
| 1 | Mission, shared dimensions, weight, floating, stability, tool checks, next test, hazards and costs |

The suggested gate is 20 points, with no zero on six key items; five are zero now. Digital work alone reaches about 19.

**The gap may be wider.** The airframe group suggests planning with [3.2 m² of drag area](../airframe-think-tank/2-drag.md) where our best candidate used 2.35. Rerun at 3.2 (`drag_area_m2` set to 2.95), it misses 8 checks instead of 4, carries 389 kg over 200 nm instead of 501, and climbs at 1.3% on one engine against a 2% target.

## Path to the threshold

| # | Product | Proof | Who | Needs |
|---|---|---|---|---|
| 1 | Saved, tagged version, not uploaded (F4) | A fresh copy gives the same answers | Owner approves, AI | |
| 2 | Lead, mission, licence and name chosen (F1, F2) | Dated entry in decisions | Owner | |
| 3 | Hull, wing and wheel weights from parts (F3) | PBY-5A hull within 10% | AI, engineer | 1 |
| 4 | Agreed drag, propeller data, second tank-tested hull (F7) | Two real aircraft within 10% | AI, newcomer | 1 |
| 5 | One redesigned aircraft (F1, F6, F7) | Passes every check when heavy, plus fins and elevator | AI, engineer | 2, 3, 4 |
| 6 | Five missing drawings | No conflicts with the model | AI, newcomer | 5 |
| 7 | One command that runs and compares everything (F8) | Works on Linux | AI, newcomer | 1 |
| 8 | Sourced loads, reviewed hazards | 80% of watts sourced; comments signed | AI, engineer | 5 |
| 9 | Public release (F4) | Patent and licence check done | Lawyer, owner | 1, 2 |
| 10 | Small floating model (F6) | Rest angle against a saved prediction | Owner, newcomer | 1 |
| 11 | Operator's need | Written confirmation | Owner | 2 |
| 12 | Outside review, priced test request (F2) | Signed list of errors | Engineer, lead | 5 to 11 |

Start with 1 and 2. Step 10 begins the chosen radio-controlled seaplane. No finish date: step 5 may need several attempts.

We accept all [eight skeptic's faults](8-skeptic.md), marked F. F5, the outdated front page, is under corrections. Our heavy-end test is stricter than the suggested 5% margin: about 1,016 kg, or 12%.

## Decisions only the owner can make

1. **Mission.** We suggest 500 kg over 200 nm at the heavy end, which today means about 1,500 kg at best estimate.
2. **Lead,** named in writing.
3. **Licence, neutral name and patents.** A public upload cannot be undone.
4. **Level hull or built-in ramp,** if a folding ramp cannot give both.
5. **Budget** for engineer, lawyer and model.

## Corrections

| File, line | Change |
|---|---|
| [README](../../../README.md), 21, 22, 51 | Weight and hull checks ran; cargo goal unmet |
| [Plan](../../plan.md), 11 to 15 | Step 3 missed; 4 to 7 have first results |
| [Problems](../../problems.md), 11, 17 | Add tail-down floating, wet fins, thrust until liftoff |
| [Decisions](../../decisions.md), 39, 40 | Cargo unmet; drag area disputed, 2.1 or 3.2 m² |
| [Analysis](../../../analysis/README.md), 3; [models](../../../models/README.md), 8; [validation](../../../validation/README.md), 9, 15 | List new packages, layout, misses |
| [Calculator](../../../tools/sizing/sea_duck_sizing.py), 16 | Warn: 8,249 kg is too hopeful |
| [Report 1](1-shape-and-drawings.md), 5, 30, 31, 79 | Floats tilted; ramp cut 0.66 m under |
| [Report 2](2-weight-and-balance.md), 87, 89 | Four-change design fails fit, takeoff, climb |
| [Report 3](3-simulation.md), 33 | Add 2.2% one-engine climb; use one propeller efficiency |
| [Report 4](4-avionics.md), 25, 31 | Third main battery; pumps for up to nine spaces |
| [Report 5](5-credibility.md), 28 | Quest needed another $20 million |
| [Report 6](6-partners-and-ownership.md), 15 | OpenFlexure names no approved maker |
| [Report 7](7-integration.md), 25 | Climb passes only at lower drag |

## Inputs for the solar group

It already used these weights and loads. Rerun with higher drag.

| File | Values |
|---|---|
| `analysis/AP-001_empty-weight/results/sea_duck.json` | 7,220 kg empty (6,230 to 8,230) |
| `models/systems/electrical_loads.csv` | Watts: emergency 786, day 1,288, night ice 4,213. Daily: parked 213 Wh, moored 504 Wh |
| `models/energy/inputs.json` | Raise high drag area from 2.25 to 3.2 m² |
| `analysis/AP-005_closure/inputs/best_candidate.json` | Trial only: 25 m span, 7,059 kg empty |

## Open questions

- Can a lighter hull float level?
- Can a person repeat this elsewhere? Only AI has.
