"""Draws and meshes one pole of a motor with V-shaped buried magnets, then finds its voltage and torque with field.py.

All lengths in metres, angles in degrees. The pole covers 360/poles degrees, starting at angle 0. The rotor's magnet axis sits in its middle.
"""
import math
import gmsh
import numpy as np
from field import Field, Steel


def rot(p, a): c, s = math.cos(a), math.sin(a); return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mesh_part(faces, frame, sizes, span, rings):
    """faces: list of (name, drawing function giving surface tags). frame: function giving the whole sector. Returns a part for Field."""
    occ, g = gmsh.model.occ, gmsh.model; whole = [(2, frame())]; tools = [(n, [(2, t) for t in f()]) for n, f in faces]
    flat = [t for _, ts in tools for t in ts]; out, m = occ.fragment(whole, flat); occ.synchronize(); name = {}
    for t in m[0]: name[t[1]] = "steel"
    k = len(whole)
    for n, ts in tools:
        for _ in ts:
            for t in m[k]: name[t[1]] = n
            k += 1
    name = {t: n for t, n in name.items() if n != "cut"}; everything = {t for _, t in g.getEntities(2)}; occ.remove([(2, t) for t in everything - set(name) if t], recursive=True); occ.synchronize()
    ang = lambda p: math.degrees(math.atan2(p[1], p[0])); lines = [t for _, t in g.getEntities(1)]; L, Rr = [], []
    for t in lines:
        q = [g.getValue(0, abs(p[1]), []) for p in g.getBoundary([(1, t)], oriented=False)]
        if len(q) == 2 and all(abs(ang(p)) < 1e-6 for p in q): L.append(t)
        if len(q) == 2 and all(abs(ang(p) - span) < 1e-6 for p in q): Rr.append(t)
    key = lambda t: sum(math.hypot(*g.getValue(0, p[1], [])[:2]) for p in g.getBoundary([(1, t)], oriented=False)); L.sort(key=key); Rr.sort(key=key); assert len(L) == len(Rr), (len(L), len(Rr))
    c, s = math.cos(math.radians(span)), math.sin(math.radians(span)); g.mesh.setPeriodic(1, Rr, L, [c, -s, 0, 0, s, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1])
    for n, h in sizes.items(): g.mesh.setSize(g.getBoundary([(2, t) for t, k in name.items() if k == n], recursive=True), h)
    for r, n, gap in rings:                                       # even steps on the gap circle
        for t in lines:
            if t in L or t in Rr: continue
            q = [g.getValue(0, p[1], []) for p in g.getBoundary([(1, t)], oriented=False)]
            if len(q) == 2 and all(abs(math.hypot(*p[:2]) - r) < 1e-9 for p in q): a = abs(ang(q[0]) - ang(q[1])); g.mesh.setTransfiniteCurve(t, round(n * a / span) + 1)
    g.mesh.generate(2); ids, xyz, _ = g.mesh.getNodes(); xyz = xyz.reshape(-1, 3)[:, :2]; tri, reg = [], []
    for t, n in name.items():
        for et, _, nod in zip(*g.mesh.getElements(2, t)):
            if et == 2: tri.append(nod.reshape(-1, 3)); reg += [n] * (len(nod) // 3)
    tri = np.vstack(tri); used, inv = np.unique(tri, return_inverse=True); pos = {int(t): i for i, t in enumerate(ids)}; xy = xyz[[pos[int(t)] for t in used]]; tri = inv.reshape(-1, 3)
    v = xy[tri]; e1, e2 = v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]; flip = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0] < 0; tri[flip] = tri[flip][:, ::-1]; r, t = np.hypot(*xy.T), np.degrees(np.arctan2(xy[:, 1], xy[:, 0]))
    left, right = np.flatnonzero(np.abs(t) < 1e-6), np.flatnonzero(np.abs(t - span) < 1e-6); left, right = left[np.argsort(r[left])], right[np.argsort(r[right])]; assert len(left) == len(right) and np.abs(r[left] - r[right]).max() < 1e-8
    ring = np.flatnonzero(np.abs(r - rings[0][0]) < 1e-8); ring = ring[np.argsort(t[ring])]; assert len(ring) == rings[0][1] + 1 and np.abs(np.diff(t[ring]) - span / rings[0][1]).max() < 1e-4
    return dict(xy=xy, tri=tri, region=np.array(reg), left=left, right=right, ring=ring, r=r)


