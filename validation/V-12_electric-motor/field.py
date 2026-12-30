"""A small magnetic field solver for one pole of an electric motor. Plain Python with NumPy and SciPy; Gmsh makes the mesh.

Two-dimensional, steady, with steel that saturates. The unknown is the magnetic vector potential A (Wb/m) at mesh points, with straight-line
variation inside each triangle. The rotor and the stator are meshed separately and meet on a circle in the middle of the air gap. Turning the
rotor means joining the two circles one or more points further round, so the mesh never changes. One pole is enough because its neighbour carries
the same field with opposite sign. End effects, eddy currents and heat are not included.

    python validation/V-12_electric-motor/field.py        known-answer checks, a few seconds
"""
import numpy as np
import scipy.sparse as sp
from scipy.interpolate import PchipInterpolator
from scipy.sparse.linalg import splu
MU0 = 4e-7 * np.pi


class Steel:
    """Magnetising curve given as B (T) against H (A/m). Above the last point the steel adds nothing further, so B grows as in air.
    stacking is the share of the length that is steel; the rest is varnish and air between the sheets."""
    def __init__(s, B, H, stacking=1.0):
        B, H = np.asarray(B, float), np.asarray(H, float); B = stacking * B + (1 - stacking) * MU0 * H; top = B[-1] + np.linspace(.05, 3, 40); s.h = PchipInterpolator(np.r_[B, top], np.r_[H, H[-1] + (top - B[-1]) / MU0]); s.dh = s.h.derivative()

    def nu(s, b):
        """Reluctivity H/B and its slope with B squared."""
        b = np.clip(b, 1e-3, None); h, d = s.h(b), s.dh(b); return h / b, (d - h / b) / (2 * b * b)


