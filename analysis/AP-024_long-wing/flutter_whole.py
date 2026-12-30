"""AP-024 part 4: flutter screening of the whole aircraft: wing, strut, engines, booms, tail and tip floats, free in the air.

    source tools/setup/activate.sh
    python analysis/AP-024_long-wing/flutter_whole.py            6 min; writes results/flutter.json
    python analysis/AP-024_long-wing/flutter_whole.py --check    repeats V-04 runs with this model, 20 s

Flutter is a vibration that takes energy from the air and grows. Air forces and the flutter search are the ones tested in V-04 (Theodorsen's
strips, imported unchanged). New and NOT validated: joining wing, booms and tail into one frame of beams. One half of the aircraft is
modelled twice, once moving as a mirror image and once in the opposite sense. Left out: controls that move, propellers, a hull that bends.
"""
import csv, importlib.util, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; UP = HERE.parent; ROOT = UP.parent; sys.path[:0] = [str(HERE)]
import numpy as np
from scipy.linalg import eigh
import loads as L
spec = importlib.util.spec_from_file_location("v04", ROOT / "validation/V-04_weighted-wing-flutter/predict.py"); V4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(V4)
Z, A, KT = L.Z, L.A, L.KT; NEED, SAFE = 1.15 * L.VD, .85             # 25.629: 1.15 times dive speed. V-04: take 15% off every calculated speed
KS_V4, B_V4 = V4.KS, V4.B


