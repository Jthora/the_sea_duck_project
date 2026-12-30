# Can the project's main claims be traced?

*Research report. Started 2026-12-29 18:41 CST, finished 2026-12-29 19:07 CST. Later corrections are in [decisions](../../decisions.md).*

**Mostly yes, but several headline numbers use an old drag figure.** We listed 80 claims in [claims.csv](../../../data/claims/claims.csv). Each has its source, today's check, the decision resting on it and what would overturn it. Repeating a number does not prove it right.

| Status | Claims | Meaning |
|---|---|---|
| Calculated | 34 | From a formula, a sum of parts or a count |
| Read in source | 17 | A rule, patent or outside figure (a label we added) |
| Replaced | 10 | A newer number exists |
| Rejected | 8 | The claim or method failed its check |
| Assumed | 7 | Judgement or a starting choice |
| Matched to a published test | 2 | The S-40 takeoff time and the Twin Otter cargo sum |
| Simulated | 2 | From a flow or structure program |

We reran the script behind 53 claims and opened the source of 26.

## Claims that contradict each other

The concept (the aircraft as drawn) now has 3.2 m² of drag area. Older results used 2.1 to 2.35 m².

| Where | It says | Today | Fix |
|---|---|---|---|
| `analysis/README.md`, problem P9 | The concept leaves the water with 3% spare thrust | At 3.2 m² the same sum never lifts off. One-engine climb is 0.8%, not 2.2%; the rule is 2% | State both drag figures. Test against a later hull |
| `README.md`, decisions | The best trial carries about 500 kg over 200 nautical miles (nm), or 370 km | 389 kg at 3.2 m², missing 8 checks instead of 4 | Correct the figure |
| Decisions | The full mission needs 10,213 kg at takeoff | With growing structure, 11,450 to 12,400 kg | Call 10,213 kg a lower bound |
| Decisions | Energy ranges are about 15% too long | 239 km becomes 190 km: 26% too long | Correct it |
| Propulsion summary | 1,759 kg over 300 nm | It assumes a 5,690 kg empty aircraft. At 6,200 kg: 1,114 kg | Rerun at 6,200 kg and 2.6 m² |
| `comparable-performance.md` | 1.6 to 2.3 t over 500 km | About 1.2 t | Correct it |
| Weight report, plan, problems | 5,775, 5,760, 5,690 kg for 600 nm | Each uses another shape and drag | Name both |
| Goal GOAL-4 | The calculator supports 1,000 kg over 600 nm | Decisions call it too hopeful | Remove the sentence |

## Where the weight gap goes

The concept weighs 7,220 kg empty and the planned redesign 6,200 kg. Estimates in kg, including growth, from [weight_gap.py](../../../data/claims/weight_gap.py). The sorting is our judgement.

| Cause | Change | Main parts |
|---|---|---|
| Real saving | -741 | Carbon parts -438 (least certain), slimmer hull, no wing struts |
| Left ashore or given up | -381 | Plain hold -174, hold heating -131, built-in ramp -50, anchor kit -26 |
| Corrected estimate | +206 | More growth +281, structure +65, unusable fuel +35, wheels -94, propellers -81 |
| Unexplained | -107 | From averaging in outside comparisons, not from any part |
| **Total** | **-1,023** | |

| Mission at 2.6 m² | Empty weight allowed | Planned 6,200 kg |
|---|---|---|
| 500 kg over 200 nm | 7,026 kg | Fits, 829 kg to spare |
| 1,000 kg over 300 nm | 6,314 kg | Fits, 117 kg to spare |
| 1,000 kg over 600 nm | 5,690 kg | 507 kg too heavy, still open |

**Solution:** plan the first mission without carbon or the unexplained 107 kg. That gives about 6,740 kg, enough for 200 nm but not 300. **Test:** draw and weigh the missing parts, then predict a similar aircraft's weight unseen.

## Five claims to trace by hand

1. **The weight limit is 8,618 kg.** Open [rule 23.2005](https://www.ecfr.gov/current/title-14/section-23.2005). Multiply its 19,000 pounds by 0.45359.
2. **The concept weighs 7,220 kg.** Open the group table in [the weight report](../credibility-think-tank/2-weight-and-balance.md). The rounded weights add up to 6,877 kg. Multiply by 1.05 for growth.
3. **It cannot carry 1,000 kg over 600 nm.** From 8,618 take 7,220 (empty), 200 (crew) and 1,000 (cargo). That leaves 198 kg for fuel. The trip needs about 1,645 kg with reserves, as `analysis/AP-001_empty-weight/sea_duck.py` prints.
4. **Our weight target is believable, but not proven.** Open page 2 of the [Twin Otter floats sheet](https://dehavilland.com/wp-content/uploads/2026/07/DHC_Twin_Otter_300-G_FLOATS_V2_Digital.pdf). Divide 3,888 by 5,670: 69% empty. Ours is 6,200 / 8,618, or 72%.
5. **The ship simulation came within 7%.** In the [tank-test paper](https://www.uni-due.de/imperia/md/content/ist/dtc_str_vol50no3.pdf), page 4 of the file, table 4, the last drag value is 31.83 N. Our [result file](../../../compute/results/dtc-coarse-2026-12-29-1828.json) says 33.94 N. Divide: 1.066. It still drifted by 2.7%, over our 2% limit, so it is not a pass.

## Other findings

- **Water pressure.** A real 19,000 lb flying boat met local peaks above 276 kPa (40 psi) in moderate landings ([NACA RM SL9G01](https://ntrs.nasa.gov/citations/20090026524)). We size the bottom for 188 kPa. Those peaks cover small areas, so this is a warning, not a failure. **Test:** add local pressure to validation case V-08.
- **Patents.** Both Divergent patents opened today; decisions says they could not. One covers software that chooses and scores how a product is split into printed parts. **Open route:** people choose the splits, and parts are joined in a cradle. This needs a patent lawyer's check.
- **Rights.** The Twin Otter sheet is on its maker's site but carries a confidentiality notice. Check the terms.

## Not verified

- EASA's (the European regulator's) engine and propeller sheets did not open.
- Seven claims were only read, counted or compared.
- "Wheels in closed hull wells need no exception" has no source.

## Run it yourself

`python3 data/claims/rerun.py` repeats 21 numbers in about 12 seconds with plain Python. With `--all` and the engineering tools, all 40 repeated in 3 minutes, using 0.7 GB.
