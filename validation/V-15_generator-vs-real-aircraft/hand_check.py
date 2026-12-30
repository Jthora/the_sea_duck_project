"""V-15: one trip and one climb of the 17 t PACKAGE aircraft, worked with a calculator's arithmetic and none of AP-018's code.

    python3 validation/V-15_generator-vs-real-aircraft/hand_check.py      plain Python, instant
"""
import math
g, b, S, f, E = 9.81, 32.496, 103.03, 3.60, 11218       # AP-018 results/candidates.json, 17,000 kg PACKAGE
rho, eta, e, kt = .660, .82, .75, 145; v = kt * .5144; q = .5 * rho * v * v; full = 626 * 1564.4 / 783 * .660 / .905       # kW per engine at 6,000 m
def flow(W):                                             # kg/h for both engines at one weight
    D = q * f + (W * g) ** 2 / (q * math.pi * b * b * e); kw = D * v / eta / 2000
    return 2 * (.353 * 400 / (.24 * 626 + .76 * 400)) * .9 * (.24 * full + .76 * kw), D, kw
def back(W, h):                                          # weight at the start of a stretch of h hours, using the flow at its middle weight
    x = W
    for _ in range(6): x = W + flow((W + x) / 2)[0] * h
    return x
print(f"pressure {q:.0f} Pa, full power at height {full:.0f} kW each; at 15,000 kg: drag {flow(15000)[1]:.0f} N, {flow(15000)[2]:.0f} kW each, {flow(15000)[0]:.0f} kg/h")
W = E + 200; hold = back(W, .75); alt = back(hold, 50 / (kt - 8)); home = back(alt, 650 * 1.05 / (kt - 8)); leave = home / .987
print(f"home empty {W:.0f}; +45 min {hold:.0f}; +50 nm {alt:.0f}; start of cruise home {home:.0f}; leaves the island {leave:.0f} (AP-018: 13,498)")
lo, hi = 0, 5000
for _ in range(40):
    c = (lo + hi) / 2; s = back(leave + c, 650 * 1.05 / kt) / .987; lo, hi = (c, hi) if s < 17000 else (lo, c)
print(f"cargo {lo:.0f} kg (AP-018: 1,619), arrives at {leave + lo:.0f} kg (AP-018: 15,117), fuel {17000 - E - 200 - lo:.0f} kg (AP-018: 3,963)")
print("\nClimb after takeoff, wheels up, 30 C, one engine (AP-018: 2.42%)")
W, r, d, P, k = 17000 * 9.80665, 1.1645, 3.80, 1564.4 * .95 * 1000, .80; A = math.pi * d * d / 4; vs = math.sqrt(2 * W / (r * S * 1.9))
for m in (1.13, 1.2, 1.287, 1.365):
    v = m * vs; q = .5 * r * v * v; w = 10.
    for _ in range(60): w = k * P / (2 * r * A * (v + w) ** 2) * .5 + w * .5
    T = 2 * r * A * (v + w) * w; Dp = q * (f + .015 * S + .06 * A) * 1.03; Di = W * W / (q * math.pi * b * b * .75); print(f"{m} Vs = {v / .5144:.0f} kt: thrust {T:.0f} N (propeller efficiency {T * v / P:.2f}), drag {Dp:.0f} + {Di:.0f} N, slope {100 * (T - Dp - Di) / W:.2f}%")
