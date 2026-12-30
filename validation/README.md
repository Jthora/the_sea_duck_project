# Testing our tools against real measurements

A simulation can look convincing and still be wrong. Before we use a tool for design, it has to reproduce a published test. The pass marks below are our own targets.

`check_tools.py` shows only that a tool is installed and gives sensible answers, so it does not count here.

| Case | Tool | Published source | Pass | Status |
|---|---|---|---|---|
| V-01 S-40 hull drag and trim | OpenPlaning, later OpenFOAM | [NACA TN 512](https://ntrs.nasa.gov/citations/19930081307) | Trend right; differences explained | [Compared](V-01_s40-hull/README.md). Formulas average 2.5% low at the hump and 75% low near takeoff, so we use the tank data instead |
| V-02 V-bottom planing plates | OpenPlaning | [NACA TN 2876](https://ntrs.nasa.gov/citations/19930083757) | Lift and pressure centre within 10-15% | Open |
| V-03 AGARD 445.6 wing flutter | SDPM, PyPK | [NASA TM-100492](https://ntrs.nasa.gov/citations/19880001820) | Speed within 10% at low Mach number | Tools' own cases pass |
| V-04 Wing with offset weight | SDPM, PyPK | [NACA TR 966](https://ntrs.nasa.gov/citations/19930092029) | Within 10-15% | Open |
| V-05 Thin-web beams | CalculiX | [NACA TN 2662](https://ntrs.nasa.gov/citations/19930083352) | Stress within 10%; right failure mode | Open |
| V-06 Stiffened one-piece panel | CalculiX | [NASA/TP-2012-217584](https://ntrs.nasa.gov/citations/20120011954) | Buckling within 5%; failure within 10% | Open |
| V-07 NACA 0012 airfoil | XFOIL, NeuralFoil | NASA TM-4074 | Lift slope within 5%; drag within 10% | [**Missed**](V-07_naca-0012/README.md): lift slope 6.4% high; smooth-surface drag 12.5% low |
| V-08 Seaplane landing loads | Load script | [JRS-1 data](https://ntrs.nasa.gov/citations/20090026524) | Peak total load within 20% | Open |

Give each case its own folder with the inputs, script, comparison plot and result. Keep the result when it misses the target, and explain the gap.
