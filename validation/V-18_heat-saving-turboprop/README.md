# V-18: can we predict the fuel use of a heat-saving turboprop?

*Prediction saved and pushed to Git in commit 86bf342, before the fuel figures were opened. Compared 2026-12-30. Prepared by AI; no person has checked it.*

**Result: passed.** For 17 engine designs, our fuel figures were 2.5% off on average and 5.1% at worst. The fuel saved against an ordinary engine was within 2.1 percentage points on average. The pass mark was 4% on average, 8% at worst, and 3 points for the savings.

**What this does not prove.** The answers come from an engine maker's own calculations, so this shows that our short program agrees with a professional one. It is not a comparison with a measured engine.

## The test

NASA paid Avco Lycoming to design a small turboprop with a **recuperator**, a heat exchanger that uses hot exhaust to warm the air before it is burned. The report is [NASA CR-175077](https://ntrs.nasa.gov/citations/19910014891), from 1986. It gives the pressures, temperatures and part qualities of an ordinary engine and many improved ones. We used those as inputs. A script hid every line that mentioned fuel.

| Engine | Predicted, lb/hp-h | Report | Miss |
|---|---|---|---|
| Ordinary engine, takeoff | 0.461 | 0.466 | -1.1% |
| Ordinary engine, cruise | 0.466 | 0.469 | -0.7% |
| Recuperator, parts of the 1980s, 80% heat recovery | 0.376 | 0.371 | +1.2% |
| With better airflow parts, 80% | 0.359 | 0.343 | +4.7% |
| Hotter, with better cooling, 80% | 0.338 | 0.328 | +3.0% |
| Uncooled ceramic turbine, 80% | 0.314 | 0.305 | +2.8% |
| Final engine, cruise | 0.298 | 0.301 | -1.0% |

All 17 are in `result.json`. To get kg/kWh, multiply by 0.608.

## What was seen beforehand

- The fuel savings of the three designs with 1980s parts slipped past the script, and so did the final aircraft's trip fuel. The savings score leaves those three designs out.
- The report's power for each unit of air was in the input tables. Our program matches it within 5%. That is a check and not a blind result.
- An AI may have met this public report in training.
- One mistake in the program was corrected before sealing: it had left out the heat needed to warm the fuel itself.

## A measured engine, not blind

Solar's Mercury 50 is a recuperated generator engine in production. We get 40.5% efficiency, against [the maker's 38.5%](https://solarturbines.com/en_US/products/power-generation-packages/mercury-50.html), and an exhaust of 363 °C against 366 °C. Its pressure ratio and temperature were recalled and its part qualities estimated, so this is only a rough check.

## Where to use it

Steady running of small gas turbines from 3:1 to 15:1 with a recuperator, or near 13:1 without one. It has not been tested at part power, at higher pressure ratios, or for the weight of anything.

**Run it again:** `python3 validation/V-18_heat-saving-turboprop/score.py`
