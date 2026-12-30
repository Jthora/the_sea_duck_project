"""AP-008: one bay of hull bottom plating in CalculiX, against the hand rule in sizing.plate().
    source tools/setup/activate.sh && python analysis/AP-008_structure-weight/fe_check.py        (about 40 s, under 0.5 GB)
Plate 150 x 500 mm between stringers and frames, edges held still (the neighbouring bays push back equally). Metal yields at 290 MPa, then hardens gently.
"""
import json, math, pathlib, shutil, subprocess, sys, tempfile
import sizing as Z
HERE = pathlib.Path(__file__).resolve().parent; m = Z.MAT["metal"]; B, A, P = .15, .50, .875 * 188e3
CCX = shutil.which("ccx") or sys.exit("Run: source tools/setup/activate.sh")


def bay(t, p, mode, nx=20, ny=8):
    """mode: elastic (small bulge, no yield) or real (large bulge, yield, then unload). Returns middle deflection under load and after, m."""
    W, H = 2 * nx + 1, 2 * ny + 1; nid = lambda i, j: j * W + i + 1; use = lambda i, j: not (i % 2 and j % 2)
    L = ["*NODE"] + [f"{nid(i,j)},{A*i/(W-1):.6f},{B*j/(H-1):.6f},0" for j in range(H) for i in range(W) if use(i, j)] + ["*ELEMENT,TYPE=S8R,ELSET=E"]; e = 0
    for j in range(0, H - 1, 2):
        for i in range(0, W - 1, 2): e += 1; L.append(f"{e}," + ",".join(str(nid(*q)) for q in ((i, j), (i+2, j), (i+2, j+2), (i, j+2), (i+1, j), (i+2, j+1), (i+1, j+2), (i, j+1))))
    edge = [nid(i, j) for j in range(H) for i in range(W) if use(i, j) and (i in (0, W-1) or j in (0, H-1))]; mid = nid(W // 2, H // 2)
    L += ["*NSET,NSET=EDGE"] + [f"{n}," for n in edge] + [f"*NSET,NSET=MID\n{mid},", "*MATERIAL,NAME=AL", "*ELASTIC", f"{m['E']:g},.33"]
    if mode == "real": L += ["*PLASTIC", "290e6,0", "345e6,.02", "430e6,.12"]
    L += ["*SHELL SECTION,ELSET=E,MATERIAL=AL", f"{t:g}", "*BOUNDARY", "EDGE,1,6"]
    for f in ([1] if mode == "elastic" else [1, 1e-4]):
        L += ["*STEP" + (",NLGEOM,INC=200" if mode == "real" else ""), "*STATIC", ".1,1.,1e-5,.2" if mode == "real" else "", "*DLOAD,OP=NEW", f"E,P,{p*f:g}", "*NODE PRINT,NSET=MID,FREQUENCY=1000", "U", "*END STEP"]
    with tempfile.TemporaryDirectory() as d:
        (pathlib.Path(d) / "p.inp").write_text("\n".join(x for x in L if x) + "\n"); r = subprocess.run([CCX, "p"], cwd=d, capture_output=True, text=True, errors="replace")
        rows = [l.split() for l in (pathlib.Path(d) / "p.dat").read_text().split("\n")]; u = [abs(float(q[3])) for q in rows if len(q) == 4 and q[0] == str(mid)]
        if not u: print(r.stdout[-1500:])
    return u


def bulge(t, p):
    """Hand estimate for a long plate with one-wave cosine shape and edges that cannot pull in (energy method). Bulge m, edge stress Pa."""
    E = m["E"] / (1 - .33**2); D_ = E * t**3 / 12; lo, hi = 0, .05
    for _ in range(60):
        w = (lo + hi) / 2; lo, hi = (w, hi) if 2 * math.pi**4 * D_ / B**3 * w + math.pi**4 * E * t / (16 * B**3) * w**3 < p * B / 2 else (lo, w)
    return w, E * (math.pi * w / B)**2 / 4 + E * t * math.pi**2 * w / B**2


def main():
    Z.PLATE_SAG = .01; t1 = Z.plate(P, B, m, .1)[0]; Z.version2(); t2 = Z.plate(P, B, m, .1)[0]; res = {"pressure_kPa": P / 1e3}
    print(f"Pressure {P/1e3:.0f} kPa. Rule 1 asks for {t1*1e3:.2f} mm, rule 2 for {t2*1e3:.2f} mm.\nWritten before the first run: rule 2 leaves a lasting bulge under 0.75 mm, rule 1 about 1.5 mm.")
    D = lambda t: m["E"] * t**3 / 12 / (1 - .33**2)
    for n, t in (("rule 2", t2), ("rule 1", t1)):
        e, r, r2, h = bay(t, P, "elastic"), bay(t, P, "real"), bay(t, 2 * P, "real"), bulge(t, P)
        res[n] = {k: round(v, 2) for k, v in dict(t_mm=t*1e3, small_bulge_formula_mm=.0026*P*B**4/D(t)*1e3, small_bulge_ccx_mm=e[0]*1e3, hand_mm=h[0]*1e3, hand_edge_stress_MPa=h[1]/1e6, ccx_mm=r[0]*1e3, ccx_lasting_mm=r[-1]*1e3, ccx_at_double_pressure_mm=r2[0]*1e3, ccx_lasting_after_double_mm=r2[-1]*1e3).items()}
    res["finer mesh, rule 1"] = [round(x*1e3, 2) for x in bay(t1, P, "real", 40, 16)]
    print(json.dumps(res, indent=1)); (HERE / "results/fe_plate.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__": main()
