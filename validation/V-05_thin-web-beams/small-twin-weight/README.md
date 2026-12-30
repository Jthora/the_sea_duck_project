# Predict the parts of a small twin before looking

*Predictions saved 2026-12-29 19:23 and 19:27 CST. Compared 2026-12-29 19:28 CST. Prepared by an AI agent; no person has checked it.*

**Result: the wing, body and tail of a Cessna 414A came out 2.7% of takeoff weight too light, inside our 4% target. We found no free weight list for a whole small twin, so step 3 of the [plan](../../../docs/plan.md) is only partly done.**

```bash
python3 validation/V-05_thin-web-beams/small-twin-weight/compare.py     # 1 second, plain Python
```

The wing and tail are sized from loads with [AP-008](../../../analysis/AP-008_structure-weight/README.md). AP-008 has no land-plane body, wheels or systems, so those use the formulas of [AP-001](../../../analysis/AP-001_empty-weight/README.md), version 2. Neither method was changed.

| Aircraft | Part | Predicted, kg | Published, kg | Miss | Share of takeoff weight | Blind? |
|---|---|---|---|---|---|---|
| Cessna 414A | Wing | 256 | 291 | -12% | -1.2% | Yes, with the warning below |
| | Body | 260 | 308 | -16% | -1.6% | |
| | Tail | 76 | 73 | +4% | +0.1% | |
| | **Sum** | **592** | **673** | **-12%** | **-2.7%** | |
| Cessna 340 | Wing | 198 | 247 | -20% | -1.8% | No: seen by accident first |
| | Wheels | 155 | 122 | +28% | +1.2% | |

Three more twins were run with the same method after their weights had been seen, so they only show the spread:

| Aircraft | Wing | Body | Tail | Sum, share of takeoff weight |
|---|---|---|---|---|
| Cessna 441 | -26% | -23% | -17% | **-4.9%, over the target** |
| Cessna T303 | -11% | -7% | +11% | -1.3% |
| DHC-6 Twin Otter | +11% | **-43%** | -7% | **-5.2%, over the target** |

**What this means.** AP-008 makes small wings too light: four of these five are 11 to 26% low. The older AP-001 wing formula is 18 to 31% too heavy on the same aircraft, so the truth lies between the two. For planning, add about 15% to an AP-008 wing. That allowance is an estimate from five aircraft and has not itself been tested blind.

## What was and was not blind

- Predictions for the Tecnam P2006T, BN-2A Islander and Cessna 404 were saved first ([prediction.json](prediction.json)). Five web searches found no free part-by-part weights for them, so they remain open.
- NASA CR-178163 was then found to hold four part weights for 12 aircraft. Its numbers were masked while a second set was saved ([prediction_2.json](prediction_2.json)). The Cessna 425 in that set turned out not to be in the table.
- The table calls its aircraft A to L. We matched A to the 414A by takeoff weight, span and wing area.
- The predictor is an AI. A well-known textbook lists the 414A and 404, and it may have met those numbers in training. No input was adjusted.
- Propellers, engines, wheels and systems were predicted but have nothing to be compared with, except the 340's wheels.

SHA-256 of `prediction.json`: `fe126047946368a7760fc981f5fd4409f8dab1fca5d1ba7e858eab0fcac2c5ea`
SHA-256 of `prediction_2.json`: `714fbb18a2e0a46d816eaf7c253207b0e197d037496b1d7d8e54f7d7830149f0`

## Next

| Problem | Solution | Test |
|---|---|---|
| No whole weight list for a small twin | Look for a scanned military weight report, such as one for the Beech C-45 | Predict all its groups within 4% of takeoff weight |
| Bodies come out light | Size the body from loads, as AP-008 does for hulls | Repeat the 12 aircraft in CR-178163; keep half unseen by the person who writes it |

## Sources

- Part weights: `measured.csv`, from [NASA CR-178163](https://ntrs.nasa.gov/citations/19860022059), table 4b, PDF page 32, and [NASA CR-152303 volume 5](https://ntrs.nasa.gov/citations/19810010566), PDF pages 32 and 44. The Twin Otter's wing, 1,212 lb, is the same in both.
- Shapes: Wikipedia, with total empty weights filtered out. Items marked `est` in the scripts are our estimates.