class Frame:
    """Beams in space. Six movements per node: x aft, y right, z up, and turns about them. Everything tied rigidly to a node is moved to it."""
    def __init__(s): s.xyz, s.K, s.M, s.air = [], [], [], []
    def node(s, x, y, z): s.xyz.append((x, y, z)); return len(s.xyz) - 1
    @staticmethod
    def off(d): T = np.eye(6); x, y, z = d; T[:3, 3:] = [[0, z, -y], [-z, 0, x], [y, -x, 0]]; return T      # movement of a point at d from a node that turns
    def beam(s, i, j, EIn, EIt, GJ, EA, up, at=None):
        """EIn: bending toward "up", EIt: bending sideways. at: true end points if the beam is held off its nodes by rigid arms."""
        P, Q = (np.array(p, float) for p in (at or (s.xyz[i], s.xyz[j]))); e = Q - P; l = np.linalg.norm(e); e /= l; n = np.array(up, float); n -= n @ e * e; n /= np.linalg.norm(n); t = np.cross(e, n); k = np.zeros((12, 12))
        k[np.ix_([0, 6], [0, 6])] = EA / l * np.array([[1, -1], [-1, 1]]); k[np.ix_([3, 9], [3, 9])] = GJ / l * np.array([[1, -1], [-1, 1]]); b = lambda EI, g: EI / l ** 3 * np.array([[12, 6 * l * g, -12, 6 * l * g], [6 * l * g, 4 * l * l, -6 * l * g, 2 * l * l], [-12, -6 * l * g, 12, -6 * l * g], [6 * l * g, 2 * l * l, -6 * l * g, 4 * l * l]])
        k[np.ix_([1, 5, 7, 11], [1, 5, 7, 11])] = b(EIn, 1); k[np.ix_([2, 4, 8, 10], [2, 4, 8, 10])] = b(EIt, -1); R = np.zeros((12, 12)); r = np.array([e, n, t])
        for q in range(4): R[3 * q:3 * q + 3, 3 * q:3 * q + 3] = r
        T = np.zeros((12, 12)); T[:6, :6] = s.off(P - np.array(s.xyz[i])); T[6:, 6:] = s.off(Q - np.array(s.xyz[j])); s.K.append(((i, j), T.T @ R.T @ k @ R @ T))
    def spring(s, i, j, k): T = np.hstack([-s.off(np.array(s.xyz[j]) - np.array(s.xyz[i])), np.eye(6)]); s.K.append(((i, j), T.T @ np.diag(k) @ T))
    def bar(s, i, a, j, b, EA): a, b = np.array(a, float), np.array(b, float); e = b - a; l = np.linalg.norm(e); e /= l; g = np.concatenate([-e @ s.off(a - np.array(s.xyz[i]))[:3], e @ s.off(b - np.array(s.xyz[j]))[:3]]); s.K.append(((i, j), EA / l * np.outer(g, g)))
    def mass(s, i, m, at=None, r=(0, 0, 0)): T = s.off(np.array(at if at is not None else s.xyz[i], float) - np.array(s.xyz[i])); s.M.append((i, T.T @ np.diag([m, m, m, *(m * q * q for q in r)]) @ T, m, at if at is not None else s.xyz[i]))
    def strip(s, i, j, width, b, a, slope, fin=False): s.air.append((i, j, width, b, a, slope, fin))      # halfway between two nodes, on the line through them
    def solve(s, mirror, modes):
        n = 6 * len(s.xyz); K, M = np.zeros((n, n)), np.zeros((n, n)); ix = lambda *q: np.concatenate([np.arange(6 * i, 6 * i + 6) for i in q])
        for q, k in s.K: K[np.ix_(ix(*q), ix(*q))] += k
        for i, m, *_ in s.M: M[np.ix_(ix(i), ix(i))] += m
        fixed = [6 * i + d for i in s.centre for d in ((1, 3, 5) if mirror else (0, 2, 4))]; free = np.setdiff1d(np.arange(n), fixed); k, m = K[np.ix_(free, free)], M[np.ix_(free, free)]; far = 10.; z = len(free)      # turned round (largest 1/frequency squared first), because the stiff ties would drown the low frequencies
        mu, V = eigh(m, k + far * m, subset_by_index=[z - modes, z - 1]); mu, V = mu[::-1], V[:, ::-1] / np.sqrt(mu[::-1]); U = np.zeros((n, modes)); U[free] = V; return np.sqrt(np.maximum(1 / mu - far, (2 * math.pi * .05) ** 2)), U
    def forces(s, U, bref):
        """Air force on the modes over density and frequency squared, as V-04's neutral() wants it."""
        by = {}
        for i, j, width, b, a, slope, fin in s.air: d, r, g = (1, 5, -1) if fin else (2, 4, 1); by.setdefault((round(b, 4), a, slope), []).append(np.array([-(U[6 * i + d] + U[6 * j + d]) / 2, g * (U[6 * i + r] + U[6 * j + r]) / 2]) * math.sqrt(width))
        G = {k: np.einsum("sam,sbn->abmn", np.array(v), np.array(v)) for k, v in by.items()}
        def F(k): return sum(math.pi * b * b * np.einsum("ab,abmn->mn", V4.air(max(k * b / bref, 1e-6), b, a, slope), g) for (b, a, slope), g in G.items())
        return F


def all_neutral(w, F, rho, bref, ks, damp=.01, above=0.):
    """V-04's neutral(), which returns only the lowest speed. This one can skip speeds below "above", where an aircraft free in the air shows harmless slow wandering."""
    n = len(w); Kinv = np.diag(1 / w ** 2); last = None; found = []
    for k in ks[::-1]:
        lam = np.linalg.eigvals(Kinv @ (np.eye(n) + rho * F(k)))
        if last is not None:
            lam = lam[V4.linear_sum_assignment(abs(np.log(last[1][:, None] + 0j) - np.log(lam[None, :] + 0j)))[1]]
            for a, b in zip(last[1], lam):
                if a.real > 0 and b.real > 0:
                    ga, gb = a.imag / a.real, b.imag / b.real
                    if ga < damp <= gb:
                        s = (damp - ga) / (gb - ga); kk = last[0] + s * (k - last[0]); om = (a.real + s * (b - a).real) ** -.5; v = om * bref / kk
                        if v > above: found.append((v, om / 2 / math.pi, kk))
        last = (k, lam)
    return min(found) if found else (None, None, None)


