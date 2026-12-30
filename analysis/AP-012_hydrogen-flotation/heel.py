"""Floating at any lean angle, for a hull with bodies added to it. Imported by compare.py.

Everything that pushes water aside is cut into small blocks. Each block belongs to one named space, and each space is
counted once: a tank inside the hull adds nothing until the space around it floods. The nose-to-tail angle is free.
Axes: x aft from the nose, y to the right, z up from the keel, in metres. Calm fresh water, no wind, no waves.
"""
import math
import numpy as np
RHO, G = 1000., 9.81


class Blocks:
    def __init__(s): s.xyz, s.v, s.name = [], [], []
    def add(s, name, xyz, v): s.xyz.append(np.asarray(xyz, float)); s.v.append(np.asarray(v, float)); s.name += [name] * len(v)
    def done(s): s.P, s.V, s.N = np.vstack(s.xyz), np.concatenate(s.v), np.array(s.name); return s
    def volume(s, start=""): return float(s.V[np.char.startswith(s.N, start)].sum())


def slab(B, name, F, x0, x1, inner, outer, z0, z1, ny=8, sides=(1, -1)):
    """Blocks between two half-width functions of (x, z)."""
    pts, vol = [], []
    for x in F["x"][(F["x"] > x0) & (F["x"] < x1)]:
        for z in F["z"][(F["z"] > z0) & (F["z"] < z1)]:
            a, b = inner(x, z), outer(x, z)
            if b - a < 1e-6: continue
            y = a + (np.arange(ny) + .5) * (b - a) / ny
            for sd in sides: pts += [(x, sd * q, z) for q in y]; vol += [(b - a) / ny * F["dx"] * F["dz"]] * ny
    if pts: B.add(name, pts, vol)


def keep(B, share):
    """share: {start of name: part of that volume that stays dry}. The longest matching start wins."""
    k = np.ones(len(B.V))
    for n in sorted(share, key=len): k[np.char.startswith(B.N, n)] = share[n]
    return B.V * k


def settle(B, v, kg, cg, heel):
    """Free nose-to-tail angle and free level at a set lean (degrees, right side down). Returns righting arm in m, tail-down angle, level at the keel line below the balance point."""
    f = math.radians(heel); r = B.P - np.asarray(cg); need = kg / RHO
    if v.sum() < need: return None
    def state(th):
        u = np.array([-math.sin(th), -math.sin(f) * math.cos(th), math.cos(f) * math.cos(th)]); h = r @ u; o = np.argsort(h); c = np.cumsum(v[o]); i = min(int(np.searchsorted(c, need)), len(o) - 1)
        w = v[o[:i + 1]].copy(); w[-1] -= c[i] - need; b = (w[:, None] * r[o[:i + 1]]).sum(0) / need
        ahead = np.array([math.cos(th), -math.sin(f) * math.sin(th), math.cos(f) * math.sin(th)]); side = np.cross(u, ahead); return b @ ahead, b @ side, h[o[i]]
    lo, hi = -.6, .6
    if state(lo)[0] > 0 or state(hi)[0] < 0: return None
    for _ in range(15): m = (lo + hi) / 2; lo, hi = (m, hi) if state(m)[0] < 0 else (lo, m)
    a, b = state((lo + hi) / 2)[1:]; return a, math.degrees((lo + hi) / 2), cg[2] + b


def curve(B, v, kg, cg, angles): return [(a, (settle(B, v, kg, cg, a) or (float("nan"),) * 3)[0]) for a in angles]


def rests(c):
    """Every lean angle where the aircraft comes to rest: the righting arm changes from minus to plus."""
    return [a0 + (a1 - a0) * -g0 / (g1 - g0) for (a0, g0), (a1, g1) in zip(c, c[1:]) if g0 <= 0 < g1]


def rest(c): z = rests(c); return min(z, key=abs) if z else None
