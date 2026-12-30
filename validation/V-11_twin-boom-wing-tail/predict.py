"""V-11: predict lift, drag and pitching moment of NACA TN 1649's twin-boom wing and tail.

    source tools/setup/activate.sh && python validation/V-11_twin-boom-wing-tail/predict.py          print only
    ... predict.py --save      write the dated prediction files (refuses to overwrite them)

Reads only validation/library/T03_tn1649-twin-boom-wing-tail/inputs/. It never opens sealed/.

Method: a vortex-lattice model with one row of panels (Weissinger), in which every strip must carry
the lift that NeuralFoil gives for its wing section. So thickness, friction and the start of the stall
are included, and the wing, tail and fins feel each other. Small additions cover booms, nacelles and
windmilling propellers. Lengths are in model inches; forces are divided by dynamic pressure.
"""
import argparse, csv, json, pathlib, sys, time, warnings
from datetime import datetime
import numpy as np
warnings.filterwarnings("ignore")
HERE = pathlib.Path(__file__).resolve().parent
INPUTS = HERE.parent / "library/T03_tn1649-twin-boom-wing-tail/inputs"
GEO = {r["item"]: r["value"] for r in csv.DictReader(open(INPUTS / "geometry.csv", encoding="utf-8"))}
g = lambda name: float(GEO[name])
SREF, CREF = g("wing area") * 144, g("reference chord for pitching moment")     # sq in, in
C0, CT, YC = g("centre-section chord (constant)"), g("tip chord"), g("centre-section half width")
YT = YC + g("outer panel span, each side")
RE_PER_IN = 1.98e6 / CREF
A_GRID = np.arange(-14, 26.01, 0.5)

# Everything that the inputs do not give, or give only roughly. (value, plus-or-minus) used for the error band.
GUESS = dict(
    laminar=(1.0, None),        # 1: outer wing free to stay laminar, middle turbulent. See transition() for the band
    tail_z=(g("tailplane height above thrust line"), 1.0),
    tail_x=(g("tailplane reference line behind wing 0.20-chord line"), 15.48 / 4),   # is the line at half or quarter chord?
    centre_x=(g("moment centre behind root leading edge"), None),                     # second reading reported separately
    fin_chord=(24.0, 5.0),      # in; total area is known, shape is not
    nacelle_d=(8.5, 2.0),       # in; about 5 ft at full size, a usual size for a large engine
    boom_d=(5.5, 1.5),          # in; average behind the wing
    windmill_cd=(0.012, 0.007), # four windmilling propellers: 0.13 x disc area each (stopped-propeller rule of thumb)
    wake_dip=(1.6, 0.6),        # wake angle in units of CL / (pi AR)
)


def sections():
    """The four wing-section shapes, as AeroSandbox airfoils."""
    import aerosandbox as asb
    x = (1 - np.cos(np.linspace(0, np.pi, 90))) / 2
    tr = np.array([[float(v) for v in r.values()] for r in csv.DictReader(open(INPUTS / "section_trace.csv"))])
    offset = tr[(tr[:, 0] > .3) & (tr[:, 0] < .85), 3].mean()              # the drawing sits slightly low: remove it
    droop = np.interp(x, np.r_[0, .85, tr[tr[:, 0] > .855, 0], 1], np.r_[0, 0, tr[tr[:, 0] > .855, 3] - offset, tr[-1, 3] - offset - .0002])
    def make(thick, camber, name):
        return asb.Airfoil(name, coordinates=np.r_[np.c_[x, camber + thick / 2][::-1], np.c_[x, camber - thick / 2][1:]])
    base = lambda name, t: (lambda f: f.local_thickness(x) * t / f.max_thickness())(asb.Airfoil(name))
    traced = np.interp(x, np.r_[0, tr[:, 0], 1], np.r_[0, tr[:, 4], .001])
    lead = x < .0075; traced[lead] = tr[0, 4] * np.sqrt(x[lead] / .0075)
    return {"root": make(base("naca633018", .20), droop, "root"), "tip": make(base("naca653218", .18), droop, "tip"),
            "trace": make(traced, np.interp(x, np.r_[0, tr[:, 0], 1], np.r_[0, tr[:, 3] - offset, tr[-1, 3] - offset - .0002]), "trace"),
            "tail": asb.Airfoil("naca0010")}


