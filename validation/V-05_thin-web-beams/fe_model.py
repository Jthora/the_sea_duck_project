"""V-05: one repeating bay of a thin-web shear beam in CalculiX. Used by predict.py and mesh_check.py.

The piece is cut halfway between uprights, and its two cut faces are tied so that the pattern repeats along the beam. Neighbouring
uprights could bow in opposite directions, which one bay forbids, so mesh_check.py repeats two beams with bays=2.
Web, flange angles and upright are solid bricks (C3D20R) on one shared grid, so nothing needs gluing. The top end is slid past the
bottom end slowly (implicit dynamics, large movements, metal that yields). The answer is the force that this takes.

Left out: rivets and their slip, the growth of bending along the beam, measured metal strengths, tearing.
Tearing is judged afterwards: the web is called torn when the stress averaged through its thickness, over a patch about one rivet
pitch wide, reaches TEAR x the tensile strength. TEAR = 0.80 because rivet holes usually remove about a fifth of the metal.
Inches, pounds and seconds inside, because the source uses them.
"""
import csv, math, pathlib, re, shutil, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent; LIB = HERE.parent / "library/T04_tn2662-shear-web-beams/inputs"
TEAR = .80
# Typical handbook values, recalled, not measured on these beams: tensile strength ksi, E ksi, curve of true stress ksi against plastic strain
METAL = {
 "24S-T": dict(ftu=70, E=10600, web=[(40, 0), (45, .0007), (48, .002), (52, .01), (57, .03), (67, .08), (80, .15)], up=[(38, 0), (42, .001), (45, .002), (50, .01), (56, .03), (67, .08), (80, .15)]),
 "17S-T": dict(ftu=62, E=10500, web=[(32, 0), (36, .0007), (39.5, .002), (44, .01), (50, .03), (60, .08), (72, .15)], up=[(32, 0), (36, .0007), (39.5, .002), (44, .01), (50, .03), (60, .08), (72, .15)]),
 "75S-T-clad": dict(ftu=76, E=10400, web=[(58, 0), (64, .0007), (67, .002), (70, .01), (74, .03), (80, .06), (86, .10)], up=[(58, 0), (64, .0007), (67, .002), (70, .01), (74, .03), (80, .06), (86, .10)]),
}


def beams():
    out = {}
    for r in csv.DictReader(open(LIB / "beams.csv")):
        f = lambda k: float(r[k]); s = r["upright_section_in"]
        if r["beam"].startswith("IV"):                                       # typed in beams_typed.txt only
            s = [l.split()[-1] for l in open(LIB / "beams_typed.txt") if l.startswith(r["beam"] + " ")][0]
        q = re.match(r"([\d./]+?)x([\d./x]+)$", s); legs = [float(x) for x in re.split("[x/]", s)]
        b = dict(name=r["beam"], he=f("effective_depth_in"), hu=f("upright_length_in"), t=f("web_thickness_in"), d=f("upright_spacing_in"), A=f("upright_area_sq_in"), Ae=f("effective_upright_area_sq_in"),
                 rho=f("upright_radius_of_gyration_in"), wd=f("omega_d"), web=r["web_metal"], upm=r["upright_metal"], kind=r["upright_type"], sec=legs, tu=legs[-1], set=r["set"])
        n = b["name"]; fl = r["flanges"]
        b["D"] = 77.5 if n[:2] == "IV" else 26.1 if n.startswith("I-25") else 25.5 if n[:2] in ("II",) else (41.1 if n[5] in "12" else 43.1)
        b["steel"] = "steel" in fl
        b["leg"], b["tf"] = (3., .3125) if "3x3" in fl else (2., .25 if "1/4" in fl else .1875)
        if n[:2] == "IV":                                                     # flange not typed: depth from the upright length, thickness from the stiffness number omega-d, which counts steel as 29/10.6 times aluminium
            b["leg"] = (b["D"] - b["hu"]) / 2; I = 2 * b["t"] / (4 * b["he"]) / (b["wd"] / (.7071 * b["d"]))**4 / (29 / 10.6); b["tf"] = round((I * 12 / b["leg"]**3 - b["t"]) / 2, 3); b["plain"] = True
        out[n] = b
    return out


