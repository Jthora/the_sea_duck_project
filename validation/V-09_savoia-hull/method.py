"""Predicts one flying-boat hull from another hull's tank test, corrected by floating sums and planing formulas.

Known hull: Sikorsky S-40, NACA TN 512 (validation/V-01_s40-hull/tn512_table2.csv). Nothing here reads a sealed file.
Everything is scaled by hull width b. Load coefficient = load / (water weight x b^3). Speed coefficient = speed / sqrt(g b).
"keel trim" is the angle of the front keel to the water. The two hulls measure trim from different lines, so we match the keels.
Forces act on the step. The lever is the nose-up moment about the keel at the step, divided by load x width.
"""
import csv, math, pathlib, sys, warnings
import numpy as np
from scipy.optimize import brentq, minimize
warnings.filterwarnings("ignore")
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "validation/V-01_s40-hull"), str(ROOT / "models/reference/s40")]
from run import predict as savitsky          # OpenPlaning at a set trim and load
from s40_table import T as S40_TABLE
IN, FT, LB, G = .0254, .3048, 4.44822, 9.80665
RHO = 63.5 * .45359 / FT ** 3
NU = 1.055e-5 * FT ** 2                      # est: NACA's tank water in 1952 (TN 2876). T01 gives no temperature
NU_S40 = 1.4e-5 * FT ** 2                    # TN 512, Table II heading


class Hull:
    """Stations as (x aft of the bow, [(half width, height down)...]) in metres, deck first and keel last."""
    def __init__(s, name, b, step_x, keel_z, forebody, deadrise, keel_angle, centre, sections):
        s.name, s.b, s.step_x, s.keel_z, s.forebody, s.deadrise, s.keel_angle = name, b, step_x, keel_z, forebody, deadrise, keel_angle
        s.centre = centre                    # moment centre from the keel at the step: forward, up (hull drawing axes)
        s.w3 = RHO * G * b ** 3
        z0 = min(p[0][1] for _, p in sections); z1 = max(p[-1][1] for _, p in sections)
        s.z = np.linspace(z0, z1, 241); s.x = np.array([x for x, _ in sections]); s.half = []
        for _, p in sections:                # half width at each height; hollow bottoms are handled by top and bottom edges
            y = np.zeros_like(s.z)
            for (ya, za), (yb, zb) in zip(p, p[1:]):
                lo, hi = sorted((za, zb)); m = (s.z >= lo) & (s.z <= hi)
                if hi > lo: y[m] = np.maximum(y[m], ya + (yb - ya) * (s.z[m] - za) / (zb - za))
            s.half.append(y)
        s.half = np.array(s.half)

    def centre_at(s, trim):
        """Moment centre from the step keel, forward and up, in water axes. trim is the drawing's own trim, degrees."""
        a = math.radians(trim); x, z = s.centre
        return x * math.cos(a) - z * math.sin(a), x * math.sin(a) + z * math.cos(a)

    def floating_lever(s, trim, load_coef):
        """Still-water lever about the step keel, in widths."""
        a = math.radians(trim); X, Z = np.meshgrid(s.step_x - s.x, s.keel_z - s.z, indexing="ij")
        fwd, up = X * math.cos(a) - Z * math.sin(a), X * math.sin(a) + Z * math.cos(a); dz = s.z[1] - s.z[0]
        def vol(d):
            wet = np.clip((d - up) / dz + .5, 0, 1) * s.half * 2 * dz
            area, mom = wet.sum(1), (wet * fwd).sum(1)
            return np.trapezoid(area, s.x), np.trapezoid(mom, s.x)
        want = load_coef * s.b ** 3
        d = brentq(lambda q: vol(q)[0] - want, up.min(), up.max()); return vol(d)[1] / want / s.b


def s40():
    rows = []
    for r in S40_TABLE:
        st, x, k, cz, tz, oz, cy, ty, oy, dy, R = r
        if x is None or st == "FP": continue
        cy = cy if cy is not None else 5.75; dy = dy if dy is not None else cy
        rows.append((x * IN, [(dy * IN, 0), (cy * IN, cz * IN)] + ([(ty * IN, tz * IN)] if ty else []) + [(0, k * IN)]))
    for i in range(1, len(rows)):            # np.trapezoid needs rising x at the steps
        if rows[i][0] <= rows[i - 1][0]: rows[i] = (rows[i - 1][0] + 1e-5, rows[i][1])
    return Hull("S-40", 17.86 * IN, 50.42 * IN, 13 * IN, 50.42 * IN, 22, 0, (4.25 * IN, 14.56 * IN), rows)


S0 = np.log([1, 1, .6, 1, .1]) + np.vstack([np.zeros(5), .7 * np.eye(5)])      # where the search for settings starts


