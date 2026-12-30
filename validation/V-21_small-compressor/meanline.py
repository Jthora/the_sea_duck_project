"""V-21: efficiency and pressure ratio of a centrifugal compressor stage, along one average path (a "meanline" sum).

Standard Python. Loss formulas are the set collected by Oh, Yoon and Chung (1997, Proc. IMechE Part A 211, 331-338), typed from memory of the open
literature: incidence (Conrad), blade loading and recirculation (Coppage, Oh), wall friction (Coppage, constant 5.6, as in NASA's Galvas program), tip gap (Jansen), mixing (Johnston and Dean),
disc friction (Daily and Nece), leakage (Aungier). Slip: Wiesner. Vaneless space: friction marched outwards, Cf = 0.010 (1.8e5/Re)^0.2 (Japikse).
Vaned diffuser: pressure recovery = EFFECT x the ideal value for its area ratio. All angles from radial or axial, degrees. SI units.
"""
import math
R, EFFECT = 287.05, .80                         # EFFECT: share of the ideal pressure recovery that a good vaned channel reaches, est from channel tests
BLOCK = .10                                     # share of the impeller exit filled by slow air
def cp(t): return 1003.0 + 33. * max(0, (t - 288) / 250) ** 1.5      # J/kg/K: 1003 at 288 K, 1036 at 538 K (air tables)
def mu(t): return 1.458e-6 * t ** 1.5 / (t + 110.4)
def static(t0, p0, c): t = t0 - c * c / 2 / cp(t0); return t, p0 * (t / t0) ** (cp(t0) / R)


def solve_cm(m, area, t0, p0, cu):
    """Subsonic through-flow speed that carries m."""
    c = 50.
    for _ in range(200): t, p = static(t0, p0, math.hypot(c, cu)); c = .7 * c + .3 * min(m * R * t / p / area, .98 * math.sqrt(1.4 * R * t))
    return c


def vaneless(g, r_a, r_b, b, m, t0, p0, cu, n=60):
    dr = (r_b - r_a) / n; r = r_a
    for _ in range(n):
        cm = solve_cm(m, 2 * math.pi * r * b, t0, p0, cu); c = math.hypot(cm, cu); t, p = static(t0, p0, c); rho = p / R / t
        cf = .010 * (1.8e5 / (rho * c * b / mu(t))) ** .2; p0 -= rho * cf * c ** 3 / (b * cm) * dr; cu = (r * cu - cf * r * c * cu / (b * cm) * dr) / (r + dr); r += dr
    cm = solve_cm(m, 2 * math.pi * r * b, t0, p0, cu); return p0, cu, cm