def lines(a, b, e): n = max(1, round((b - a) / e)); return [a + (b - a) * i / n for i in range(n + 1)]
def merge(v):
    v = sorted(v); o = [v[0]]
    for x in v[1:]:
        if x - o[-1] > 1e-6: o.append(x)
    return o


def build(b, e, gmax, bow=1e-3, wave=.5, dt=.01, heavy=1, bays=1):
    """Returns the CalculiX input text and what is needed to read the answer. e = size of a web element, in."""
    t, d, tu, D = b["t"], b["d"], b["tu"], b["D"]; tf = b["tf"]; clear = D / 2 - b["leg"]; hu = b["hu"] / 2; z0 = t / 2
    double, Z = b["kind"] == "double-angle", b["kind"] == "single-Z"
    wa, wo = b["sec"][0], b["sec"][1]; xh = d / 2 - wa / 2                    # attached leg xh..xh+wa, standing leg at its heel
    xs = lines(0, xh, e) + [xh, xh + tu] + lines(xh + tu, xh + wa, e) + lines(xh + wa, d, e)
    if Z: x3 = xh + tu - b["sec"][2]; xs = lines(0, x3, e) + lines(x3, xh, e) + [xh, xh + tu] + lines(xh + tu, xh + wa, e) + lines(xh + wa, d, e)
    xs = merge([x + d * n for n in range(bays) for x in xs])                 # neighbouring bays may buckle in opposite directions
    cap = 0 if b.get("plain") else tf; hu = min(hu, D / 2 - cap - .01) if hu > clear + .05 else clear
    half = lines(0, clear, e)[1:]; top = ([hu] if hu > clear + .05 else []) + lines(max(hu, clear), D / 2 - cap, max(e, b["leg"] / 3))[1:] + ([D / 2] if cap else [])
    ys = merge([-y for y in half + top] + [0] + half + top)
    if abs(tf - tu) < .25 * tf: tf = tu
    lv = [z0, z0 + tu, z0 + tf] + lines(z0 + tu, z0 + wo - (tu if Z else 0), max(.3, e / 2 if e < 1 else e * .6)) + [z0 + wo] + ([z0 + b["leg"]] if cap else [])
    lv = merge(lv); zs = merge([-z for z in lv] + lv)
    def what(x, y, z):                                                       # which part fills the cell with this centre
        x %= d
        a = abs(z); s = a - z0
        if a < z0: return "WEB"
        in_x = xh < x < xh + wa; heel = xh < x < xh + tu; side = z > 0 or double
        if abs(y) > clear:
            if s < tf or (cap and abs(y) > D / 2 - cap and s < b["leg"]): return "FLANGE"
        if side and abs(y) < hu:
            if s < tu and in_x: return "UP"
            if s < wo and heel: return "UP"
            if Z and wo - tu < s < wo and xh + tu - b["sec"][2] < x < xh + tu: return "UP"
        return None
    cen = lambda v: [(p + q) / 2 for p, q in zip(v, v[1:])]; cx, cy, cz = cen(xs), cen(ys), cen(zs)
    fine = lambda v: [p for a, c in zip(v, v[1:]) for p in (a, (a + c) / 2)] + [v[-1]]; X, Y, ZZ = fine(xs), fine(ys), fine(zs)
    node, els = {}, []
    def nid(i, j, k): return node.setdefault((i, j, k), len(node) + 1)
    C = [(0,0,0),(2,0,0),(2,2,0),(0,2,0),(0,0,2),(2,0,2),(2,2,2),(0,2,2),(1,0,0),(2,1,0),(1,2,0),(0,1,0),(1,0,2),(2,1,2),(1,2,2),(0,1,2),(0,0,1),(2,0,1),(2,2,1),(0,2,1)]
    for k in range(len(cz)):
        for j in range(len(cy)):
            for i in range(len(cx)):
                w = what(cx[i], cy[j], cz[k])
                if w: els.append((w, i, j, [nid(2*i+a, 2*j+q, 2*k+c) for a, q, c in C], cx[i], cy[j]))
    # Starting shape: a slightly wavy web and a slightly bowed upright. The waves repeat along the beam.
    lam = max(d / 2, 1e-9); n_w = 2 if d / b["hu"] < .6 else 3
    def z_off(x, y):
        if abs(y) >= clear: return 0
        env = math.cos(math.pi * y / 2 / clear)
        return env * (wave * t * (.7 * math.cos(2 * math.pi * (x - y) * 1 / d) + .5 * math.sin(2 * math.pi * n_w * (x - .8 * y) / d)) * min(1, abs(x % d - xh - wa / 2) / (.25 * d)) + bow * b["hu"] * (1 if bays == 1 else 1.2 - 2.2 * (x >= d) if bays == 2 else 1.4 * math.cos(2 * math.pi * x / d / bays - math.pi * y / 2 / clear)))
    L = ["*NODE,NSET=NALL"] + [f"{n},{X[i]:.7g},{Y[j]:.7g},{ZZ[k] + z_off(X[i], Y[j]):.7g}" for (i, j, k), n in node.items()]
    A, G, F = len(node) + 1, len(node) + 2, []
    L += [f"{A},0,{-D:g},0", f"{G},{d*bays:g},{-D:g},0", f"*NSET,NSET=REF\n{G}"]
    for s in ("WEB", "FLANGE", "UP"): L += [f"*ELEMENT,TYPE=C3D20R,ELSET={s}"] + [f"{n+1}," + ",".join(map(str, q[3][:15])) + ",\n" + ",".join(map(str, q[3][15:])) for n, q in enumerate(els) if q[0] == s]
    last = 2 * (len(xs) - 1); inner = lambda j: abs(Y[j]) < clear - 1e-6
    for (i, j, k), n in node.items():                                        # the right face repeats the left face
        if i == last:
            m = node[(0, j, k)]
            L += [f"*EQUATION\n3\n{n},1,1.,{m},1,-1.,{A},1,-1.", f"*EQUATION\n3\n{n},2,1.,{m},2,-1.,{G},2,-1.", f"*EQUATION\n2\n{n},3,1.,{m},3,-1."]
    L += ["*BOUNDARY", f"{A},2,3", f"{G},1,1", f"{G},3,3"]; done = False
    yf = [min(Y, key=lambda y: abs(y - s * b["he"] / 2)) for s in (-1, 1)]    # each flange is held lengthwise at its own centre only, so it is free to tilt
    for (i, j, k), n in node.items():
        if i == last or inner(j): continue
        if i == 0:
            if Y[j] in yf: L.append(f"{n},1,1")
            if not done and Y[j] < 0 and abs(ZZ[k]) < z0 * 1.01: L.append(f"{n},2,2"); done = True
        if abs(abs(ZZ[k]) - z0) < 1e-9: L.append(f"{n},3,3")
    pick = [n for (i, j, k), n in node.items() if abs(ZZ[k] - z0) < 1e-9 and xh - 1e-9 <= X[i] % d <= xh + wa + 1e-9 and i % 2 == 0 and abs(Y[j]) <= clear + 1e-6]
    where = {n: (X[i], Y[j]) for (i, j, k), n in node.items()}
    tip = [n for (i, j, k), n in node.items() if xh - 1e-9 <= X[i] % d <= xh + tu + 1e-9 and abs(ZZ[k] - z0 - wo) < 1e-9 and abs(Y[j]) <= clear + 1e-6]
    L += ["*NSET,NSET=SPINE"] + [f"{n}," for n in pick + tip]
    for s, met, key in (("WEB", b["web"], "web"), ("UP", b["upm"], "up")):
        m = METAL[met]; L += [f"*MATERIAL,NAME={s}", f"*ELASTIC\n{m['E']*1e3:g},.33", f"*DENSITY\n{2.6e-4 * heavy:g}", "*PLASTIC"] + [f"{x*1e3:g},{p:g}" for x, p in m[key]] + [f"*SOLID SECTION,ELSET={s},MATERIAL={s}"]
    L += ["*MATERIAL,NAME=FL", f"*ELASTIC\n{29e6 if b['steel'] else 10.6e6:g},.3", f"*DENSITY\n{(7.3e-4 if b['steel'] else 2.6e-4) * heavy:g}", "*SOLID SECTION,ELSET=FLANGE,MATERIAL=FL"]
    L += ["*AMPLITUDE,NAME=RAMP\n0,0,1,1", "*STEP,NLGEOM,INC=5000", "*DYNAMIC,ALPHA=-0.3", f"{dt/4:g},1.,1e-7,{dt:g}", "*BOUNDARY,AMPLITUDE=RAMP", f"{G},2,2,{gmax*d*bays:g}",
          "*NODE PRINT,NSET=REF\nU,RF", "*NODE PRINT,NSET=SPINE\nU", "*EL PRINT,ELSET=WEB\nS", "*EL PRINT,ELSET=UP\nPEEQ", "*END STEP"]
    return "\n".join(L) + "\n", dict(els=els, G=G, spine=pick, tip=tip, where=where, clear=clear, d=d, n=len(node), e=e, xh=xh, wa=wa, X=X, Y=Y)