def aircraft(name, fuel_kg, mat="carbon 2026", wing=1.0, booms=1.0, twist=1.0, strut=1.0, tail=1.0, pct=28., hull_kg=None, strut_on=True, piece=.8, cache={}):
    """wing, booms, twist, strut and tail multiply those stiffnesses. fuel_kg is all the fuel aboard."""
    key = (name, mat, strut_on)
    if key not in cache:
        s, a, info = L.setup(name)
        if not strut_on: a = {k: v for k, v in a.items() if not k.startswith("strut")}
        r = L.size(a, mat) if strut_on else L.wing({**a, "cases": [dict(c) for c in a["cases"]]}, Z.MAT[mat]); X0, X1 = s.wx + .8 * s.root - .3, s.tx + .25 * s.tc; rad = lambda x: float(np.interp(x, [X0, X0 + .3, (X0 + X1) / 2, X1], [.48 * s.L, .47 * s.L, .33 * s.L, .16 * s.L])); T = info["tail_load_kN"] * 500
        bm = Z.boom((X0, X1), rad, T, T * s.q["fins_m2"] / s.q["tail_m2"], 1.03 * s.L, Z.MAT[mat], tail_kg=1.05 * s.q["groups_kg"]["tail"] / 2, inertia_n=L.WATER["step_g"] + 2); cache[key] = (s, a, r, L.stiffness(r, a, mat), bm, (X0, X1, rad))
    s, a, r, (ys, EI, GJ), bm, (X0, X1, rad) = cache[key]; g = s.q["groups_kg"]; up = 1.05; m = Z.MAT[mat]; E = m["E"]; Gs = E / 2.6 if mat == "metal" else .37 * E; f = Frame(); axis = .38      # the box runs from 15 to 62% of the chord
    ch = lambda y: float(s.chord(y)); xe = lambda y: s.wx + (axis - .25) * ch(y); ze = lambda y: s.wz + float(s.dz(y)); marks = sorted({0., a["y_side"], s.by, s.strut_y, s.float_y, s.b / 2}); Y = [0.]
    for p, q in zip(marks, marks[1:]): c = max(1, round((q - p) / piece)); Y += [p + (q - p) * i / c for i in range(1, c + 1)]
    W = [f.node(xe(y), y, ze(y)) for y in Y]; at = lambda y: W[int(np.argmin(abs(np.array(Y) - y)))]; total = 1.05 * g["wing"]; c2 = np.trapezoid([ch(y) ** 2 for y in Y], Y); lo, hi = a["fuel_y"]; hi = s.tank(max(fuel_kg, 1))["out_to_y"]; slope = s.b ** 2 / s.area; slope /= slope + 2
    for i, j in zip(range(len(Y)), range(1, len(Y))):
        y, l = (Y[i] + Y[j]) / 2, Y[j] - Y[i]; c = ch(y); w = .47 * c; ei = float(np.interp(y, ys, EI)) * wing; gj = float(np.interp(y, ys, GJ)) * wing * twist; area = ei / wing / E * 4 / (.87 * .15 * c) ** 2; f.beam(W[i], W[j], ei, E * area * w * w / 12 * wing, gj, E * area, (0, 0, 1))
        for q in (i, j):                                             # half of this piece at each end: wing own weight at 42% of the chord, fuel at 38%
            f.mass(W[q], total / 2 * c * c * l / c2 / 2, (s.wx + .17 * ch(Y[q]), Y[q], ze(Y[q])), (0, .25 * c, .25 * c)); wet = max(0, min(Y[j], hi) - max(Y[i], lo))
            if wet and fuel_kg: f.mass(W[q], fuel_kg / 2 * wet / (hi - lo) / 2, (s.wx + .13 * ch(Y[q]), Y[q], ze(Y[q])), (0, .13 * c, .13 * c))
        if y > a["y_side"]: f.strip(W[i], W[j], l, c / 2, 2 * axis - 1, slope)
    e, eng = at(s.by), s.engine                                      # engine, propeller and housing move with the wing at the boom
    for n, x, r_ in (("engines", s.px + .15 + eng["l"] / 2, (.25, .7, .7)), ("propellers", s.px, (.9, .6, .6)), ("propulsion_systems", s.px + .15 + .75 * eng["l"], (.3, .6, .6)), ("nacelles", s.px + .5 * (s.wx + .8 * s.root - s.px), (.5, 1.1, 1.1)), ("fuel_system", s.wx, (0, .4, .4))): f.mass(e, up * g[n] / 2, (x, s.by, s.pz if n != "fuel_system" else s.wz), r_)
    f.mass(at(s.float_y), up * g["floats"] / 2, (s.wx + .2, s.float_y, s.float_z + 1.), (.8, 1.2, 1.))
    n = 10; X = np.linspace(X0, X1, n + 1); zb = lambda x: s.ez + .15 * s.L * (x - X0) / (X1 - X0); N = [e] + [f.node(x, s.by, zb(x)) for x in X[1:]]; tw, wb = np.linspace(*bm["t_mm"], n) * 1e-3, up * g["booms"] / 2 / sum(rad((p + q) / 2) for p, q in zip(X, X[1:]))
    for i in range(n):
        x = (X[i] + X[i + 1]) / 2; I = math.pi * rad(x) ** 3 * tw[i]; f.beam(N[i], N[i + 1], E * I * booms, E * I * booms, Gs * 2 * I / 1.5 * booms, E * 2 * math.pi * rad(x) * tw[i], (0, 0, 1), ((X[i], s.by, zb(X[i])), (X[i + 1], s.by, zb(X[i + 1]))))
        for q in (0, 1): f.mass(N[i + q], wb * rad(x) / 2, (X[i + q], s.by, zb(X[i + q])), (rad(x), rad(x) * .7, rad(x) * .7))
    end = N[-1]; tm, st, sf = up * g["tail"] / 2, s.q["tail_m2"], s.q["fins_m2"]; skin = .0012 if mat == "metal" else .0016; ea = .35
    def surface(pts, chord, area, kg, tc, sl, fin):                  # pts outward from the boom end, est: box 45% of the chord with a plain skin
        last = end; qx = np.array(f.xyz[end])
        for p, q in zip(pts, pts[1:]):
            c = (chord(p) + chord(q)) / 2; h, w = .8 * tc * c, .45 * c; new = f.node(*q); EIs = E * w * skin * h * h / 2 * tail; f.beam(last, new, EIs, EIs * 30, 4 * (w * h) ** 2 * Gs / (2 * (w + h) / skin) * tail, E * 2 * w * skin, (0, 1, 0) if fin else (0, 0, 1), (tuple(p), tuple(q))); l = float(np.linalg.norm(np.array(q) - np.array(p)))
            for o, z in ((last, p), (new, q)): f.mass(o, kg * l * c / area / 2, (z[0] + .08 * c, z[1], z[2]), (0, 0, .25 * c) if fin else (0, .25 * c, .25 * c))
            f.strip(last, new, l, c / 2, 2 * ea - 1, sl, fin); last = new
        return last
    tc = lambda p: s.tc * (1.05 if abs(p[1]) <= s.by else 1.05 - .25 * (abs(p[1]) - s.by) / (s.th - s.by)); tx = s.tx + (ea - .25) * s.tc; line = lambda y0, y1, k: [(tx, y, s.tz) for y in np.linspace(y0, y1, k)]; ts = 2 * s.th; asp = ts ** 2 / st
    mid = surface(line(s.by, 0, 5), tc, st / 2, tm * st / (st + sf), .11, asp / (asp + 2), False); surface(line(s.by, s.th, 4), tc, st / 2, tm * st / (st + sf), .11, asp / (asp + 2), False)
    fz, fx, fc = zip(*s.fins); fin = lambda z: (float(np.interp(z, fz, fx)) + ea * float(np.interp(z, fz, fc)), s.by, z); cf = lambda p: float(np.interp(p[2], fz, fc)); z0 = zb(X1)
    surface([fin(z) for z in np.linspace(z0, fz[-1], 6)], cf, sf / 2, tm * sf / (st + sf), .11, .48, True); surface([fin(z) for z in np.linspace(z0, fz[0], 3)], cf, sf / 2, tm * sf / (st + sf), .11, .48, True)      # 0.48: AP-003
    foot, head = (s.wx + .15 * s.root, a["y_side"], s.floor + .08), (s.wx + .15 * s.root, s.strut_y, ze(s.strut_y) - .1)
    if strut_on: f.mass(at(s.strut_y), r["parts"]["struts"][0] / 4, head)      # half of the strut moves with the wing, half with the hull
    have = sum(q[2] for q in f.M); xs = sum(q[2] * q[3][0] for q in f.M); kg = (hull_kg or (17000 if fuel_kg > 0 else L.setup(name)[2]["weight_with_empty_tanks_kg"])); hull = kg / 2 - have; xc = s.le + pct / 100 * s.mac; xh = (kg / 2 * xc - xs) / hull; H = f.node(xh, 0, 1.9); f.mass(H, hull, None, (1.0, 3.7, 3.7))      # est: turning radii of the loaded hull, m
    f.spring(H, at(a["y_side"]), [1e10, 1e10, 1e10, 0, 1e10, 1e10])                                     # the wing rests on the hull sides, and bends straight through between them
    if strut_on: As = r["parts"]["struts"][0] / 1.35 / 2 / m["rho"] / r["strut_len"]; f.bar(H, foot, at(s.strut_y), head, E * As * strut)
    f.centre = [H, W[0], mid]; f.weight, f.hull_x, f.boom_kg, f.bref = kg, xh, 2 * bm["kg"], s.mac / 2; return f


