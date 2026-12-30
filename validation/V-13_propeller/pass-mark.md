# Pass mark for V-13, written before the measured results were opened

*Written 2026-12-29 22:35:09 CST.* The agent had read the description of the propellers, the tunnel and the test method in NACA TR 640, and its figure 2 (blade shape). It had not opened any chart of measured thrust, power or efficiency.

**What is compared.** Thrust at the same power and speed. We take the measured power coefficient, look up our predicted thrust coefficient in `prediction.csv` at that power and advance ratio (straight-line interpolation), and compare it with the measured thrust coefficient.

**Which points count.** Blade 5868-9 (Clark Y section), 3 and 4 blades, at advance ratios J = 0.5, 0.6, 0.7, 0.8 and 0.9, at every blade angle in the report whose measured power makes the point climb-like for our aircraft:

- measured CP / J³ from 0.29 to 1.57. This covers 1,250 to 1,700 kW into 3.2 to 4.0 m at 45 to 60 m/s;
- measured CP / (number of blades × 0.81) no more than 0.07, so the blades are not loaded harder than ours would be.

**Pass:** the average size of the thrust error is within 5%, and no single point is more than 10% off.

**Also reported, but not part of the pass mark:** the signed average, the 2-blade propeller, slow points (J = 0 to 0.4, like a takeoff from water), points loaded harder than the limit, and the share of ideal thrust.

Nothing in the prediction may change after the charts are opened. Later corrections are saved separately and labelled as not blind.

| File | SHA-256 |
|---|---|
| `prediction.csv` | `bfb77e531957eccea6396b57c5e04473e1f0b72946559726e11834a61d6c5cba` |
| `predict.py` | `d34a3c7e577780f3e1ec1a7b2df33f2569c137ad473c64ece0502a918661cb09` |
| `method.py` | `6c79875febfb2abba2510adb0e040fd2138efbe0b9df17093cba0249e58d9cdb` |
