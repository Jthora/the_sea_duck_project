#!/usr/bin/env python3
"""Measures how fast a graphics card moves fluid, and checks that the answer is right.

    python compute/gpu_speed.py                  # graphics card if there is one, otherwise the processor
    python compute/gpu_speed.py --require-cuda   # stops with exit code 4 if there is no card, instead of using the processor
    python compute/gpu_speed.py --largest 64     # stop at 64 x 64 x 64 cells

Exit codes: 0 every answer was right, 2 an answer was wrong, 4 no card although one was required, 6 not enough memory.

Each test solves a decaying swirl with a known exact answer (Taylor-Green), using the lattice Boltzmann method in
NVIDIA Warp. It shows speed and memory only for this kind of solver: air or water filling the whole space, with no
hull and no water surface. It says nothing about OpenFOAM's speed.
"""
import argparse, json, math, pathlib, platform, sys, time
import numpy as np
import warp as wp

wp.config.quiet = True
OUT = pathlib.Path(__file__).resolve().parent.parent / "output/compute"
C = [(0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),(1,1,0),(-1,-1,0),(1,-1,0),(-1,1,0),
     (1,0,1),(-1,0,-1),(1,0,-1),(-1,0,1),(0,1,1),(0,-1,-1),(0,1,-1),(0,-1,1)]
W = [1/3] + [1/18] * 6 + [1/36] * 12
vec19 = wp.types.vector(length=19, dtype=wp.float32)
CX, CY, CZ, WT = (vec19(*[float(v) for v in col]) for col in (*zip(*C), W))


@wp.func
def equilibrium(q: int, rho: wp.float32, u: wp.vec3):
    cu = CX[q] * u[0] + CY[q] * u[1] + CZ[q] * u[2]
    return WT[q] * (rho + 3.0 * cu + 4.5 * cu * cu - 1.5 * wp.dot(u, u))     # rho is the departure from 1


@wp.kernel
def start(f: wp.array(dtype=wp.float32, ndim=2), n: int, u0: wp.float32):
    i = wp.tid(); k = 2.0 * wp.pi / float(n)
    x = float(i % n) * k; y = float((i // n) % n) * k
    u = wp.vec3(u0 * wp.cos(x) * wp.sin(y), -u0 * wp.sin(x) * wp.cos(y), 0.0)
    rho = -0.75 * u0 * u0 * (wp.cos(2.0 * x) + wp.cos(2.0 * y))
    for q in range(19):
        f[q, i] = equilibrium(q, rho, u)


@wp.kernel
def step(f: wp.array(dtype=wp.float32, ndim=2), g: wp.array(dtype=wp.float32, ndim=2), n: int, omega: wp.float32):
    i = wp.tid(); x = i % n; y = (i // n) % n; z = i // (n * n)
    h = vec19(); rho = float(0.0); m = wp.vec3(0.0, 0.0, 0.0)
    for q in range(19):
        a = (x - int(CX[q]) + n) % n; b = (y - int(CY[q]) + n) % n; c = (z - int(CZ[q]) + n) % n
        v = f[q, a + n * (b + n * c)]; h[q] = v; rho += v
        m += wp.vec3(CX[q] * v, CY[q] * v, CZ[q] * v)
    for q in range(19):
        g[q, i] = h[q] + omega * (equilibrium(q, rho, m) - h[q])


@wp.kernel
def speed_x(f: wp.array(dtype=wp.float32, ndim=2), u: wp.array(dtype=wp.float32)):
    i = wp.tid(); m = float(0.0)
    for q in range(19):
        m += CX[q] * f[q, i]
    u[i] = m


def test(n, device, seconds):
    u0, nu = .04, .02; omega = 1 / (3 * nu + .5); cells = n ** 3
    f, g = (wp.empty((19, cells), dtype=wp.float32, device=device) for _ in "ab")
    wp.launch(start, cells, [f, n, u0], device=device); wp.synchronize_device(device)
    def advance(count):
        nonlocal f, g
        t = time.perf_counter()
        for _ in range(count): wp.launch(step, cells, [f, g, n, omega], device=device); f, g = g, f
        wp.synchronize_device(device); return time.perf_counter() - t
    advance(2); probe = advance(4) / 4; count = max(10, int(seconds / probe)); spent = advance(count); steps = count + 6
    u = wp.empty(cells, dtype=wp.float32, device=device); wp.launch(speed_x, cells, [f, u], device=device)
    k = 2 * math.pi / n; x = np.arange(n) * k; got = u.numpy().reshape(n, n, n)[n // 2]
    exact = u0 * math.exp(-2 * nu * k * k * steps) * np.outer(np.sin(x), np.cos(x))
    return dict(cells_per_side=n, cells=cells, steps=steps, million_cell_updates_per_second=round(cells * count / spent / 1e6, 1),
                memory_GB=round(cells * 152 / 1e9, 3), error_percent=round(100 * float(np.abs(got - exact).max() / np.abs(exact).max()), 3))


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--largest", type=int, default=0); a.add_argument("--seconds", type=float, default=3); a.add_argument("--device", choices=["auto", "cuda", "cpu"], default="auto"); a.add_argument("--require-cuda", action="store_true"); a = a.parse_args()
    wp.init(); card = wp.is_cuda_available() and a.device != "cpu"; device = "cuda:0" if card else "cpu"
    if not card and (a.require_cuda or a.device == "cuda"): print("No CUDA card was used, and this run requires one"); sys.exit(4)
    limit = a.largest or (272 if card else 64); rows = []
    print("Warp %s on %s" % (wp.config.version, "the graphics card" if card else "the processor (no graphics card used)"))
    for n in (32, 48, 64, 96, 128, 160, 192, 256, 272):
        need = n ** 3 * 152 / 1e9
        if n > limit: break
        if card and need > .6 * wp.get_device(device).free_memory / 1e9: print("Stopped before %d cells a side: not enough free memory" % n); break
        r = test(n, device, a.seconds); rows.append(r)
        print("%4d cells a side %11s cells %9.1f million updates a second %7.3f GB   error %.3f%%" % (n, format(n ** 3, ","), r["million_cell_updates_per_second"], need, r["error_percent"]), flush=True)
    good = bool(rows) and all(r["error_percent"] < 2 for r in rows)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "gpu_speed.json").write_text(json.dumps(dict(warp=wp.config.version, device="graphics card" if card else "processor", architecture=platform.machine(),
        date=time.strftime("%Y-%m-%d %H:%M %Z"), passed=good, tests=rows), indent=1) + "\n")
    print("PASS: every answer is within 2% of the exact one" if good else "FAIL: do not trust this set-up" if rows else "No test ran: not enough free memory")
    sys.exit(0 if good else 2 if rows else 6)


if __name__ == "__main__": main()