def stage(g, gap=None, m=None, rpm=None, vaned=True, effect=EFFECT, cl_model="jansen"):
    """g: geometry dictionary, metres. gap: axial tip gap at impeller exit, m. Returns efficiency (total to total) and pressure ratio."""
    m = m or g["m"]; rpm = rpm or g["rpm"]; gap = g["gap"] if gap is None else gap; om = rpm * math.pi / 30; r1t, r1h, r2, b2, Z = g["r1t"], g["r1h"], g["r2"], g["b2"], g["Z"]; t01, p01 = 288.15, 101325.
    U2 = om * r2; r1m = math.sqrt((r1t ** 2 + r1h ** 2) / 2); A1 = math.pi * (r1t ** 2 - r1h ** 2) * g.get("block1", .96); c1 = solve_cm(m, A1, t01, p01, 0.); t1, p1 = static(t01, p01, c1); rho1 = p1 / R / t1
    c1t = c1 * g.get("tip_speedup", 1.1); u1t, u1h = om * r1t, om * r1h; w1t, w1h = math.hypot(u1t, c1t), math.hypot(u1h, c1); w1 = math.hypot(om * r1m, c1)
    beta = math.radians(g["back"]); slip = 1 - math.sqrt(math.cos(beta)) / Z ** .7; width = b2 + gap; area2 = (2 * math.pi * r2 - Z * g["t2"] / math.cos(beta)) * width * (1 - BLOCK)
    cm2 = .25 * U2; loss = dict.fromkeys("incidence loading friction gap mixing".split(), 0.); ext = dict.fromkeys("disc recirculation leakage".split(), 0.)
    for _ in range(200):
        cu2 = slip * U2 - cm2 * math.tan(beta); euler = U2 * cu2; t02 = t01 + (euler + sum(ext.values())) / cp(t01); T = t01 + (euler - sum(loss.values())) / cp((t01 + t02) / 2); cpm = cp((t01 + t02) / 2); t02 = t01 + (euler + sum(ext.values())) / cpm; p02 = p01 * (T / t01) ** (cpm / R)
        cm2 = .8 * cm2 + .2 * solve_cm(m, area2, t02, p02, cu2); c2 = math.hypot(cm2, cu2); t2, p2 = static(t02, p02, c2); rho2 = p2 / R / t2; w2 = math.hypot(cm2, U2 - cu2); alpha2 = math.atan2(cu2, cm2)
        loss["incidence"] = .6 * (w1 * math.sin(math.atan2(om * r1m, c1) - math.radians(g["beta1"]))) ** 2 / 2
        Df = 1 - w2 / w1t + .75 * euler / U2 ** 2 / (w1t / w2 * (Z / math.pi * (1 - r1t / r2) + 2 * r1t / r2)); loss["loading"] = .05 * Df ** 2 * U2 ** 2
        b1t, b1h = math.atan2(u1t, c1t), math.atan2(u1h, c1); L = math.pi / 8 * (2 * r2 - (r1t + r1h) - width + 2 * g["Lz"]) * 2 / ((math.cos(b1t) + math.cos(b1h)) / 2 + math.cos(beta))
        # hydraulic diameter: mean of inlet and outlet passages
        def hyd(side, h): return 2 * side * h / (side + h)
        Zi = g.get("Z_in", Z); D = (hyd(2 * math.pi * r1m / Zi * math.cos(math.atan2(om * r1m, c1)), r1t - r1h) + hyd(2 * math.pi * r2 / Z * math.cos(beta), width)) / 2
        wbar = (c1t + c2 + w1t + 2 * w1h + 3 * w2) / 8; re = (rho1 + rho2) / 2 * wbar * D / mu((t1 + t2) / 2); cf = .0412 / re ** .1925; loss["friction"] = 5.6 * cf * L / D * (w1 ** 2 + w2 ** 2) / 2
        loss["gap"] = .6 * gap / b2 * cu2 * math.sqrt(4 * math.pi / (b2 * Z) * (r1t ** 2 - r1h ** 2) / ((r2 - r1t) * (1 + rho2 / rho1)) * cu2 * c1)
        wake = .20; loss["mixing"] = ((1 - wake - g["b3"] / width) / (1 - wake)) ** 2 * cm2 ** 2 / 2
        red = rho2 * U2 * r2 / mu(t2); fd = .0622 / red ** .2; ext["disc"] = fd * (rho1 + rho2) / 2 * r2 ** 2 * U2 ** 3 / (4 * m)
        ext["recirculation"] = 8e-5 * math.sinh(3.5 * alpha2 ** 3) * Df ** 2 * U2 ** 2
        # leakage over the blade tips. The shims open the gap at the exit, not at the axial inlet, so the average of the two is used
        gm = (gap + g["gap_in"]) / 2; rb, bb = (r1m + r2) / 2, ((r1t - r1h) + b2) / 2; dp = m * r2 * cu2 / (Z * rb * bb * L); ucl = .816 * math.sqrt(2 * dp / rho2); ext["leakage"] = rho2 * Z * gm * L * ucl * ucl * U2 / (2 * m)
    w = euler + sum(ext.values()); out = dict(U2=U2, cu2_U2=cu2 / U2, work=w / U2 ** 2, alpha2=math.degrees(alpha2), Df=Df, M2=c2 / math.sqrt(1.4 * R * t2), pr_impeller=p02 / p01, eff_impeller=cpm * t01 * ((p02 / p01) ** (R / cpm) - 1) / w)
    p, cu, cm = vaneless(g, r2, g["r3"], g["b3"], m, t02, p02, cu2); out["pr_vaneless"] = p / p01
    if vaned:
        c = math.hypot(cu, cm); t3, p3 = static(t02, p, c); rho3 = p3 / R / t3; out["M3"] = c / math.sqrt(1.4 * R * t3); A4 = m / (rho3 * c) * g["AR"]; p4 = p3 + effect * (1 - 1 / g["AR"] ** 2) * (p - p3); c4 = c / g["AR"]
        for _ in range(60): t4 = t02 - c4 * c4 / 2 / cp(t02); c4 = m * R * t4 / p4 / A4
        p = p4 * (t02 / t4) ** (cp(t02) / R); a4 = math.radians(g.get("alpha4", 45.)); out["M4"] = c4 / math.sqrt(1.4 * R * t4); p, *_ = vaneless(g, g["r4"], g["r5"], g["b3"], m, t02, p, c4 * math.sin(a4))
    else: p, *_ = vaneless(g, g["r3"], g["r5v"], g["b3"], m, t02, p, cu)
    out.update(pr=p / p01, t_ratio=t02 / t01, eff=cpm * t01 * ((p / p01) ** (R / cpm) - 1) / w, losses={k: round(v / w, 4) for k, v in {**loss, **ext}.items()}); out["poly"] = R / cpm * math.log(out["pr"]) / math.log(out["t_ratio"]); return out


# Geometry. Lz: impeller axial length. t2: blade thickness at exit. back: exit blade angle. beta1: inlet blade angle at mean radius
CC3 = dict(m=4.54, rpm=21789, r1t=.105, r1h=.041, r2=.2155, b2=.017, Z=30, Z_in=15, back=50., beta1=53., t2=.002, gap=.000203, gap_in=.00015, Lz=.130, r3=.2155 * 1.08, b3=.017, AR=2.75, r4=.362, r5=.40, r5v=.2155 * 1.18, alpha4=45.)      # NASA TM-107541; beta1, t2, Lz and diffuser recalled or est
X3552 = dict(m=1.033, rpm=68384, r1t=.05005, r1h=.02167, r2=.0805, b2=.00516, Z=19, back=34.1, beta1=53.5, t2=.00100, gap=.039 * .00516, gap_in=.0002, Lz=.047, block1=.93, r3=.0937, b3=.00536, AR=2.48, r4=.1257, r5=.1596, alpha4=43., r5v=.0805 * 1.4)     # NASA TM X-3552, measured hardware where given; Lz scaled from figure 1
TP1091 = dict(m=.907, rpm=80000, r1t=.04635, r1h=.02318, r2=.06825, b2=.00467, Z=24, back=30.8, beta1=55., t2=.0006, gap=.027 * .00467, gap_in=.00015, Lz=.045, block1=.95, r3=.0819, b3=.00480, AR=2.45, r4=.1126, r5=.1599, alpha4=45., r5v=.0880)      # NASA TP-1091; not blind. AR from its design Mach numbers, est
