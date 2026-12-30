# V-04: flutter of a wing carrying weights

Started 2026-12-29 19:24 CST. Pass marks and predictions saved 19:31, measured results opened 19:32.

**Result: passed, with a warning. We predicted 96 flutter tests before seeing any of the speeds. In the 86 that match our model, 94% of predictions fell within 15%. They were 8% too high on average, which is the dangerous direction.**

Flutter is a vibration that takes energy from the air and grows until something breaks. Divergence is when the air twists a wing off without vibrating. NACA hung 12 weights along one 48 by 8 inch wing and raised the speed until one of the two happened. Engines, tanks and booms load our wing in a similar way.

![Left: predicted against measured speed for all 96 runs; most dots lie just above the equal line. Right: moving a weight along the wing changes the flutter speed, and the lines follow the dots.](comparison.png)

## Score

The predicted event is whichever of the two comes at the lower speed. Ten runs had an end plate that we did not know about, so they are scored apart.

| Quantity | Pass mark, and why | SDPM panels | Slices of wing, as in [AP-003](../../analysis/AP-003_stability-and-loads/README.md) |
|---|---|---|---|
| Speed, average size of error | 15%, already set for V-04 | 7.9%, **pass** | 7.9%, **pass** |
| Runs within 15% | 80% | 94%, **pass** | 91%, **pass** |
| Flutter frequency, average size of error | 15%, so that a right speed is not luck | 10%, **pass** | 7%, **pass** |
| Right kind of event | None set | 77 of 86 | 72 of 86 |
| Speeds more than 15% too high | None set, but reported | 5 runs, worst +42% | 8 runs, worst +44% |
| Speeds more than 15% too low | None set | None | None |

Vibration frequencies in still air, which test the structure alone, had to be within 10% on average. Bending was 4.7% off and twisting 7.5%, **pass**.

## Misses and what they mean

| Miss | What we know | What to do |
|---|---|---|
| Run 42 fluttered mildly at 253 ft/s in its second bending shape. We said 359 | The bare wing did this twice, and our model never shows it. Not explained | In our own design, look at every lightly damped vibration, not only the first to grow |
| Runs 35 and 45, heaviest weight at the tip: 322 and 316 ft/s, against 403 and 416 | The weight changes the second bending shape, where our beam is simplest | Model the weight's bracket and its own stiffness |
| Speeds 8% too high on average | The wing's tip was close to the far wall of a 4.5 ft tunnel, which makes it act like a longer wing. The endless-wing version was 1% too low on average | Lower every calculated flutter speed by 15% before comparing it with a target |

## Where the method may be used

Straight, slender, uniform wings (length 6 times the chord) with rigid weights, below about Mach 0.75. That was the fastest run, and most were below 0.45. It does not cover our real booms and tail, loose or moving controls, propellers, swept wings, or a wing free to move with the aircraft.

## How it was kept blind

NACA's Table II prints test conditions and answers side by side. We cut out the columns for weight, position, air density and still-air frequencies, and typed those first. The speed, Mach number, flutter frequency and remarks columns were opened after the prediction was saved. A search of a related report, NACA TR 966, showed one trial value from a worked example. It was not used. Every measured speed was checked against the printed indicated speed: runs 5, 46 and 54 disagree by 1 to 13% in the source.

## Run it again

```bash
source tools/setup/activate.sh
python validation/V-04_weighted-wing-flutter/predict.py        # 17 s
python validation/V-04_weighted-wing-flutter/score.py          # table and graph
python validation/V-04_weighted-wing-flutter/check_solver.py   # against PyPK, and with more panels; about 2 minutes
```

Our flutter solver and PyPK agree within 1% on seven runs. Using 2.6 times as many panels changes the speed by less than 1%.

**Estimated by us:** structural damping of 0.01. Half the speeds move by less than 2.5% with none or with 0.03. The largest changes are 31% lower with none (run 59) and 8% higher with 0.03. Both sets are in the prediction file. SDPM used an ordinary NACA 0010 section in place of the 16-010, and ignored the compressibility of the air.

## Source and fingerprint

NACA TN 1594, H. L. Runyan and J. L. Sewall, June 1948: [NASA record](https://ntrs.nasa.gov/citations/19930082244), public use permitted (checked 2026-12-29). PDF SHA-256 `2270e741830fb6786a7b8ef912a8cc1d7859590ca67df7f775101ea2ee1d9c0b`. Inputs: pages 6, 9, 18 and masked pages 10 to 14 of the PDF.

[prediction.csv](prediction.csv) SHA-256, recorded 19:31 before opening the results: `19b39a214ac7ce104ed08cff6233c4e4d3a5aad3bea89e4ff86eb98f66df2577`
