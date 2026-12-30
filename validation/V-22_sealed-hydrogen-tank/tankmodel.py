"""How fast does the pressure rise in a closed liquid hydrogen tank whose liquid and gas lie in layers?

The tank is cut into thin level slices of liquid and of gas. Each slice has three unknown temperatures: the still middle, the thin warm
stream that climbs the wall, and the wall. The streams carry wall heat upwards until they meet fluid as warm as themselves, then spread out.
At the surface the hydrogen boils or condenses, so the surface sits at the boiling temperature for the pressure of that moment.
Pressure follows from the mass and temperature of the gas. All slices and the pressure are solved together at each time step (implicit).

Formulas, all from textbooks and none adjusted to hydrogen tank tests:
  heat from wall to fluid      Nu = 0.13 Ra^(1/3)                              McAdams, turbulent free convection on a wall
  flow in the climbing stream  Eckert and Jackson, NACA TR 1015 (1950)         turbulent free convection stream on a wall
  overturning of warm below cold  Nu = 0.14 Ra^(1/3)                           horizontal plate, turbulent
Fluid properties: properties.json (parahydrogen). SI units throughout. Needs numpy.
"""
import json, math, pathlib
import numpy as np
_d = json.load(open(pathlib.Path(__file__).resolve().parent / "properties.json"))
TS = np.array(_d["T"]); SAT = {k: np.array(v) for k, v in _d["sat"].items()}; TV = np.array(_d["TV"], float); PV = np.array(_d["PV"], float); GAS = {k: np.array(v) for k, v in _d["gas"].items()}
G = 9.81; CPT, CPW = [15, 20, 25, 30, 40, 60, 100, 300], [4., 8.9, 17.5, 31.5, 77.5, 214., 481., 902.]      # heat capacity of aluminium, K and J/kg/K (handbook values, recalled)
def sat(k, t): return np.interp(t, TS, SAT[k])
def tsat(p): return float(np.interp(math.log(p), np.log(SAT["p"]), TS))
def gas(k, t, p):
    t = np.atleast_1d(np.asarray(t, float)); i = np.clip(np.searchsorted(PV, p) - 1, 0, len(PV) - 2); f = (p - PV[i]) / (PV[i + 1] - PV[i]); tab = GAS[k]
    if k == "rho": a = np.interp(t, TV, tab[:, i] * TV / PV[i]); b = np.interp(t, TV, tab[:, i + 1] * TV / PV[i + 1]); return ((1 - f) * a + f * b) * p / t      # density/pressure*T varies slowly
    return (1 - f) * np.interp(t, TV, tab[:, i]) + f * np.interp(t, TV, tab[:, i + 1])


def ellipsoid(d=2.2, ratio=1.2, volume=4.89, n=4001):
    a = d / 2; c = a / ratio; s = (volume / (4 / 3 * math.pi * a * a * c)) ** (1 / 3); a *= s; c *= s
    th = np.linspace(0, math.pi, n); z = c - c * np.cos(th); r = a * np.sin(th); return dict(z=z, A=math.pi * r * r, width=2 * math.pi * r, arc=np.concatenate([[0], np.cumsum(np.hypot(np.diff(z), np.diff(r)))]))
def lying_pod(d=1.8, straight=4.45, n=4001):
    r = d / 2; th = np.linspace(0, math.pi, n); z = r - r * np.cos(th); s = r * np.sin(th); return dict(z=z, A=2 * s * straight + math.pi * s * s, width=2 * straight + 2 * math.pi * s, arc=r * th)


def _cum(shape):
    z, A = shape["z"], shape["A"]; V = np.concatenate([[0], np.cumsum((A[1:] + A[:-1]) / 2 * np.diff(z))]); w = shape["width"]; S = np.concatenate([[0], np.cumsum((w[1:] + w[:-1]) / 2 * np.diff(shape["arc"]))]); return V, S
def _grid(h, first, ratio, dmax):
    d = []; s = 0; x = first
    while s + x < h: d.append(x); s += x; x = min(x * ratio, dmax)
    if not d: return np.array([h])
    d = np.array(d); return d * h / d.sum()