class Reader:
    """Reads the growing result file: force, tearing measure, bow and yielding at each saved moment.
    patch = 1 judges each web element alone. A length in inches averages finer elements over squares of that size."""
    def __init__(s, path, k, patch=1):
        s.path, s.pos, s.kind, s.h, s.patch, s.k = path, 0, None, [], patch, k; s.tail = ""
        s.webs = {n + 1: q for n, q in enumerate(k["els"]) if q[0] == "WEB" and abs(q[5]) < k["clear"]}; s.sp = set(k["spine"])

    def close(s, c):
        """Turns raw numbers of one moment into the few that matter."""
        if "S" not in c: return
        cell = {}
        for n, v in c["S"].items():
            q = s.webs[n]; g = cell.setdefault(q[1:3] if s.patch == 1 else (int(q[4] / s.patch), int((q[5] + s.k['clear']) / s.patch)), [0] * 7); [g.__setitem__(a, g[a] + v[a]) for a in range(7)]
        vm = lambda v: math.sqrt(max(0, .5 * ((v[0]-v[1])**2 + (v[1]-v[2])**2 + (v[2]-v[0])**2) + 3 * (v[3]**2 + v[4]**2 + v[5]**2)))
        c["web"] = max((vm([x / g[6] for x in g[:6]]) for g in cell.values()), default=None); c["web"] = c["web"] and c["web"] / 1e3
        amp = {}                                                             # half-wave bow of each upright; the largest one counts
        for n, u in c["bow"].items(): x, y = s.k["where"][n]; amp.setdefault(int(x // s.k["d"]), []).append(2 * u[2] * math.cos(math.pi * y / 2 / s.k["clear"]))
        c["bow1"] = max((sum(v) / len(v) for v in amp.values()), key=abs, default=0)
        c["bow_max"] = max((abs(u[2]) for u in c["bow"].values()), default=0); c["twist"] = max((abs(u[0]) for u in c["tip"].values()), default=0)
        del c["S"], c["bow"], c["tip"]

    def more(s, final=False):
        with open(s.path) as f: f.seek(s.pos); text = s.tail + f.read(); s.pos = f.tell()
        rows = text.split("\n"); s.tail = rows.pop()
        for l in rows:
            q = l.split()
            if not q: continue
            if " time " in l:
                tm = float(q[-1])
                if not s.h or abs(s.h[-1]["time"] - tm) > 1e-12:
                    if s.h: s.close(s.h[-1])
                    s.h.append(dict(time=tm, S={}, bow={}, tip={}, peeq=None, V=None))
                s.kind = "S" if q[0] == "stresses" else "P" if "plastic" in l else "F" if q[0] == "forces" else "U" if "SPINE" in l else "R"; continue
            c = s.h[-1] if s.h else None
            if c is None: continue
            if s.kind == "F" and len(q) == 4: c["V"] = float(q[2])
            elif s.kind == "S" and len(q) == 8:
                n = int(q[0])
                if n in s.webs: g = c["S"].setdefault(n, [0] * 7); [g.__setitem__(i, g[i] + float(q[2 + i])) for i in range(6)]; g[6] += 1
            elif s.kind == "P" and len(q) == 3: c["peeq"] = max(c["peeq"] or 0, float(q[2]))
            elif s.kind == "U" and len(q) == 4: n = int(q[0]); (c["bow"] if n in s.sp else c["tip"])[n] = [float(x) for x in q[1:4]]
        if final and s.h: s.h.pop()                                          # the last moment may be half written
        return [c for c in s.h if "S" not in c and c["V"] is not None]


def solve(b, e, work, gmax=.05, patch=1, limit=1500, **kw):
    ccx = shutil.which("ccx") or sys.exit("Run first: source tools/setup/activate.sh"); work = pathlib.Path(work); work.mkdir(parents=True, exist_ok=True)
    text, k = build(b, e, gmax, **kw); f = work / b["name"]; f.with_suffix(".inp").write_text(text); t0 = time.time(); dat = f.with_suffix(".dat"); dat.unlink(missing_ok=True)
    p = subprocess.Popen([ccx, b["name"]], cwd=work, stdout=open(f.with_suffix(".log"), "w"), stderr=subprocess.STDOUT); why = "end of push"; r = Reader(dat, k, patch); ftu = METAL[b["web"]]["ftu"]
    while p.poll() is None:                                                  # stop once the web is torn, or the force has clearly fallen
        time.sleep(3); h = r.more() if dat.exists() else []
        if time.time() - t0 > limit: p.kill(); why = "time limit"; break
        if h and h[-1]["time"] * gmax > .002 and h[-1]["V"] < .92 * max(c["V"] for c in h): p.kill(); why = "force fell"; break
        if h and max(c["web"] or 0 for c in h) > 1.01 * TEAR * ftu: p.kill(); why = "web torn"; break
    p.wait(); txt = f.with_suffix(".log").read_text(errors="replace"); h = r.more(final=why in ("time limit", "force fell", "web torn"))
    if why == "end of push": h = [c for c in (([r.close(r.h[-1])] if "S" in r.h[-1] else []) and r.h)] or h
    if why == "end of push" and "Job finished" not in txt: why = "solver stopped: " + ([l.strip() for l in txt.split("\n") if "ERROR" in l] or ["?"])[-1]
    a = verdict(h, b, gmax); a.update(nodes=k["n"], elements=len(k["els"]), seconds=round(time.time() - t0), stopped=why, e_in=round(e, 3))
    for x in (".frd", ".dat", ".sta", ".cvg", ".12d", ".inp", ".log"): f.with_suffix(x).unlink(missing_ok=True)
    return a, [(c["time"] * gmax, c["V"], c["web"], c["bow1"], c["bow_max"], c["twist"], c["peeq"]) for c in h]


def size(b): return min(b["d"] / 11, b["hu"] / 26)                           # standard mesh


def verdict(h, b, gmax):
    """The rule for load and failure, fixed before any measured result was opened."""
    ftu = METAL[b["web"]]["ftu"]; h = [c for c in h if c["web"] is not None]; i = max(range(len(h)), key=lambda n: h[n]["V"]); P = h[i]["V"] / 1e3; torn = None
    for p, c in zip([None] + h, h[:i + 1]):
        if c["web"] >= TEAR * ftu:
            u = 1 if p is None else (TEAR * ftu - p["web"]) / (c["web"] - p["web"]); torn = c["V"] / 1e3 if p is None else (p["V"] + u * (c["V"] - p["V"])) / 1e3; break
    c = h[i]; mode = "web" if torn else "upright column" if abs(c["bow1"]) > .5 * b["rho"] else "forced crippling"
    return dict(beam=b["name"], load_kip=round(torn or P, 3), failure=mode, highest_force_kip=round(P, 3), torn=bool(torn), slide_at_peak=round(c["time"] * gmax, 5), bow_in=round(c["bow1"], 4), web_ksi=round(c["web"], 1),
                upright_plastic_strain=c["peeq"], force_fell=i < len(h) - 2)