class Smooth:
    """Gaussian-process smoother with a straight-line trend. Settings come from the S-40 readings alone (highest likelihood)."""
    def __init__(s, X, y, theta=None):
        s.mu, s.sd = X.mean(0), X.std(0); s.X = (X - s.mu) / s.sd; s.m, s.k = y.mean(), y.std(); s.y = (y - s.m) / s.k
        s.t = theta if theta is not None else minimize(s.nll, S0[0], method="Nelder-Mead", options=dict(initial_simplex=S0, maxiter=500, xatol=.02, fatol=.05)).x
        K = s.kern(s.X, s.X) + np.eye(len(y)) * math.exp(2 * s.t[4]); s.L = np.linalg.cholesky(K); s.a = np.linalg.solve(K, s.y)
    def kern(s, A, B, t=None):
        t = s.t if t is None else t; L = np.exp(t[:3])
        d = (((A[:, None] - B[None]) / L) ** 2).sum(2); return math.exp(2 * t[3]) * np.exp(-d / 2) + 9 * (1 + A @ B.T)
    def nll(s, t):
        try: L = np.linalg.cholesky(s.kern(s.X, s.X, t) + np.eye(len(s.y)) * (math.exp(2 * t[4]) + 1e-8))
        except np.linalg.LinAlgError: return 1e9
        v = np.linalg.solve(L, s.y); return .5 * v @ v + np.log(np.diag(L)).sum()
    def __call__(s, X):
        q = (np.atleast_2d(X) - s.mu) / s.sd; k = s.kern(q, s.X); v = np.linalg.solve(s.L, k.T)
        return k @ s.a * s.k + s.m, s.k * np.sqrt(np.maximum(np.diag(s.kern(q, q)) - (v ** 2).sum(0), 0))


def tank_rows():
    h = s40(); out = []
    for r in csv.DictReader(open(ROOT / "validation/V-01_s40-hull/tn512_table2.csv")):
        t, w, v, R, M = (float(r[k]) for k in ("trim_deg", "load_lb", "speed_fps", "resistance_lb", "moment_lbft"))
        fx, fz = h.centre_at(t); L = w * LB
        lever = (M * LB * FT + fx * L + fz * R * LB) / (L * h.b)
        out.append((t, L / h.w3, v * FT / math.sqrt(G * h.b), R / w, lever, int(r["moment_on_stop"])))
    return np.array(out)


feat = lambda t, c, v: np.column_stack([np.atleast_1d(t), np.log(np.atleast_1d(c)), np.log(np.atleast_1d(v))])


class Tank:
    """Measured S-40 drag/load and lever, smoothed over keel trim, load and speed."""
    def __init__(s, rows=None, theta=None):
        d = tank_rows() if rows is None else rows; ok = d[:, 5] == 0; th = theta or (None, None)
        s.drag = Smooth(feat(d[:, 0], d[:, 1], d[:, 2]), np.log(d[:, 3]), th[0])
        s.lever = Smooth(feat(d[ok, 0], d[ok, 1], d[ok, 2]), d[ok, 4], th[1]); s.vmin = .85
    def __call__(s, trim, cd, cv):
        c = max(cv, s.vmin); f = feat(trim, cd, c); r, e = s.drag(f); l, le = s.lever(f)
        return math.exp(r[0]) * (min(1, cv / s.vmin)) ** 2, e[0], l[0], le[0]


def formula(b, deadrise, trim, cd, cv, nu, forebody):
    """Planing formulas: drag/load, lever about the step keel, and whether the formula's own limits hold."""
    v = cv * math.sqrt(G * b); w = cd * RHO * G * b ** 3
    p = savitsky(trim, w / LB, v / FT, b, deadrise, 0, 0, RHO, nu)
    if p is None or not np.isfinite(p["R"]): return None
    air = .5 * 1.225 * v ** 2 * .19 * 70 / 49 * FT ** 2           # V-01 adds the S-40 model's air drag; take it out
    return (p["R"] - air) / w, p["M"] / (w * b), p["keel"] <= forebody and p["lam"] <= 4 and cv >= 1.5


def transfer(tank, old, new, trim, load, speed):
    """Drag (N), moment (N m) and spread for the new hull. trim is measured as in the new hull's own test."""
    b = new.b; cd, cv = load / new.w3, speed / math.sqrt(G * b); keel = trim + new.keel_angle
    r, er, lever, el = tank(keel, cd, cv); base = r
    slow = min(1, max(0, 2 - cv)); notes = []
    if slow > 0:                              # floating sums, at the speed where the hull still floats
        lever += slow * (new.floating_lever(trim, cd) - old.floating_lever(keel - old.keel_angle, min(cd, .95)))
    if slow < 1:                              # difference between the two bottoms, from the planing formulas
        n, o = formula(b, new.deadrise, keel, cd, cv, NU, new.forebody), formula(old.b, old.deadrise, keel, cd, cv, NU_S40, old.forebody)
        if n and o and n[2] and o[2]:
            r = max(r + (1 - slow) * (n[0] - o[0]), math.tan(math.radians(max(keel, 0)))*.9); lever += (1 - slow) * (n[1] - o[1]); notes.append("formula")
    fx, fz = new.centre_at(trim); R = r * load
    out = keel > 9.5 or cd > .6 or keel < 2 or cv > 8.1 or cv < .8
    return dict(R=R, M=load * b * lever - fx * load - fz * R, plain=base * load, spread=math.hypot(.30 if out else .18, er), outside=out)
