# V-11: twin-boom wing and tail

Started 2026-12-29 19:10 CST. Pass marks written 2026-12-29 19:20 CST, before any measured result was opened.

## Pass marks

"Low angle" means -3.5 to 8.1 degrees, before any part of the wing is predicted to stall.

| Quantity | Pass | Reason |
|---|---|---|
| Lift slope at low angle, flap up | Within 7% | About the miss already seen in V-07, so a pass means the whole wing is no worse than one section |
| Tail effect on pitching moment, per degree of tail angle | Within 15% | Tail size could be off by this much without using up our balance margin |
| Neutral point (where extra lift acts when the angle changes) | Within 5% of the chord | AP-003 keeps a 5% margin |
| Drag at low angle and lift coefficient below 0.6, flap up | Typical error within 15% | The test library's mark |
| Extra lift from the flap at low angle | Within 20% | A rough mark: our flap model is new |

The case passes only if every mark is met in both the practice half and the held-back half, where that half has the data.

## Saved predictions

Saved 2026-12-29 19:22 CST. Fingerprints recorded 2026-12-29 19:23 CST, still before opening any result.

| File | What it is | SHA-256 |
|---|---|---|
| [prediction.csv](prediction.csv) | Main: our usual allowances from V-07 | `1affd27dfdf2e45672d42af1c831fbf1b11a0d1f3e7e17322c907e376cd69280` |
| [prediction-no-allowance.csv](prediction-no-allowance.csv) | The tools as they come | `4193166b86859a97133a59eadd9707f1e8a175028e3fb748123db5481176cc07` |
| [prediction-other-centre.csv](prediction-other-centre.csv) | Main, with the other reading of the moment centre | `c5cc4979d14ae0fa3c713cb4a38e269f7ecd8295c27e3402ebe5f2f1934319f3` |