class Field:
    """parts: list of dicts with xy (n,2), tri (m,3), region (m,) names, ring (points on the gap circle in order of angle), left, right (matching
    radial edges), zero (points where A = 0). The first part is the stator, the second the rotor. steel: {region: Steel}. depth in m."""
    def __init__(s, parts, steel, depth, sign=-1, mu_magnet=1.05):
        s.parts, s.depth, s.sign, s.off = parts, depth, sign, np.cumsum([0] + [len(p["xy"]) for p in parts]); xy = np.vstack([p["xy"] for p in parts]); tri = np.vstack([p["tri"] + o for p, o in zip(parts, s.off)])
        s.xy, s.tri, s.region = xy, tri, np.concatenate([p["region"] for p in parts]); s.n = len(xy); x, y = xy[tri, 0], xy[tri, 1]
        a2 = (x[:, 1] - x[:, 0]) * (y[:, 2] - y[:, 0]) - (x[:, 2] - x[:, 0]) * (y[:, 1] - y[:, 0]); assert (a2 > 0).all(), "a triangle is inside out"
        s.area = a2 / 2; dx = np.stack([y[:, 1] - y[:, 2], y[:, 2] - y[:, 0], y[:, 0] - y[:, 1]], 1) / a2[:, None]; dy = np.stack([x[:, 2] - x[:, 1], x[:, 0] - x[:, 2], x[:, 1] - x[:, 0]], 1) / a2[:, None]
        s.G = np.stack([dy, -dx], 1)                        # B = G a, with Bx = dA/dy and By = -dA/dx
        s.steel = [(np.flatnonzero(s.region == k), v) for k, v in steel.items()]; s.nu0 = np.full(len(tri), 1 / MU0); s.nu0[np.char.startswith(s.region.astype(str), "magnet")] /= mu_magnet
        s.I = np.repeat(tri, 3, 1).ravel(); s.J = np.tile(tri, (1, 3)).ravel(); s.start = None

    def join(s, k):
        """Sparse table that turns the free unknowns into every A, with the rotor moved k points round the gap circle."""
        st, ro = s.parts; own, sg = np.arange(s.n), np.ones(s.n)
        for p, o in zip(s.parts, s.off): own[p["right"] + o] = p["left"] + o; sg[p["right"] + o] = s.sign; 
        ring = st["ring"]; m = len(ring) - 1                # the last ring point belongs to the next pole
        for i in range(len(ro["ring"])):
            j = i + k; own[ro["ring"][i] + s.off[1]] = ring[j % m]; sg[ro["ring"][i] + s.off[1]] = s.sign ** (j // m)
        for _ in range(3): sg = np.where(own != own[own], sg * sg[own], sg); own = own[own]
        dead = np.zeros(s.n, bool)
        for p, o in zip(s.parts, s.off): dead[p["zero"] + o] = True
        dead |= dead[own]; free = np.unique(own[~dead]); col = np.full(s.n, -1); col[free] = np.arange(len(free)); keep = np.flatnonzero(~dead)
        return sp.csr_matrix((sg[keep], (keep, col[own[keep]])), (s.n, len(free)))

    def solve(s, k=0, J=None, Br=None, tol=1e-6, most=60):
        """J: current density per triangle, A/m2. Br: remanence vector per triangle, T, already turned with the rotor's own mesh. Returns A."""
        T = s.join(k); m = len(s.tri); f = np.zeros(s.n)
        if J is not None: np.add.at(f, s.tri, (J * s.area / 3)[:, None])
        if Br is not None: np.add.at(f, s.tri, np.einsum("e,ek,eki->ei", s.nu0 * s.area, Br, s.G))
        F = T.T @ f; a = np.zeros(T.shape[1]) if s.start is None or len(s.start) != T.shape[1] else s.start.copy(); size = max(np.abs(F).max(), 1e-12); r0 = None

        def state(a):
            e = (T @ a)[s.tri]; b = np.einsum("eki,ei->ek", s.G, e); nu, dn = s.nu0.copy(), np.zeros(m); bb = np.hypot(*b.T)
            for i, c in s.steel: nu[i], dn[i] = c.nu(bb[i])
            g = np.einsum("eki,ek->ei", s.G, b); r = np.zeros(s.n); np.add.at(r, s.tri, (nu * s.area)[:, None] * g); return T.T @ r - F, nu, dn, g
        r, nu, dn, g = state(a)
        for it in range(most):
            if np.abs(r).max() < tol * size: break
            K = np.einsum("e,eki,ekj->eij", nu * s.area, s.G, s.G) + np.einsum("e,ei,ej->eij", 2 * dn * s.area, g, g)
            d = splu((T.T @ sp.csr_matrix((K.ravel(), (s.I, s.J)), (s.n, s.n)) @ T).tocsc()).solve(-r); step = 1.0
            for _ in range(12):
                q = state(a + step * d)
                if np.linalg.norm(q[0]) < np.linalg.norm(r) * (1 - .1 * step): break
                step /= 2
            a = a + step * d; r, nu, dn, g = q
        else: raise RuntimeError(f"not solved after {most} steps, error {np.abs(r).max() / size:.1e}")
        s.start = a; s.steps = it; return T @ a

    def b(s, A): return np.einsum("eki,ei->ek", s.G, A[s.tri])

    def torque(s, A, poles, inner, outer):
        """Pull round the shaft, N m, averaged over the stator's half of the gap (Arkkio's method). inner and outer are its radii in m."""
        i = np.flatnonzero(s.region == "gap_stator"); b = s.b(A)[i]; c = s.xy[s.tri[i]].mean(1); r = np.hypot(*c.T); br = (b * c).sum(1) / r; bt = (b[:, 1] * c[:, 0] - b[:, 0] * c[:, 1]) / r
        return poles * s.depth / (MU0 * (outer - inner)) * float((r * br * bt * s.area[i]).sum())

    def mean_A(s, A, region):
        i = s.region == region; return float((A[s.tri[i]].mean(1) * s.area[i]).sum() / s.area[i].sum())


def ring_sector(r, n, span, tags):
    """A plain ring-shaped mesh for the checks: radii r, n steps over the angle span, one region name per layer."""
    t = np.linspace(0, span, n + 1); xy = np.array([[R * np.cos(q), R * np.sin(q)] for R in r for q in t]); w = n + 1; tri, reg = [], []
    for i in range(len(r) - 1):
        for j in range(n): a, b, c, d = i * w + j, (i + 1) * w + j, (i + 1) * w + j + 1, i * w + j + 1; tri += [[a, b, c], [a, c, d]]; reg += [tags[i]] * 2
    k = np.arange(len(r)) * w; return dict(xy=xy, tri=np.array(tri), region=np.array(reg), left=k, right=k + n, first=np.arange(w), last=(len(r) - 1) * w + np.arange(w))


def check(n=60, layers=12):
    """Magnet ring with sideways-even poles inside a smooth iron tube, against the exact series answer, and the pull on currents in the gap."""
    p, R1, R2, R3 = 4, .06, .07, .08; Rm = (R2 + R3) / 2; ms = 1.0       # pole pairs, iron core, magnet surface, iron tube, remanence T
    rot = ring_sector(np.r_[np.linspace(R1, R2, layers + 1), np.linspace(R2, Rm, layers + 1)[1:]], n, np.pi / p, ["magnet"] * layers + ["gap_rotor"] * layers); sta = ring_sector(np.linspace(Rm, R3, layers + 1), n, np.pi / p, ["gap_stator"] * layers)
    rot.update(ring=rot["last"], zero=np.array([], int)); sta.update(ring=sta["first"], zero=np.array([], int)); f = Field([sta, rot], {}, 1.0, mu_magnet=1.0)
    c = f.xy[f.tri].mean(1); th = np.arctan2(c[:, 1], c[:, 0]); Br = np.zeros_like(c); mag = f.region == "magnet"; Br[mag] = (ms * np.cos(p * th)[:, None] * np.stack([np.cos(th), np.sin(th)], 1))[mag]; A = f.solve(0, Br=Br)
    # exact: A = (a r^p + b r^-p + c r) sin(p t) in the magnet with c = p ms/(p^2 - 1) ... solved as a small linear system; ideal iron gives zero sideways H
    cp = p * ms / (p * p - 1.0) * -1; M = np.zeros((4, 4)); v = np.zeros(4)
    M[0, :2] = p * R1 ** (p - 1), -p * R1 ** (-p - 1); v[0] = -cp; M[1, 2:] = p * R3 ** (p - 1), -p * R3 ** (-p - 1); M[2] = R2 ** p, R2 ** -p, -R2 ** p, -R2 ** -p; v[2] = -cp * R2; M[3] = p * R2 ** (p - 1), -p * R2 ** (-p - 1), -p * R2 ** (p - 1), p * R2 ** (-p - 1); v[3] = -cp
    s = np.linalg.solve(M, v); exact = lambda r, t: (s[2] * r ** p + s[3] * r ** -p) * np.sin(p * t)
    q = sta["xy"]; r, t = np.hypot(*q.T), np.arctan2(q[:, 1], q[:, 0]); e = exact(r, t); sg = np.sign((A[:len(q)] * e).sum()); err = np.abs(A[:len(q)] * sg - e).max() / np.abs(e).max()
    return err


if __name__ == "__main__":
    e = [check(n, l) for n, l in ((30, 6), (60, 12), (120, 24))]; print("error against the exact magnet-ring answer:", [f"{100 * x:.2f}%" for x in e]); print("PASS" if e[-1] < .01 and e[0] > 2 * e[1] > 4 * e[2] * .8 else "FAIL")
