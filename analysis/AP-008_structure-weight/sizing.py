"""AP-008: sizes wing, booms, tail and hull from loads. Python 3.9+, standard library only. SI units inside.

Each part gets the largest thickness asked for by strength, buckling, water pressure or the thinnest practical sheet.
The answer records which of these won. Ideal metal is then multiplied by one published non-optimum factor.
Water loads: 14 CFR 25.527-25.535 and Appendix B figure 2. Flight loads: 14 CFR 23.333-23.443 as of 2016 (still public text).
"""
import math
G, KT, RHO, LB, FT = 9.80665, .514444, 1.225, .45359237, .3048
PSI = 6894.76
NONOPT = 1.35        # NASA TM-110392 eq. 99 (fuselage 1.3503) and eq. 107 (wing 1.3442): actual over calculated structure, eight transports

# rho kg/m3; E Pa; ten, com = ultimate stress allowed in tension and compression; shear = stiffened web; tmin mm by place.
# Metal values: textbook figures for 2024-T3 and 7075-T6 sheet, recalled, tension lowered for holes and fatigue. Composite: E x strain limit.
MAT = {
 "metal": dict(rho=2780, E=71e9, ten=310e6, com=290e6, shear=125e6, yld=290e6, ductile=True, extra=0.0, tmin=dict(wing=.8, tail=.64, move=.5, boom=.8, side=.8, bottom=1.0, web=.8, frame=.8)),
 "metal 1941": dict(rho=2780, E=71e9, ten=310e6, com=260e6, shear=115e6, yld=270e6, ductile=True, extra=0.0, tmin=dict(wing=.8, tail=.64, move=.5, boom=.8, side=.8, bottom=1.0, web=.8, frame=.8)),
 "carbon 2026": dict(rho=1580, E=65e9, ten=65e9 * .0045, com=65e9 * .0040, shear=130e6, yld=65e9 * .0027, ductile=False, extra=.25, tmin=dict(wing=1.1, tail=.9, move=.75, boom=1.1, side=1.1, bottom=2.0, web=1.0, frame=1.1)),
 "carbon 2032": dict(rho=1580, E=70e9, ten=70e9 * .0050, com=70e9 * .0048, shear=150e6, yld=70e9 * .0032, ductile=False, extra=.18, tmin=dict(wing=.9, tail=.75, move=.6, boom=.9, side=.9, bottom=1.7, web=.8, frame=.9)),
 "carbon radical": dict(rho=1550, E=90e9, ten=90e9 * .0065, com=90e9 * .0065, shear=220e6, yld=90e9 * .0045, ductile=False, extra=.10, tmin=dict(wing=.6, tail=.5, move=.4, boom=.6, side=.6, bottom=1.2, web=.5, frame=.6)),
}


# ---------------------------------------------------------------- loads
def manoeuvre_n(kg): return min(3.8, 2.1 + 24000 / (kg / LB + 10000))                       # 23.337
def gust_n(kg, S, span, kt, a, fps=50):                                                     # 23.341, sea level
    ws, c = kg / LB / (S / FT**2), S / span / FT; mu = 2 * ws / (.002377 * c * a * 32.174); k = .88 * mu / (5.3 + mu)
    return 1 + k * fps * kt * a / (498 * ws)
def slope(span, S): A = span**2 / S; return 2 * math.pi * A / (2 + math.sqrt(4 + A * A))
def stall_kt(kg, S, cl): return math.sqrt(2 * kg * G / (RHO * S * cl)) / KT
def water_n(kg, vs0, beta, K1=1, rx=0):                                                     # 25.527
    n = .012 * vs0**2 / (math.tan(math.radians(beta))**(2 / 3) * (kg / LB)**(1 / 3)) * K1 / (1 + rx * rx)**(2 / 3)
    return max(n, 2.33) if rx == 0 and K1 == 1 else n
