"""AP-003, part 2: first stress, deflection and stiffness of the wing and one tail boom at limit load.

    source tools/setup/activate.sh && python analysis/AP-003_stability-and-loads/structure.py

Each part is worked out twice: by hand (beam theory, below) and with a CalculiX shell model of the same box
or tube. Agreement shows that the sum was done correctly. It does not show that the loads are right.
Loads and skin thicknesses are estimates chosen here to start the discussion.
"""
import json, math, pathlib, shutil, subprocess, sys, tempfile, time
import numpy as np
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "models/concept"))
import concept as C
B, G, E, NU = C.SPAN, 9.80665, 71e9, .33          # aluminium stiffness
KG, N_LIMIT = 8618, 2.93                          # former 14 CFR 23.337: 2.1 + 24,000 / (lb + 10,000)
KT = .514444


def chord(y): return np.where(y < C.BOOM_Y * B, C.ROOT * B, C.ROOT * B + (C.TIP - C.ROOT) * B * (y - C.BOOM_Y * B) / ((.5 - C.BOOM_Y) * B))


# ---- wing: box from 15% to 62% of the chord, average depth 13% of the chord --------------------------------
W_ROOT, W_TIP = .074 * B, .485 * B                # side of the hull to near the tip
def wing_box(y): c = chord(y); return .47 * c, .13 * c
def wing_skin(y): return np.interp(y, [W_ROOT, C.BOOM_Y * B, .33 * B, W_TIP], [.0048, .0042, .0026, .0014])   # skin with stringers smeared in
WEB = .0020


def wing_load(y):
    """Net upward load per metre at limit load: Schrenk's average of chord shape and ellipse, less wing weight."""
    S = 61.0; lift = N_LIMIT * KG * G; ell = 4 * S / (math.pi * B) * np.sqrt(np.clip(1 - (2 * y / B) ** 2, 0, 1))
    return lift / S * (chord(y) + ell) / 2 - N_LIMIT * G * 900 / S * chord(y)     # wing structure 900 kg, estimate


ENGINE_KG = 850                                   # engine, propeller, nacelle, boom and half the tail on one side: estimate


# ---- boom: round tube, tapering as in the concept model ------------------------------------------------------
B_ROOT, B_TIP = .43 * B, .80 * B
def boom_r(x): return np.interp(x, [.44 * B, .55 * B, .70 * B, .858 * B], [.0225 * B, .0170 * B, .0130 * B, .0095 * B])
VA = math.sqrt(2 * N_LIMIT * KG * G / (1.225 * 61 * 1.5)); QA = .5 * 1.225 * VA ** 2    # manoeuvre speed, clean lift limit 1.5
TAIL_UP = .8 * QA * 14.7 / 2                      # tailplane at lift 0.8, shared by two booms
FIN_SIDE, FIN_ARM = .8 * QA * 6.3, .045 * B       # fin at lift 0.8, acting about 1 m above the boom


def beam(x, I, shear_tip, load=None, points=()):
    """Cantilever from x[0]. Returns moment, slope and deflection from tip shear, spread load and point loads (N, at x)."""
    V = np.full_like(x, float(shear_tip))
    if load is not None: V += np.concatenate([np.cumsum((((load[1:] + load[:-1]) / 2) * np.diff(x))[::-1])[::-1], [0]])
    for P, a in points: V += np.where(x <= a, P, 0)
    M = np.concatenate([np.cumsum((((V[1:] + V[:-1]) / 2) * np.diff(x))[::-1])[::-1], [0]])
    cum = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))])
    slope = cum(M / (E * I)); return M, slope, cum(slope)


