"""AP-003, part 3: a first look at boom-and-tail flutter. It shows which way things move, and nothing more.

    source tools/setup/activate.sh && python analysis/AP-003_stability-and-loads/flutter.py

Model: one boom as a tapered beam fixed at the wing, half the tail at its end, Theodorsen's unsteady air forces
on the tailplane (up-and-down case) or fin (sideways and twisting case). The wing does not move, the controls are
locked and there is no propeller. Masses are estimates. Validation cases V-03 and V-04 are still open.
"""
import json, math, pathlib, sys, time
import numpy as np
from scipy.linalg import eigh
from scipy.special import hankel2
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(HERE))
from structure import boom_r, B_ROOT, B_TIP, E, NU, B, KT
RHO = 1.225


def air(k, b, a, slope):
    """Force (up) and nose-up moment on a strip of unit span from plunge h (down) and pitch, divided by pi rho b^2 w^2.
    a: rotation point aft of mid-chord in half-chords. slope: 3D lift slope over 2 pi. Theodorsen, NACA TR 496."""
    C = 1.0 if k < 1e-6 else hankel2(1, k) / (hankel2(1, k) + 1j * hankel2(0, k)); C *= slope
    k = max(k, 1e-6)
    Lh = 1 - 2j * C / k; La = b * (-a - 1j / k - 2 * C / k ** 2 - 2j * (.5 - a) * C / k) * 1.0
    # L = pi rho b^2 [h'' + U th' - b a th''] + 2 pi rho U b C [h' + U th + b(1/2 - a) th'], with d/dt = i w
    Lh = -(1) + 2j * C / k; La = b * a + 1j * b / k + 2 * b * C / k ** 2 + 2j * b * (.5 - a) * C / k
    Mh = -b * a + b * (a + .5) * 2j * C / k
    Ma = b * b * (-(1j / k) * (.5 - a) + (1 / 8 + a * a) + (a + .5) * (2 * C / k ** 2 + 2j * (.5 - a) * C / k))
    return np.array([[-Lh, -La], [Mh, Ma]])      # rows: generalised force on h (down), on pitch (nose up)


def pk(M, K, T, area, b, a, slope, U, modes=3, damp=0.0):
    """p-k method. T maps the unknowns to (h, pitch) of the lifting surface. Returns (frequency Hz, damping g) per mode."""
    w2, V = eigh(M, K); order = np.argsort(-w2)[:max(modes, 6)]; V = V[:, order]; Mr, Kr = V.T @ M @ V, V.T @ K @ V * (1 + 1j * damp); Tr = T @ V; n = len(order); out = []
    for m in range(modes):
        w = math.sqrt(Kr[m, m].real / Mr[m, m])
        for _ in range(80):
            k = max(w * b / U, 1e-4); A = math.pi * RHO * b * b * (area / (2 * b)) * (U * k / b) ** 2 * air(k, b, a, slope); Q = Tr.T @ A @ Tr
            # M p^2 + K = Q, with the aerodynamic term held at frequency k
            p = np.sqrt(np.linalg.eigvals(np.linalg.solve(Mr, Q - Kr)).astype(complex)); p = np.where(p.imag < 0, -p, p)
            p = p[np.argsort(abs(p.imag))]; new = p[min(m, n - 1)]
            if abs(new.imag - w) < 1e-6 * max(w, 1): break
            w = .5 * w + .5 * new.imag
        out.append((new.imag / 2 / math.pi, 2 * new.real / max(abs(new.imag), 1e-6)))
    return out


def flutter_speed(f, speeds):
    """First speed where any mode's damping turns positive."""
    last = None
    for U in speeds:
        g = max(x[1] for x in f(U))
        if g > 1e-4 and last is not None: return U if last[1] >= 0 else last[0] + (U - last[0]) * (-last[1]) / (g - last[1])
        last = (U, g)
    return None


def benchmark():
    """Two-degree typical section with the parameters of the Hodges and Pierce textbook example. The expected
    answer, 2.17, is recalled and not reopened."""
    a, e, mu, r2, s = -.2, -.1, 20., .24, .4; b = 1.; m = mu * math.pi * RHO; w = 50.
    M = m * np.array([[1, b * (e - a)], [b * (e - a), r2]]); K = m * np.array([[(s * w) ** 2, 0], [0, r2 * w * w]])
    return flutter_speed(lambda U: pk(M, K, np.eye(2), 2 * b, b, a, 1.0, U, 2), np.arange(20, 200, .5)) / (b * w)


