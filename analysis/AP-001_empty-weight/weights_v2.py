"""Version 2: one physical correction to version 1, made AFTER seeing the blind-test results.

FLOPS eq. 61 gives too little skin for a short, fat body. Version 1 gave the Arava pod 40 m2, while a
plain estimate (0.8 x pi x diameter x length) gives 58 m2. Version 2 uses that estimate when a body is
under 5 diameters long, or the area measured from a 3D model when one exists. Nothing else changes, and
the calibration factors stay the same. Because the test aircraft prompted the change, its score is not blind.
"""
import json, math
from weights_v1 import FT, HERE, base, calibrate, predict as v1


def predict(a, f):
    g, D = v1(a, f), (a["body_width_m"] + a["body_depth_m"]) / 2
    old = base(a)["_body_wet"] * FT**2
    new = a.get("body_wet_m2") or (.8 * math.pi * D * a["body_length_m"] if a["body_length_m"] / D < 5 else old)
    for n in ("body", "cargo_body"):
        if n in g: g[n] *= (new / old) ** .508            # power of wetted area in GASP V.1.73
    return g


def score(method):
    """Miss in points of takeoff weight, first published value of each case."""
    f, _ = calibrate(); inp = json.load(open(HERE / "inputs/blind.json"))["aircraft"]; pub = json.load(open(HERE / "inputs/published.json"))
    return {n: 100 * (sum(method(a, f).values()) - next(iter(pub[n].values()))) / a["mtow_kg"] for n, a in inp.items()}


if __name__ == "__main__":
    a, b = score(v1), score(predict)
    print(f"{'miss in points of takeoff weight':34}{'version 1':>10}{'version 2':>10}")
    for n in a: print(f"{n:34}{a[n]:+10.1f}{b[n]:+10.1f}")
