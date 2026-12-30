"""AP-034: a blade from the left propeller that also cuts something in the right nacelle. python3 analysis/AP-034_shared-power-failures/far_blade.py"""
import math
from search import Layout, N
P = N["installed_electric_kw"]; L = Layout("three", ["left", "right", "centre"], [P / 3] * 3); right = [k for k, p in L.parts.items() if p["place"] == "right"]
for name, lost in (("fuel cells on the right", [k for k in right if k.endswith(" 2")]), ("motor on the right", ["motor right"]), ("one inverter on the right", ["inverter right1"]), ("everything in the right nacelle", right)):
    margin, left = L.climbs(["motor left"] + lost); print(f"{name:34s} {left:6.0f} kW left, margin {margin:6.0f}")
print("half width of the 5 degree path at the far nacelle, m:", round(2 * 4.21 * math.tan(math.radians(5)), 2))
