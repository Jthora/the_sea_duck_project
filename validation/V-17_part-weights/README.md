# V-17: can we weigh an aircraft part by part?

*2026-12-29, 23:05 to 23:17 CST. Prepared by an AI agent. No person has checked it.*

**For straight-winged propeller cargo aircraft, it looks promising. In general, not yet.** Our part-by-part method passed every mark on two versions of the C-130 cargo aircraft. It missed every mark on the F-28, a small jet airliner, which came out 26% too light. We found no published part weights for a flying boat that we had not already seen, so **the water hull and the folding wheels have not had a blind test.**

## The marks, set before looking

Wing, body and landing gear must each be within 15% of the published weight. The parts together must be within 8%. The tail counts only in the total.

## Results

Weights in kilograms.

| Aircraft | Part | Predicted | Published | Miss | |
|---|---|---|---|---|---|
| **C-130A**, 49 t | Wing | 5,367 | 4,805 | +12% | Pass |
| | Tail | 1,573 | 1,447 | +9% | |
| | Body | 5,467 | 6,371 | -14% | Pass |
| | These three | 12,407 | 12,623 | -2% | Pass |
| **C-130E**, 70 t | Wing | 5,484 | 5,283 | +4% | Pass |
| | Tail | 1,573 | 1,546 | +2% | |
| | Body | 5,666 | 6,460 | -12% | Pass |
| | Landing gear | 2,605 | 2,303 | +13% | Pass |
| | All four | 15,328 | 15,592 | -2% | Pass |
| **F-28**, 28 t | Wing | 2,354 | 3,414 | -31% | **Missed** |
| | Tail | 560 | 670 | -16% | |
| | Body | 2,379 | 3,134 | -24% | **Missed** |
| | Landing gear | 935 | 1,163 | -20% | **Missed** |
| | All four | 6,228 | 8,381 | -26% | **Missed** |

The source gives no landing gear weight for the C-130A.

**What this supports.** The two C-130s are almost the same airframe, so count them as one success. Their good totals also hide errors that cancel: the wings are too heavy and the bodies too light. They are three to four times heavier than our aircraft.

**What the misses may mean.** The method was also 43% light on the Metro II's wing, which we knew beforehand. Both are smaller, faster aircraft with cabin pressure. That pattern suggests that it leaves out weight which matters more on such aircraft, but two cases cannot prove it. Our aircraft is slower and has no cabin pressure. We therefore allow for being too light in [AP-023](../../analysis/AP-023_part-by-part-weight/README.md), and have not changed the method.

## What was blind, and what was not

| Aircraft | Blind? | Reason |
|---|---|---|
| C-130A, C-130E, F-28 | Yes, with the limits below | Not used anywhere in the project before |
| **PBY-5A Catalina** | **No, no part of it** | All its part weights are in [group-weights.csv](../../data/group-weights.csv). They set our constants for wheels |
| CV-600, Metro II | No | They set our constants for tails, bodies and straight wheel legs |

A script hid every digit while we looked for sources. It then showed only the size and load rows of the chosen report. The prediction was [sealed](sealed.txt) at 23:12:37 and the weights were opened after that. Three weaknesses remain:

- The weight of the tyres alone showed through for the F-28 (383 lb) and the C-130E (1,117 lb).
- The AI may remember published C-130 or F-28 weights from its training.
- Many inputs are estimates, including the F-28's body skin area and all wheel leg lengths. [aircraft.py](aircraft.py) says which.

For the known aircraft, the method gives these misses. They are not evidence, because we set constants from the same numbers.

| | Wing | Tail | Body | Landing gear |
|---|---|---|---|---|
| PBY-5A | +10% | +3% | +12% | 0% |
| CV-600 | +6% | +7% | -3% | +7% |
| Metro II | -43% | -9% | +12% | -36% |

The PBY-5A's wing and hull are compared with their structure only, as in [AP-008](../../analysis/AP-008_structure-weight/README.md).

## Next, all free

| Problem | Solution | Test |
|---|---|---|
| No blind test of a water hull or of wheels that fold into one | Find a part-by-part list for an Albatross, Mariner or CL-215. An archive request needs a maintainer's approval | Predict it with the method unchanged |
| Light on small, fast aircraft | List what the F-28's wing and body hold that our sums leave out, then add it from geometry | Predict another small airliner. Not the DC-9-10: its weights were on the page we opened |
| Few propeller aircraft near 17 tonnes | Look for part weights of the C-123, Caribou, Buffalo, C-119 or S-2. We searched NASA's library and the open web without success, and DTIC's own site refused automated downloads | As above |

## Run it again

```bash
python3 validation/V-17_part-weights/predict.py     # the predictions, under a second
python3 validation/V-17_part-weights/score.py       # checks the seal and scores
```

`--seal` refuses to overwrite the sealed file. The method is [method.py](../../analysis/AP-023_part-by-part-weight/method.py), and editing it breaks the seal.

## Source

NASA CR-151970, *Parametric Study of Transport Aircraft Systems Cost and Weight*, 1977: [record](https://ntrs.nasa.gov/citations/19770019162). Sizes, loads and weights come from PDF pages 154, 157, 168 and 170. The digits were read by machine. We checked the C-130 wing, tail and body figures and the F-28 wing and tail by eye. The parts of both landing gears add up to the printed totals. The F-28 body weight was read by machine only.
