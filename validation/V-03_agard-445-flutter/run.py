"""V-03: flutter of the AGARD 445.6 wing with SDPM's air forces.

    source tools/setup/activate.sh && python validation/V-03_agard-445-flutter/run.py       # 30 s, 0.43 GB

Vibration shapes: a finite-element model of the same wing that comes with SDPM. Frequencies and mass: measured, NASA TM-100492.
The shapes are scaled here from the wing's mass, spread in proportion to its thickness, and not from any flutter result.
Structural damping: 0.02, the value the report recommends. The answer was already known, so this is a check, not a blind prediction.
"""
import csv, json, os, pathlib, re, sys, tempfile, time
import numpy as np
from scipy.interpolate import CubicSpline, RBFInterpolator
from scipy.optimize import linear_sum_assignment
HERE = pathlib.Path(__file__).resolve().parent
import sdpm; from sdpm.gmsh import MeshLoader
MODELS = pathlib.Path(sdpm.__file__).parent / "models"
if not MODELS.exists(): MODELS = pathlib.Path(os.environ["SEA_DUCK_TOOLS"]) / "src/sdpm/sdpm/models"
KREF, KS, SLUG, FT = [.001, .03, .07, .12, .18, .25, .35, .5, .8], np.geomspace(.03, .8, 400), 14.5939, .3048
pts = np.array([[float(v) for v in m] for m in re.findall(r"Point\(\d+\) = \{([-\d.e]+),\s*([-\d.e]+),\s*([-\d.e]+)", (MODELS / "agard445.geo").read_text())])
root, tip = pts[pts[:, 1] == pts[:, 1].min()], pts[pts[:, 1] == pts[:, 1].max()]
CR, CT, SPAN, XT = np.ptp(root[:, 0]), np.ptp(tip[:, 0]), tip[0, 1] - root[0, 1], tip[:, 0].min() - root[:, 0].min(); B = CR / 2
RAW = np.loadtxt(MODELS / "agard445_modes.csv", delimiter=",", skiprows=1); RAW = RAW[np.unique(RAW[:, :2], axis=0, return_index=True)[1]]
shape = RBFInterpolator(RAW[:, :2], RAW[:, 3:], smoothing=0)


def scale():
    """Generalised mass of each shape for 1 kg of wing, by adding up thickness x movement squared."""
    up = root[root[:, 2] >= 0]; up = up[np.argsort(up[:, 0])]; s = (np.arange(60) + .5) / 60; e = (np.arange(60) + .5) / 60; S, E = np.meshgrid(s, e)
    c = CR + (CT - CR) * E; t = np.interp(S, (up[:, 0] - root[:, 0].min()) / CR, up[:, 2]) * c; m = (t * c).ravel(); m /= m.sum()
    z = shape(np.c_[(root[:, 0].min() + XT * E + S * c).ravel(), (root[0, 1] + E * SPAN).ravel()])[:, 2::6]; return z.T @ (m[:, None] * z)


def forces(mach, nc=20, ns=10):
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d); log = os.dup(1); null = os.open(os.devnull, os.O_WRONLY); sys.stdout.flush(); os.dup2(null, 1)
        try:
            pathlib.Path("w.geo").write_text((MODELS / "agard445.geo").read_text()); msh = MeshLoader("w.geo").run({"nC": nc, "nS": ns, "pC": 1.1, "pS": 1.0}); p = sdpm.Problem(msh); p.setGeometry(.353, CR, 0., 0., 0., True); p.setFreestream(0., 0., mach); p.setUnsteady(4, KREF)
            w = sdpm.Body(msh, "wing"); w.addWake("te", CR, nc); w.initialize(4, len(KREF)); x = shape(np.array([[n.getCoords()[0], n.getCoords()[1]] for n in w.getNodes()]))
            for i in range(4): w.addMotion(); w.setFlexibleMotion(i, 1., x[:, 6*i:6*i+6])
            p.addBody(w); s = sdpm.Solver(p); s.update(); s.run(); Q = np.array([np.array(s.getGafMatrixRe(i)) + 1j * np.array(s.getGafMatrixIm(i)) for i in range(len(KREF))])
        finally: sys.stdout.flush(); os.dup2(log, 1); os.chdir(here)
    return Q


def flutter(Q, gm, w, rho, gs):
    """Lowest speed at which a vibration neither grows nor fades. gm: generalised mass; w: natural frequencies in radians a second."""
    q = CubicSpline(KREF, Q / np.sqrt(np.outer(gm, gm))); last, found = None, []
    for k in KS[::-1]:
        lam = np.linalg.eigvals(np.diag(1 / w ** 2) @ (np.eye(4) + rho * B * B / (2 * k * k) * q(k)))
        if last is not None:
            lam = lam[linear_sum_assignment(abs(last[1][:, None] - lam[None, :]) / abs(last[1][:, None]))[1]]
            for a, b in zip(last[1], lam):
                ga, gb = a.imag / a.real, b.imag / b.real
                if a.real > 0 and b.real > 0 and ga < gs <= gb: s = (gs - ga) / (gb - ga); kk = last[0] + s * (k - last[0]); om = (a.real + s * (b - a).real) ** -.5; found.append((om * B / kk, om))
        last = (k, lam)
    return min(found) if found else (np.nan, np.nan)


if __name__ == "__main__":
    t0 = time.time(); G = scale(); d = np.sqrt(np.diag(G)); print("shapes independent (should be near the identity):\n", np.round(G / np.outer(d, d), 3)); print("generalised mass of the supplied shapes with the measured panel mass:", np.round(np.diag(G) * .12764 * SLUG, 3)); out = []
    for r in csv.DictReader(open(HERE / "tests.csv")):
        f = {k: float(v) for k, v in r.items() if k != "model"}; gm = np.diag(G) * f["panel_mass_slug"] * SLUG; w = 2 * np.pi * np.array([f[f"f{i}_Hz"] for i in (1, 2, 3, 4)]); rho = f["density_slug_ft3"] * 515.378818; row = dict(model=r["model"], mach=f["mach"], measured_fps=f["measured_speed_fps"])
        Q = forces(f["mach"])
        for gs in (.02, 0.): v, om = flutter(Q, gm, w, rho, gs); row |= {f"speed_fps_damping_{gs}": round(v / FT, 1), f"speed_error_pct_damping_{gs}": round(100 * (v / FT / f["measured_speed_fps"] - 1), 1), f"frequency_error_pct_damping_{gs}": round(100 * (om / f["measured_flutter_rad_s"] - 1), 1)}
        out.append(row); print(row)
    Q = forces(.499, 30, 16); w = 2 * np.pi * np.array([9.6, 38.1, 50.7, 98.5]); v, _ = flutter(Q, np.diag(G) * .12764 * SLUG, w, .00083 * 515.378818, .02); print("Mach 0.499 with 2.4 times as many panels:", round(v / FT, 1))
    (HERE / "result.json").write_text(json.dumps(dict(rows=out, finer_mesh_mach_0499_fps=round(v / FT, 1), generalised_mass_check=np.round(np.diag(G) * .12764 * SLUG, 3).tolist(), seconds=round(time.time() - t0)), indent=1) + "\n")
