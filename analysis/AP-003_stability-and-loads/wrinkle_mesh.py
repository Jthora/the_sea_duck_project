"""AP-003, side study: how fine must a shell model be to find skin wrinkling in the boom? One size per run.

    python analysis/AP-003_stability-and-loads/wrinkle_mesh.py 61 48      (also 121 96, 241 96, 361 192)

The largest took 44 s and 2.3 GB on a laptop with 8 GB. Close other programs first.
"""
import math, pathlib, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import structure as s
nx, m = int(sys.argv[1]), int(sys.argv[2]); x = np.linspace(s.B_ROOT, s.B_TIP, nx)
ring = lambda i: [tuple(float(s.boom_r(x[i])) * f(2 * math.pi * j / m) for f in (math.sin, math.cos)) for j in range(m)]
factors, took, n = s.shell("boom", x, ring, lambda i, j: .0024, (0, 0, s.TAIL_UP), buckle=True)
print(f"{n} shells, wrinkling at {factors[0]:.2f} times limit load for a perfect 2.4 mm tube, {took:.0f} s")
