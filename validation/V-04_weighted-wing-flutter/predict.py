"""V-04: predict 96 flutter tests of one wing carrying weights in different places (NACA TN 1594).

    source tools/setup/activate.sh && python validation/V-04_weighted-wing-flutter/predict.py           print
    ... predict.py --save      write the dated prediction (refuses to overwrite)

Flutter is a vibration that takes energy from the air and grows. Two methods share one structural model:
  strip   Theodorsen's air forces on each slice of wing: the function used in analysis/AP-003 for our booms
  sdpm    air forces from the panel program SDPM, which knows that the wing has a tip
Structure: a beam that bends and twists, held at the root, with the weight fixed rigidly to it.
It reads inputs/ only. No measured flutter speed or flutter frequency is in those files.
"""
import argparse, contextlib, csv, json, math, os, pathlib, sys, tempfile, time
from datetime import datetime
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh
from scipy.optimize import linear_sum_assignment
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / "analysis/AP-003_stability-and-loads"))
from flutter import air                                            # the same function that AP-003 uses for the booms
IN, LB, LBF, SLUG = .0254, .45359237, 4.4482216, 515.378818
W = {r["item"]: r["value"] for r in csv.DictReader(open(HERE / "inputs/wing.csv"))}; num = lambda k: float(W[k])
CHORD, L = num("chord") * IN, num("length") * IN; B = CHORD / 2; MASS = num("weight") * LB
EI, GJ = (num(k) * LBF * IN ** 2 for k in ("bending stiffness EI", "twisting stiffness GJ"))
INERTIA = num("moment of inertia about elastic axis (whole wing)") * LBF * IN
AX = num("elastic axis behind leading edge") / 100; A_TH = 2 * AX - 1; E_CG = (num("centre of gravity behind leading edge") / 100 - AX) * CHORD
WEIGHTS = {r["weight"]: [float(v) for v in list(r.values())[1:]] for r in csv.DictReader(open(HERE / "inputs/weights.csv"))}
RUNS = list(csv.DictReader(open(HERE / "inputs/runs.csv")))
GS = .01                                                           # structural damping: a typical guess, not given in the source
SPAN_FACTOR = 12 / 14                                              # lift slope of a wing of aspect ratio 12 (6, mirrored by the wall), over a flat slice's
N_EL, N_MODES = 48, 6
KREF = [.001, .02, .05, .1, .15, .2, .3, .45, .7, 1.0, 1.5]
KS = np.geomspace(.02, 1.5, 260)


def structure(weight, station):
    """Mass and stiffness. Unknowns per node: movement (down), slope, nose-up twist about the elastic axis."""
    n = N_EL; N = 3 * (n + 1); M, K = np.zeros((N, N)), np.zeros((N, N)); l = L / n; m, i0 = MASS / L, INERTIA / L
    bend = np.array([[12, 6*l, -12, 6*l], [6*l, 4*l*l, -6*l, 2*l*l], [-12, -6*l, 12, -6*l], [6*l, 2*l*l, -6*l, 4*l*l]]) * EI / l ** 3
    mass = np.array([[156, 22*l, 54, -13*l], [22*l, 4*l*l, 13*l, -3*l*l], [54, 13*l, 156, -22*l], [-13*l, -3*l*l, -22*l, 4*l*l]]) * m * l / 420
    mix = np.array([[21, 9], [3*l, 2*l], [9, 21], [-2*l, -3*l]]) * m * E_CG * l / 60
    for e in range(n):
        b, t = [3*e, 3*e+1, 3*e+3, 3*e+4], [3*e+2, 3*e+5]
        K[np.ix_(b, b)] += bend; M[np.ix_(b, b)] += mass; K[np.ix_(t, t)] += GJ / l * np.array([[1, -1], [-1, 1]]); M[np.ix_(t, t)] += i0 * l / 6 * np.array([[2, 1], [1, 2]])
        M[np.ix_(b, t)] += mix; M[np.ix_(t, b)] += mix.T
    if weight != "None":
        r, e, i = WEIGHTS[weight]; mw = r * MASS; T = np.zeros((2, N)); y = station * IN; el = min(int(y / l), n - 1); s = y / l - el
        T[0, 3*el:3*el+5:3] = 1 - 3*s*s + 2*s**3, 3*s*s - 2*s**3; T[0, 3*el+1:3*el+5:3] = l * (s - 2*s*s + s**3), l * (s**3 - s*s); T[1, 3*el+2:3*el+6:3] = 1 - s, s
        M += T.T @ np.array([[mw, mw * e * B], [mw * e * B, i * INERTIA]]) @ T
    w2, V = eigh(K[3:, 3:], M[3:, 3:]); V = np.vstack([np.zeros((3, V.shape[1])), V]); return np.sqrt(w2), V