# ---- CalculiX shell model of any tapered tube ------------------------------------------------------------------
def shell(name, xs, ring, thick, tip_force, tip_moment_x=0, line=None, points=(), buckle=False):
    """xs: stations (odd count); ring(i): m points round the section (y, z), m even. 8-node shells, tip held rigid in shape."""
    nx, m = len(xs), len(ring(0)); nid = lambda i, j: i * m + j % m + 1
    use = lambda i, j: not (i % 2 and j % 2)
    L = ["*NODE"] + [f"{nid(i,j)},{xs[i]:.6f},{p[0]:.6f},{p[1]:.6f}" for i in range(nx) for j, p in enumerate(ring(i)) if use(i, j)]
    ref, rot = nx * m + 1, nx * m + 2; zc = np.mean([p[1] for p in ring(nx - 1)]); L += [f"{ref},{xs[-1]:.6f},0,{zc:.6f}", f"{rot},{xs[-1]:.6f},0,{zc:.6f}"]
    groups, e = {}, 0
    for i in range(0, nx - 1, 2):
        for j in range(0, m, 2):
            e += 1; t = round(float(thick(i + 1, j + 1)), 6)
            q = [(i, j), (i + 2, j), (i + 2, j + 2), (i, j + 2), (i + 1, j), (i + 2, j + 1), (i + 1, j + 2), (i, j + 1)]
            groups.setdefault(t, []).append(f"{e}," + ",".join(str(nid(*p)) for p in q))
    for k, (t, rows) in enumerate(groups.items()): L += [f"*ELEMENT,TYPE=S8R,ELSET=T{k}"] + rows
    L += ["*NSET,NSET=ROOT"] + [f"{nid(0,j)}," for j in range(m)] + ["*NSET,NSET=TIP"] + [f"{nid(nx-1,j)}," for j in range(m)]
    L += ["*MATERIAL,NAME=AL", "*ELASTIC", f"{E:g},{NU}", "*DENSITY", "2800"]
    for k, t in enumerate(groups): L += [f"*SHELL SECTION,ELSET=T{k},MATERIAL=AL", f"{t}"]
    L += [f"*RIGID BODY,NSET=TIP,REF NODE={ref},ROT NODE={rot}", "*BOUNDARY", "ROOT,1,6", "*STEP", "*BUCKLE" if buckle else "*STATIC"] + (["3"] if buckle else [])
    L += ["*CLOAD"] + [f"{ref},{d+1},{f:.6g}" for d, f in enumerate(tip_force) if f] + ([f"{rot},1,{tip_moment_x:.6g}"] if tip_moment_x else [])
    if line is not None:
        F = np.zeros(nx)                         # share every load between the two nearest stations, keeping its moment
        fine = np.linspace(xs[0], xs[-1], 4001); df = np.diff(fine); mid = (fine[1:] + fine[:-1]) / 2; even = xs[::2]
        for P, a in list(zip(np.interp(mid, *line) * df, mid)) + list(points):
            k = min(np.searchsorted(even, a, "right") - 1, len(even) - 2); u = (a - even[k]) / (even[k + 1] - even[k]); F[2 * k] += P * (1 - u); F[2 * k + 2] += P * u
        for i in range(2, nx - 1, 2):           # loads go into the webs, so the skins are not dented
            j = [c for c in range(m) if abs(abs(ring(i)[c][0]) - max(abs(p[0]) for p in ring(i))) < 1e-6]
            L += [f"{nid(i,c)},3,{F[i]/len(j):.6g}" for c in j]
        L.append(f"{ref},3,{F[-1]:.6g}")
    if not buckle: L += ["*NODE FILE", "U", "*EL FILE", "S"]
    L.append("*END STEP"); L.insert(L.index("*MATERIAL,NAME=AL"), f"*NSET,NSET=REF\n{ref},\n{rot},")
    if not buckle: L.insert(-1, "*NODE PRINT,NSET=REF\nU")
    with tempfile.TemporaryDirectory() as d:
        (pathlib.Path(d) / "m.inp").write_text("\n".join(L) + "\n"); t0 = time.time()
        r = subprocess.run([shutil.which("ccx") or sys.exit("Run: source tools/setup/activate.sh"), "m"], cwd=d, capture_output=True, text=True, errors="replace"); took = time.time() - t0
        dat = (pathlib.Path(d) / "m.dat").read_text().split("\n")
        if buckle: return [float(l.split()[1]) for l in dat if len(l.split()) == 2 and l.split()[0].isdigit()], took, e
        u = [list(map(float, l.split()[1:])) for l in dat if len(l.split()) == 4 and l.split()[0].isdigit()]
        # Stresses at nodes: read the along-the-tube stress from the results file.
        sx, coord, mode = {}, {}, None
        for l in open(pathlib.Path(d) / "m.frd", errors="replace"):
            if l.startswith("    2C"): mode = "xyz"
            elif l.startswith(" -4"): mode = l.split()[1]
            elif l.startswith(" -3"): mode = None
            elif l.startswith(" -1") and mode in ("xyz", "STRESS"):
                n, v = int(l[3:13]), [float(l[13 + 12 * k:25 + 12 * k]) for k in range(3)]; (coord if mode == "xyz" else sx)[n] = v
        return dict(u=u[0], rot=u[1], stress=[(coord[n], s[0]) for n, s in sx.items() if n in coord]), took, e


