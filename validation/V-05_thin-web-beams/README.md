# V-05: can we predict when a thin-web beam breaks?

*Predictions saved 2026-12-29 20:27 CST (hand formulas) and 22:53 CST (CalculiX). Compared 2026-12-29 22:53 CST. Prepared by an AI agent; no person has checked it.*

**Result: CalculiX missed. Do not size uprights with this model.** It was useful when the thin sheet failed first. When an upright failed first, it promised up to 68% too much strength. NACA's 1950s hand formulas did better, but they were partly fitted to these very beams.

![Dot chart of 34 beams. For beams whose web failed first, both methods are mostly within 20 per cent. For beams whose upright failed first, the simulation is mostly 20 to 68 per cent too high, while the hand formulas stay within about 25 per cent.](comparison.png)

Wing spars and hull frames are often built from a thin sheet, the **web**, held between two strong edges, the **flanges**. The web buckles early and then works like a row of diagonal straps. Small posts called **uprights** keep the flanges apart. The test data are in the [library, T04](../library/T04_tn2662-shear-web-beams/README.md).

## Scores

The [pass mark](pass-mark.md) was written first: average size of error 10% or less, no beam over 25%, and the right failure in three beams out of four.

| | Practice, 22 beams | Held back, 12 beams | Verdict |
|---|---|---|---|
| CalculiX: average size of error | 18.5% | 32.4% | **Miss** |
| CalculiX: worst beam | +59% | +68% | **Miss** |
| CalculiX: right failure | 7 of 22 | 6 of 12 | **Miss** |
| Hand formulas: average size of error | 11.7% | 8.5% | Miss, then pass |
| Hand formulas: worst beam | -29% | +21% | Miss, then pass |
| Hand formulas: right failure | 13 of 22 | 11 of 12 | Miss, then pass |

We had stated an uncertainty of 15% either way. Only 17 of the 34 CalculiX loads fell inside it, against 27 for the hand formulas.

Splitting all 34 beams by what really failed shows where each method can be used:

| What failed in the test | Beams | CalculiX, average (range) | Hand formulas, average (range) |
|---|---|---|---|
| Web | 10 | +5% (-10 to +19%) | -10% (-29 to +4%) |
| Upright bent like a column | 9 | +22% (-9 to +68%) | -11% (-24 to +9%) |
| Upright crushed by the web's folds | 13 | **+34%** (-7 to +67%) | +4% (-11 to +21%) |
| Flange, or nothing | 2 | +16%, -10% | +6%, -28% |

## Where to use them

| Method | Use it for | Do not use it for |
|---|---|---|
| CalculiX model | Web strength when the uprights are known to be strong enough | Choosing uprights. It hides their weakness |
| Hand formulas | First sizing. Divide the load by 1.25, because the worst beam was 21% over | Anything outside the range below |

**Range tested:** flat, riveted aluminium webs 0.26 to 3.1 mm thick, 0.6 to 1.9 m deep, uprights 0.25 to 0.51 m apart, one steady load. Not curved skins, repeated loads, corrosion, carbon, bonded or printed parts.

## Why CalculiX missed

A finer mesh does not explain it. These checks change nothing in the saved prediction.

| Check | Change in load |
|---|---|
| Elements 0.6 x the size: IV-72-2S, I-25-3D (webs failed) | -0.1%, -0.5% |
| The same: II-25-8S (upright failed, model 46% high) | -3.5% |
| Elements 1.5 x the size: IV-72-2S, I-25-3D | +0.8%, +1.9% |
| Slower push: IV-72-2S, I-25-3D | 0.0%, 0.0% |
| Larger starting waves and bow: IV-72-2S, II-25-8S, I-25-3D | -0.2%, -0.6%, -0.1% |
| Two bays instead of one: I-40-1D, III-25-7D (run before the comparison) | -0.5%, -0.9% |
| Four bays with a long slanting bow: I-40-1D | -7%, and it now names the right failure |

- **The model glues parts that were riveted.** Beams I-40-4Da, b and c have the same sizes and differ only in rivet strength, yet broke at 135, 143 and 159 kN. The model gives 173 kN for all three. Rivets are therefore part of the answer.
- **One bay is too short for some column failures.** A slanting bow across several uprights can only appear in a longer piece. That cut the error on I-40-1D from 68% to 56%.
- **The rest is unexplained.** Our guess is that between rivets the web's folds push the upright's thin leg sideways, which glue prevents.

| Problem | Solution | Test |
|---|---|---|
| Uprights look too strong | Join the leg to the web at rivet points only, and use four bays | Save predictions for a different published beam series. T04 is now used up as a blind test |
| V-05 also asks for upright stress within 10% | Type figures 11 to 15 of TN 2662 and print the model's upright stress | Save the stresses before anyone types the figures |
| Metal strength is assumed | Take strengths from a public military handbook | Rerun and report the change |

**A warning for [AP-008](../../analysis/AP-008_structure-weight/README.md).** It allows 125 MPa of shear in every stiffened aluminium web. Ten of these 34 beams failed below that, at 77 to 122 MPa, mostly with light or thin uprights. With uprights at least 3.1 times as thick as the web, and an area at least 0.3 of the web it supports, no beam here failed below 129 MPa (`web_stress.py`). We picked those two limits after seeing the data, so they are only a first guess. Every spar and frame needs that check.

## Run it again

```bash
source tools/setup/activate.sh
python validation/V-05_thin-web-beams/predict.py --hand        # 1 second
python validation/V-05_thin-web-beams/predict.py BEAM          # one beam: 1 to 13 minutes, 0.5 GB
python validation/V-05_thin-web-beams/compare.py practice      # then held-back
```

Finished beams are kept in `runs.jsonl`. Move that file away to repeat them; all 34 take about 3 hours.

| File | What it is |
|---|---|
| `fe_model.py`, `hand_formulas.py` | The two methods |
| `prediction_calculix.csv` | SHA-256 `ce84312bf8f77f4b9021274616641b71cbf7a7103f123bebbffdea0ec026769a` |
| `prediction_hand.csv` | SHA-256 `971aa1c2a4fdd4af24985848fbfb0193923c33f41aa29183d5a4886ffb6f253e` |
| `mesh_check.py`, `mesh_check.jsonl` | The checks above |
| `compare_data.py`, `plot.py`, `web_stress.py` | Score by failure, the chart, web stresses |

`fe_model.py` gained the four-bay option, and a rule against stopping a run too early, after the predictions were saved. The one-bay model is unchanged.

**Assumed, not measured:** metal strengths are typical book values recalled by the AI. The web counts as torn at 80% of its tensile strength, to allow for rivet holes. The flanges of the four largest beams are worked out from a stiffness number in the source. NACA's formulas were recalled from textbooks, with their crushing limit raised by 20% to aim at the average instead of a safe minimum.

**Also here:** [predicting the part weights of a small twin](small-twin-weight/README.md).
