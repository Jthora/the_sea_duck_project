# V-13: how much thrust does a real propeller give?

*2026-12-29, 22:30 to 22:42 CST. Prepared by an AI agent. No person has checked it.*

**Passed.** A free NASA method predicted the thrust of two real propellers with an average error of 3.4% in climb-like conditions. The worst of 17 points was 6.2% off. The predictions were fixed before the measurements were opened.

This matters because our climb sums start from a perfect propeller and multiply by a guessed share. That share, `prop_q`, helps set the size of the engines.

**What to use now:**

| Use | `prop_q` | Range |
|---|---|---|
| Climb, 45 to 60 m/s | **About 0.81** with 5 blades and 0.83 with 6, if the propeller grows with the engine as in our generator. The present guess of 0.80 is good | 0.74 to 0.88 |
| Takeoff from water | **It changes with speed.** See the table below. A single value of 0.76 is too hopeful below about 35 m/s | |

All of these are estimates for a propeller that nobody has chosen yet.

## The test

[NACA Report 640](https://ntrs.nasa.gov/citations/19930091715) (1938) measured 3.05 m propellers in a wind tunnel, in front of a full-size engine housing. We predicted its 3-blade and 4-blade propellers with Clark Y blade sections, using the [method in NASA CR-2066](https://ntrs.nasa.gov/citations/19720017355) as coded in NASA's [Aviary](https://github.com/OpenMDAO/Aviary). The [pass mark](pass-mark.md) was an average error within 5%, with no point more than 10% off.

| Points | Number | Average size of error | Average with sign | Worst |
|---|---|---|---|---|
| **Climb-like, 3 and 4 blades (decides the result)** | 17 | **3.4%** | 2.9% low | 6.2% low |
| 3 blades only | 8 | 4.6% | 4.6% low | 6.2% low |
| 4 blades only | 9 | 2.3% | 1.3% low | 3.6% |
| Slow, like a takeoff run | 12 | 3.8% | 2.2% low | 8.3% low |
| Blades loaded harder than ours | 20 | 7.7% | **7.5% high** | 13.1% high |
| Cruise-like, chosen after scoring | 18 | 2.1% | 0.5% high | 8.0% high |

![Thrust error against how hard the blades are loaded. Climb-like points stay between 6% low and 4% high. Overloaded blades are mostly 5 to 13% too high.](comparison.png)

The measured propellers gave 0.68 to 0.86 of ideal thrust at the climb-like points, 0.82 on average. The method said 0.79. So the test itself supports about 0.80, without relying on the method.

Another 17 points fell outside these groups, mostly with very lightly loaded blades. The largest error there was 26%, where the propeller made almost no thrust. Every point is in [comparison.csv](comparison.csv).

## Share of ideal thrust for our size

Middle case: 3.6 m, 1,475 kW, average of 15 °C and 30 °C, 5 and 6 blades together. The range is for this size and allows for the blade width, blade curve, tip speed and housing we have not chosen, plus the method's own error.

| Speed | Likely | Range |
|---|---|---|
| 0 m/s | 0.55 | 0.43 to 0.65 |
| 10 m/s | 0.61 | 0.49 to 0.70 |
| 20 m/s | 0.67 | 0.56 to 0.75 |
| 30 m/s | 0.73 | 0.61 to 0.81 |
| 40 m/s | 0.78 | 0.67 to 0.86 |
| 45 m/s | 0.80 | 0.72 to 0.87 |
| 50 m/s | 0.82 | 0.74 to 0.88 |
| 55 m/s | 0.83 | 0.76 to 0.89 |
| 60 m/s | 0.84 | 0.77 to 0.90 |

Size matters more than the number of blades. This is the likely climb value, averaged over 45 to 60 m/s:

| Blades and diameter | 1,250 kW | 1,475 kW | 1,700 kW |
|---|---|---|---|
| 5 blades, 3.2 m | 0.79 | 0.75 | 0.70 |
| 5 blades, 3.6 m | 0.84 | 0.81 | 0.78 |
| 5 blades, 4.0 m | 0.87 | 0.85 | 0.83 |
| 6 blades, 3.2 m | 0.81 | 0.79 | 0.76 |
| 6 blades, 3.6 m | 0.85 | 0.83 | 0.81 |
| 6 blades, 4.0 m | 0.86 | 0.85 | 0.84 |

The [aircraft generator](../../analysis/AP-018_aircraft-generator/README.md) makes the propeller larger as the power grows (3.69 m at 1,475 kW). With 5 blades on a 30 °C day that gives:

| Speed | 5 m/s | 10 m/s | 20 m/s | 30 m/s | 40 m/s | 45 m/s | 50 m/s | 55 m/s | 60 m/s |
|---|---|---|---|---|---|---|---|---|---|
| `prop_q` | 0.56 | 0.59 | 0.66 | 0.72 | 0.78 | 0.80 | 0.81 | 0.83 | 0.84 |

The generator now uses 0.76 for the whole takeoff run. At 10 m/s that gives about 20% too much thrust, at 20 m/s about 12% too much, and at 40 m/s about 2% too little. Runs that depend on low-speed thrust should be repeated with this row.

## Cruise efficiency

Efficiency is the share of engine power that becomes useful push. These are averages over 5 and 6 blades of 3.6 m and speeds of 130 to 150 knots, with the tip slowed to 200 m/s.

| Power taken by each propeller | 3,000 m | 6,000 m |
|---|---|---|
| 500 kW | 0.84 (0.79 to 0.87) | 0.81 (0.77 to 0.84) |
| 750 kW | 0.80 (0.76 to 0.83) | 0.77 (0.72 to 0.79) |
| 1,000 kW | 0.77 (0.72 to 0.80) | 0.71 (0.64 to 0.75) |

Our trip sums use 0.82 at every height. That suits about 600 to 700 kW at 3,000 m. At 6,000 m it is about 2 points hopeful at that power, and more if the propeller carries more.

## How far to trust this

- **The tested propellers are old and differ from ours.** They had 3 or 4 blades and a tip speed of at most 160 m/s. We expect 5 or 6 blades and about 225 m/s. The step to more blades and the loss from fast tips are untested here.
- **Heavily loaded blades are the danger.** When a blade is close to stalling, the method promises 5 to 13% more thrust than was measured. Our slow-speed values lean that way, so their range reaches further down. Five blades of 3.2 m taking 1,700 kW are in this area.
- **221 of our 324 cases run past the end of at least one table inside the method**, some of them far past it. The method then holds the last value. `inside_method_tables` in the CSV files marks these with 0. Four of the 17 scored points were also in this state. Their errors were between 6.1% low and 3.6% high.
- **The result depends on what we fed in.** With a design lift of 0.60 instead of our 0.49, the worst point would have been 13.6% off, which is a miss. With a blade 11% wider the average error falls to 2.5%. See [after.py](after.py).
- **The 3-blade propeller passed narrowly.** Its average error alone was 4.6%.
- **Reading the charts adds an error of about 1 to 2%, by our estimate.** The report's own tables were only available by request in 1938.
- **Not included:** the drag of propeller wash over the wing and struts, propeller tilt in the climb, spray and engine exhaust.

This is good enough for sizing. A propeller maker's own data for one real propeller must replace it before the design is fixed.

## How it was kept blind

The agent read the description of the propellers, the tunnel and the blade shapes. It then wrote the prediction and the pass mark at 22:35:09, and only afterwards opened the measured charts. `score.py` refuses to run if the prediction file has changed. This is weaker proof than in V-12, because the prediction was not published first. The AI model may also have met this 1938 report in its training.

Two things changed after sealing:

- The first automatic reading of the power charts caught the wrong line in about 15 places. We corrected them by looking at the marked-up charts, before comparing anything.
- We added the cruise-like points after scoring. They do not count towards the pass. The sealed table already covered them.

The pass mark also promised the 2-blade propeller. We have not read those charts.

## Next, all free

1. Give the generator the speed-dependent row above, and use 0.81 in the climb.
2. Predict a modern propeller with 5 or 6 blades at a tip speed above 200 m/s, if a published test can be found. **Pass:** thrust within 5% on average, predicted blind. This would test the two gaps that matter most.

## Files and how to run them

| File | What it holds |
|---|---|
| [prop_q.csv](prop_q.csv) | 324 cases: likely value, range and thrust |
| [cruise_efficiency.csv](cruise_efficiency.csv) | 108 cruise cases |
| [summary.json](summary.json) | The averages used on this page |
| [prediction.csv](prediction.csv), [measured.csv](measured.csv), [result.json](result.json) | The sealed prediction, the chart readings and the score |

```bash
source tools/setup/activate.sh
python validation/V-13_propeller/method.py          # known-answer check, 1 s
python validation/V-13_propeller/predict.py /tmp/check.csv   # repeats the prediction, 1 s
python validation/V-13_propeller/score.py           # 1 s
python validation/V-13_propeller/our_propeller.py   # 2 s
```

`read_charts.py` repeats the chart reading. It needs the report's PDF and a folder for temporary pictures.

## Sources

| Source | Terms | Used for |
|---|---|---|
| [NACA TR 640](https://ntrs.nasa.gov/citations/19930091715), Hartman and Biermann, 1938. PDF SHA-256 `8dbac568053c7cde59c32364d4853bb47702c745e630e1ce174d1af5048493e0` | NASA record: public, "GOV_PUBLIC_USE_PERMITTED" (checked 2026-12-29) | Propeller shape and measured results |
| [NASA CR-2066](https://ntrs.nasa.gov/citations/19720017355) and [CR-114399](https://ntrs.nasa.gov/citations/19720010354), Hamilton Standard, 1971 to 1972 | Same | The method. We used the code and did not check it against the printed reports |
| [Aviary](https://github.com/OpenMDAO/Aviary), commit `ccda6ce7a623ee2245efd008830d47784fa4de6c`. File SHA-256 `7d48accaaa32f1e56d31a3a3601a45e31f21ba3247af8548403d60404a8ce028` | Apache 2.0, [licence kept here](aviary/LICENSE) | An unchanged copy of `hamilton_standard.py`, and one table typed into `method.py` |

## AI use

| Part | What AI produced | Who checked it | How |
|---|---|---|---|
| Method wrapper | All code | No person yet | Repeats Aviary's three published test values within 0.1%. `thrust_2` gives the same thrust back |
| Blade width, blade curve and housing size | Read from a chart, or estimated | No person yet | Changed one at a time in `after.py` |
| Pass mark | Chosen by AI, following an earlier suggestion in our [design tools report](../../docs/research/make-or-buy/6-design-tools-data-standards.md) | No person yet | None |
| Chart readings | By script, starting from AI readings | No person yet | Drawn back onto the charts and looked at by AI |
| Guesses for our propeller | Chosen by AI | No person yet | Tried over a range |

AI may draft, model and check. It cannot sign or approve.
