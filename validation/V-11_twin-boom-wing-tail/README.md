# V-11: twin-boom wing and tail

Started 2026-12-29 19:10 CST. Pass marks written 19:20, predictions saved 19:22, results opened 19:23.

**Result: missed as a whole. Lift is good. Drag and balance are not.** We predicted 269 wind-tunnel readings of a wing, two booms and a tail ([test T03](../library/T03_tn1649-twin-boom-wing-tail/README.md), NACA TN 1649) before opening any of them.

![Three graphs. Predicted lift follows the measured dots closely. Predicted drag is too low without propellers. Predicted pitching moment is too nose-down by a steady amount.](comparison.png)

## Score

The main prediction uses our usual allowances from [V-07](../V-07_naca-0012/README.md): 6% off section lift and 10% added to drag. "Low angle" is -3.5 to 8.1 degrees, before any predicted stall.

| Quantity | Pass mark, and why | Practice half | Held-back half |
|---|---|---|---|
| Lift slope | Within 7%, the miss seen in V-07 | -0.8% and -0.6%, **pass** | -0.9%, **pass** |
| Tail effect on pitching moment | Within 15%, to protect the balance margin | -18%, **miss** (tail moved only 1.8°, so readings matter) | -0.9%, **pass** (tail moved 9°) |
| Neutral point, where extra lift acts | Within 5% of the chord, the margin AP-003 keeps | 4.6 and 4.5 points too far back, **pass** | 5.6 points too far back, **miss** |
| Drag at low lift, no propellers | Typical error within 15% | 35% **miss**, too low | Not measured |
| Drag at low lift, windmilling propellers | Typical error within 15% | 30% **miss**, too high | Not measured |
| Extra lift from the flap | Within 20%, a rough mark for a new model | 18% too high, **pass** | 17% and 3% too high, **pass** |

The case passes only if every mark is met in both halves. Nothing was retuned between them.

**Without the allowances** the lift slope is 4% too high, so the 6% allowance helped. With the other reading of the moment centre, 14.7 in, the neutral point is 8 points off.

## What went wrong

| Miss | What we know | Next test |
|---|---|---|
| Nose-down by 0.05 at every angle | The size equals about 5° of tail angle. It is far outside our stated error band, which was too narrow. **Not explained** | Predict a wing-and-boom test without a tail, to see which part causes it |
| Drag too low without propellers | At zero lift we gave 0.0110 and the tunnel 0.0177. Drag also grows about 24% faster with lift than we said. Bare propeller hubs, gaps and nacelle-to-wing junctions are likely causes, not proven | Count junctions and gaps part by part, then predict another nacelle model |
| Propeller drag too high | Our stopped-propeller rule gave 0.012. The tunnel shows almost none | Use a windmilling propeller test |
| Highest lift | After the first predicted stall, errors reach 0.1 or more | None planned: use test data for stall |

## Where the method may be used

| Use it for | Do not use it for |
|---|---|
| Lift below the first stall, straight wings of aspect ratio near 10, sections 18 to 20% thick, Reynolds number near 2 million, Mach 0.07 | Highest lift, stall or trim angle |
| How much a tail between two fins changes the pitching moment | Drag of a complete shape, unless a measured allowance is added |
| First flap estimates up to 40° | Hulls, running propellers, or proof of safety |

## Run it again

```bash
source tools/setup/activate.sh
python validation/V-11_twin-boom-wing-tail/check_lattice.py      # compares the method with AVL, seconds
python validation/V-11_twin-boom-wing-tail/predict.py            # prints the error study, about 130 s, 0.09 GB
python validation/V-11_twin-boom-wing-tail/score.py held-back --plot
python validation/V-11_twin-boom-wing-tail/v07_cause.py          # why V-07 missed
```

The lattice check agrees with AVL within 0.3% on lift slope and about 2% on tail effect, and places the neutral point 0.3% of the chord away. At first AVL gave 18% less tail effect. It needs a tail and its fins to share one `COMPONENT` number, or it weakens the pair where they touch.

## Saved predictions

Saved 2026-12-29 19:22 CST. Fingerprints (SHA-256) recorded 19:23, before opening any result.

| File | What it is | SHA-256 |
|---|---|---|
| [prediction.csv](prediction.csv) | Main | `1affd27dfdf2e45672d42af1c831fbf1b11a0d1f3e7e17322c907e376cd69280` |
| [prediction-no-allowance.csv](prediction-no-allowance.csv) | The tools as they come | `4193166b86859a97133a59eadd9707f1e8a175028e3fb748123db5481176cc07` |
| [prediction-other-centre.csv](prediction-other-centre.csv) | Main, other moment centre | `c5cc4979d14ae0fa3c713cb4a38e269f7ecd8295c27e3402ebe5f2f1934319f3` |

**Estimated by us:** fin shape, nacelle and boom size, tail section, propeller drag, and where the airflow turns turbulent. [sensitivity.json](sensitivity.json) shows the effect of each. The measurements were read by eye from graphs.
