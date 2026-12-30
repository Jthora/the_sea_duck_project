"""Is the mesh fine enough, and do two separate ways of finding torque agree? About 20 s."""
import math, sys
sys.dont_write_bytecode = True
import numpy as np
import inputs
from motor import Motor
for n, fine in ((72, 1.6), (144, 1.2), (288, .7)):
    m = Motor(inputs.motor(), inputs.steel(), n=n, fine=fine); m.settle(n // 6); T, F = [], []
    for k in range(0, n // 3, n // 24): i = m.currents(k, 200, math.radians(130)); q, lam, _ = m.run(k, i); d, l = m.dq(k, lam); T.append(q); F.append(1.5 * 4 * (d * 200 * math.sin(math.radians(130)) - l * 200 * math.cos(math.radians(130))))
    print(f"{len(m.f.tri)} triangles: torque from the gap {np.mean(T):.2f} N m, from the coils {np.mean(F):.2f} N m, magnet flux {m.flux:.5f} Wb")