def boom(skin, tail_mass, arm, inertia, lateral, n=14):
    """Beam model fixed at the wing. Unknowns: sideways or down movement, slope, and twist when lateral."""
    d = 3 if lateral else 2; N = d * (n + 1); M, K = np.zeros((N, N)), np.zeros((N, N)); x = np.linspace(B_ROOT, B_TIP, n + 1)
    for i in range(n):
        l = x[i + 1] - x[i]; r = float(boom_r((x[i] + x[i + 1]) / 2)); I = math.pi * r ** 3 * skin; mu = 2800 * 1.25 * 2 * math.pi * r * skin + 3    # frames 25%, pipes and cables 3 kg/m
        kb = E * I / l ** 3 * np.array([[12, 6*l, -12, 6*l], [6*l, 4*l*l, -6*l, 2*l*l], [-12, -6*l, 12, -6*l], [6*l, 2*l*l, -6*l, 4*l*l]])
        mb = mu * l / 420 * np.array([[156, 22*l, 54, -13*l], [22*l, 4*l*l, 13*l, -3*l*l], [54, 13*l, 156, -22*l], [-13*l, -3*l*l, -22*l, 4*l*l]])
        ix = [d*i, d*i+1, d*(i+1), d*(i+1)+1]; K[np.ix_(ix, ix)] += kb; M[np.ix_(ix, ix)] += mb
        if lateral:
            ix = [d*i+2, d*(i+1)+2]; K[np.ix_(ix, ix)] += E / 2 / (1 + NU) * 2 * I / l * np.array([[1, -1], [-1, 1]]); M[np.ix_(ix, ix)] += mu * r * r * l / 6 * np.array([[2, 1], [1, 2]])
    t = N - d; M[t, t] += tail_mass; M[t, t+1] += tail_mass * arm; M[t+1, t] += tail_mass * arm; M[t+1, t+1] += inertia
    return M[d:, d:], K[d:, d:], N - d


def main():
    t0 = time.time(); res = {"typical_section_flutter_speed": round(benchmark(), 3), "textbook_value_recalled": 2.17, "cases": {}}
    speeds = np.arange(40, 420, 4) * KT
    # Half the tail: 14.7 m2 of tailplane and 12.6 m2 of fin at 13 kg/m2, plus 40 kg of actuators and balance: estimates.
    m_tail = (14.7 + 12.6) / 2 * 13 + 20
    for skin in (.0012, .0016, .0024, .0032):
        for arm in (.15, .30, .45):
            # Up and down: movement is positive down, slope positive nose-up means the tail end moves down going aft.
            M, K, n = boom(skin, m_tail, arm, m_tail * (arm ** 2 + .35 ** 2), False); T = np.zeros((2, n)); T[0, n-2] = 1; T[1, n-1] = 1
            f = lambda U: pk(M, K, T, 14.7 / 2, 1.31 / 2, -.5, .80, U, 2, .02); freq = np.sqrt(eigh(K, M, eigvals_only=True)[:2]) / 2 / math.pi
            # Sideways and twist: the fin's centre of area is about 1 m above the boom.
            zf = .045 * B; M2, K2, n2 = boom(skin, m_tail, arm, m_tail * (arm ** 2 + .35 ** 2), True); mf = 6.3 * 13; c = n2 - 1
            M2[c, c] += mf * zf ** 2 * 1.4 + 7.35 * 13 * 2.8 ** 2; M2[c, n2-3] += mf * zf; M2[n2-3, c] += mf * zf; T2 = np.zeros((2, n2)); T2[0, n2-3] = 1; T2[0, n2-1] = zf; T2[1, n2-2] = 1
            M2[c, n2-2] += mf * zf * arm; M2[n2-2, c] += mf * zf * arm
            f2 = lambda U: pk(M2, K2, T2, 6.3, .92, -.72, .48, U, 3, .02); fr2 = np.sqrt(eigh(K2, M2, eigvals_only=True)[:3]) / 2 / math.pi
            v1, v2 = flutter_speed(f, speeds), flutter_speed(f2, speeds); kt = lambda v: None if v is None else round(v / KT)
            res["cases"][f"{skin*1e3:.1f} mm skin, tail balance point {arm*100:.0f} cm behind the boom end"] = dict(up_down_Hz=[round(float(x), 1) for x in freq], up_down_flutter_kt=kt(v1),
                sideways_twist_Hz=[round(float(x), 1) for x in fr2], sideways_twist_flutter_kt=kt(v2))
        # Steady bending: the boom gives way under tail lift and takes some of the angle off.
        x = np.linspace(B_ROOT, B_TIP, 801); I = math.pi * boom_r(x) ** 3 * skin; th = float(np.trapezoid((x[-1] - x) / (E * I), x))
        for v in (130, 230): res.setdefault("tail_effect_left_pct", {})[f"{skin*1e3:.1f} mm, {v} kt"] = round(100 / (1 + .5 * RHO * (v * KT) ** 2 * 14.7 / 2 * 5.1 * th))
    res["seconds"] = round(time.time() - t0, 1); (HERE / "flutter.json").write_text(json.dumps(res, indent=2) + "\n"); print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