def strip_forces(V, slope):
    """Air force on the modes, divided by frequency squared and air density, at every k in KS. Two-point rule along each element."""
    n = N_EL; l = L / n; H, T = [], []
    for s in (.5 - .5 / math.sqrt(3), .5 + .5 / math.sqrt(3)):
        i = 3 * np.arange(n); H.append((1 - 3*s*s + 2*s**3) * V[i] + l * (s - 2*s*s + s**3) * V[i+1] + (3*s*s - 2*s**3) * V[i+3] + l * (s**3 - s*s) * V[i+4]); T.append((1 - s) * V[i+2] + s * V[i+5])
    H, T = np.vstack(H), np.vstack(T); P = np.stack([H, T]); G = np.einsum("aim,bin->abmn", P, P) * l / 2
    return lambda k: math.pi * B * B * np.einsum("ab,abmn->mn", air(k, B, A_TH, slope), G)


def basis(y, nb=6):
    """Shapes on which SDPM is run: a plain cantilever's bending and twisting shapes, and the bending slope is not needed."""
    x = y / L; r = [1.8751041, 4.6940911, 7.8547574, 10.9955407, 14.1371684, 17.2787595][:nb]
    s = [(math.cosh(q) + math.cos(q)) / (math.sinh(q) + math.sin(q)) for q in r]
    return [(np.cosh(q*x) - np.cos(q*x) - c * (np.sinh(q*x) - np.sin(q*x))) / 2 for q, c in zip(r, s)], [np.sin((j + .5) * np.pi * x) for j in range(nb)]


def sdpm_forces(nc=20, ns=16, mach=0.0, nb=6):
    """Generalised air forces (q = down movement or nose-up twist) from SDPM at KREF, on the shapes in basis()."""
    import sdpm; from sdpm.gmsh import MeshLoader
    t = (1 - np.cos(np.linspace(0, np.pi, 41))) / 2; yt = .5 * (.2969 * np.sqrt(t) - .126 * t - .3516 * t**2 + .2843 * t**3 - .1036 * t**4)
    up = [(a, b) for a, b in zip(t[::-1], yt[::-1])]; loop = up + [(a, -b) for a, b in zip(t[1:-1], yt[1:-1])]; P = len(loop); geo = []
    for j, y in enumerate((0, L)): geo += [f"Point({j*P+i+1}) = {{{a*CHORD:.8f},{y:.8f},{b*CHORD:.8f}}};" for i, (a, b) in enumerate(loop)]
    for j in (0, 1): geo += [f"Spline({2*j+1}) = {{{j*P+1}:{j*P+41}}};", f"Spline({2*j+2}) = {{{j*P+41}:{j*P+P},{j*P+1}}};"]
    geo += [f"Line(61) = {{1,{P+1}}};", f"Line(62) = {{41,{P+41}}};", "Line Loop(11) = {1,62,-3,-61};", "Line Loop(12) = {2,61,-4,-62};", "Surface(11) = {-11};", "Surface(12) = {-12};",
            f"Transfinite Line{{1,3}} = {nc+1} Using Bump 0.2;", f"Transfinite Line{{2,4}} = {nc+1} Using Bump 0.2;", f"Transfinite Line{{61,62}} = {ns+1};", "Transfinite Surface{11,12};", "Recombine Surface{11,12};",
            'Physical Line("te") = {61};', 'Physical Surface("wing") = {11,12};']
    here = os.getcwd(); n = 2 * nb
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d); log = os.dup(1); null = os.open(os.devnull, os.O_WRONLY); sys.stdout.flush(); os.dup2(null, 1)
        try:
            pathlib.Path("w.geo").write_text("\n".join(geo) + "\n"); msh = MeshLoader("w.geo").run({}); pbl = sdpm.Problem(msh)
            pbl.setGeometry(L * CHORD, CHORD, 0., 0., 0., True); pbl.setFreestream(0., 0., mach); pbl.setUnsteady(n, KREF)
            wing = sdpm.Body(msh, "wing"); wing.addWake("te", CHORD, nc); wing.initialize(n, len(KREF)); xy = np.array([list(p.getCoords())[:2] if hasattr(p.getCoords(), "__iter__") else [p.getCoords()[0], p.getCoords()[1]] for p in wing.getNodes()])
            hb, tb = basis(xy[:, 1], nb)
            for i in range(n):
                f = np.zeros((len(xy), 6)); f[:, 2] = hb[i] if i < nb else tb[i - nb] * (xy[:, 0] - AX * CHORD); f[:, 4] = 0 if i < nb else -tb[i - nb]     # SDPM turns about y the other way
                wing.addMotion(); wing.setFlexibleMotion(i, 1., f)
            pbl.addBody(wing); sol = sdpm.Solver(pbl); sol.update(); sol.run()
            Q = np.array([np.array(sol.getGafMatrixRe(i)) + 1j * np.array(sol.getGafMatrixIm(i)) for i in range(len(KREF))])
        finally: sys.stdout.flush(); os.dup2(log, 1); os.chdir(here)
    return Q


