"""Builds the OpenFOAM cases. Used by flow.py. Plain Python 3.8 or newer.

The hull cases start from OpenFOAM's own DTCHull tutorial, which is copied from the installed program
when the case is built. No OpenFOAM file is stored in this project.
"""
import csv, math, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
IN, FT, LB = .0254, .3048, 4.44822
S40 = ROOT / "models/reference/s40"
TANK = ROOT / "validation/V-01_s40-hull/tn512_table2.csv"
RHO, NU = 63.5 * .45359 / FT ** 3, 1.4e-5 * FT ** 2     # tank water in TN 512


def swap(path, *pairs):
    """Replaces text and stops if the text is missing, so a changed tutorial cannot slip through."""
    t = path.read_text()
    for pattern, new in pairs:
        t, n = re.subn(pattern, lambda m: new, t, flags=re.M)
        if not n: sys.exit("The installed tutorial is different from the tested one: no '%s' in %s" % (pattern, path.name))
    path.write_text(t)


def common(case, iterations):
    swap(case / "system/controlDict", (r"^endTime\s.*", "endTime         %d;" % iterations),
         (r"^startFrom\s.*", "startFrom       latestTime;"), (r"^purgeWrite\s.*", "purgeWrite      2;"))


def dtc(case, job):
    f = job["size"]
    p = case / "system/blockMeshDict"; t = p.read_text()
    t, n = re.subn(r"\((\d+) (\d+) (\d+)\) simpleGrading", lambda m: "(%s) simpleGrading" %
                   " ".join(str(max(2, round(int(x) * f))) for x in m.groups()), t)
    if n != 6: sys.exit("The installed DTCHull tutorial is different from the tested one.")
    p.write_text(t); common(case, job["iterations"])


def tank_point(job):
    trim, load, speed = job["point"]
    for r in csv.DictReader(open(TANK)):
        if (float(r["trim_deg"]), float(r["load_lb"]), float(r["speed_fps"])) == (trim, load, speed):
            return dict(trim=trim, speed=speed * FT, draft=float(r["draft_step_in"]) * IN, lift_N=load * LB,
                        drag_N=float(r["resistance_lb"]) * LB, moment_Nm=float(r["moment_lbft"]) * LB * FT)
    sys.exit("No such tank reading: %s" % job["point"])


def s40_surface(path, trim, draft):
    """Writes the hull as triangles, in metres: x forward from the step, z up from the water."""
    sys.path.insert(0, str(S40)); from s40_table import T
    H, N, a = .19, 8, math.radians(trim)

    def outline(r):                              # half section from deck edge to keel, inches
        st, x, k, cz, tz, oz, cy, ty, oy, dy, R = r
        if st == "42A": cy = dy = 5.75
        if st == "AP": dy = .29
        k0 = min(H, cy * .6)
        if st == "1/2": corners = [(1.08, 0), (.20, 4.15), (.19, 4.20), (.18, 4.25)]
        elif ty is not None: corners = [(dy, 0), (cy, cz), (ty, tz), (k0, k)]
        else: corners = [(dy, 0), (cy, cz), (k0, k)]
        pts = []
        for i, (p, q) in enumerate(zip(corners, corners[1:])):
            for j in range(N):
                s = j / N
                if i == 1 and R:                 # the flare is a circular arc
                    b, c = math.atan2(oz - cz, cy - oy), math.atan2(oz - tz, ty - oy)
                    pts.append((oy + R * math.cos(b + (c - b) * s), oz - R * math.sin(b + (c - b) * s)))
                else: pts.append((p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * s))
        pts += [corners[-1], (0, k)]
        ring = [(0, 0)] + pts + [(-y, z) for y, z in reversed(pts[:-1])]
        out = []
        for y, z in ring:
            X, Z = (50.42 - x) * IN, (13 - z) * IN
            out.append((X * math.cos(a) - Z * math.sin(a), y * IN, X * math.sin(a) + Z * math.cos(a) - draft))
        return out

    tris = []
    for rows in (T[1:18], T[18:28], [r for r in T[28:] if r[1] is not None]):
        rings = [outline(r) for r in rows]
        for A, B in zip(rings, rings[1:]):
            n = len(A)
            for i in range(n):
                j = (i + 1) % n; tris += [(A[i], B[i], B[j]), (A[i], B[j], A[j])]
        for ring, flip in ((rings[0], 0), (rings[-1], 1)):
            m = tuple(sum(c) / len(ring) for c in zip(*ring))
            for i in range(len(ring)):
                p, q = ring[i], ring[(i + 1) % len(ring)]; tris.append((m, q, p) if flip else (m, p, q))
    volume = 0
    with open(path, "w") as f:
        f.write("solid hull\n")
        for A, B, C in tris:
            u, v = [B[i] - A[i] for i in range(3)], [C[i] - A[i] for i in range(3)]
            n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
            L = math.sqrt(sum(c * c for c in n))
            volume += sum(A[i] * n[i] for i in range(3)) / 6
            if L < 1e-12: continue
            f.write("facet normal %g %g %g\nouter loop\n" % tuple(c / L for c in n))
            for p in (A, B, C): f.write("vertex %.7g %.7g %.7g\n" % p)
            f.write("endloop\nendfacet\n")
        f.write("endsolid hull\n")
    return abs(volume)


