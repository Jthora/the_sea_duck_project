# V-12: can we predict a real electric motor before looking?

*2026-12-29, 21:13 to 21:32 CST. Prepared by an AI agent. No person has checked it.*

**Not well enough yet.** Our own field solver got the shape of the torque curve and the efficiency right. It predicted 13% too much voltage and 21 to 34% too much torque. **Do not design a motor with it until the cause is found.**

The motor drives the 2010 Toyota Prius. Oak Ridge National Laboratory took one apart, measured it and [published the results](https://info.ornl.gov/sites/publications/files/pub26762.pdf).

| Quantity | Pass mark | Blind result | |
|---|---|---|---|
| Voltage made by the spinning magnets | Within 5% on average | 12.8% too high | **Missed** |
| Highest standstill torque, 50 to 250 A | Within 10% at every current | 23 to 34% too high | **Missed** |
| Torque against rotor angle | Typical error within 10% of the highest torque | 8.7%, after a shared shift of 7 degrees | Passed |
| Efficiency of the motor alone | Within 2 points on average | 1.7 points | Passed |

The efficiency pass is weaker than it looks. Too much torque and guessed losses can partly cancel each other out.

## How it was kept blind

One AI agent read the report and sealed the results. Another saw only sizes, materials and test conditions. The [pass marks](pass-mark.md) and predictions were [published in a commit](https://github.com/Jthora/the_sea_duck_project/commit/586d62a) before the seal was opened. The predictions have not been changed since.

## Is the solver itself wrong?

Probably not, though this does not rule it out:

- It matches an exact answer for a ring of magnets within 0.01%.
- Two separate ways of finding torque agree within 0.2%, and a mesh three times finer changes torque by 0.1%.

The likelier cause is what we told it. The report does not give the steel, the magnet temperature or the tooth width, and we read the rotor from a photograph. We also ignore the field that leaks out at the motor's two ends, which matters in a motor only 50 mm long.

## Looking for the cause (no longer blind)

| Change | Voltage at 1,000 rpm | Torque at 100 A | Torque at 250 A |
|---|---|---|---|
| **Measured** | **37 V** | **107 N·m** | **214 N·m** |
| As predicted | 41.5 V | 127 | 288 |
| Magnets at 100 °C, not 40 °C | 37.8 V | 121 | 279 |
| Steel bridges 1 mm thicker | 38.3 V | 121 | 278 |
| No groove in the rotor surface | 39.2 V | 126 | 284 |
| Teeth 6.8 mm wide, not 8.1 mm | 41.5 V | 117 | 271 |
| Steel that needs three times the current to magnetise | 42.2 V | 121 | 268 |

Magnet temperature or bridge thickness could explain the voltage. **No single change explains the torque at high current.** We have not combined changes until they fit, because that would prove nothing.

## Next, all free

1. Add the end leakage with a three-dimensional sum of one pole, and check the wiring of the standstill test in the laboratory's other reports.
2. Fix the cause on this motor, then predict a **different** motor blind. The same laboratory measured Camry and Lexus motors.
3. Only after that passes, start designing our own.

## Run it again

```bash
source tools/setup/activate.sh
python validation/V-12_electric-motor/field.py           # known-answer check, 1 s
python validation/V-12_electric-motor/mesh_check.py      # 40 s
python validation/V-12_electric-motor/predict.py torque  # 50 s
python validation/V-12_electric-motor/predict.py rest    # 70 s
python validation/V-12_electric-motor/score.py           # 1 s
```

`predict.py` was made faster after scoring. It repeats the saved voltages and torques exactly and the efficiencies within rounding. Save the original files first, because it overwrites them.

We wrote our own solver because [PYLEECAN](https://github.com/Eomys/pyleecan), the best-known free motor design program, connects to its field solver only on Windows. Ours needs only Python, SciPy and Gmsh.