def keel_pressure(vs1, beta, K2): return .00213 * K2 * vs1**2 / math.tan(math.radians(beta)) * PSI      # 25.533(b), local
def frame_pressure(vs0, beta, K2): return .078 * .012 * K2 * vs0**2 / math.tan(math.radians(beta)) * PSI # 25.533(c), average
def float_load(kg, vs0, beta, ry): return .0053 * vs0**2 * (kg / LB)**(2 / 3) / (math.tan(math.radians(beta))**(2 / 3) * (1 + ry * ry)**(2 / 3)) * LB * G  # 25.535(b)
def K2(u, aft):                                                                             # Appendix B figure 2: u = 0 at bow or step, 1 at step or sternpost
    if aft: return .5 + .5 * u
    return 2 - 1.25 * u / .5 if u < .5 else .75 + .25 * (u - .5) / .5


# ---------------------------------------------------------------- pieces
def column(N, L, m, eff=.75):
    """Ultimate stress a stringer panel reaches in compression. Ideal Z panel is about 0.96 (textbook); 0.75 is our estimate for real ones."""
    if N <= 0: return m["com"]
    s = eff * math.sqrt(N * m["E"] / L)
    return m["com"] * (1 - m["com"] / (4 * s)) if m["ductile"] and s > m["com"] / 2 else min(s, m["com"])


def cover(N, q, L, m, tmin, tension=False, stringer=1.5):
    """Smeared thickness (skin plus stringers) for end load N and shear flow q, both ultimate per metre. Returns t, reason."""
    s = m["ten"] if tension else column(N, L, m); a, b = N / s, stringer * q / m["shear"]
    t = (a + math.sqrt(a * a + 4 * b * b)) / 2                                              # N/(s t) + (q/(Fs t_skin))^2 = 1
    lo = tmin * 1e-3 * stringer
    return (t, "load") if t > lo else (lo, "minimum")


PLATE_SAG = .01      # version 1. Version 2 sets 0: no lasting bulge at limit load, as 14 CFR 23.305 (2016) and 25.305 ask
STIFF_FLOORS = False # version 2 sets True: the deep floor beams are far stiffer than the side frames, so each floor works as a simple beam and the
                     # side frames carry only the sideways part of a lopsided landing, 25.529(b). Both changes came after seeing the PBY-5A answers
def version2():
    global PLATE_SAG, STIFF_FLOORS
    PLATE_SAG, STIFF_FLOORS = 0, True
def plate(p, b, m, tmin):
    """Thickness of a long clamped plate, pitch b, under limit pressure p. Metal: rigid-plastic, with the bulge held to PLATE_SAG of the pitch.
    Composite cannot yield, so edge bending stress stays under its limit."""
    if m["ductile"]:
        w = PLATE_SAG * b; lo, hi = 1e-4, .05
        for _ in range(50):
            t = (lo + hi) / 2; r = w / t; cap = 4 * m["yld"] * (t / b)**2 * (1 + r * r if r < 1 else 2 * r)
            lo, hi = (lo, t) if cap > p else (t, hi)
        t = hi
    else: t = b * math.sqrt(.5 * p / m["yld"])
    return (t, "load") if t > tmin * 1e-3 else (tmin * 1e-3, "minimum")


def add(d, k, kg, why=None):
    d.setdefault(k, [0, 0]); d[k][0] += kg
    if why == "minimum": d[k][1] += kg


