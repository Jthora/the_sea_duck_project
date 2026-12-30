# V-10: a V-shaped plate, predicted before looking

## Pass marks, written 2026-12-29 before any result was opened

Scored on held-back runs inside the formulas' limits (mean wet length up to 4 widths, speed coefficient up to 13). Runs outside are reported separately.

| Quantity | Pass | Why this mark |
|---|---|---|
| Lift, worked out from the measured wet length | Typical error 15% or less | The mark already set for V-02 |
| Centre of pressure | 15% or less | Same |
| Drag | 10% or less | Same as V-09 |
| Mean wet length | 15% or less | Friction follows it |

The method that counts is OpenPlaning, unchanged. A second formula (Shuford, NACA) is for comparison.
**This is not a fully blind test of OpenPlaning.** From memory, Savitsky's 1964 paper used this NACA report among its data. We have not checked. The numbers were still hidden from us.

## Saved predictions

Saved 2026-12-29 19:15 CST. SHA-256 fingerprints, recorded before any result was opened:

| File in `predictions/` | SHA-256 |
|---|---|
| 1_openplaning.csv | `1b2b9448c2615147281683150130d0293e87555e4e8e8650fae3e4181c9d9ef0` |
| 2_shuford.csv | `53d48b4833635768bd366161b79a1f3016de51c14dd5e5a7702e765ac21b6410` |

The time stamp and fingerprint are what we can show. No outside witness holds a copy.

## Result: missed, though drag is close

*Compared 2026-12-29, 19:15 to 19:16 CST. Nothing was changed after the practice half was opened.*

Typical error of OpenPlaning. A sign shows the average direction.

| | Pass mark | Held back, inside limits (11 runs) | Held back, outside (45) | Practice, inside (16) | Practice, outside (62) |
|---|---|---|---|---|---|
| Drag, without readings the source contradicts | 10% | **10.1%** (+7) | 6.0% (+3) | 9.5% (+7) | 4.9% (+2) |
| Lift at the measured wet length | 15% | **22%** (-20) | 16% (-15) | 17% (-15) | 18% (-16) |
| Mean wet length | 15% | **36%** (+33) | 25% (+21) | 30% (+24) | 32% (+25) |
| Centre of pressure | 15% | **39%** (+22) | 30% (+24) | 36% (+26) | 36% (+25) |

The test page had already named three doubtful drag readings (P001, P005, P089). With them, held-back drag error is 10.4% inside and 13.2% outside.

![Three graphs of predicted against measured values. Drag lies on the line. Wet length and centre of pressure lie above it.](comparison.png)

**Why drag is right when wet length is wrong.** The load is given, and most of the drag is the backward lean of that load, which depends only on trim. The formulas give too little lift for a given wet length, so they make the plate sit deeper and put the balance point too far forward.

Shuford's formula, written from memory, came closer on lift: 12% inside the limits and 16% outside, held back. It had no solution for 10 runs. Check it against NACA TN 3939 before using it.

## Where OpenPlaning may be used

| | |
|---|---|
| Drag | A plain V bottom with 20-degree faces, trim 2 to 12 degrees, speed coefficient 4.6 to 25: allow ±10% |
| Balance, trim or wet length | Do not use without a correction tested on another plate |
| A stepped hull | Only the front part, near the hump. See [V-09](../V-09_savoia-hull/README.md) |

**Next test:** the 40-degree plate in Table II of the same report.

```bash
source tools/setup/activate.sh
python validation/V-10_planing-plate/predict.py && python validation/V-10_planing-plate/score.py
```
