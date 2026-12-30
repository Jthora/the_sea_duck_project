"""Span efficiency e, from AVL's lifting-surface wake plus XFOIL section drag. Needs: source tools/setup/activate.sh
e is defined as in flight testing: CD = CD0 + CL^2 / (pi x aspect ratio x e), fitted over CL 0.4 to 1.0."""
import json, math, pathlib, re, shutil, subprocess, sys, tempfile
import numpy as np
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
def run(exe, text, files):
    with tempfile.TemporaryDirectory() as d:
        for n, t in files.items(): (pathlib.Path(d) / n).write_text(t)
        o = subprocess.run([shutil.which(exe), *files], input=text, capture_output=True, text=True, cwd=d, errors="replace").stdout
        p = pathlib.Path(d) / "p.txt"; return o, p.read_text() if p.exists() else ""
def polar(foil, re_, trip=None):
    o, p = run("xfoil", f"PLOP\nG F\n\nNACA {foil}\nPPAR\nN 200\n\n\nOPER\nVISC {re_:.0f}\n" + (f"VPAR\nXTR {trip} {trip}\n\n" if trip else "") + "ITER 200\nPACC\np.txt\n\nASEQ -4 12 0.5\n\nQUIT\n", {})
    rows = p.split("----\n")[-1] if "----\n" in p else "\n".join(p.splitlines()[12:])
    r = np.array([list(map(float, l.split()[:3])) for l in rows.splitlines() if len(l.split()) > 5]); return r[:, 1], r[:, 2]
def plain_avl(S, c, b, wing, tail, foil="3415"):
    """wing, tail: lists of (y, z, leading edge x, chord, twist)."""
    t = f"x\n0\n0 0 0\n{S} {c} {b}\n{.25 * c} 0 0\n0\n"
    for n, rows, nf, ns, prof in (("W", wing, 8, 30, foil), ("T", tail, 6, 16, "0011")):
        t += f"SURFACE\n{n}\n{nf} 1 {ns} 1\nYDUPLICATE\n0\n" + "".join(f"SECTION\n{x} {y} {z} {k} {a}\nNACA\n{prof}\n" + ("CONTROL\nelev 1 0.6 0 1 0 1\n" if n == "T" else "") for y, z, x, k, a in rows)
    return t
def induced(text, cl, name=None):
    o, _ = run("avl", f"OPER\nA C {cl}\n" + ("D1 PM 0\n" if "elev" in text and "flap" not in text else "") + "X\n\nQUIT\n", {"a.avl": text})
    return float(re.findall(r"CDff\s*=\s*([-\d.E+]+)", o)[-1]), float(re.findall(r" e =\s*([-\d.]+)", o)[-1])
def fit(text, b, S, foil, re_, width, trip=.05):
    """trip .05: turbulent almost from the nose, as on a service aircraft."""
    AR = b * b / S; CL = np.linspace(.4, 1.0, 7); cl, cd = polar(foil, re_, trip); w = (1 - 2 * (width / b) ** 2)        # body cuts the span loading (textbook factor, recalled)
    CDi = np.array([induced(text, x)[0] for x in CL]) / w; prof = np.interp(CL * 1.03, cl, cd) * .9; tot = CDi + prof
    k = np.polyfit(CL ** 2, tot, 1)[0]; wake = np.polyfit(CL ** 2, CDi * w, 1)[0]; return 1 / (math.pi * AR * k), 1 / (math.pi * AR * wake)
if __name__ == "__main__":
    out = {}
    to = plain_avl(39.0, 1.98, 19.81, [(0, 0, 0, 1.98, 2), (9.905, .5, 0, 1.98, 2)], [(0, -.3, 7.5, 1.45, 0), (3.2, -.3, 7.5, 1.45, 0)])
    c2 = plain_avl(100.33, 3.54, 28.6, [(0, 0, 0, 3.54, 2), (14.3, 0, 0, 3.54, 2)], [(0, 1.2, 10, 2.64, 0), (5.37, 1.2, 10, 2.64, 0)], "4417")
    for n, t, b, S, foil, re_, wd, ans in (("DHC-6 Twin Otter", to, 19.81, 39.0, "3415", 7e6, 1.75, .7635), ("Canadair CL-215", c2, 28.6, 100.33, "4417", 1.3e7, 2.6, .80)):
        e, wake = fit(t, b, S, foil, re_, wd); out[n] = dict(e=e, wake_only=wake, measured=ans); print(f"{n:22} wing and tail wake only {wake:.2f}, with section drag and body {e:.2f}, flight {ans:.2f}, miss {100 * (e / ans - 1):+.0f}%")
    sys.path.insert(0, str(ROOT / "analysis/AP-005_closure")); import closure as Q
    for n, f in (("concept", None), ("best_candidate", ROOT / "analysis/AP-005_closure/inputs/best_candidate.json")):
        p = Q.load(f); b = Q.set_shape(p); S = p["wing_area_m2"]; w = Q.hull_size(b)[1]; txt = Q.ST.avl_text(Q.C.WING_X * b + .1, .125 * b); e, wake = fit(txt, b, S, "3415", 9e6, w)
        out[n] = dict(e=e, wake_only=wake); print(f"{n:22} wing and tail wake only {wake:.2f}, with section drag and body {e:.2f}")
    r = [v["measured"] / v["e"] for v in out.values() if "measured" in v]; k = sum(r) / len(r)
    for n in ("concept", "best_candidate"): out[n]["scaled_by_flight"] = out[n]["e"] * k; print(f"{n:22} scaled by the two flight results: {out[n]['e'] * k:.2f}")
    json.dump(out, open(HERE / "results/span_efficiency.json", "w"), indent=1)
