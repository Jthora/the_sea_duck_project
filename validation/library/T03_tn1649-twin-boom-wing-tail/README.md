# T03: twin-boom wing and tail in the wind tunnel

**Question:** can a tool predict lift, drag and pitching moment for a wing with two booms and a tail between them? NACA tested a 1/7-size model of a proposed four-engine twin-boom aircraft with no fuselage.

## Use these files

| File | What it gives |
|---|---|
| `inputs/geometry.csv` | Wing, flap, tail and boom sizes in inches and metres, and the moment centre |
| `inputs/section_trace.csv` | Wing section traced from a companion report |
| `inputs/conditions.csv` | Speed, Reynolds number, axes and corrections |
| `inputs/runs.csv` | 269 points: tail angle, flap angle, angle of attack and the coefficient wanted |

In the prediction file, use the columns `point` and `value`. Drag is positive backwards. Pitching moment is positive nose-up.

**Held back:** tail angles of -3.2 and 5.8 degrees, and flap angles of 30 and 40 degrees (120 of 269, or 45%).

**Suggested first tool:** a vortex-lattice model such as AeroSandbox for lift and moment, with section drag from NeuralFoil. Such models cannot predict a stall, so mark where you stop trusting yours. Suggested pass marks, which are our own targets: lift slope within 7%, tail effect on moment within 15%, and drag within 15% at low lift.

## Source

NACA Technical Note 1649, G. W. Brewer and R. W. May, October 1948: [NASA record](https://ntrs.nasa.gov/citations/19930082266). The wing section comes from figure 4 (PDF page 35) of the companion report on the all-wing version, NACA MR L6C13: [NASA record](https://ntrs.nasa.gov/citations/19930092688). NASA marks both public, with public use permitted (checked 2026-12-29).

Shape: TN 1649 PDF pages 24 and 32. Conditions: pages 4 to 9. Results: figures 19 and 20 on pages 50 and 51. **The summary and everything after page 9, except pages 24 and 32, may give away answers.**

| PDF | Fingerprint (SHA-256) |
|---|---|
| TN 1649 | `37ba8436e5a0e1534d2708cfe1adf7c4ecb3aaa61b9adc5880f0f3af4a1c3df2` |
| MR L6C13 | `519bf676697678317c77b1ea96644db8cdf6e453a8d81da355c3c64b29dfb10f` |

## How far to trust the numbers

The results exist only as graphs. We read them by eye and drew each reading back over the page, where it sat on its symbol. Estimated reading error: 0.1 degree, 0.01 in lift coefficient, 0.002 in drag coefficient and 0.003 in moment coefficient. Hidden symbols were left out.

| Doubtful | What to do |
|---|---|
| **Moment centre** | The report calls 46.8 in the mean aerodynamic chord, but that is area divided by span. The true value for this wing is 53.7 in. We place the centre 16.4 in behind the root leading edge, which agrees with the drawing (16.7 in). Also report the moment for the other reading, 14.7 in |
| Wing section | The traced drawing is about 21% thick and the text says 20% at the root. Use the standard section ahead of 85% chord and the traced droop behind it, then try the trace itself |
| Tail | Its section is not given, and its height of 19.4 in is scaled from the drawing, give or take 1 in |
| Flap at 40 degrees | Symbols overlap with a 49-degree setting that we did not type. Lift may be 0.015 off |
| Flap 0, two highest angles | Several symbols overlap |

Pitching moment with the flap down is not typed, because the symbols could not be told apart.

A match supports a tool for the wing, booms and tail at this small size and low speed. It does not cover a fuselage or hull, running propellers or a full-size stall.