_tables = {}
def table(shape, re, free, flap, secs):
    """Lift, drag and moment against angle for one section. Reynolds number is rounded to 5 steps per decade or so."""
    key = (shape, round(np.log(re) * 4) / 4, free, flap)
    if key not in _tables:
        import aerosandbox as asb
        cs = [asb.ControlSurface(name="f", hinge_point=.87, deflection=flap)] if flap else []
        t = 1.0 if free else .05
        r = secs[shape].get_aero_from_neuralfoil(alpha=A_GRID, Re=float(np.exp(key[1])), mach=.07, n_crit=9, xtr_upper=t, xtr_lower=t,
                                                 model_size="xxlarge", control_surfaces=cs)
        _tables[key] = np.array([r["CL"], r["CD"], r["CM"]])
    return _tables[key]


def segment(p, a, b):
    """Velocity at p from a straight vortex a to b of unit strength (Biot-Savart). Shapes broadcast."""
    r1, r2 = p - a, p - b; c = np.cross(r1, r2); n1, n2 = np.linalg.norm(r1, axis=-1), np.linalg.norm(r2, axis=-1)
    d = n1 * n2 * (n1 * n2 + (r1 * r2).sum(-1)); d = np.where(abs(d) < 1e-9, np.inf, d)
    return c * ((n1 + n2) / d)[..., None] / (4 * np.pi)


def ray(p, a, u):
    """Velocity at p from a straight vortex that starts at a and runs to infinity along the unit vector u."""
    r = p - a; n = np.linalg.norm(r, axis=-1); d = n * (n - (r * u).sum(-1)); d = np.where(abs(d) < 1e-9, np.inf, d)
    return np.cross(np.broadcast_to(u, r.shape), r) / d[..., None] / (4 * np.pi)


