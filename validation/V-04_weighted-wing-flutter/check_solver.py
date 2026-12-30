"""Check V-04's own flutter solver against PyPK on the same matrices, and against a finer model.

    source tools/setup/activate.sh && python validation/V-04_weighted-wing-flutter/check_solver.py     # about 25 s
"""
import contextlib, io, math, sys
import numpy as np
from scipy.interpolate import CubicSpline
import predict as p
from pypk import init_pypk
Q = np.load(p.HERE / "sdpm_forces.npy"); y = np.linspace(0, p.L, p.N_EL + 1); hb, tb = p.basis(y); FT = .3048
kk = np.r_[np.arange(.02, .5, .02), .6, .8, 1.0, 1.5]; Qk = CubicSpline(p.KREF, Q)(kk)
pick = [r for r in p.RUNS if r["run"] in ("1", "31", "34", "57", "81", "87", "92")]; own = p.predict(Q, pick, gs=0.); fine = p.predict(p.sdpm_forces(30, 28), pick, gs=0.)
print("run | own solver | PyPK | own solver with 2.6 times as many panels, ft/s, no structural damping")
for r in pick:
    w, V = p.structure(r["weight"], float(r["station_in"] or 0)); n = p.N_MODES; w, V = w[:n], V[:, :n]; rho = float(r["density_slug_ft3"]) * p.SLUG
    C = np.vstack([np.linalg.lstsq(np.array(b).T, V[i::3], rcond=None)[0] for i, b in ((0, hb), (2, tb))]); u = np.arange(100, 480, 2) * FT
    with contextlib.redirect_stdout(io.StringIO()):
        s = init_pypk(dict(name="v04", k_ref=kk, l_ref=p.B, mach=0., rho_inf=rho, u_idx=u, mu=1., f_ref=1 / (2 * math.pi * p.B), n_modes=n, rho_ks=1e6, method="nipk", fluid="unmatched", vrb=0))
        s.set_matrices(np.eye(n), np.diag(w ** 2), np.array([C.T @ q @ C for q in Qk]))
        try: s.compute(); s.find_flutter(); v = f"{s.f_speed / FT:.0f} (steps of 2)"
        except Exception as e: v = f"stopped: {e}"
    print(r["run"], "|", f"{own[r['run']]['sdpm'][0]/FT:.0f}", "|", v, "|", f"{fine[r['run']]['sdpm'][0]/FT:.0f}")