NAMES = ("mirror", "opposite")
def run(name, fuel, heights=(0, 3000, 6000), damp=.01, modes=22, **kw):
    f = aircraft(name, fuel, **kw); out = {}; ks = np.geomspace(.015, 12, 420)
    for mirror in (True, False):
        w, U = f.solve(mirror, modes); F = f.forces(U, f.bref); best = None; div = None
        for h in heights:
            rho = 1.225 * ((288.15 - .0065 * h) / 288.15) ** 4.2559; q = all_neutral(w, F, rho, f.bref, ks, damp, 60 * KT * math.sqrt(1.225 / rho)); k = 1e-4; flex = w > 2 * math.pi * .3; Q0 = (F(k) * 2 * k * k / f.bref ** 2).real[np.ix_(flex, flex)]; d = V4.divergence(w[flex], Q0, rho)
            if q[0]: v = q[0] * math.sqrt(rho / 1.225) / KT; best = min(best, (v, q[1], h)) if best else (v, q[1], h)
            if d: d *= math.sqrt(rho / 1.225) / KT; div = min(div, d) if div else d
        out[NAMES[0 if mirror else 1]] = dict(still_air_Hz=[round(float(x) / 2 / math.pi, 2) for x in w if x > 2 * math.pi * .3][:8], flutter_kt=best and round(best[0]), at_Hz=best and round(best[1], 1), at_height_m=best and best[2], steady_twist_off_kt=div and round(div))
    return out