class Model:
    def __init__(self, section_set="standard", rules=True, transition="mixed", ideal=False, fine=1, **change):
        self.ideal, self.fine = ideal, fine      # ideal: friction-free flat sections, only for checking the lattice
        self.v = {k: v[0] for k, v in GUESS.items()} | change; self.rules, self.transition = rules, transition
        self.secs = sections(); self.root = "trace" if section_set == "trace" else "root"; self.tip = "trace" if section_set == "trace" else "tip"

    def mesh(self, tail):
        v = self.v; rows = []
        def strip(p1, p2, c1, c2, kind, twist, normal):      # p1, p2: leading-edge corners
            rows.append((np.array(p1, float), np.array(p2, float), c1, c2, kind, np.radians(twist), np.array(normal, float)))
        half = np.r_[np.linspace(0, g("flap span, total") / 2, 7 * self.fine + 1), np.linspace(g("flap span, total") / 2, YC, 4 * self.fine + 1)[1:], YC + (YT - YC) * np.sin(np.linspace(0, np.pi / 2, 18 * self.fine + 1))[1:]]
        ys = np.r_[-half[:0:-1], half]; ch = lambda y: C0 if abs(y) <= YC else C0 + (CT - C0) * (abs(y) - YC) / (YT - YC)
        dr = np.radians(g("outer panel dihedral")); z = lambda y: max(abs(y) - YC, 0) * np.tan(dr)
        for a, b in zip(ys[:-1], ys[1:]):
            m = np.sign(a + b) * dr if abs(a + b) / 2 > YC else 0
            strip([.2 * (C0 - ch(a)), a, z(a)], [.2 * (C0 - ch(b)), b, z(b)], ch(a), ch(b), "wing", 0, [0, -np.sin(m), np.cos(m)])
        if tail is not None:
            ct, bt = g("tailplane chord (constant)"), g("tailplane span"); xt = .2 * C0 + v["tail_x"] - ct / 2; yb = bt / 2      # the tail fits between the fins
            e = np.linspace(-yb, yb, 16 * self.fine + 1)
            for a, b in zip(e[:-1], e[1:]): strip([xt, a, v["tail_z"]], [xt, b, v["tail_z"]], ct, ct, "tail", tail, [0, 0, 1])
            h = g("fins, total area, both") * 144 / 2 / v["fin_chord"]; zs = v["tail_z"] + np.linspace(-h / 2, h / 2, 8 * self.fine + 1)
            for s in (-1, 1):
                for a, b in zip(zs[:-1], zs[1:]): strip([xt - 4, s * yb, a], [xt - 4, s * yb, b], v["fin_chord"], v["fin_chord"], "fin", 0, [0, -1, 0])
        return rows

    def solve(self, alpha, tail=0.0, flap=0.0, windmill=False):
        v = self.v; rows = self.mesh(tail); al = np.radians(alpha); n = len(rows); AR = g("aspect ratio"); X = np.array([1., 0, 0])
        kind = np.array([r[4] for r in rows]); c = np.array([(r[2] + r[3]) / 2 for r in rows]); tw = np.array([r[5] for r in rows]); N = np.array([r[6] for r in rows])
        q1 = np.array([r[0] + .25 * r[2] * X for r in rows]); q2 = np.array([r[1] + .25 * r[3] * X for r in rows])
        t1 = np.array([r[0] + r[2] * X for r in rows]); t2 = np.array([r[1] + r[3] * X for r in rows])
        mid = (q1 + q2) / 2; ctrl = mid + .5 * c[:, None] * X; span = q2 - q1; w = np.linalg.norm(span[:, 1:], axis=1); y = abs(mid[:, 1])
        Vinf = np.array([np.cos(al), 0, np.sin(al)]); wing, tl, fin = kind == "wing", kind == "tail", kind == "fin"
        # Section data for each strip
        tabs = []
        for i in range(n):
            if fin[i]: tabs.append(None); continue
            free = {"free": True, "forced": False}.get(self.transition, not (wing[i] and y[i] < YC))   # mixed: nacelles and booms trip the middle
            re = RE_PER_IN * c[i]
            if tl[i]: t = table("tail", re, free, 0, self.secs)
            else:
                f = flap if y[i] < g("flap span, total") / 2 else 0; s = max(0, (y[i] - YC) / (YT - YC))
                t = (1 - s) * table(self.root, re, free, f, self.secs) + s * table(self.tip, re, free, f, self.secs)
            t = t.copy()
            if self.rules: t[0] *= .94; t[1] *= 1.10                     # the project's allowances from V-07
            if self.ideal: t = np.array([2 * np.pi * np.radians(A_GRID), 0 * A_GRID, 0 * A_GRID])
            tabs.append(t)
        look = lambda i, a, k: np.interp(np.degrees(a), A_GRID, tabs[i][k])
        G, CL, eta, af = np.zeros(n), alpha * .08, 1.0, np.zeros(n)
        for outer in range(4):                                             # wake direction and tail wake loss depend on lift
            dip = al - v["wake_dip"] * CL / np.pi / AR; u = np.array([np.cos(dip), 0, np.sin(dip)])
            def induced(P):
                P = P[:, None, :]
                return segment(P, q1, q2) + segment(P, t1, q1) + segment(P, q2, t2) + ray(P, t2, u) - ray(P, t1, u)
            I34, I14 = induced(ctrl), induced(mid)
            D = (I34 * N[:, None, :]).sum(-1)
            Vloc = np.where(tl, np.sqrt(eta), 1.0)
            geo = np.where(fin, 0, np.where(wing, np.arcsin(N @ Vinf), al + tw))
            for it in range(80):                                           # Newton's method, slowed down near the stall
                af = geo + D @ G / Vloc + G / (np.pi * c * Vloc)             # section angle: all wash except the strip's own 2D part
                cl = np.array([2 * np.pi * af[i] if fin[i] else look(i, af[i], 0) for i in range(n)])
                up = np.array([2 * np.pi * (af[i] + .01) if fin[i] else look(i, af[i] + .01, 0) for i in range(n)])
                res = G - .5 * cl * c * Vloc; step = np.abs(res / c).max()
                if step < 1e-5: break
                J = np.eye(n) - (.5 * c * Vloc * (up - cl) / .01)[:, None] * (D / Vloc[:, None] + np.diag(1 / (np.pi * c * Vloc)))
                move = np.linalg.solve(J, -res); G = G + move * min(1, .15 / np.abs(move / c).max()) * (1 if it < 30 else .3)
            V14 = Vinf + np.einsum("ijk,j->ik", I14, G)
            F = 2 * G[:, None] * np.cross(V14, span)                          # force / q, per strip: rho V x Gamma
            cd = np.array([2 * .0055 * 1.25 if fin[i] else look(i, af[i], 1) for i in range(n)])
            d = V14 / np.linalg.norm(V14, axis=1)[:, None]; P = (cd * c * w * Vloc ** 2)[:, None] * d
            lift = lambda Q: -Q[0] * np.sin(al) + Q[2] * np.cos(al); drag = lambda Q: Q[0] * np.cos(al) + Q[2] * np.sin(al)
            CL = lift(F.sum(0)) / SREF
            if tail is not None:                                           # wake loss at the tail: Silverstein and Katzoff's formulas, recalled
                cd0 = look(np.argmin(np.where(wing, y, 9e9)), af[np.argmin(np.where(wing, y, 9e9))], 1); xi = (mid[tl, 0].mean() - C0) / C0
                zeta = .68 * np.sqrt(cd0 * (xi + .15)); loss = 2.42 * np.sqrt(cd0) / (xi + .3)
                off = abs(v["tail_z"] - (mid[tl, 0].mean() - C0) * np.tan(dip)) / C0
                eta = 1 - min(loss, .8) * np.cos(np.pi / 2 * off / zeta) ** 2 if off < zeta else 1.0
        cm = np.array([0 if fin[i] else look(i, af[i], 2) for i in range(n)]) * c ** 2 * w * Vloc ** 2
        T = F + P; ref = np.array([v["centre_x"], 0, 0]); r = mid - ref
        M = (r[:, 2] * T[:, 0] - r[:, 0] * T[:, 2]).sum() + cm.sum()
        total = T.sum(0); parts = dict(induced=drag(F.sum(0)) / SREF, wing_profile=drag(P[wing].sum(0)) / SREF, tail_and_fins=drag(P[~wing].sum(0)) / SREF)
        # Booms and nacelles: skin friction, flow across the sloping booms, and the nose-up moment of the nacelles.
        body = np.zeros(3); dn, db = v["nacelle_d"], v["boom_d"]; nose = g("propeller plane to rear of fin") - (.2 * C0 + v["tail_x"] + g("tailplane chord (constant)") / 2)
        wet = 4 * np.pi * dn * .8 * nose + 2 * .8 * np.pi * dn * .5 * C0 + 2 * np.pi * db * 100
        cf = .455 / np.log10(24.1 * 3.85 / 1.45e-5) ** 2.58; fr = wet * cf * 1.15 * 1.3 * (1.1 if self.rules else 1)
        lean = np.radians(g("boom angle to thrust line")) - dip; cross = 1.2 * 2 * 100 * db * np.sin(lean) * abs(np.sin(lean))
        body += fr * Vinf; body += cross * np.array([np.sin(np.radians(13)), 0, -np.cos(np.radians(13))])
        M += -(C0 + 45 - ref[0]) * -cross * np.cos(np.radians(13))
        munk = 4 * np.pi / 2 * dn ** 2 * 1.7 * nose; M += munk * al
        parts["booms_and_nacelles"] = drag(body) / SREF; total = total + body
        if windmill:
            wd = v["windmill_cd"] * SREF * (1.1 if self.rules else 1); disc = np.pi * (g("propeller diameter") / 2) ** 2; nf = 4 * disc * .12 * al
            f = wd * Vinf + nf * np.array([0, 0, 1.]); total = total + f; M += (nose + ref[0]) * nf; parts["propellers"] = drag(f) / SREF
        stalled = any(af[i] > np.radians(A_GRID[tabs[i][0].argmax()]) for i in range(n) if not fin[i])
        return dict(lifting_only=(lift(F.sum(0)) / SREF, (r[:, 2] * F[:, 0] - r[:, 0] * F[:, 2]).sum() / SREF / CREF), lift=lift(total) / SREF, drag=drag(total) / SREF, moment=M / SREF / CREF, stalled=bool(stalled), parts=parts, residual=float(step), eta=float(eta),
                    downwash=float(np.degrees((al + tw - af)[tl].mean())) if tail is not None else None)