# ---------------------------------------------------------------- wing or tail surface
def wing(a, m, n=120):
    """a: span, S, taper, y_break (constant chord inside it), tc, y_side, points [(y, kg)], fuel_kg, cases, rib, fabric, strut_y ...
    cases: list of dicts(lift_n, inertia_n, torque [(y, Nm)], tip=(y, N up), VD kt, cm). Factors are limit; sf multiplies them."""
    b2, S = a["span"] / 2, a["S"]; yb, tp = a.get("y_break", 0), a["taper"]
    c0 = S / 2 / (yb + (b2 - yb) * (1 + tp) / 2)
    ch = lambda y: c0 if y <= yb else c0 * (1 - (1 - tp) * (y - yb) / (b2 - yb))
    y0, dy = a["y_side"], (b2 - a["y_side"]) / n; ys = [y0 + (i + .5) * dy for i in range(n)]
    wf, hf, L = a.get("box", .47), .87 * a["tc"], a.get("rib", .5); sf = a.get("sf", 1.5); W = a["kg"]
    T = m["tmin"]; tm = T[a.get("place", "wing")]; own = a.get("guess", 12 * S)
    ell = lambda y: 4 * S / (math.pi * 2 * b2) * math.sqrt(max(0, 1 - (y / b2)**2))
    EI = [1.0] * n
    for it in range(12):
        D = {}; up = [0] * n; lo = [0] * n; why = [""] * n; web = [0] * n; q_s = [0] * n; Rmax = Rmin = 0; peak = 0
        for cs in a["cases"]:
            Lft, ni = cs["lift_n"] * W * G, cs["inertia_n"]
            w = [Lft / S * (ch(y) + ell(y)) / 2 - ni * G * own / S * ch(y) - (ni * G * a["fuel_kg"] / 2 / (a["fuel_y"][1] - a["fuel_y"][0]) if a.get("fuel_kg") and a["fuel_y"][0] < y < a["fuel_y"][1] else 0) for y in ys]
            pts = [(y, -ni * G * k) for y, k in a.get("points", [])] + ([cs["tip"]] if cs.get("tip") else [])
            def run(pt):
                V = M = 0; Vs, Ms = [0] * n, [0] * n
                for i in range(n - 1, -1, -1):
                    V += w[i] * dy + sum(P for y, P in pt if ys[i] - dy / 2 <= y < ys[i] + dy / 2); M += V * dy; Vs[i], Ms[i] = V, M
                return Vs, Ms
            Vs, Ms = run(pts); R = 0
            if a.get("strut_y"):                    # prop reaction: wing clamped by symmetry through the hull, strut stiff at strut_y
                s = a["strut_y"]; k = [max(0, s - y) for y in ys]
                fl = lambda MM: sum(MM[i] / EI[i] * k[i] * dy for i in range(n)) + MM[0] / EI[0] * y0 * s
                unit = [k_ for k_ in k]; R = fl(Ms) / fl(unit)
                Vs, Ms = run(pts + [(s, -R)]); Rmax, Rmin = max(Rmax, R), min(Rmin, R)
            ax = R / math.tan(a["strut_angle"]) if a.get("strut_y") else 0           # strut squeezes (or pulls) the wing inside it
            peak = max(peak, abs(Ms[0]), max(abs(x) for x in Ms))
            for i, y in enumerate(ys):
                c = ch(y); bw, h = wf * c, hf * c; Aq = 2 * bw * h; Ma = sf * Ms[i]; sq = sf * ax if a.get("strut_y") and y < a["strut_y"] else 0
                qd = .5 * RHO * (cs.get("VD", 0) * KT)**2
                Tq = sf * (sum(t for yt, t in cs.get("torque", []) if yt > y) + abs(cs.get("cm", 0)) * qd * c * c * (b2 - y) * .8 + .12 * c * abs(Vs[i]))
                q = Tq / Aq; Nm = abs(Ma) / (bw * h)
                for sgn, arr in ((1, up), (-1, lo)):
                    comp = (Ma * sgn >= 0); N = Nm + (sq / 2 / bw if comp else -sq / 2 / bw)
                    t, r = cover(max(0, N), q, L, m, tm, tension=not comp)
                    if t > arr[i]: arr[i] = t; why[i] = r if arr is up else why[i]
                web[i] = max(web[i], (sf * abs(Vs[i]) / (2 * h) + q) / m["shear"])
        rho, ex = m["rho"], m["extra"]
        for i, y in enumerate(ys):
            c = ch(y); bw, h = wf * c, hf * c
            EI[i] = m["E"] * bw * (up[i] + lo[i]) * h * h / 4 + 1
            mn = "minimum" if why[i] == "minimum" else None
            add(D, "covers", 2 * dy * bw * (rho * (up[i] + lo[i]) + 2 * ex), mn)
            tw = max(web[i], T["web"] * 1e-3); add(D, "spar webs", 2 * dy * 2 * h * tw * 1.4 * rho, "minimum" if web[i] <= T["web"] * 1e-3 else None)
            add(D, "ribs", 2 * dy / L * bw * h / .87 * T["web"] * 1e-3 * 1.4 * rho, "minimum")
        c = ch(y0); bw, h = wf * c, hf * c                                         # straight through the hull
        add(D, "covers", 2 * y0 * bw * (rho * (up[0] + lo[0])), "minimum" if why[0] == "minimum" else None)
        add(D, "spar webs", 2 * y0 * 2 * h * T["web"] * 1e-3 * 1.4 * rho, "minimum"); add(D, "ribs", 2 * y0 / L * bw * h * T["web"] * 1e-3 * 1.4 * rho, "minimum")
        sheet = lambda f, t, rib, k=0: f * S * (2.05 * (t * 1e-3 * rho * (1 + rib) + ex) + k)
        add(D, "leading edge", sheet(.15, tm, .4), "minimum")
        if a.get("fabric"): add(D, "trailing edge, ribs and fabric", 3.0 * (1 - .15 - wf - a.get("aileron", .075)) * S, "minimum"); add(D, "ailerons", 5.5 * a.get("aileron", .075) * S, "minimum")
        else:
            fl, al = a.get("flap", .15), a.get("aileron", .075)
            add(D, "trailing edge, fixed", sheet(1 - .15 - wf - fl - al, T["move"], .4), "minimum"); add(D, "flaps", sheet(fl, T["move"], .6, 2.5), "minimum"); add(D, "ailerons or rudders", sheet(al, T["move"], .6, 1.5), "minimum")
        for k in D: D[k] = [v * NONOPT for v in D[k]]
        tot = sum(v[0] for v in D.values())
        if abs(tot - own) < .5: break
        own = tot
    out = dict(parts=D, kg=own, peak_moment=peak, t_root_mm=round(1e3 * up[0], 2), EI=EI, ys=ys, dy=dy, chord=[ch(y) for y in ys], t_up=up, why=why, web=web)
    if a.get("strut_y"):
        s = a["strut_y"]; Ls = (s - y0) / math.cos(a["strut_angle"]); F = Rmax / math.sin(a["strut_angle"]) * sf; C = -Rmin / math.sin(a["strut_angle"]) * sf
        k = a.get("strut_split", 2); area = max(F / m["ten"] * 1.1, 4e-4)          # tension; then compression as an Euler column braced once at mid length
        tk = a.get("strut_thick", .07); I = C / k * (Ls / 2)**2 / (math.pi**2 * m["E"]); a_c = k * I / (tk / 2)**2 * 2.2
        st = 2 * m["rho"] * Ls * max(area, a_c, k * .002 * .30) * NONOPT                # two sides; 0.30 m round the outside, 2 mm wall at least
        out.update(strut_kg=st, strut_tension_kN=F / 1e3, strut_push_kN=C / 1e3, strut_len=Ls); out["parts"]["struts"] = [st, 0]; out["kg"] += st
    d = sl = 0; last = 0                                                            # tip deflection in the case with most lift is left to the caller
    return out


