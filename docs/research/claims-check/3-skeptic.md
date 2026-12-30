# Which claims survive a second check?

*Research report. Started 2026-12-29 19:08 CST, finished 2026-12-29 19:19 CST. Later corrections are in [decisions](../../decisions.md).*

**Of 30 claims, 19 held and 11 needed new wording.** The usual fault is one firm figure that a reasonable change in a guess would reverse.

Twenty claims came from a random draw (seed 20261229). I chose ten more because decisions rest on them: W01, D02, C02, C06, F01, T02, T05, K01, K05 and M01. I had seen the first two members' short summaries, but not their notes on each claim. My sums are in [skeptic.py](../../../data/claims/skeptic.py), and the verdicts are in the last column of [claims.csv](../../../data/claims/claims.csv).

## Claims that held

| Subject | My answer |
|---|---|
| Concept's cargo over 200 nautical miles (nm) | 345 kg at 2.1 m² of drag area, 201 kg at 3.2 m² |
| Best trial over 200 nm | 388 kg at 3.2 m², not 500 |
| Slimmer shape, 6,197 kg empty | 1,329 kg over 200 nm, 1,117 kg over 300 nm |
| Resting angle of the concept | 9° tail-down, give or take 1° |
| Water landing load and bottom pressure | 3.56 g and 192 kPa; the project says 3.5 and 188 |
| Rules 23.2005, 110.2, 119.23, 125.1 and 121.157(h) | Text agrees |
| Both Divergent patents | Opened; the summary is fair |

## Claims I corrected

| Claim | What was wrong | Use this |
|---|---|---|
| M04, batteries | It joined two cases | 121 minutes at 786 W, just passing. 94 minutes if loads are 25% higher |
| T02, "never leaves the water" | It depends on one guess. A propeller quality of 0.70 fails; the 0.74 used elsewhere in the project leaves the water in 1,545 m | Too close to call. Every variant tried misses the 25% spare-thrust target |
| C05, "matches a Twin Otter within 16 kg" | The drag comes from a guessed 430 kW, which then sets the fuel. Other guesses miss by -38 to +66 kg | Calculated, not matched to a test |
| C06, "81% chance" | It uses a guessed 500 kg spread. Our own misses give 730 kg, and then it is 74% | Do not quote a percentage |
| W07, 5,550 to 6,850 kg | Same guessed spread | About 6,200 kg (5,260 to 7,130) |
| K05, climbs at 2.0% on one engine | My range is 1.6 to 2.7%; the rule is 2% | No margin shown |
| T05, 18 to 35% spare thrust | Lower propeller quality gives 13% | 13 to 35%; the target is 25% |
| E05, kerosene range of 239 km | Too little drag and fuel burn | About 175 km, so 37% too long |
| M01, ship simulation within 7% | Its own file says it did not pass | Not a pass. The next run, a flying-boat hull, had 25.5% too little lift (new claim M07) |
| K06, two flooded spaces | That rule was removed | Our choice of an older standard |
| K09, wheel wells need no exception | No project file says so | Unknown |

**A better test of the cargo sum.** The Twin Otter sheet also gives a range of 705 nm with standard tanks and no cargo. Our sum says 714 to 820 nm for speeds from 140 down to 110 knots, so it reads 1 to 16% long. I had seen the answer first. **Next test:** predict another amphibian's cargo and range while a person hides the answer.

## Smaller faults in the register

- "Rejected" sometimes marks a true statement about a failed method, as in T03 and W04.
- The 741 kg "real saving" is only planned. Those parts are not drawn, and 438 kg of it is carbon.
- The 2.6 m² for the slimmer shape is typed into the check, not calculated there. It needs every drag fix to work.
- 7,220 kg is 84% of takeoff weight. Real amphibians in the same check run from 65 to 75%, so ours may be overestimated.

## Is the failure story right?

I opened eight of its sources and the figures match. The ranking has problems.

**Overblown**

- Causes 1, 4 and 6 are largely one cause: AI writes faster than people check.
- "One author" describes a repository whose first commit was made the same day.

**Missing**

| Cause | Why it belongs | Solution | Test that would settle it |
|---|---|---|---|
| Drag stays high | At 3.2 m² the concept climbs at only about 1% on one engine. The story watches weight only | Above 2.6 m², change the wing, propeller or takeoff weight | Predict a real twin's one-engine climb unseen |
| An existing aircraft does the job | Over 250 nm with 45 minutes in reserve, a Twin Otter on floats carries 18.3% of its takeoff weight. Ours would carry 17.0% | Name what ours does better, such as beach loading | Compare one real load, step by step, on both |
| Somebody builds or flies from our files | The worst outcome gets half a line | Mark every exported model "not for building or flight" | A stranger opens three files and finds the warning |
| Printed joints crack or corrode in salt water | It is our main building idea, and no cause covers it | Calculate each joint with today's proven strengths and a bolted backup | Reproduce a published fatigue test of a printed joint |
| Success is never defined | A finished public design would count as failure | State what a finished $0 result is | A maintainer writes it in the plan |

## Not verified

- I did not check whether the online repository is public. Local Git shows all three commits on its main branch.
- I did not recheck the other 50 claims or the hydrogen range.
- My sums reuse the project's engine data and shapes, so they cannot reveal errors there. No person has checked them.

## Run it yourself

`python3 data/claims/skeptic.py` needs plain Python. Add `--takeoff` with the engineering tools.