def s40(case, job):
    t, h = tank_point(job), job["size"]
    tri = case / "constant/triSurface"; tri.mkdir(parents=True, exist_ok=True)
    s40_surface(tri / "hull.stl", t["trim"], t["draft"])
    # Blocks: cells 64 h wide, halved six times towards the hull; layers h thick around the water surface.
    X, Y, Z, W = (-7., 4.5), 5., [-3.5, -.24, .3, 1.8], 64 * h
    nx, ny, mid = round((X[1] - X[0]) / W), round(Y / W), round((Z[2] - Z[1]) / h)
    v = [p for z in Z for p in ((X[0], -Y, z), (X[1], -Y, z), (X[1], 0, z), (X[0], 0, z))]
    q = lambda a, b, c, d: "(%d %d %d %d)" % (a, b, c, d)
    side = lambda a, b: " ".join(q(4 * i + a, 4 * i + b, 4 * i + 4 + b, 4 * i + 4 + a) for i in range(3))
    def graded(length, ratio=1.18):              # layers that start h thick and grow away from the water
        n = 1
        while h * (ratio ** n - 1) / (ratio - 1) < length: n += 1
        return n, ratio ** (n - 1)
    (lo, gl), (hi, gh) = graded(Z[1] - Z[0]), graded(Z[3] - Z[2])
    layers = [(lo, 1 / gl), (mid, 1), (hi, gh)]
    patch = lambda n, kind, f: "%s { type %s; faces ( %s ); }\n" % (n, kind, f)
    (case / "system/blockMeshDict").write_text(
        "FoamFile { version 2.0; format ascii; class dictionary; object blockMeshDict; }\nscale 1;\nvertices\n(\n"
        + "\n".join("(%g %g %g)" % p for p in v) + "\n);\nblocks\n(\n"
        + "\n".join("hex (%s) (%d %d %d) simpleGrading (1 1 %.5g)" % (" ".join(str(4 * i + j) for j in range(8)), nx, ny, n, g)
                    for i, (n, g) in enumerate(layers)) + "\n);\nboundary\n(\n"
        + patch("atmosphere", "patch", q(12, 13, 14, 15)) + patch("inlet", "patch", side(1, 2)) + patch("outlet", "patch", side(3, 0))
        + patch("bottom", "symmetryPlane", q(0, 3, 2, 1)) + patch("side", "symmetryPlane", side(0, 1))
        + patch("midPlane", "symmetryPlane", side(2, 3)) + ");\n")
    for i, b in enumerate(["-4 -2.2 -1.2) (3.5 0 1.2", "-3 -1.4 -.8) (2.8 0 .9", "-2.4 -.9 -.5) (2.2 0 .7",
                           "-1.9 -.6 -.3) (1.8 0 .45", "-1.6 -.42 -.2) (1.5 0 .3", "-1.4 -.32 -.13) (1.4 0 .16"], 1):
        swap(case / ("system/topoSetDict.%d" % i), (r"box\s+\(.*", "box (%s);" % b))
    swap(case / "system/snappyHexMeshDict", (r"DTC-scaled\.stl", "hull.stl"), (r"DTC-scaled\.eMesh", "hull.eMesh"),
         (r"locationInMesh .*;", "locationInMesh (2.0137 -1.0171 -.5073);"))
    swap(case / "system/surfaceFeatureExtractDict", (r"DTC-scaled\.stl", "hull.stl"))
    swap(case / "system/setFieldsDict", (r"999 999 0\.244", "999 999 0"))
    swap(case / "constant/hRef", (r"^value\s.*", "value 0;"))
    swap(case / "constant/transportProperties", (r"1\.09e-06", "%.4g" % NU), (r"998\.8", "%.5g" % RHO))
    k = 1.5 * (.006 * t["speed"]) ** 2
    swap(case / "0.orig/U", (r"^Umean .*", "Umean %.5g;" % t["speed"]), (r"^mUmean .*", "mUmean -%.5g;" % t["speed"]))
    swap(case / "0.orig/k", (r"^internalField.*", "internalField uniform %.4g;" % k))
    swap(case / "0.orig/omega", (r"^internalField.*", "internalField uniform %.4g;" % (k / (50 * NU))))
    swap(case / "0.orig/nut", (r"nutkRoughWallFunction", "nutkWallFunction"), (r"^\s*Ks\s.*", ""), (r"^\s*Cs\s.*", ""))
    a = math.radians(t["trim"]); X0, Z0 = 4.25 * IN, 14.56 * IN     # the tank's moment point
    swap(case / "system/controlDict", (r"rhoInf\s.*", "rhoInf %.5g;" % RHO),
         (r"CofR\s.*", "CofR (%.5f 0 %.5f);" % (X0 * math.cos(a) - Z0 * math.sin(a), X0 * math.sin(a) + Z0 * math.cos(a) - t["draft"])))
    common(case, job["iterations"])