def main():
    t0 = time.time(); res = {}
    # Wing by hand
    y = np.linspace(W_ROOT, W_TIP, 801); w, h = wing_box(y); t = wing_skin(y); I = 2 * w * t * (h / 2) ** 2 + 2 * WEB * h ** 3 / 12
    q = wing_load(y); pts = [(-N_LIMIT * G * ENGINE_KG, C.BOOM_Y * B)]; M, sl, de = beam(y, I, 0, q, pts); sig = M * (h / 2) / I
    shear = np.concatenate([np.cumsum(((q[1:] + q[:-1]) / 2 * np.diff(y))[::-1])[::-1], [0]]) + np.where(y <= pts[0][1], pts[0][0], 0)
    de_shear = float(np.trapezoid(shear / (E / 2 / (1 + NU) * 2 * WEB * h), y))
    k = 81; xs = np.linspace(W_ROOT, W_TIP, k); m = 32
    def rect(i):
        a, b = (float(v) / 2 for v in wing_box(xs[i])); s = [-1, -.75, -.5, -.25, 0, .25, .5, .75]
        return [(a * v, b) for v in s] + [(a, -b * v) for v in s] + [(-a * v, -b) for v in s] + [(-a, b * v) for v in s]
    f, tw, ne = shell("wing", xs, rect, lambda i, j: wing_skin(xs[i]) if (j // 8) % 2 == 0 else WEB, (0, 0, 0), line=(y, q), points=pts)
    mid = lambda a, b: [s for (c, s) in f["stress"] if a <= c[0] <= b and c[2] > 0]
    x1 = W_ROOT + .9; near = mid(x1 - .2, x1 + .2)
    res["wing"] = dict(limit_load_factor=N_LIMIT, root_moment_kNm=round(M[0] / 1e3), hand_peak_stress_MPa=round(sig.max() / 1e6), hand_stress_0p9m_out_MPa=round(float(np.interp(x1, y, sig)) / 1e6),
        ccx_mean_stress_0p9m_out_MPa=round(abs(np.median(near)) / 1e6), hand_tip_deflection_bending_only_m=round(de[-1], 3), hand_tip_deflection_with_shear_m=round(de[-1] + de_shear, 3), ccx_tip_deflection_m=round(f["u"][2], 3),
        box_metal_both_sides_kg=round(2 * 2800 * float(np.trapezoid(2 * w * t + 2 * h * WEB, y))), shells=ne, ccx_seconds=round(tw, 1))
    # Boom by hand and by CalculiX, three skins
    x = np.linspace(B_ROOT, B_TIP, 801); r = boom_r(x); res["boom_loads"] = dict(manoeuvre_speed_kt=round(VA / KT), tail_load_each_boom_kN=round(TAIL_UP / 1e3, 1), fin_side_load_kN=round(FIN_SIDE / 1e3, 1), length_m=round(x[-1] - x[0], 2))
    res["boom"] = {}
    for skin in (.0012, .0016, .0024, .0032):
        I = math.pi * r ** 3 * skin; J = 2 * I; Gs = E / 2 / (1 + NU); out = {}
        M, sl, de = beam(x, I, TAIL_UP); s1 = M * r / I; Ms, ss, ds = beam(x, I, FIN_SIDE); Tq = FIN_SIDE * FIN_ARM; twist = float(np.trapezoid(Tq / (Gs * J), x))
        kx, mr = 61, 48; xb = np.linspace(B_ROOT, B_TIP, kx); circ = lambda i: [(float(boom_r(xb[i])) * math.sin(2 * math.pi * j / mr), float(boom_r(xb[i])) * math.cos(2 * math.pi * j / mr)) for j in range(mr)]
        up, t1, ne = shell("boom", xb, circ, lambda i, j: skin, (0, 0, TAIL_UP)); side, t2, _ = shell("boom", xb, circ, lambda i, j: skin, (0, FIN_SIDE, 0), tip_moment_x=-Tq)
        # Skin wrinkling: classical tube stress with the NASA SP-8007 allowance for real, imperfect tubes in bending.
        knock = 1 - .731 * (1 - np.exp(-np.sqrt(r / skin) / 16)); ideal = .605 * E * skin / r; lf = lambda k: float(((k * ideal)[:-1] / s1[:-1]).min())
        xm = B_ROOT + 1.5; s_mid = max(abs(s) for c, s in up["stress"] if abs(c[0] - xm) < .15)
        out = dict(hand_peak_stress_MPa=round(s1.max() / 1e6), hand_stress_1p5m_aft_MPa=round(float(np.interp(xm, x, s1)) / 1e6), ccx_stress_1p5m_aft_MPa=round(s_mid / 1e6),
            hand_tail_deflection_mm=round(de[-1] * 1e3, 1), ccx_tail_deflection_mm=round(up["u"][2] * 1e3, 1), hand_twist_deg=round(math.degrees(twist), 2), ccx_twist_deg=round(abs(math.degrees(side["rot"][0])), 2),
            bending_stiffness_at_tail_kN_per_m=round(TAIL_UP / de[-1] / 1e3), torsion_stiffness_kNm_per_deg=round(Tq / math.degrees(twist) / 1e3, 1),
            wrinkling_load_factor_perfect_tube=round(lf(1), 2), wrinkling_load_factor_real_tube=round(lf(knock), 2), metal_one_boom_kg=round(2800 * float(np.trapezoid(2 * math.pi * r * skin, x))), shells=ne, ccx_seconds=round(t1 + t2, 1))
        res["boom"][f"{skin*1e3:.1f} mm skin"] = out
    res["seconds"] = round(time.time() - t0, 1)
    (HERE / "structure.json").write_text(json.dumps(res, indent=2) + "\n"); print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