def curve(model, runs):
    """Value and trust flag for each point in runs.csv. Each setting is solved once per angle."""
    done, out = {}, {}
    for r in runs:
        k = (float(r["angle_of_attack_deg"]), float(r["tail_angle_deg"]), float(r["flap_deg"]), r["propellers"] == "windmilling")
        if k not in done: done[k] = model.solve(k[0], k[1], k[2], k[3])
        out[r["point"]] = (done[k][{"lift": "lift", "drag": "drag", "pitching moment": "moment"}[r["coefficient_wanted"]]], done[k]["stalled"])
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--save", action="store_true"); a = ap.parse_args(); t0 = time.time()
    runs = list(csv.DictReader(open(INPUTS / "runs.csv", encoding="utf-8"))); P = [r["point"] for r in runs]
    base = curve(Model(), runs); raw = curve(Model(rules=False), runs); other = curve(Model(centre_x=g("moment centre, other possible reading")), runs)
    val = lambda c: np.array([c[p][0] for p in P]); mid = val(base); var = np.zeros(len(P)); effects = {}
    trials = {k: [Model(**{k: b + s * d}) for s in (-1, 1)] for k, (b, d) in GUESS.items() if d}
    trials |= {"transition": [Model(transition="free"), Model(transition="forced")], "section": [Model(section_set="trace")], "allowances": [Model(rules=False)]}
    want = np.array([r["coefficient_wanted"] for r in runs])
    for k, ms in trials.items():
        d = np.max([abs(val(curve(m, runs)) - mid) for m in ms], axis=0); var += d ** 2
        effects[k] = {c: round(float(np.sqrt((d[want == c] ** 2).mean())), 4) for c in ("lift", "drag", "pitching moment")}
    band = np.sqrt(var + np.where(want == "lift", .01, np.where(want == "drag", .002, .003)) ** 2)    # plus the reader's stated error
    print(json.dumps(effects, indent=1)); print(f"{time.time()-t0:.0f} s; worst residual checked separately")
    s = Model(); 
    for al in (0, 4, 8): r = s.solve(al, 0, 0); print(al, {k: v if not isinstance(v, float) else round(v, 4) for k, v in r.items() if k != "parts"}, {k: round(float(v), 5) for k, v in r["parts"].items()})
    if not a.save: return
    now = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    for name, c, what in (("prediction.csv", base, "with the V-07 allowances: main prediction"), ("prediction-no-allowance.csv", raw, "tools as they come, no allowance"),
                          ("prediction-other-centre.csv", other, "main method, moment centre 14.68 in behind the root leading edge")):
        f = HERE / name
        if f.exists(): sys.exit(f"{name} already exists. A saved prediction is never overwritten.")
        with open(f, "w", encoding="utf-8") as h:
            h.write(f"# saved {now}, V-11 predict.py, {what}\npoint,value,plus_or_minus,past_first_stall\n")
            for p, b in zip(P, band): h.write(f"{p},{c[p][0]:.4f},{b:.4f},{'yes' if c[p][1] else 'no'}\n")
    (HERE / "sensitivity.json").write_text(json.dumps(effects, indent=1) + "\n"); print("saved", now)


if __name__ == "__main__":
    main()