# ---------------------------------------------------------------- boom
def boom(xs, r_of, P_up, P_side, arm, m, frame=.5, sf=1.5, stiffness=None, tail_kg=0, inertia_n=0, n=80):
    """Tube from xs[0] (root) to xs[1] (tail). Loads at the tail, limit N; arm = height of the fin load. stiffness: N/m wanted at the tail."""
    L = xs[1] - xs[0]; dx = L / n; k = 1.0; tm = m["tmin"]["boom"]
    def go(k):
        D, defl, t_all = {}, 0, []; load = 0
        for i in range(n):
            z = (i + .5) * dx; r = r_of(xs[0] + z); s = L - z
            t = 0; why = ""
            for P, Tq in ((max(P_up, inertia_n * G * tail_kg), 0), (P_side, P_side * arm), (.75 * math.hypot(P_up, P_side), .75 * P_side * arm)):
                N = sf * P * s / (math.pi * r * r); q = sf * (P / (math.pi * r) + Tq / (2 * math.pi * r * r)); a, w = cover(N, q, frame, m, tm)
                if a > t: t, why = a, w
            t *= k; why = "stiffness" if k > 1.001 else why
            add(D, "skin and stringers", dx * 2 * math.pi * r * (t * m["rho"] + m["extra"]), why); t_all.append(t)
            add(D, "frames", dx / frame * 2 * math.pi * r * 1.25e-1 * m["tmin"]["frame"] * 1e-3 * m["rho"], "minimum")
            defl += s * s * dx / (m["E"] * math.pi * r**3 * t)
        return {a: [v * NONOPT for v in b] for a, b in D.items()}, 1 / defl, t_all
    D, K, t = go(1)
    if stiffness and K < stiffness: D, K, t = go(stiffness / K)
    return dict(parts=D, kg=sum(v[0] for v in D.values()), stiffness=K, t_mm=(round(1e3 * t[0], 2), round(1e3 * t[-1], 2)), wet=sum(2 * math.pi * r_of(xs[0] + (i + .5) * dx) * dx for i in range(n)))