def worst(r): v = [q["flutter_kt"] for q in r.values() if q["flutter_kt"]] + [q["steady_twist_off_kt"] for q in r.values() if q["steady_twist_off_kt"]]; return min(v) if v else None
def short_line(r): return {k: (v["flutter_kt"], v["at_Hz"], v["steady_twist_off_kt"]) for k, v in r.items()}


def check():
    """V-04's wing built from this file's beams and strips, against V-04's own strip answers. Then AP-003's boom."""
    P = V4; old = {r["run"]: r for r in csv.DictReader(l for l in open(ROOT / "validation/V-04_weighted-wing-flutter/prediction.csv") if not l.startswith("#"))}; rows = []
    for r in P.RUNS[::8]:
        f = Frame(); n = 48; l = P.L / n; st = round(float(r["station_in"] or 0) * P.IN, 6); Y = [0.]; [Y.append(v) for v in sorted({round(float(v), 6) for v in np.linspace(0, P.L, n + 1)} | {st}) if v - Y[-1] > 1e-3 or v == st and v]; W = [f.node(0, y, 0) for y in Y]; m, i0 = P.MASS / P.L, P.INERTIA / P.L
        for i in range(len(Y) - 1):
            d = Y[i + 1] - Y[i]; f.beam(W[i], W[i + 1], P.EI, P.EI * 1e2, P.GJ, 1e6, (0, 0, 1)); f.strip(W[i], W[i + 1], d, B_V4, P.A_TH, P.SPAN_FACTOR)
            for q in (i, i + 1): f.mass(W[q], m * d / 2, (P.E_CG, Y[q], 0), (0, math.sqrt(max(0, i0 / m - P.E_CG ** 2)), 0))
        if r["weight"] != "None": q, e, i = P.WEIGHTS[r["weight"]]; mw = q * P.MASS; x = e * B_V4; T = np.zeros((6, 6)); T[2, 2], T[4, 4], T[2, 4], T[4, 2] = mw, i * P.INERTIA, -mw * x, -mw * x; f.M.append((W[Y.index(st)], T, mw, (x, st, 0)))
        f.centre = []; f.K.append(((W[0],), np.eye(6) * 1e8)); w, U = f.solve(True, 6); v = all_neutral(w, f.forces(U, B_V4), float(r["density_slug_ft3"]) * P.SLUG, B_V4, KS_V4)[0]; a = old[r["run"]]["strip_flutter_fps"]; rows.append((r["run"], r["weight"], a, None if v is None else round(v / .3048)))
    return rows


