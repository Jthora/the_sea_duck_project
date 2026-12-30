# Testing our tools against real measurements

A simulation can look convincing and still be wrong. Before we use a tool for design, it has to reproduce a published test. The pass marks below are our own targets.

`check_tools.py` shows only that a tool is installed and gives sensible answers, so it does not count here.

| Case | Tool | Published source | Pass | Status |
|---|---|---|---|---|
| V-01 S-40 hull drag and trim | OpenPlaning, later OpenFOAM | [NACA TN 512](https://ntrs.nasa.gov/citations/19930081307) | Trend right; differences explained | [Compared](V-01_s40-hull/README.md). Formulas average 2.5% low at the hump and 75% low near takeoff, so we use the tank data instead |
| V-02 V-bottom planing plates | OpenPlaning | [NACA TN 2876](https://ntrs.nasa.gov/citations/19930083757) | Lift and pressure centre within 10-15% | [**Missed**](V-10_planing-plate/README.md), tested as V-10 |
| V-03 AGARD 445.6 wing flutter | SDPM, PyPK | [NASA TM-100492](https://ntrs.nasa.gov/citations/19880001820) | Speed within 10% at low Mach number | [**Passed**](V-03_agard-445-flutter/README.md): five speeds within 4%. Not blind, because the answers were known |
| V-04 Wing with offset weight | SDPM, PyPK | [NACA TN 1594](https://ntrs.nasa.gov/citations/19930082244) | Within 10-15% | [**Passed**](V-04_weighted-wing-flutter/README.md), predicted blind: 94% of 86 runs within 15%, on average 8% too high |
| V-05 Thin-web beams | CalculiX | [NACA TN 2662](https://ntrs.nasa.gov/citations/19930083352) | Stress within 10%; right failure mode | Running. The [pass mark](V-05_thin-web-beams/pass-mark.md) was written before the results were opened |
| V-06 Stiffened one-piece panel | CalculiX | [NASA/TP-2012-217584](https://ntrs.nasa.gov/citations/20120011954) | Buckling within 5%; failure within 10% | Open |
| V-07 NACA 0012 airfoil | XFOIL, NeuralFoil | NASA TM-4074 | Lift slope within 5%; drag within 10% | [**Missed**](V-07_naca-0012/README.md): lift slope 6.4% high; smooth-surface drag 12.5% low |
| V-08 Seaplane landing loads | Load script | [JRS-1 data](https://ntrs.nasa.gov/citations/20090026524) | Peak total load within 20% | Open |
| V-09 Savoia S-55-X hull | Tank data plus corrections | NACA TN 635 | Drag within 10%, predicted blind | [**Missed**](V-09_savoia-hull/README.md): typical drag error 29% |
| V-10 V-shaped planing plate | OpenPlaning | NACA TN 2876 | Drag within 10%, predicted blind | [**Missed**](V-10_planing-plate/README.md) |
| V-11 Twin-boom wing and tail | AeroSandbox and our section corrections | NACA TN 1649 | Lift slope within 7%, drag within 15%, balance within 5% of the chord, predicted blind | [**Missed as a whole**](V-11_twin-boom-wing-tail/README.md): lift slope 1% low, drag 35% low without propellers, balance point 5.6 points off |
| V-12 Electric motor of a 2010 Prius | Our own field solver | [Oak Ridge TM-2010/253](https://info.ornl.gov/sites/publications/files/pub26762.pdf) | Voltage within 5%, torque within 10%, efficiency within 2 points, predicted blind | [**Missed**](V-12_electric-motor/README.md): voltage 13% high and peak torque 21 to 34% high. Curve shape and efficiency passed |
| V-13 Real propellers, 3 and 4 blades | NASA/Hamilton Standard method, from Aviary | [NACA TR 640](https://ntrs.nasa.gov/citations/19930091715) | Climb thrust within 5% on average and no point over 10%, predicted blind | [**Pass**](V-13_propeller/README.md): 3.4% on average, worst 6.2%. Fast tips and 5 or 6 blades are not tested |
| V-14 Empty weight of large flying boats | AP-001 weight formulas | US Navy data sheets and published tables | Within 3% of takeoff weight for each aircraft, predicted blind | [**Missed**](V-14_flying-boat-weights/README.md): 1 of 4 passed, with misses from 18% too light to 13% too heavy |
| V-15 Aircraft generator (AP-018) | Our own trip, climb and drag sums | Published figures for real aircraft | Climb slope within 0.8 points, fuel within 10%, drag within 15% | [**Missed**](V-15_generator-vs-real-aircraft/README.md): climb 4 of 9, fuel 6 of 15, drag 4 of 5. Only some rows were blind |
| V-16 CN-235, Saab 340B and Dash 8-300 | Generator version 2 (AP-022) | Makers' sheets | Range, fuel and two-engine climb within 10%, one-engine slope within 0.6 points, one-engine ceiling within 600 m, predicted blind | [**Missed**](V-16_cn-235/README.md): range 1 of 11, on average 19% too short. One-engine slope 0 of 4, too pessimistic |
| V-17 Part-by-part weights | Our load-based sums (AP-023) | [NASA CR-151970](https://ntrs.nasa.gov/citations/19770019162) | Wing, body and landing gear within 15% each, total within 8%, predicted blind | [**Passed on the C-130, missed on the F-28 jet**](V-17_part-weights/README.md): total 2% light and 26% light. No water hull or folding wheels tested blind |

Give each case its own folder with the inputs, script, comparison plot and result. Keep the result when it misses the target, and explain the gap.
