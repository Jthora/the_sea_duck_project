# AP-009: is this the right shape?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29 &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

1. **Claim.** With the same hold, wing, engines and 8,618 kg limit, a single-body amphibian with a side door carries 350 to 570 kg more over 200 nm than a twin-boom one with a rear ramp.
2. **Decision.** Whether to keep the twin booms, and which rival to develop beside them. A wrong answer drops the aircraft's best-known feature for nothing, or keeps a costly one unknowingly.
3. **Requirement.** GOAL-4, AC-1, AC-4, problems P1, P2 and P9.
4. **Design.** Layouts in [layouts.json](inputs/layouts.json). The project has no commit yet.
5. **Method.** AP-001's weight formulas and AP-002's takeoff sum, copied unchanged. AP-005's fuel, takeoff and climb sums, rewritten without the 3D model. New: drag added up part by part, and NACA's length and width rule for hulls. Python with NumPy, as in `tools/setup`.
6. **Inputs.** All rates are in `layouts.json` as low, middle and high.

   | Input | Low, middle, high | Unit | Source |
   |---|---|---|---|
   | Hull drag by length/width | table, x 0.90, 1.0, 1.15 | m²/m² | [NACA TN 1305](https://ntrs.nasa.gov/citations/19930081937), wind tunnel |
   | Hull length² x width | 330 at 8,618 kg | m³ | [NACA TN 1570](https://ntrs.nasa.gov/citations/19930082382), table I |
   | Rear ramp upsweep, per m² of body cross-section | 0.02, 0.04, 0.055 | m² | scaled from a Lockheed Martin figure of up to 11% of C-130 drag, read in a search extract |
   | Boom weight against the formula | 0.75, 1.0, 1.6 | times | AP-001 hand check; the Arava miss |
   | Side door weight, share of floor and ramp | 0.35, 0.55, 0.75 | | estimate |
   | Tail cone weight per m² against the hull's | 0.7, 1.0, 1.4 | times | estimate |
   | Box wing weight | 1.0, 1.35, 2.0 | times | estimate; one study found twice |
   | Fans and battery; hydrofoils | 150 to 400; 170 to 400 | kg | estimate |

7. **Assumptions.** Same 5.2 m long, 1.6 m wide and high hold everywhere. Metal structure. The booms add no twisting weight to the wing, which is kind to twin booms. The fitted layouts have not been checked for balance, floating angle, flooding or flutter.
8. **Verification.** Repeats eight AP-001 and AP-005 numbers within 0.3%. A second hull sum uses the PBY-5A's 10.6 kg per m² of skin: 1,048 kg against 998 for the narrow hull.
9. **Validation.** See [checks.txt](results/checks.txt). Top speeds of six real aircraft came out 4 to 12% too high, so real drag is about 20% above our sum. The twin-boom weight test (Arava) missed by 3 points. The takeoff sum wrongly says that NACA's 1948 flying boat cannot leave the water. Nothing was adjusted.
10. **Result.** [comparison.txt](results/comparison.txt).
11. **Sensitivity.** Hull width, then boom weight, then rear-opening drag.
12. **Limits.** Use the differences between layouts, not the absolute weights. AP-001's spread of 8.5 points of takeoff weight, about 730 kg, still applies to every row. Not for building or flying.

**Run it again**
```bash
source tools/setup/activate.sh
python analysis/AP-009_configurations/configs.py           # everything, 10 seconds
python analysis/AP-009_configurations/configs.py --check   # checks only
```

To try a layout, copy an entry in `inputs/layouts.json`, change it and run again. The score weights are there too.

| Result file | What is in it |
|---|---|
| [layouts.csv](results/layouts.csv) | Weight, drag, cargo, takeoff and climb of 15 layouts |
| [differences.csv](results/differences.csv) | Each layout against the fitted twin boom, with ranges |
| [takeoff_weight.csv](results/takeoff_weight.csv) | Takeoff weight needed for five missions |
| [converted.csv](results/converted.csv) | Existing aircraft on floats |
