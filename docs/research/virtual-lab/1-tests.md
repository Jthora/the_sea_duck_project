# Published tests we can predict before looking

Started 2026-12-29 18:41 CST. Finished 2026-12-29 19:10 CST.

We need to know which of our tools can be trusted. A fair way to find out is to predict an old experiment, save the prediction, and only then look at what was measured. This report explains which experiments we chose and what is ready to use.

**Four tests are ready** in the [test library](../../../validation/library/README.md). They ask for 696 predictions, and 276 of those (40%) are held back for a final check. The library describes the shapes and conditions. The measurements sit in separate `sealed/` folders, and this report does not reveal them.

> **Correction, 2026-12-30.** A second reader retyped a random fifth of the tables in four reports, two of them in this library (T02 and T04), and found no error in 867 values. Reading 39 Savoia drag points again gave differences of 0.16 lb at most. The planing plate's lightest runs, under about 1 lb of drag, are too close to the tank's own accuracy (0.15 lb) to test a method. See the [skeptic's report](5-skeptic.md).

## Ready to predict

| Test | Why it helps a Sea Duck | Predictions wanted | Held back |
|---|---|---|---|
| [Savoia S-55-X hull](../../../validation/library/T01_tn635-savoia-hull/README.md) (NACA TN 635) | Twin hulls and a tail on booms; a real hull with a step | 259 runs and a free-to-pitch run | 88 and the free-to-pitch run |
| [V-bottom planing plate](../../../validation/library/T02_tn2876-planing-plate/README.md) (NACA TN 2876) | The simplest planing shape, with stated accuracy | 134 | 56 |
| [Twin-boom wing and tail](../../../validation/library/T03_tn1649-twin-boom-wing-tail/README.md) (NACA TN 1649) | Lift, drag and balance with a tail between two booms | 269 | 120 |
| [Thin-web shear beams](../../../validation/library/T04_tn2662-shear-web-beams/README.md) (NACA TN 2662) | Built like wing spars and hull frames | 34 | 12 |

The free-to-pitch run adds a separate set of curves and is not in the 696.

## What to prepare next

The full list of 28 tests is in [`tests.csv`](../../../validation/library/tests.csv). The order is our judgement of how closely each test matches our questions and how easy it is to use.

| Order | Test | Question it covers |
|---|---|---|
| 5 | AGARD 445.6 wing, NASA TM-100492 | Flutter, a self-feeding vibration in flight |
| 6 | JRS-1 seaplane, NACA RM SL9G01 | Landing loads on a full-size amphibian |
| 7 | Latecoere 521 hull, NACA TN 836 | A second hull, so that we do not tune to one |
| 8 | Wing with a movable weight, NACA TR 966 | Flutter with engines and tanks on the wing |
| 9 | T-stiffened panel, NASA/TP-2012-217584 | Buckling of a one-piece panel |

## What we still lack

| Gap | Way forward | Test that would prove it |
|---|---|---|
| No spray or landing test is ready | Prepare RM SL9G01 first, then the spray report WR L-763 | A blind landing-load prediction within 20%, the mark set for V-08 |
| The hull tests cover one hull at a time | Search for a published tank test of two hulls side by side | A blind drag prediction for both hulls together |
| No flutter test is ready | Type the AGARD wing's shape and vibration data | A blind flutter speed within 10% at low speed |
| NACA's beam formulas were partly fitted to the same beams | Use a finite-element model as the blind test | Held-back beams within 10% on average |
| Stress in the beam uprights exists only in graphs | Read figures 11 to 15 of TN 2662 | Stress within 10%, the mark set for V-05 |

## How the data were checked

| Test | Check | Result |
|---|---|---|
| Savoia hull | 135 shape values against a separate earlier typing | All agree |
| Savoia hull | Speeds read from two separate graphs | Within 0.18 ft/s in the practice half, except one run |
| Planing plate | The source's own arithmetic, 134 rows | Three drag values contradict themselves in the source |
| Twin-boom model | Wing area and span worked out from the drawing | 161.6 sq ft and 497.14 in, as printed |
| Twin-boom model | Mean chord worked out from the drawing | **Differs:** 53.7 in, against 46.8 in printed |
| Shear beams | Area ratios and stresses worked out from the typed values | All 34 agree |

The mean chord matters because the pitching moment is measured about a point set by it. The printed value is area divided by span. Our reading puts the moment centre 16.4 in behind the wing's root leading edge, and the drawing supports it. Predictions should also give the moment for the other reading, 14.7 in.

Two results sets, the Savoia hull and the twin-boom model, were read by eye from graphs. Their reading errors are estimates, and each test page lists the doubtful points. One person's readings should be repeated by another before a close pass or fail is decided.

## Terms of use

NASA's catalogue marks all 28 reports as public, with public use permitted (checked 2026-12-29). Source links, page numbers and file fingerprints are in each prepared test's README.

Most of the reports still marked `next` or `listed` were chosen from their catalogue entry. Their data may turn out to be incomplete. NASA's entry for the T-stiffened panel gives the report number as 217583, but the cover says 217584. We use the cover.