class Motor:
    def __init__(s, d, steel, n=180, fine=1.0):
        s.d, s.n = d, n; span = s.span = 360 / d["poles"]; s.gapR = (d["stator_id"] / 2 + d["rotor_od"] / 2) / 2; q = s.per_pole = d["slots"] // d["poles"]; occ = gmsh.model.occ; h = 1e-3 * fine
        gmsh.initialize(interruptible=False); gmsh.option.setNumber("General.Terminal", 0); gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 1)
        try:
            gmsh.option.setNumber("Geometry.Tolerance", 1e-9); gmsh.option.setNumber("Geometry.ToleranceBoolean", 1e-9)
            def sector(r0, r1):
                a, b = 0, math.radians(span); p = [occ.addPoint(r * math.cos(t), r * math.sin(t), 0) for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))]; c = occ.addPoint(0, 0, 0)
                l = [occ.addLine(p[0], p[1]), occ.addCircleArc(p[1], c, p[2]), occ.addLine(p[2], p[3]), occ.addCircleArc(p[3], c, p[0])]; return occ.addPlaneSurface([occ.addCurveLoop(l)])
            def poly(pts): p = [occ.addPoint(x, y, 0) for x, y in pts]; return occ.addPlaneSurface([occ.addCurveLoop([occ.addLine(p[i], p[(i + 1) % len(p)]) for i in range(len(p))])])
            S = d["slot"]; Rs = d["stator_id"] / 2
            def slot(i, copper):
                a = math.radians((i + .5) * span / q); r0, r1, r2, r3 = Rs * math.cos(S["opening"] / 2 / Rs), Rs + S["lip"], Rs + S["lip"] + S["wedge"], Rs + S["depth"]; o, t, b = S["opening"] / 2, S["width_top"] / 2, S["width_bottom"] / 2; f = lambda pts: poly([rot(p, a) for p in pts])
                if not copper:                                  # the slot mouth follows the bore, so its first edge is an arc
                    p = [occ.addPoint(*rot(x, a), 0) for x in [(r0, -o), (r1, -o), (r2, -t), (r2, t), (r1, o), (r0, o)]]; return [occ.addPlaneSurface([occ.addCurveLoop([occ.addLine(p[j], p[j + 1]) for j in range(5)] + [occ.addCircleArc(p[5], occ.addPoint(0, 0, 0), p[0])])])]
                arc = [(r3 - b + b * math.cos(x), b * math.sin(x)) for x in np.linspace(-math.pi / 2, math.pi / 2, 9)]; return [f([(r2, -t)] + arc + [(r2, t)])]
            gmsh.model.add("stator"); st = mesh_part([(f"slot{i}", (lambda i: lambda: slot(i, 1))(i)) for i in range(q)] + [("air", lambda: [t for i in range(q) for t in slot(i, 0)]), ("gap_stator", lambda: [sector(s.gapR, Rs)])], lambda: sector(s.gapR, d["stator_od"] / 2), {"steel": 3.0 * h, **{f"slot{i}": 1.6 * h for i in range(q)}, "air": .5 * h, "gap_stator": .35 * h}, span, [(s.gapR, n, 0)])
            M = d["magnet"]; mid = math.radians(span / 2); half = math.radians(M["v_angle"] / 2)
            def side(u):                                        # one leg of the V: u = +1 or -1. Local x runs along the leg from the inner end, y through the magnet, outwards
                e = (math.cos(half), u * math.sin(half)); nrm = (math.sin(half), -u * math.cos(half)); o = (M["inner_r"], u * M["inner_offset"])
                return lambda x, y: rot((o[0] + e[0] * x + nrm[0] * y, o[1] + e[1] * x + nrm[1] * y), mid)
            def magnets(u): f = side(u); w, t = M["width"], M["thick"]; return [poly([f(0, 0), f(w, 0), f(w, t), f(0, t)])]
            def barriers():
                out = []
                for u in (1, -1):                               # corners as (sideways from the pole axis, outwards from the shaft)
                    for shape in d["barriers"]: out.append(poly([rot((y, u * x), mid) for x, y in shape]))
                    a, b, deep = d["notch"]; R = d["rotor_od"] / 2; t = [mid + u * math.radians(x) for x in ((a, b) if u > 0 else (b, a))]; c = occ.addPoint(0, 0, 0); p = [occ.addPoint(x * math.cos(y), x * math.sin(y), 0) for x, y in ((R - deep, t[0]), (R, t[0]), (R, t[1]), (R - deep, t[1]))]
                    out.append(occ.addPlaneSurface([occ.addCurveLoop([occ.addLine(p[0], p[1]), occ.addCircleArc(p[1], c, p[2]), occ.addLine(p[2], p[3]), occ.addCircleArc(p[3], c, p[0])])]))
                return out
            gmsh.model.add("rotor"); ro = mesh_part([("gap_rotor", lambda: [sector(d["rotor_od"] / 2, s.gapR)]), ("air", barriers), ("magnetA", lambda: magnets(1)), ("magnetB", lambda: magnets(-1))], lambda: sector(d["rotor_id"] / 2, s.gapR), {"steel": 3.0 * h, "magnetA": 1.2 * h, "magnetB": 1.2 * h, "air": .6 * h, "gap_rotor": .35 * h}, span, [(s.gapR, n, 0)])
        finally: gmsh.finalize()
        st["zero"] = np.flatnonzero(np.abs(st["r"] - d["stator_od"] / 2) < 1e-7); ro["zero"] = np.flatnonzero(np.abs(ro["r"] - d["rotor_id"] / 2) < 1e-7)
        s.f = Field([st, ro], {"steel": steel}, d["stack"], mu_magnet=M["mu_r"]); s.Br = np.zeros((len(s.f.tri), 2))
        for u, k in ((1, "magnetA"), (-1, "magnetB")): s.Br[s.f.region == k] = M["Br"] * np.array(rot((math.sin(half), -u * math.cos(half)), mid))
        s.slot_area = [s.f.area[s.f.region == f"slot{i}"].sum() for i in range(q)]; s.phase = d["phase_of_slot"]      # e.g. [("a", 1), ("a", 1), ("c", -1), ...]

    def run(s, k, i=None, magnets=True):
        """Rotor moved k steps. i: phase currents (A), a dict. Returns torque and the linked flux of each phase (Wb)."""
        J = np.zeros(len(s.f.tri)); N, par = s.d["conductors_per_slot"], s.d["parallel"]
        if i:
            for m, (ph, sg) in enumerate(s.phase): J[s.f.region == f"slot{m}"] = sg * i[ph] * N / par / s.slot_area[m]
        A = s.f.solve(k, J if i else None, s.Br if magnets else None); lam = dict(a=0.0, b=0.0, c=0.0)
        for m, (ph, sg) in enumerate(s.phase): lam[ph] += sg * s.f.mean_A(A, f"slot{m}") * N * s.f.depth * s.d["poles"] / par
        return s.f.torque(A, s.d["poles"], s.gapR, s.d["stator_id"] / 2), lam, A

    def dq(s, k, lam):
        """Turn three phases into the rotor's own two axes: d along the magnets, q a quarter cycle ahead."""
        th = s.angle(k); a = np.array([lam["a"], lam["b"], lam["c"]]); x = th - 2 * np.pi / 3 * np.arange(3); return 2 / 3 * (a * np.cos(x)).sum(), -2 / 3 * (a * np.sin(x)).sum()

    def angle(s, k): return s.zero + k / s.n * np.pi * s.turn

    def settle(s, step=None):
        """Find the magnet axis from the no-load flux, and the phase order from which way it turns."""
        s.f.start = None; ks = np.arange(0, 2 * s.n, step or s.n // 12); L = np.array([[*s.run(int(k))[1].values()] for k in ks]); c = L @ np.exp(1j * 2 * np.pi / 3 * np.arange(3)) * 2 / 3; w = np.unwrap(np.angle(c)); s.turn = 1 if w[-1] > w[0] else -1
        assert s.turn == 1, "phase order runs backwards; swap two phases"
        s.zero = float(np.mean(w - ks / s.n * np.pi)); s.flux = float(np.abs(np.mean(c * np.exp(-1j * (s.zero + ks / s.n * np.pi))))); return ks, L

    def currents(s, k, peak, ahead):
        """Balanced three-phase currents of the given peak, 'ahead' electrical radians beyond the magnet axis (90 degrees = all torque-making)."""
        x = s.angle(k) + ahead; return {p: peak * math.cos(x - j * 2 * math.pi / 3) for j, p in enumerate("abc")}