class Tank:
    def __init__(s, shape, fill, p0, q, wall_kg_m2=8.0, wall_t=2.08e-3, wall_k=1.2, lid=None, first=1.5e-3, ratio=1.2, dmax=.05, liquid_t=None, heat=1., flow=1.):
        """fill = liquid share of volume. q = heat through the wall, W/m2 of inside surface (a number, or a function of height share 0..1).
        lid = (kg, share of height above which it is spread). wall_k = heat conductivity of the wall divided by its temperature, W/m/K2: 1.2 for
        aluminium alloy 2219, so 25 W/m/K near 20 K, held at 130 W/m/K at most (est, from similar alloys)."""
        z = shape["z"]; V, S = _cum(shape); s.V = V[-1]; s.S = S[-1]; zi = np.interp(fill * s.V, V, z); H = z[-1]
        dl = _grid(zi, first, ratio, dmax)[::-1]; dv = _grid(H - zi, first, ratio, dmax); s.nl, s.nv = len(dl), len(dv); s.n = n = s.nl + s.nv
        zf = np.concatenate([[0], np.cumsum(dl), zi + np.cumsum(dv)]); zf[-1] = H; s.zf = zf; s.zc = (zf[1:] + zf[:-1]) / 2; s.dz = np.diff(zf); s.Vj0 = np.diff(np.interp(zf, z, V)); s.Sj = np.diff(np.interp(zf, z, S))
        s.Af = np.interp(zf, z, shape["A"]); s.L = np.diff(np.interp(zf, z, shape["arc"])); s.w = s.Sj / s.L; s.sin = np.clip(s.dz / s.L, .05, 1); s.wf = np.interp(zf, z, shape["width"]); s.Ai = float(s.Af[s.nl]); s.zi = zi
        s.q = np.array([q(x / H) for x in s.zc]) if callable(q) else np.full(n, float(q)); s.heat, s.flow = heat, flow; s.kt = wall_k * wall_t; s.mw = wall_kg_m2 * s.Sj
        if lid: up = s.zc > lid[1] * H; s.mw = s.mw + np.where(up, lid[0] * s.Sj / s.Sj[up].sum(), 0)
        s.P = p0; t0 = tsat(p0); s.T = np.full(n, t0); s.liq = np.arange(n) < s.nl
        if liquid_t: s.T[:s.nl] = liquid_t
        s.B = s.T.copy(); s.W = s.T + .05; s.t = 0.; s.fd = np.zeros(n); s.Vg = s.Vj0[s.nl:].sum(); s.mg = float((gas("rho", s.T[s.nl:], p0) * s.Vj0[s.nl:]).sum())
        s.ml = float((sat("rho_l", s.T[:s.nl]) * s.Vj0[:s.nl]).sum()); s.m_old = None; s.rate = 0.; s.evap = 0.; s.stir = 0.; s.out = 0.

    def step(s, dt, vent=False, draw=0., mix_h=0., its=3, pump_w=0.):
        """vent=True holds the pressure. draw = kg/s of gas taken out. mix_h = extra heat path, W/m2/K, between surface and a stirred liquid."""
        n, nl = s.n, s.nl; T0, W0, P0 = s.T.copy(), s.W.copy(), s.P; T, B, W, P = T0.copy(), s.B.copy(), W0.copy(), P0; mg0 = s.mg; N = 3 * n + 1; ev = s.evap; liq = s.liq
        if not vent: P = P0 + s.rate * dt
        for it in range(its):
            tg = np.maximum(T[nl:], tsat(P)); rho = np.where(liq, 0, 1.); cp, k, mu, beta = (np.empty(n) for _ in range(4)); tl = T[:nl]
            rho[:nl] = sat("rho_l", tl); cp[:nl] = sat("cp_l", tl); k[:nl] = sat("k_l", tl); mu[:nl] = sat("mu_l", tl); beta[:nl] = sat("beta_l", tl)
            rho[nl:] = gas("rho", tg, P); cp[nl:] = gas("cp", tg, P); k[nl:] = gas("k", tg, P); mu[nl:] = gas("mu", tg, P); beta[nl:] = gas("beta", tg, P)
            nu = mu / rho; al = k / rho / cp; pr = nu / al; ga = (G * beta / nu / al)
            Vl = (s.ml / (rho[:nl] * s.Vj0[:nl]).sum()) * s.Vj0[:nl]; s.Vg = s.V - Vl.sum(); Vj = np.concatenate([Vl, s.Vj0[nl:] * s.Vg / s.Vj0[nl:].sum()]); m = rho * Vj
            dW = np.maximum(W - T, 1e-4); h = s.heat * .13 * k * (ga * s.sin * dW) ** (1 / 3)
            # climbing streams: width s.w, Eckert and Jackson: flow per metre = 0.1464 rho U delta, which grows as x^1.2
            c = s.flow * .1464 * rho * 1.185 * nu * .565 * pr ** (-8 / 15) * (1 + .494 * pr ** (2 / 3)) ** (-.4) * (G * beta * s.sin * dW / nu ** 2) ** .4      # flow per metre = c x^1.2
            Mo = np.zeros(n); Mi = np.zeros(n); Min = 0.
            for j in range(n):
                if j == nl: Min = 0.
                x = (Min / s.w[j] / c[j]) ** (1 / 1.2) if Min > 0 else 0.; Mi[j] = Min; Mo[j] = max(c[j] * (x + s.L[j]) ** 1.2 * s.w[j], Min); last = j == nl - 1 or j == n - 1
                f = 1. if last else min(1., max(0., (T[j + 1] - T[j]) / max(B[j] - T[j], 1e-6))); s.fd[j] = f if last else .5 * s.fd[j] + .5 * f; Min = Mo[j] * (1 - s.fd[j])
            up = Mo * (1 - s.fd)                                                                                        # stream flow through the top face of each slice
            F = np.zeros(n); F[nl:] = ev - np.cumsum(m[nl:] - s.m_old) / dt if s.m_old is not None else 0.               # net gas flow through the top face
            C = F - up                                                                                                  # middle flow through the top face, up is positive
            dzf = (s.dz[1:] + s.dz[:-1]) / 2; kf = (k[1:] + k[:-1]) / 2; inv = T[:-1] - T[1:]; gaf = (ga[1:] + ga[:-1]) / 2
            U = np.where(inv > 0, np.maximum(kf / dzf, .14 * kf * (gaf * np.maximum(inv, 0)) ** (1 / 3)), kf / dzf) + s.stir * np.where(np.arange(n - 1) < nl - 1, 1, 0); Uf = U * s.Af[1:-1]; Uf[nl - 1] = 0
            ts = tsat(P); dts = (tsat(P * 1.001) - ts) / (P * .001); hfg = float(sat("h_v", ts) - sat("h_l", ts)); ex = T[nl - 1] - ts
            Hl = s.Ai * (max(k[nl - 1] / (s.dz[nl - 1] / 2), .14 * k[nl - 1] * (ga[nl - 1] * max(ex, 0)) ** (1 / 3)) + mix_h); Hv = s.Ai * k[nl] / (s.dz[nl] / 2)
            A = np.zeros((N, N)); b = np.zeros(N); i = np.arange(n); iT, iB, iW, iP = i, n + i, 2 * n + i, 3 * n
            A[iT, iT] = m * cp / dt; b[iT] = m * cp / dt * T0                                                           # middle of each slice
            D = Mo * s.fd * cp; A[iT, iT] += D; A[iT, iB] -= D
            dn = np.maximum(-C[:-1], 0) * cp[:-1]; dn[nl - 1] = 0; A[i[:-1], i[:-1]] += dn; A[i[:-1], i[1:]] -= dn
            u = np.maximum(C[:-1], 0) * cp[1:]; u[nl - 1] = 0; A[i[1:], i[1:]] += u; A[i[1:], i[:-1]] -= u
            A[i[:-1], i[:-1]] += Uf; A[i[:-1], i[1:]] -= Uf; A[i[1:], i[1:]] += Uf; A[i[1:], i[:-1]] -= Uf
            bt = np.where(liq, 0, beta * T) * Vj / dt; A[iT, iP] -= bt; b[iT] -= bt * P0                                # gas warms when squeezed
            A[nl - 1, nl - 1] += Hl; A[nl - 1, iP] -= Hl * dts; b[nl - 1] += Hl * (ts - dts * P); A[nl, nl] += Hv; A[nl, iP] -= Hv * dts; b[nl] += Hv * (ts - dts * P)
            if ev > 0: A[nl, nl] += ev * cp[nl]; A[nl, iP] -= ev * cp[nl] * dts; b[nl] += ev * cp[nl] * (ts - dts * P)    # new gas arrives at the boiling temperature
            if pump_w: b[:nl] += pump_w * m[:nl] / m[:nl].sum()
            E = Mo - Mi; hs = h * s.Sj                                                                                  # climbing stream
            A[iB, iB] = Mo * cp; A[iB, iT] -= E * cp + 0; A[iB, iW] -= hs; A[iB, iT] += hs; Bi = Mi * cp; A[iB[1:], iB[:-1]] -= Bi[1:]; A[iB[nl], iB[nl - 1]] = 0
            cw = s.mw * np.interp(W, CPT, CPW)
            A[iW, iW] = cw / dt + hs; A[iW, iT] -= hs; b[iW] = cw / dt * W0 + s.q * s.Sj; Lw = (s.L[1:] + s.L[:-1]) / 2; K = s.kt * np.minimum((W[1:] + W[:-1]) / 2, 108) * s.wf[1:-1] / Lw
            A[iW[:-1], iW[:-1]] += K; A[iW[:-1], iW[1:]] -= K; A[iW[1:], iW[1:]] += K; A[iW[1:], iW[:-1]] -= K
            if vent: A[iP, iP] = 1; b[iP] = P0
            else:                                                                                                      # gas mass = old mass + boiled - drawn
                rP = rho[nl:] / P * 1.03; rT = -rho[nl:] * beta[nl:]; g = 1e3
                A[iP, iT[nl:]] = rT * Vj[nl:] * g; A[iP, iP] = (rP * Vj[nl:]).sum() * g; b[iP] = g * (mg0 - draw * dt - (Vj[nl:] * (rho[nl:] - rP * P - rT * T[nl:])).sum())
                e = g * dt / hfg; A[iP, nl] -= e * Hv; A[iP, nl - 1] -= e * Hl; A[iP, iP] += e * (Hv + Hl) * dts; b[iP] -= e * (Hv + Hl) * (ts - dts * P)
            X = np.linalg.solve(A, b); T, B, W, P = X[iT], X[iB], X[iW], float(X[iP]); ts = tsat(P); ev = float((Hv * (T[nl] - ts) + Hl * (T[nl - 1] - ts)) / hfg)
        s.rate = (P - P0) / dt; s.T, s.B, s.W, s.P, s.evap = T, B, W, P, ev; s.t += dt; s.ml -= ev * dt; rho = gas("rho", np.maximum(T[nl:], ts), P); s.m_old = rho * Vj[nl:]; mg = float(s.m_old.sum())
        if vent: s.out = mg0 + ev * dt - mg; s.mg = mg
        else: s.out = draw * dt; s.mg = mg0 + ev * dt - draw * dt
        s.Tm = float((T[:nl] * m[:nl]).sum() / m[:nl].sum()); return s

    def energy(s):
        """Inside energy of all hydrogen and heat held by the wall, J: used to check that no heat is lost by the sums."""
        nl = s.nl; tl = s.T[:nl]; r = sat("rho_l", tl); v = s.ml / (r * s.Vj0[:nl]).sum() * s.Vj0[:nl]; vg = s.Vj0[nl:] * (s.V - v.sum()) / s.Vj0[nl:].sum(); tg = np.maximum(s.T[nl:], tsat(s.P))
        x = np.arange(14, 301.); wall = np.interp(s.W, x, np.cumsum(np.interp(x, CPT, CPW)))
        return float((r * v * sat("u_l", tl)).sum() + (gas("rho", tg, s.P) * vg * gas("u", tg, s.P)).sum() + (s.mw * wall).sum())


def mixed_rate(V, fill0, p0, Q, p1, p2):
    """Average pressure rise rate, Pa/s, from p1 to p2 when everything stays at one temperature. Closed at p0 with liquid share fill0."""
    t = tsat(p0); m = V * (fill0 * sat("rho_l", t) + (1 - fill0) * sat("rho_v", t))
    def u(p): t = tsat(p); vl, vv = 1 / sat("rho_l", t), 1 / sat("rho_v", t); x = (V / m - vl) / (vv - vl); return m * ((1 - x) * sat("u_l", t) + x * sat("u_v", t))
    return (p2 - p1) / ((u(p2) - u(p1)) / Q)
