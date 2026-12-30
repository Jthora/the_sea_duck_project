# V-03: flutter of the AGARD 445.6 wing

Run 2026-12-29, 19:32 to 19:42 CST.

**Result: passed. Five flutter speeds from Mach 0.34 to 0.95 came out within 4% of the wind tunnel. The mark was 10% at low Mach number.**

**This was not a blind test.** The measured speeds are widely published and we knew them. Nothing was adjusted to fit, but the blind evidence is in [V-04](../V-04_weighted-wing-flutter/README.md).

The wing is thin, tapered and swept back 45 degrees. NASA held it by the root in a tunnel and raised the speed until it fluttered.

| Model | Mach number | Measured, ft/s | Calculated, ft/s | Speed error | Flutter-frequency error |
|---|---|---|---|---|---|
| Weakened 4 | 0.338 | 383.4 | 368.4 | -3.9% | +2.9% |
| Weakened 3 | 0.499 | 565.8 | 566.0 | 0.0% | +2.3% |
| Weakened 3 | 0.678 | 759.1 | 765.1 | +0.8% | +5.4% |
| Weakened 3 | 0.901 | 973.4 | 940.0 | -3.4% | -4.4% |
| Weakened 3 | 0.954 | 1008.4 | 1031.9 | +2.3% | -5.6% |

## Method

SDPM calculates the air forces. The vibration shapes come from a finite-element model supplied with SDPM. Frequencies and mass are measured values from the report. We scaled the shapes from the wing's mass, spread in proportion to its thickness, and the four shapes came out independent of each other within 0.6%. Structural damping is 0.02, as the report advises. With no damping, the errors are -4.4% to +1.4%.

## Limits

- The agreement near Mach 0.95 may be partly luck, because SDPM leaves out shock waves.
- The measured frequencies were given to the calculation. A new design has none, so its errors will be larger.
- It covers a bare wing held at the root, and says nothing about booms, tails, controls or propellers.

## Run it again

```bash
source tools/setup/activate.sh && python validation/V-03_agard-445-flutter/run.py     # 30 s, 0.43 GB
```

The numbers are in [result.json](result.json). With 2.4 times as many panels, the Mach 0.499 speed rises from 566 to 575 ft/s, or 1.6%.

**Source:** NASA TM-100492, E. C. Yates Jr., 1987, appendix tables I and II (PDF pages 50 and 51): [NASA record](https://ntrs.nasa.gov/citations/19880001820), public use permitted (checked 2026-12-29). PDF SHA-256 `7145d3283d6859f7a685a5546515d9f2bdc93cbdefb4a8bcd65002ad54c2dd75`.