def neutral(w, F, rho, gs=GS):
    """Lowest speed at which a vibration neither grows nor fades. F(k): air force over (density x frequency squared)."""
    n = len(w); Kinv = np.diag(1 / w ** 2); last = None; found = []
    for k in KS[::-1]:                                             # from high k (slow air) to low k (fast air)
        lam = np.linalg.eigvals(Kinv @ (np.eye(n) + rho * F(k)))
        if last is not None:
            lam = lam[linear_sum_assignment(abs(np.log(last[1][:, None] + 0j) - np.log(lam[None, :] + 0j)))[1]]
            for a, b in zip(last[1], lam):
                if a.real > 0 and b.real > 0:
                    ga, gb = a.imag / a.real, b.imag / b.real
                    if ga < gs <= gb: s = (gs - ga) / (gb - ga); kk = last[0] + s * (k - last[0]); om = (a.real + s * (b - a).real) ** -.5; found.append((om * B / kk, om / 2 / math.pi, kk))
        last = (k, lam)
    return min(found) if found else (None, None, None)


def divergence(w, Q0, rho):
    """Speed at which steady air twists the wing off without any vibration. Q0: steady air force over dynamic pressure."""
    e = np.linalg.eigvals(np.diag(1 / w ** 2) @ Q0); e = e[(abs(e.imag) < 1e-6 * abs(e)) & (e.real > 0)].real; return math.sqrt(2 / rho / e.max()) if len(e) else None


def predict(Qb, runs=RUNS, gs=GS, slopes=(("strip", SPAN_FACTOR), ("strip, endless wing", 1.0))):
    out, y = {}, np.linspace(0, L, N_EL + 1); hb, tb = basis(y); spl = CubicSpline(KREF, Qb)
    for r in runs:
        w, V = structure(r["weight"], float(r["station_in"] or 0)); w, V = w[:N_MODES], V[:, :N_MODES]; rho = float(r["density_slug_ft3"]) * SLUG
        C = np.vstack([np.linalg.lstsq(np.array(hb).T, V[0::3], rcond=None)[0], np.linalg.lstsq(np.array(tb).T, V[2::3], rcond=None)[0]])
        row = dict(freqs=[float(x) / 2 / math.pi for x in w])
        for name, slope in slopes:
            F = strip_forces(V, slope); row[name] = neutral(w, F, rho, gs) + (divergence(w, (F(1e-4) * 2 * 1e-8 / B ** 2).real, rho),)
        row["sdpm"] = neutral(w, lambda k: C.T @ spl(k) @ C * B * B / (2 * k * k), rho, gs) + (divergence(w, (C.T @ Qb[0] @ C).real, rho),); out[r["run"]] = row
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--save", action="store_true"); a = ap.parse_args(); t0 = time.time()
    store = HERE / "sdpm_forces.npy"                                 # delete this file to run SDPM again (15 s)
    if not store.exists(): np.save(store, sdpm_forces())
    Q = np.load(store); res = predict(Q); low, high = predict(Q, gs=.0), predict(Q, gs=.03); fps = lambda v: "" if v is None else f"{v/.3048:.0f}"
    head = "run,strip_flutter_fps,strip_flutter_Hz,strip_divergence_fps,endless_flutter_fps,endless_flutter_Hz,endless_divergence_fps,sdpm_flutter_fps,sdpm_flutter_Hz,sdpm_divergence_fps,sdpm_fps_no_damping,sdpm_fps_damping_0.03,mode1_Hz,mode2_Hz,mode3_Hz,mode4_Hz"
    rows = []
    for n, r in res.items():
        q = [n]
        for m in ("strip", "strip, endless wing", "sdpm"): v, f, k, d = r[m]; q += [fps(v), "" if f is None else f"{f:.1f}", fps(d)]
        rows.append(q + [fps(low[n]["sdpm"][0]), fps(high[n]["sdpm"][0])] + [f"{x:.2f}" for x in r["freqs"][:4]])
    print(head); [print(",".join(q)) for q in rows]; print(f"{time.time()-t0:.0f} s")
    if not a.save: return
    f = HERE / "prediction.csv"
    if f.exists(): sys.exit("prediction.csv already exists. A saved prediction is never overwritten.")
    now = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    f.write_text(f"# saved {now}, V-04 predict.py, strip theory and SDPM, structural damping {GS}\n{head}\n" + "\n".join(",".join(q) for q in rows) + "\n"); print("saved", now)


if __name__ == "__main__":
    main()
