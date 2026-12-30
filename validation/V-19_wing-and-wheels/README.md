# V-19: can we weigh a braced wing, and wheels that fold into a body?

*2026-12-30, 11:46 to 12:01 CST. Prepared by an AI agent. No person has checked it.*

**All three marks were met, but the wing test was not properly blind.** Our part-by-part method made the wing of the Dornier Do X, a flying boat of 1929 with strut-braced wings, 12% too heavy. It weighed the folding wheels of two large cargo aircraft within 5%. Neither test covers wheels that swing out of a hull on arms, which is what we have drawn.

## Results

The mark was 15% for each part. The method is [AP-023](../../analysis/AP-023_part-by-part-weight/README.md)'s, unchanged.

| Part | Aircraft weight used | Predicted | Published | Miss | |
|---|---|---|---|---|---|
| **Do X:** wing, struts and small upper wing | 46 t | 8,445 kg | 7,559 kg | +11.7% | Pass |
| **C-141A:** wheels and legs | 143 t | 4,889 kg | 4,776 kg | +2.4% | Pass |
| **C-133B:** wheels and legs | 130 t | 4,806 kg | 5,018 kg | -4.2% | Pass |
| *C-5A: wheels and legs* | 330 t | 13,638 kg | 17,068 kg | -20% | Does not count |

Before sealing, we left the C-5A out of the marks. Its wheels kneel and steer, and the method has nothing for that.

The C-141A's total hides errors that cancel. Its tyres, wheels and brakes came out 15% light, its legs 15% heavy, and its folding jacks 5% heavy.

## How blind was it?

- **Do X: not strictly blind.** A script was meant to hide every weight in the report. On one page it missed a table. The wing's own line stayed hidden, but the other parts and the total showed, so the wing's weight could have been found by subtraction. We did not do that sum before sealing. We did use the engine, propeller and housing weights from that page as loads.
- **C-141A, C-133B, C-5A: blind.** Only takeoff weight, tyre pressure and the number of legs were opened. The AI may still remember published figures from its training.
- The prediction was [sealed](sealed.txt) at 11:52:09 and pushed to Git before the weights were opened.

Several inputs are estimates, including all three leg lengths, the angle of the Do X's struts and 20 kg/m² for its upper wing (published: 18). [predict.py](predict.py) marks each one. With other fair choices for the Do X, the prediction ran from 7,969 to 9,197 kg, so the pass depends partly on those choices.

## What it supports

| Claim | Supported? |
|---|---|
| The method can weigh a strut-braced, straight wing | Partly. The Do X is 12% heavy. The PBY-5A Catalina, whose weight we knew beforehand, is 10% heavy |
| The method can weigh straight legs that fold into a body | Yes, from 70 to 143 tonnes. The C-130E in [V-17](../V-17_part-weights/README.md) was 13% heavy |
| The method can weigh wheels on swinging arms in a water hull | **No.** That figure still rests on the PBY-5A alone, and the arm weight was set from it |
| Our planning weight can fall | **No.** See [AP-028](../../analysis/AP-028_wing-and-wheels/README.md) |

The Do X is also a poor twin for our wing. It is mostly fabric over open metal beams, and nearly three times our weight.

## Next, all free

| Problem | Solution | Test |
|---|---|---|
| No part weights for wheels that fold into a hull, apart from the PBY-5A | A maintainer could ask an archive for the weight sheets of an Albatross, Mallard or CL-215 | Predict them with the method unchanged |
| The wing test leaked | Mask every number on a page, then reveal only named inputs | Use that rule in the next test |

We searched for part weights of the Twin Otter, Skyvan, Short 330, Hurel-Dubois, Albatross, S-43 and CL-215 and found none we could open. A Cranfield University thesis on amphibians may hold some, but its site refuses automated downloads.

## Run it again

```bash
python3 validation/V-19_wing-and-wheels/predict.py     # the predictions, a few seconds
python3 validation/V-19_wing-and-wheels/score.py       # checks the seal and scores
```

`--seal` refuses to overwrite the sealed file.

## Sources

- **Do X:** sizes and loads from NACA Technical Memorandum 546, [record](https://ntrs.nasa.gov/citations/19930092446). Weights from NACA Aircraft Circular 109, pages 4 and 15, [record](https://ntrs.nasa.gov/citations/19930090252). The two pages give the same wing weight.
- **C-141A, C-133B, C-5A:** NASA CR-151970, PDF page 170, [record](https://ntrs.nasa.gov/citations/19770019162), read by eye from the page image.