# ---------------------------------------------------------------- hull
def hull(h, m):
    """h: rows [(x, keel z, chine y, chine z, shoulder y, shoulder z, top z)], x_step, x_stern, vs0, vs1, kg, frame, stringer pitch,
    heavy_load N (limit, wing on hull), bulkheads [(x, full height?)], contents_kg ... Returns ideal parts times the factor."""
    R, a, b = h["rows"], h["frame"], h["stringer"]; T, rho, ex, sf = m["tmin"], m["rho"], m["extra"], h.get("sf", 1.5); D = {}; peak = {}
    def at(x):
        for p, q in zip(R, R[1:]):
            if p[0] <= x <= q[0]: u = (x - p[0]) / max(1e-9, q[0] - p[0]); return [i + u * (j - i) for i, j in zip(p, q)]
        return R[-1]
    x0, x1 = R[0][0], R[-1][0]; N = max(1, round((x1 - x0) / a)); a = (x1 - x0) / N; wet = [0, 0]; tb_all = []
    # Bending of the forward hull in a bow landing: 25.529(a)(2), hull and contents spread evenly, pitching included.
    Lf = h["x_step"] - x0; xb = x0 + Lf / 5; rx = (h["x_cg"] - xb) / h["k_pitch"]; sb = at(xb); bb = math.degrees(math.atan2(sb[3] - sb[1], sb[2])); bb = min(45, max(12, bb))
    k1 = 1.5 - .5 * .2 / max(.2, (h["x_cg"] - x0) / Lf); nb = water_n(h["kg"], h["vs0"], bb, k1, rx); Pb = nb * h["kg"] * G; mu = h["contents_kg"] / (x1 - x0)
    acc = lambda x: Pb / h["kg"] + Pb * (h["x_cg"] - xb) / (h["kg"] * h["k_pitch"]**2) * (h["x_cg"] - x)
    def moment(x):
        if x > h["x_wing"]: x = max(x0, h["x_wing"] - (x - h["x_wing"]) * (h["x_wing"] - x0) / max(1e-6, x1 - h["x_wing"]))    # mirrored shape behind the wing: rough
        M = Pb * max(0, x - xb); k = 40; dz = (x - x0) / k
        return abs(M - sum(mu * acc(x0 + (i + .5) * dz) * (x - x0 - (i + .5) * dz) * dz for i in range(k)))
    for i in range(N):
        x = x0 + (i + .5) * a; _, k, cy, cz, sy, sz, t = at(x); cy, sy = max(cy, .02), max(sy, .02)
        slant = math.hypot(cy, cz - k); up = math.hypot(sy - cy, sz - cz) + 1.12 * math.hypot(sy, t - sz); beta = min(45, max(10, math.degrees(math.atan2(cz - k, cy))))
        wet[0] += 2 * slant * a; wet[1] += 2 * up * a
        in_water = x <= h["x_stern"]
        if in_water:
            u, aft = ((x - x0) / Lf, False) if x <= h["x_step"] else ((x - h["x_step"]) / (h["x_stern"] - h["x_step"]), True); k2 = K2(u, aft)
            p, pf = .875 * keel_pressure(h["vs1"], beta, k2), frame_pressure(h["vs0"], beta, k2)
        else: p = pf = 7e3                                                                       # above the water: 1 psi handling and suction, estimate
        tb, w = plate(p, b, m, T["bottom"] if in_water else T["side"]); tb_all.append((x, p, tb, w))
        add(D, "bottom plating", 2 * slant * a * (tb * rho + ex), w)
        d = min(.05, max(.025, a / 12)); As = sf * p * b * a * a / 10 / (.333 * d * m["com"]); Am = 2.5 * d * T["frame"] * 1e-3
        add(D, "bottom stringers", 2 * slant / b * a * rho * max(As, Am), "minimum" if As < Am else None)
        w_ = sf * pf * a; B = 2 * cy; hf = .5 * (cz - k) + .15; M = w_ * B * B / (8 if STIFF_FLOORS else 10); caps = 2 * M * .7 / (hf * .9 * .8 * m["com"]); tw = max(w_ * B / 2 * .6 / (hf * m["shear"]), T["web"] * 1e-3)
        add(D, "bottom frames", rho * B * (caps + hf * tw * 1.3), "minimum" if caps < hf * tw else None)
        Ms = .25 * math.tan(math.radians(beta)) * w_ * B * (sz - cz) / 4 if STIFF_FLOORS else w_ * B * B / 48
        Af = max(2 * Ms / (.075 * .8 * m["com"]), 1.25e-1 * T["frame"] * 1e-3)
        add(D, "side and roof frames", 2 * up * rho * Af, "minimum" if Af <= 1.25e-1 * T["frame"] * 1e-3 + 1e-12 else None)
        dep = max(.3, t - k); need = sf * moment(x) / (.8 * dep * sy * 2) ; ts, w = cover(need, sf * Pb / 2 / dep * .5, a, m, T["side"], stringer=1.35)
        skin = max(T["side"] * 1e-3, ts / 1.35); add(D, "side and roof skin", 2 * up * a * (skin * rho + ex), w); add(D, "side and roof stringers", 2 * up * a * (ts - skin) * rho, w)
        if in_water: add(D, "keel and chines", a * rho * (6e-4 + 2 * 2.5e-4) * min(1, h["kg"] / 8618))
    for x, full in h["bulkheads"]:
        _, k, cy, cz, sy, sz, t = at(x); top = t if full else h.get("floor_z", cz); A = cy * (cz - k) + (cy + sy) * max(0, min(top, sz) - cz) + (1.6 * sy * (t - sz) if full else 0)
        tp, w = plate(1000 * G * (top - k) * .67, .2, m, T["web"]); add(D, "watertight bulkheads", A * tp * 1.6 * rho, w)
    # Strong frames that hang the wing, struts and wheels on the hull: load down each side with a 0.3 m offset, 0.12 m deep frame.
    n_h = h.get("strong_frames", 3); P = sf * h["heavy_load"] / n_h / 2; s = at(h["x_wing"]); per = 2 * (s[5] - s[1]) + 2 * s[4]
    add(D, "strong frames", n_h * per * rho * (2 * P * .3 / (.12 * .8 * m["com"]) * .7 + P / m["com"] + .12 * 1.6e-3 * 1.3))
    D = {k: [v * NONOPT for v in w] for k, w in D.items()}
    for k, kg in h.get("fixed", {}).items(): D[k] = [kg, 0]
    return dict(parts=D, kg=sum(v[0] for v in D.values()), wet=sum(wet), wet_bottom=wet[0], plating=tb_all, bow_n=nb, bow_moment=max(moment(x0 + i * a) for i in range(N)), t_bottom_max=max(t[2] for t in tb_all))


def show(name, r):
    print(f"\n{name}: {r['kg']:.0f} kg"); [print(f"   {k:34}{v[0]:7.0f} kg   {100 * v[1] / max(v[0], 1e-9):4.0f}% at minimum thickness") for k, v in r["parts"].items()]
