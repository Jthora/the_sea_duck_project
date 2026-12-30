"""Check the V-11 lattice before trusting it: compare it with AVL on the same flat shape, then double the strips.

    source tools/setup/activate.sh && python validation/V-11_twin-boom-wing-tail/check_lattice.py      # a few seconds
"""
import pathlib, re, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import predict as p
m = p.Model(ideal=True, rules=False); g = p.g


def avl(alpha, tail):
    v = m.v; bt, ct = g("tailplane span") / 2, g("tailplane chord (constant)"); xt = .2 * p.C0 + v["tail_x"] - ct / 2; h = g("fins, total area, both") * 144 / 4 / v["fin_chord"]
    zt = -(p.YT - p.YC) * .02968
    sec = lambda x, y, z, c, i=0: f"SECTION\n{x} {y} {z} {c} {i}\n"
    text = (f"TN1649\n0.0\n0 0 0\n{p.SREF} {p.CREF} 497.14\n{v['centre_x']} 0 0\n"
            f"SURFACE\nWing\n8 1.0 40 1.0\nYDUPLICATE\n0\n" + sec(0, 0, 0, p.C0) + sec(0, p.YC, 0, p.C0) + sec(.2 * (p.C0 - p.CT), p.YT, zt, p.CT) +
            f"SURFACE\nTail\n8 1.0 20 1.0\nCOMPONENT\n2\nYDUPLICATE\n0\n" + sec(xt, 0, v["tail_z"], ct, tail) + sec(xt, bt, v["tail_z"], ct, tail) +
            f"SURFACE\nFin\n8 1.0 16 1.0\nCOMPONENT\n2\nYDUPLICATE\n0\n" + sec(xt - 4, bt, v["tail_z"] - h, v["fin_chord"]) + sec(xt - 4, bt, v["tail_z"], v["fin_chord"]) + sec(xt - 4, bt, v["tail_z"] + h, v["fin_chord"]))
    with tempfile.TemporaryDirectory() as d:
        (pathlib.Path(d) / "m.avl").write_text(text)
        out = subprocess.run(["avl", "m.avl"], input=f"OPER\nA A {alpha}\nX\n\nQUIT\n", capture_output=True, text=True, cwd=d, timeout=60).stdout
    return [float(re.search(rf"{k}\s*=\s*(-?[\d.]+)", out)[1]) for k in ("CLtot", "Cmtot")]


def mine(a, t, **k): return p.Model(ideal=True, rules=False, **k).solve(a, t)["lifting_only"]


for name, f in (("AVL", avl), ("V-11 lattice", mine), ("V-11, twice the strips", lambda a, t: mine(a, t, fine=2))):
    a, b, c = f(0, 0), f(4, 0), f(0, 4)
    print(f"{name:24} lift slope {(b[0]-a[0])/4:.4f}, moment slope {(b[1]-a[1])/4:.5f}, tail effect on moment {(c[1]-a[1])/4:.5f}, all per degree")