def main():
    rows = check(); print("run, weight, V-04 strips ft/s, this model ft/s:", rows)
    if "--check" in sys.argv: return
    out = dict(status="estimate, not approved for any use", required_kt=round(NEED, 1), calculated_speed_must_reach_kt=round(NEED / SAFE), check_against_V04_fps=rows, base={}, stiffness={}, trials={}); F = {"full": 4342, "empty": 0}
    for n in ("long", "short"):
        for mat in ("carbon 2026", "metal"):
            for t, kg in F.items(): r = run(n, kg, mat=mat); out["base"][f"{n}, {mat}, tanks {t}"] = r; print(n, mat, t, json.dumps(r), flush=True)
    grid = [(f"whole aircraft {k:g} times as stiff", dict(wing=k, booms=k, strut=k, tail=k)) for k in (.35, .5, .7, 1.4)] + [("wing half as stiff", dict(wing=.5)), ("wing half as stiff in twist only", dict(twist=.5)), ("wing 80% as stiff in twist only", dict(twist=.8)), ("wing 90% as stiff in twist only", dict(twist=.9)), ("booms half as stiff", dict(booms=.5)), ("booms twice as stiff", dict(booms=2.)), ("strut a quarter as stiff", dict(strut=.25)), ("tail half as stiff", dict(tail=.5)), ("no strut", dict(strut_on=False)), ("balance point at 22%", dict(pct=22.)), ("balance point at 34%", dict(pct=34.)), ("no damping", dict(damp=0.)), ("no damping, whole aircraft 1.4 times as stiff", dict(damp=0., wing=1.4, booms=1.4, strut=1.4, tail=1.4)), ("damping 0.03", dict(damp=.03)), ("more shapes counted, 34", dict(modes=34)), ("wing cut into 0.4 m pieces", dict(piece=.4))]
    for k, kw in grid:
        out["stiffness"][k] = q = {n: {t: worst(run(n, kg, heights=(0, 6000), **kw)) for t, kg in F.items()} for n in ("long", "short")}; print(k, q, flush=True)
    (HERE / "results/flutter.json").write_text(json.dumps(out, indent=1, default=float) + "\n")


if __name__ == "__main__": main()
