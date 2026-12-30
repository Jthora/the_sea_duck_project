"""How much sunlight lands on the concept aircraft, and how much electricity its panels could make.

Reads the concept model's STL files, cuts the skin into cell-sized squares, removes places where panels
cannot go, then follows the sun through an average day of each month. Shade, curved skin, cell heat and
strings limited by their weakest cell are included. Direct and scattered light are kept apart throughout.

Run:   source tools/setup/activate.sh
       python models/energy/sun.py                     builds the shape, then writes sun_results.csv
       python models/energy/sun.py --stl output/concept/stl     uses shapes you already have
Takes about 40 seconds and 400 MB. Needs numpy. Axes: x nose to tail, y right, z up, metres.
Estimates are marked [est]. Change shared aircraft numbers in inputs.json, not here.
"""
import argparse, ast, csv, json, math, pathlib, subprocess, sys, tempfile
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
CONCEPT = HERE.parent / "concept" / "concept.py"
INPUTS = json.loads((HERE / "inputs.json").read_text())
LEVELS = ("low", "mid", "high")

def given(name, level="mid"):
    e = INPUTS[name]
    return e.get({"mid": "value"}.get(level, level), e["value"])

def concept_sizes():
    """Read the plain numbers at the top of concept.py without importing its CAD library."""
    out = {}
    for n in ast.parse(CONCEPT.read_text()).body:
        if isinstance(n, ast.Assign):
            names = n.targets[0].elts if isinstance(n.targets[0], ast.Tuple) else n.targets
            vals = n.value.elts if isinstance(n.value, ast.Tuple) else [n.value]
            for k, v in zip(names, vals):
                if isinstance(v, ast.Constant): out[k.id] = v.value
    return out

K = concept_sizes(); B = K["SPAN"]
HULL_HALF = 0.074 * B             # m, widest shoulder in the concept hull table

# ---------------------------------------------------------------- sunlight
# NASA POWER, power.larc.nasa.gov, community RE, fetched 2026-12-29. Each month: flat-ground total, scattered on
# flat ground, direct facing the sun (kWh/m2/day); then air temperature (C), wind at 10 m (m/s), ground reflectance.
# mean = 2001-2025 climatology. poor and good = average of the days ranked 5-15% and 85-95% by total, 2016-2025.
SITES = {
 "galapagos": {"lat": -0.74, "lon": -90.31,
  "mean": [(5.77,2.15,4.78),(6.17,2.18,5.10),(6.59,2.10,5.69),(6.19,2.06,5.26),(5.69,1.99,4.93),(5.19,2.03,4.26),(5.02,2.08,3.86),(5.34,2.14,4.00),(5.53,2.20,4.06),(5.85,2.25,4.58),(5.70,2.24,4.51),(5.49,2.27,4.23)],
  "poor": [(4.73,2.44,3.0),(5.08,2.52,3.17),(5.27,2.49,3.22),(5.1,2.43,3.2),(4.56,2.23,2.96),(4.18,2.15,2.58),(4.18,2.11,2.53),(4.51,2.1,3.05),(4.76,2.22,3.1),(4.88,2.31,3.08),(4.62,2.22,3.11),(4.56,2.36,2.89)],
  "good": [(6.85,1.68,7.12),(7.08,1.91,6.84),(7.28,1.77,7.17),(6.94,1.84,6.72),(6.44,1.71,6.38),(6.12,1.69,6.19),(5.92,1.81,5.65),(6.31,1.9,5.8),(6.46,2.18,5.44),(6.79,2.05,6.23),(6.86,1.82,6.89),(6.47,1.87,6.31)],
  "air": [25.0,26.2,26.3,25.9,24.9,23.8,22.8,21.8,21.7,22.0,22.6,23.6], "wind": [4.2,3.2,3.0,3.2,4.4,5.0,5.3,5.5,5.5,5.3,5.3,4.9], "ground": .07},
 "st_louis": {"lat": 38.63, "lon": -90.20,
  "mean": [(2.09,.94,3.15),(2.80,1.26,3.39),(3.76,1.65,3.70),(5.03,1.99,4.60),(5.64,2.47,4.39),(6.42,2.55,5.21),(6.28,2.46,5.16),(5.57,2.24,4.76),(4.75,1.67,5.14),(3.44,1.20,4.56),(2.40,.91,3.76),(1.81,.83,2.88)],
  "poor": [(.77,.62,.35),(.99,.79,.39),(1.35,1.08,.31),(1.96,1.54,.4),(2.76,2.13,.49),(3.93,2.78,1.21),(3.72,2.55,1.23),(3.4,2.46,.93),(2.76,2.01,.96),(1.24,1.01,.29),(.89,.71,.38),(.71,.58,.27)],
  "good": [(3.24,.84,6.4),(4.58,1.0,7.62),(5.99,1.24,8.46),(7.31,1.33,9.45),(7.92,1.79,8.93),(8.41,1.32,10.28),(7.83,1.76,8.62),(7.08,1.68,8.0),(6.26,1.38,8.03),(4.99,.79,8.26),(3.63,.66,7.21),(2.84,.53,6.72)],
  "air": [-1.0,.6,6.9,13.4,18.7,23.7,25.8,25.0,21.0,13.8,6.9,1.4], "wind": [4.4,4.4,4.4,4.5,3.7,3.1,2.7,2.7,3.0,3.7,4.1,4.1], "ground": .15},
 "bergen": {"lat": 60.39, "lon": 5.32,
  "mean": [(.23,.19,.46),(.78,.52,1.27),(1.86,1.13,2.24),(3.47,1.93,3.53),(4.86,2.63,4.31),(5.18,2.87,4.14),(4.64,2.75,3.45),(3.57,2.21,2.90),(2.16,1.36,2.20),(1.08,.69,1.58),(.36,.27,.73),(.136,.12,.255)],
  "poor": [(.13,.13,.06),(.33,.32,.11),(.84,.79,.14),(1.91,1.71,.41),(2.77,2.28,.72),(2.68,2.28,.43),(2.56,2.18,.38),(1.76,1.54,.33),(.98,.91,.17),(.4,.38,.12),(.16,.16,.08),(.09,.09,.02)],
  "good": [(.42,.3,1.05),(1.35,.67,3.11),(3.12,1.15,5.77),(5.4,1.59,8.3),(6.88,1.99,9.31),(7.26,2.28,9.01),(6.66,2.61,7.61),(5.17,2.13,6.6),(3.69,1.53,5.68),(1.9,.93,3.57),(.68,.41,1.73),(.21,.17,.61)],
  "air": [-2.0,-2.1,-.3,3.8,8.0,11.7,14.1,13.5,10.2,5.8,1.8,-.8], "wind": [3.8,3.4,3.1,2.7,2.6,2.4,2.3,2.4,2.9,3.0,3.3,3.5], "ground": .09}}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
DAYS = np.array([31,28,31,30,31,30,31,31,30,31,30,31])
MID_DAY = [17,47,75,105,135,162,198,228,258,288,318,344]   # day of year nearest each month's average sun path
STEP = 0.5                                                 # hours
HOURS = np.arange(STEP / 2, 24, STEP)                      # solar time: the sun is highest at 12
HEADINGS = np.arange(0, 360, 45)

# ---------------------------------------------------------------- panels and losses
HEAT_LOSS = 0.0038     # per C above 25 C, Solbian and MiaSole data sheets quoted in future-energy report 5
KEEP = {"low": .74, "mid": .84, "high": .92}  # [est] left after dirt or salt, wiring, controllers and mid-life ageing
MOORED_SALT = .98      # [est] extra salt film when moored
GLANCING = .05         # ASHRAE-type loss at shallow angles: 1 - .05 (1/cos - 1). Usual textbook value [est]
SCATTER_KEEP = .95     # [est] the same loss averaged over the sky
BACKED = (-2.81, -.0455)   # Sandia cell heat model, panel with an insulated back (King 2004, pvpmc.sandia.gov)
CRUISE_ALT = 3000.0    # m
CLEAR_SCATTER = .06    # [est] scattered light on flat ground as a share of direct light, clear sky at 3,000 m
CLOUD_BELOW = .3       # [est] average reflectance of sea and broken cloud seen from above
BATTERY_RETURN = .90    # [est] energy out of a battery over solar energy put in
FULL_WING_DRAG = {"low": .03, "mid": .01, "high": .0}      # [est] added share of drag at 34 m2, future-energy report 5

# Where panels cannot go. Fractions of chord or span, or metres. All [est]; see the report.
# low = cautious layout, mid = planning layout, high = nearly everything that could carry a cell.
LAYOUT = {
 "leading_edge":   {"low": .20, "mid": .15, "high": .10},   # front share of chord: curve, de-icing, grit
 "control_start":  {"low": .70, "mid": .72, "high": .75},   # flaps and ailerons behind this share of chord
 "tip_start":      {"low": .45, "mid": .47, "high": .48},   # share of span from the centreline: lightning, curve
 "hot_margin":     {"low": K["PROP_D"] * B / 2 - .0325 * B, "mid": .30, "high": .15},  # m each side of a nacelle. low = whole propeller wash
 "wing_walk":      {"low": .60, "mid": .50, "high": .30},   # m beside the hull
 "roof_walk":      {"low": .60, "mid": .50, "high": .30},   # m wide along the roof
 "prop_plane":     {"low": 1.0, "mid": .50, "high": .30},   # m each side of the propeller plane: thrown ice and stones
 "cockpit_end":    {"low": .180, "mid": .165, "high": .150},# share of span from the nose
 "roof_end":       {"low": .46, "mid": .50, "high": .54},   # ramp machinery and narrowing roof behind this
 "roof_level":     {"low": .85, "mid": .71, "high": .50},   # smallest upward part of the skin direction
 "wing_fittings":  {"low": .20, "mid": .15, "high": .08},   # caps, tank doors, lights, gaps, awkward corners
 "roof_fittings":  {"low": .35, "mid": .20, "high": .12}}   # hatches, antennas, vents, life-raft door

CELL = .125            # m, one common silicon cell
ROW = 10               # cells side by side along the span share one bypass diode
TILE = 4               # rows in a tile. Each tile has its own small controller, about 0.5 x 1.25 m


def read_stl(path):
    t = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    return np.fromfile(path, t, offset=84)["v"].astype(float)

def load(stl):
    """Join touching pieces so that they do not shade each other at the seams."""
    group = lambda n: next((g for k, g in (("hull", "hull"), ("wing", "wing"), ("nacelle", "nacelle"), ("spinner", "nacelle"), ("boom", "boom"),
                                            ("fin", "fin"), ("tail", "tailplane"), ("float", "float"), ("strut", "strut")) if n.startswith(k)), None)
    solids, blades = {}, []
    for f in sorted(pathlib.Path(stl).glob("*.stl")):
        v = read_stl(f)
        if f.stem.startswith("blade"): blades.append(v)
        else:
            side = "_left" if f.stem.endswith("left") and "wing" not in f.stem else "_right" if f.stem.endswith("right") and "wing" not in f.stem else ""
            solids.setdefault(group(f.stem) + side, []).append((f.stem, v))
    return solids, np.concatenate(blades)


def cells_along(solids, axis):
    """Cell-sized squares on skin that can be reached along one axis without starting inside another part.

    axis 2 looks at skin facing up, axis 1 at skin facing sideways.
    """
    a, b = (0, 1) if axis == 2 else (0, 2)
    hits = []                                      # ray column, ray row, depth, part number, normal
    names = [(g, n) for g, L in solids.items() for n, _ in L]
    for k, (g, n) in enumerate(names):
        v = dict(solids[g])[n]
        nrm = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); size = np.linalg.norm(nrm, axis=1)
        ok = size > 1e-10; v, nrm = v[ok], nrm[ok] / size[ok, None]
        lo = np.ceil((v[:, :, [a, b]].min(1) + 1e-5) / CELL - .5).astype(int); hi = np.floor((v[:, :, [a, b]].max(1) + 1e-5) / CELL - .5).astype(int)
        for i in np.where((hi >= lo).all(1) & (abs(nrm[:, axis]) > 1e-6))[0]:
            gx, gy = np.meshgrid(np.arange(lo[i, 0], hi[i, 0] + 1), np.arange(lo[i, 1], hi[i, 1] + 1), indexing="ij")
            p = np.stack([(gx.ravel() + .5) * CELL - 1e-5, (gy.ravel() + .5) * CELL - 1e-5], 1)
            q = v[i][:, [a, b]]; e1, e2, d = q[1] - q[0], q[2] - q[0], p - q[0]
            det = e1[0] * e2[1] - e1[1] * e2[0]
            s = (d[:, 0] * e2[1] - d[:, 1] * e2[0]) / det; t = (e1[0] * d[:, 1] - e1[1] * d[:, 0]) / det
            m = (s >= 0) & (t >= 0) & (s + t <= 1)
            w = v[i][0, axis] + s * (v[i][1, axis] - v[i][0, axis]) + t * (v[i][2, axis] - v[i][0, axis])
            for u, r, z in zip(gx.ravel()[m], gy.ravel()[m], w[m]): hits.append((u, r, z, k, *nrm[i]))
    H = np.array(hits); H = H[np.lexsort((H[:, 2], H[:, 1], H[:, 0]))]
    keep, out = [], {}
    start = np.r_[0, np.where(np.any(np.diff(H[:, :2], axis=0) != 0, axis=1))[0] + 1, len(H)]
    for s, e in zip(start, start[1:]):
        ray = H[s:e]
        for r in ray:
            n = r[4 + axis]
            # Up-facing means within 60 degrees of straight up. Sideways means neither up nor down, so no skin counts twice.
            if (n <= .5) if axis == 2 else (abs(n) < .5 or abs(r[6]) > .5): continue
            inside = any((ray[(ray[:, 3] == k) & (ray[:, 2] > r[2])].shape[0]) % 2 for k in set(ray[:, 3]) - {r[3]})
            if not inside: keep.append(np.r_[r, any(ray[ray[:, 3] != r[3], 2] > r[2])])
    R = np.array(keep); P = np.zeros((len(R), 3)); P[:, a] = (R[:, 0] + .5) * CELL; P[:, b] = (R[:, 1] + .5) * CELL; P[:, axis] = R[:, 2]
    part = np.array([names[int(k)][0] for k in R[:, 3]])
    N = R[:, 4:7]; area = CELL ** 2 / abs(N[:, axis])
    return P, N, area, part, R[:, 7] > 0            # the last item: is another part directly above?


class Shade:
    """Which cells the sun can see. Every surface is sprayed with points, then viewed from the sun."""
    PIX = .10
    def __init__(self, solids, blades, seed=1):
        rng = np.random.default_rng(seed); self.names = list(solids); pts, tag = [], []
        def spray(v, per_m2=900):
            ar = np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1) / 2; n = int(ar.sum() * per_m2)
            i = rng.choice(len(v), n, p=ar / ar.sum()); r1, r2 = np.sqrt(rng.random(n)), rng.random(n)
            return v[i, 0] * (1 - r1)[:, None] + v[i, 1] * (r1 * (1 - r2))[:, None] + v[i, 2] * (r1 * r2)[:, None]
        for k, g in enumerate(self.names):
            q = spray(np.concatenate([v for _, v in solids[g]])); pts.append(q); tag.append(np.full(len(q), k))
        nrm = np.cross(blades[:, 1] - blades[:, 0], blades[:, 2] - blades[:, 0]) / 2
        R = K["PROP_D"] * B / 2
        self.blade_share = abs(nrm[:, 0]).sum() / 2 / (2 * math.pi * R * R)    # part of the propeller disc that is blade
        for s in (1, -1):
            n = int(math.pi * R * R * 900); r, t = R * np.sqrt(rng.random(n)), rng.random(n) * 2 * math.pi
            pts.append(np.stack([np.full(n, K["PROP_X"] * B), s * K["BOOM_Y"] * B + r * np.cos(t), K["ENGINE_Z"] * B + r * np.sin(t)], 1))
            tag.append(np.full(n, len(self.names)))
        self.P, self.tag = np.concatenate(pts), np.concatenate(tag)

    def view(self, sun, P, N, part):
        """Share of direct light reaching each cell, 0 to 1, for a sun direction in aircraft axes."""
        u = np.cross(sun, [0, 0, 1.0] if abs(sun[2]) < .9 else [1.0, 0, 0]); u /= np.linalg.norm(u); w = np.cross(sun, u)
        A = np.stack([u, w, sun]); S, C = self.P @ A.T, (P + .01 * N) @ A.T
        o = np.minimum(S[:, :2].min(0), C[:, :2].min(0)) - .5
        ij, cj = ((S[:, :2] - o) / self.PIX).astype(int), ((C[:, :2] - o) / self.PIX).astype(int)
        nx, ny = np.maximum(ij.max(0), cj.max(0)) + 1; T = len(self.names) + 1
        buf = np.full(T * nx * ny, -1e9); np.maximum.at(buf, self.tag * nx * ny + ij[:, 0] * ny + ij[:, 1], S[:, 2])
        D = buf.reshape(T, -1)[:, cj[:, 0] * ny + cj[:, 1]]
        D[part, np.arange(len(P))] = -1e9                       # a part never shades itself here; its own angle does that
        lit = (D[:-1].max(0) <= C[:, 2] + .08).astype(float)
        return lit * (1 - self.blade_share * (D[-1] > C[:, 2] + .03))

    def table(self, P, N, part):
        """View from 648 directions, in 10-degree steps around and 5-degree steps up."""
        self.az, self.el = np.arange(0, 360, 10.), np.arange(2.5, 90, 5.)
        V = np.zeros((36, 18, len(P)), np.float32); k = np.array([self.names.index(p) for p in part])
        for i, a in enumerate(np.radians(self.az)):
            for j, e in enumerate(np.radians(self.el)):
                V[i, j] = self.view(np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)]), P, N, k)
        a, e = np.meshgrid(np.radians(self.az), np.radians(self.el), indexing="ij")
        dirs = np.stack([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)], -1)
        solid_angle = np.radians(10) * (np.sin(e + np.radians(2.5)) - np.sin(e - np.radians(2.5)))
        self.V = V
        self.sky = np.einsum("ijn,ijn,ij->n", V, np.maximum(0, dirs @ N.T), solid_angle) / math.pi   # share of an even sky that is seen
        return self

    def look(self, s):
        """Blend the table for sun directions s of shape (..., 3)."""
        a = (np.degrees(np.arctan2(s[..., 1], s[..., 0])) % 360) / 10; e = np.clip((np.degrees(np.arcsin(np.clip(s[..., 2], -1, 1))) - 2.5) / 5, 0, 17)
        i, j = np.floor(a).astype(int) % 36, np.minimum(np.floor(e).astype(int), 16); fa, fe = (a % 1)[..., None], (e - j)[..., None]
        V = self.V; i2 = (i + 1) % 36
        return (1 - fa) * ((1 - fe) * V[i, j] + fe * V[i, j + 1]) + fa * ((1 - fe) * V[i2, j] + fe * V[i2, j + 1])


def sun_path(lat, month, hours=HOURS):
    """Sun direction as east, north, up at each solar hour."""
    d = math.radians(23.45 * math.sin(math.radians(360 * (284 + MID_DAY[month]) / 365))); f = math.radians(lat); w = np.radians(15 * (hours - 12))
    return np.stack([-np.cos(d) * np.sin(w), np.cos(f) * math.sin(d) - np.sin(f) * math.cos(d) * np.cos(w), np.sin(f) * math.sin(d) + np.cos(f) * math.cos(d) * np.cos(w)], -1)

def to_aircraft(s, heading, bank=0.0):
    """Turn a world direction into aircraft axes. Positive bank lowers the right wing."""
    h, k = math.radians(heading), math.radians(bank)
    nose, right = s[:, 0] * math.sin(h) + s[:, 1] * math.cos(h), s[:, 0] * math.cos(h) - s[:, 1] * math.sin(h)
    return np.stack([-nose, right * math.cos(k) - s[:, 2] * math.sin(k), s[:, 2] * math.cos(k) + right * math.sin(k)], -1)

def air_mass(up):
    z = np.degrees(np.arccos(np.clip(up, 0.0, 1))); return 1 / (np.maximum(up, 0) + .50572 * (96.07995 - z) ** -1.6364)

def clear_direct(up, km, month):
    """Clear-sky direct light, W/m2. Fit from pveducation.org, 'Air Mass', good to a few kilometres up."""
    a = .14 * km
    return np.where(up > 0, 1353 * (1 + .033 * math.cos(2 * math.pi * MID_DAY[month] / 365)) * ((1 - a) * .7 ** (air_mass(up) ** .678) + a), 0)

def light(site, month, sky, state):
    """Direct (facing the sun) and scattered (on flat ground) light by time step, W/m2.

    Direct light is scaled so that direct on flat ground plus scattered equals the published total: nothing is counted twice.
    """
    S = SITES[site]; up = sun_path(S["lat"], month)[:, 2]; day = up > 0
    def surface(kind):
        total, scat, direct = S[kind][month]
        d = np.where(day, up, 0); d = 1000 * scat * d / (d.sum() * STEP)
        shape = clear_direct(up, 0, month); raw = 1000 * direct * shape / (shape.sum() * STEP)
        flat = (raw * np.maximum(up, 0)).sum() * STEP / 1000
        fix = (total - scat) / flat
        return raw * fix, d, (flat + scat) / total - 1
    if state != "cruise": return surface(sky)
    d0, s0, r = surface("mean"); d1 = clear_direct(up, CRUISE_ALT / 1000, month); s1 = CLEAR_SCATTER * d1
    w = {"poor": 0., "mean": .5, "good": 1.}[sky]   # poor = as cloudy as the ground; good = no cloud above; mean = halfway [est]
    return d0 * (1 - w) + d1 * w, s0 * (1 - w) + s1 * w, r


def layout(P, N, area, part, covered, level):
    """Usable area of every cell, and what each deduction removed, in the order applied."""
    L = {k: v[level] for k, v in LAYOUT.items()}; x, y = P[:, 0], abs(P[:, 1]); nz = N[:, 2]
    f = np.clip((y / B - K["BOOM_Y"]) / (.485 - K["BOOM_Y"]), 0, 1); chord = B * (K["ROOT"] + f * (K["TIP"] + .002 - K["ROOT"]))
    along = (x - K["WING_X"] * B) / chord + .25
    wing, hull, tail, boom = (np.char.startswith(part, k) for k in ("wing", "hull", "tail", "boom"))
    left, log = area.copy(), []
    def cut(name, where, share=1.0):
        lost = left * where * share; left[:] -= lost
        for k in sorted(set(part)):
            v = lost[part == k].sum()
            if v > 5e-3: log.append((k, name, v))
    cut("directly under another part", covered)
    cut("wing tips", wing & (y > L["tip_start"] * B)); cut("leading edge", wing & (along < L["leading_edge"]))
    cut("flaps and ailerons", wing & (along > L["control_start"]))
    cut("hot or oily strip beside engines, or propeller wash", wing & (abs(y - K["BOOM_Y"] * B) < .0325 * B + L["hot_margin"]))
    cut("wing walkway", wing & (y > HULL_HALF) & (y < HULL_HALF + L["wing_walk"])); cut("roof walkway", (wing | hull) & (y < L["roof_walk"] / 2))
    cut("nose, windows and cockpit roof", hull & (x < L["cockpit_end"] * B)); cut("propeller plane", hull & (abs(x - K["PROP_X"] * B) < L["prop_plane"]))
    cut("rear roof over ramp machinery", hull & (x > L["roof_end"] * B)); cut("roof edge too steep", hull & (nz < L["roof_level"]))
    if level == "high":
        t = (x - (.80 - .25 * .057) * B) / (.057 * B)
        cut("tail edges and elevator", tail & ((t < .15) | (t > .65))); cut("boom sides and hot front end", boom & ((nz < .85) | (x < .50 * B)))
    else: cut("tail: balance and flutter", tail); cut("booms: narrow and curved", boom)
    cut("engine covers, fins, floats and struts", ~(wing | hull | tail | boom))
    cut("caps, doors, lights and gaps", wing, L["wing_fittings"]); cut("hatches, antennas and vents", hull, L["roof_fittings"])
    if level == "high": cut("caps, doors, lights and gaps", tail | boom, L["wing_fittings"])
    return left, log


class Wiring:
    """Groups cells into rows (one bypass diode each) and tiles (one controller each)."""
    def __init__(self, P, use, part, mode):
        self.mode = mode; self.i = np.where(use > 0)[0]; P, part = P[self.i], part[self.i]; self.a = use[self.i]
        side = (P[:, 1] > 0).astype(int); col = np.floor(abs(P[:, 1]) / CELL / ROW).astype(int); row = np.floor(P[:, 0] / CELL).astype(int)
        if mode == "half-wing string": tile = [f"{p}{s}" for p, s in zip(part, side)]
        else: tile = [f"{p}{s}_{c}_{r // TILE}" for p, s, c, r in zip(part, side, col, row)]
        _, self.tile = np.unique(tile, return_inverse=True); self.nt = self.tile.max() + 1
        rows, self.row = np.unique(np.stack([self.tile, row], 1) if mode != "half-wing string" else np.stack([self.tile, self.tile], 1), axis=0, return_inverse=True)
        self.row = self.row.ravel(); self.nr = len(rows); self.order = np.argsort(self.row, kind="stable"); self.first = np.r_[0, np.where(np.diff(self.row[self.order]))[0] + 1]
        self.ra = np.bincount(self.row, self.a); t = rows[:, 0]; c = np.bincount(t); self.pad = np.full((self.nt, c.max()), self.nr); n = np.zeros(self.nt, int)
        for r, k in enumerate(t): self.pad[k, n[k]] = r; n[k] += 1
    def watts(self, G):
        """Light on cells (..., n) in W/m2 -> watts of light turned into useful current, per tile."""
        if self.mode == "every cell alone": return (G * self.a) @ np.eye(self.nt)[self.tile] if self.nt < 400 else np.stack([np.bincount(self.tile, r) for r in (G * self.a).reshape(-1, G.shape[-1])]).reshape(*G.shape[:-1], -1)
        r = np.minimum.reduceat(G[..., self.order], self.first, axis=-1)          # a row carries only what its darkest cell allows
        z = np.zeros(r.shape[:-1] + (1,)); r = np.concatenate([r, z], -1)[..., self.pad]; a = np.r_[self.ra, 0][self.pad]
        if self.mode == "tile, no bypass": return np.where(a > 0, r, 1e9).min(-1) * a.sum(-1)
        o = np.argsort(-r, -1); return (np.take_along_axis(r, o, -1) * np.cumsum(np.take_along_axis(np.broadcast_to(a, r.shape), o, -1), -1)).max(-1)   # best choice of rows to bypass


def cruise_air(speed_kt, sea_level_c):
    """Air density, speed, air temperature and cooling (W/m2/K) for turbulent flow over a flat skin, 1.5 m back."""
    T = 288.15 - .0065 * CRUISE_ALT; rho = 1.225 * (T / 288.15) ** 4.2559; V = speed_kt * .514444
    mu = 1.458e-6 * T ** 1.5 / (T + 110.4); k = .0241 * (T / 273.15) ** .82; Re = rho * V * 1.5 / mu
    return rho, V, sea_level_c - .0065 * CRUISE_ALT, .0296 * Re ** .8 * .71 ** (1 / 3) * k / 1.5


class Model:
    def __init__(self, stl, speed=115.):
        self.solids, blades = load(stl); self.speed = speed
        top, side = cells_along(self.solids, 2), cells_along(self.solids, 1)
        self.P, self.N, self.area, self.part, self.covered = (np.concatenate(z) for z in zip(top, side)); self.top = np.arange(len(self.P)) < len(top[0])
        self.shade = Shade(self.solids, blades).table(self.P, self.N, self.part)
        self.use = {l: np.where(self.top, layout(self.P, self.N, self.area, self.part, self.covered, l)[0], 0) for l in LEVELS}
        self.cuts = {l: layout(*(z[self.top] for z in (self.P, self.N, self.area, self.part, self.covered)), l)[1] for l in LEVELS}
        self.wire = {}

    def beam(self, site, month, cells, headings=HEADINGS, bank=0., shaded=True, glancing=True):
        """Direct light on each cell per W/m2 of sun-facing light: (heading, time, cell)."""
        s = sun_path(SITES[site]["lat"], month); up = s[:, 2] > 0; out = np.zeros((len(headings), len(s), len(cells)), np.float32)
        for i, h in enumerate(headings):
            b = to_aircraft(s[up], h, bank); c = np.maximum(b @ self.N[cells].T, 0)
            if glancing: c = c * np.clip(1 - GLANCING * (1 / np.maximum(c, .05) - 1), 0, 1)
            if shaded: c = c * self.shade.look(b)[..., cells]
            out[i, up] = c
        return out

    def even(self, site, state, cells, shaded=True, glancing=True):
        """Scattered light per W/m2 of scattered light, and reflected light per W/m2 of flat-ground total."""
        n = self.N[cells, 2]; g = SITES[site]["ground"] if state != "cruise" else CLOUD_BELOW; k = SCATTER_KEEP if glancing else 1
        return k * (self.shade.sky[cells] if shaded else (1 + n) / 2), k * g * (1 - n) / 2

    def light_on(self, site, month, sky, state, cells, beam=None, **kw):
        d, s, _ = light(site, month, sky, state); up = np.maximum(sun_path(SITES[site]["lat"], month)[:, 2], 0)
        beam = self.beam(site, month, cells, **kw) if beam is None else beam
        e, r = self.even(site, state, cells, kw.get("shaded", True), kw.get("glancing", True))
        return beam * d[None, :, None] + s[None, :, None] * e + (s + d * up)[None, :, None] * r

    def power(self, site, month, sky, state, level, beam=None, mode=None, heat=True, **kw):
        """Panel output in watts: (heading, time, tile), with the wiring used."""
        mode = mode or {"low": "tile, no bypass", "mid": "tile with bypass", "high": "every cell alone"}[level]
        key = (level, mode)
        if key not in self.wire: self.wire[key] = Wiring(self.P, self.use[level], self.part, mode)
        w = self.wire[key]; G = self.light_on(site, month, sky, state, w.i, beam, **kw); W = w.watts(G)
        tile_area = np.bincount(w.tile, w.a); mean = W / tile_area; air = SITES[site]["air"][month]
        if state == "cruise":
            _, V, t, h = cruise_air(self.speed, air); hot = t + .89 * V * V / 2010 + mean * .8 / h      # 0.8 of the light becomes heat [est]
        else: hot = air + mean * math.exp(BACKED[0] + BACKED[1] * SITES[site]["wind"][month])
        self.hot = hot
        out = W * given("panel_efficiency", level) * KEEP[level] * (MOORED_SALT if state == "moored" else 1)
        return out * (1 - HEAT_LOSS * (hot - 25)) if heat else out

    def carry(self, level):
        """Electric power needed to carry the panels in cruise, W, from added weight and added drag."""
        rho, V, _, _ = cruise_air(self.speed, 15); q = .5 * rho * V * V; W = given("mass_kg") * 9.80665; a = self.use[level].sum()
        m = a * given("panel_mass_kg_m2", {"low": "high", "high": "low"}.get(level, level)); eff = given("propeller_efficiency") * given("electric_drive_efficiency")
        k = q * math.pi * given("span_m") ** 2 * given("span_efficiency"); D0, Di = q * given("drag_area_m2"), W * W / k
        dW = ((W + m * 9.80665) ** 2 - W * W) / k * V / eff
        return m, dW, (D0 + Di) * FULL_WING_DRAG[level] * a / 34 * V / eff, (D0 + Di) * V / eff


def exact_view(M, sun, cells):
    """Slow, separate ray test of the same question, for checking Shade."""
    ans = np.ones(len(cells))
    for j, c in enumerate(cells):
        for g, L in M.solids.items():
            if g == M.part[c]: continue
            v = np.concatenate([x for _, x in L]); o = M.P[c] + .01 * M.N[c]; e1, e2 = v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]
            h = np.cross(sun, e2); a = np.einsum("ij,ij->i", e1, h); a[abs(a) < 1e-12] = 1e-12; s = o - v[:, 0]; u = np.einsum("ij,ij->i", s, h) / a
            q = np.cross(s, e1); w = q @ sun / a; t = np.einsum("ij,ij->i", e2, q) / a
            if ((u >= 0) & (w >= 0) & (u + w <= 1) & (t > .03)).any(): ans[j] = 0; break
    return ans


def run(M, out):
    rows = []
    def put(table, value, unit, site="", state="", month="", sky="", level="", part="", item="", hour=""):
        rows.append([table, site, state, month, sky, level, part, item, hour, f"{value:.4g}", unit])
    parts = sorted({p.split("_")[0] for p in M.part}); short = np.array([p.split("_")[0] for p in M.part])
    # 1. area
    for p in parts:
        for t, nm in ((M.top, "skin facing up, level projection"), (~M.top, "skin facing sideways, true area")):
            v = (M.area * (M.N[:, 2] if nm.startswith("skin facing up") else 1))[t & (short == p) & ~(M.top & M.covered)].sum()
            if v > .05: put("area", v, "m2", part=p, item=nm)
        put("area", M.area[M.top & (short == p)].sum(), "m2", part=p, item="skin facing up, true area")
        for l in LEVELS: put("usable_area", M.use[l][short == p].sum(), "m2", level=l, part=p)
    for l in LEVELS:
        put("usable_area", M.use[l].sum(), "m2", level=l, part="all")
        for p, n, v in M.cuts[l]: put("deduction", v, "m2", level=l, part=p, item=n)
    # 2. light on the bare shape, no panels: average of eight headings
    every = np.arange(len(M.P))
    for site in SITES:
        tot = np.zeros(len(every)); dec = None
        for m in range(12):
            e = M.light_on(site, m, "mean", "parked", every, glancing=False).mean(0).sum(0) * STEP / 1000; tot += e * DAYS[m] / 365
            if m == 11: dec = e
        for lab, e in (("year", tot), ("Dec", dec)):
            for p in parts:
                for t, nm in ((M.top, "up"), (~M.top, "sideways")):
                    c = t & (short == p)
                    if M.area[c].sum() > .05: put("light_on_skin", (e * M.area)[c].sum(), "kWh/day", site, "parked", lab, "mean", part=p, item=nm); put("light_per_m2", (e * M.area)[c].sum() / M.area[c].sum(), "kWh/m2/day", site, "parked", lab, "mean", part=p, item=nm)
    # 3. electricity
    skies, answer = ("poor", "mean", "good"), {}
    full = {l: np.where(M.use[l] > 0)[0] for l in LEVELS}
    for site in SITES:
        year = {}
        for m in range(12):
            B_ = {l: M.beam(site, m, full[l]) for l in LEVELS}
            for state in ("parked", "moored", "cruise"):
                for sky in skies:
                    for l in LEVELS:
                        w = M.power(site, m, sky, state, l, B_[l]); tot = w.sum(-1); kwh = tot.sum(1) * STEP / 1000; lab = MONTHS[m]
                        year.setdefault((state, sky, l), []).append(kwh)
                        put("energy_per_day", kwh.mean(), "kWh/day", site, state, lab, sky, l, "all", "average of 8 headings")
                        if l == "mid":
                            put("energy_per_day", kwh.max(), "kWh/day", site, state, lab, sky, l, "all", f"best heading {HEADINGS[kwh.argmax()]} deg"); put("energy_per_day", kwh.min(), "kWh/day", site, state, lab, sky, l, "all", f"worst heading {HEADINGS[kwh.argmin()]} deg")
                            put("hottest_cell", M.hot[tot > 0].max() if (tot > 0).any() else 0, "C", site, state, lab, sky, l)
                        hourly = tot.mean(0).reshape(24, -1).mean(1) / 1000
                        for h in range(24):
                            if hourly[h] > .0005 and (sky == "mean" or l == "mid"): put("power_by_hour", hourly[h], "kW", site, state, lab, sky, l, "all", "solar time, hour starting", h)
                        if state == "cruise": year.setdefault(("noon", sky, l), []).append(np.full(8, tot[:, 22:26].mean() / 1000)); year.setdefault(("six", sky, l), []).append(np.full(8, tot[:, 18:30].mean() / 1000))
        for (state, sky, l), v in year.items():
            v = (np.array(v) * DAYS[:, None]).sum(0) / 365; answer[site, state, sky, l] = v.mean()
            if state == "noon": put("cruise_power", v.mean(), "kW", site, "cruise", "year", sky, l, "all", "11:00 to 13:00 solar time")
            elif state == "six": put("cruise_power", v.mean(), "kW", site, "cruise", "year", sky, l, "all", "09:00 to 15:00 solar time")
            else: put("energy_per_day", v.mean(), "kWh/day", site, state, "year", sky, l, "all", "average of 8 headings")
    # 4. where the energy goes, one switch at a time, for the planning layout
    def yearly(site, months, f): return sum(f(m) * DAYS[m] for m in months) / sum(DAYS[m] for m in months)
    for site, lab, ms in (("galapagos", "year", range(12)), ("st_louis", "year", range(12)), ("bergen", "Dec", [11])):
        for state in ("parked", "cruise"):
            a = M.use["mid"].sum(); perfect = dict(shaded=False, glancing=False, heat=False, mode="every cell alone"); k = KEEP["mid"]
            def flat(m):
                d, s, _ = light(site, m, "mean", state); return (d * np.maximum(sun_path(SITES[site]["lat"], m)[:, 2], 0) + s).sum() * STEP / 1000 * a * given("panel_efficiency")
            e = lambda **o: yearly(site, ms, lambda m: M.power(site, m, "mean", state, "mid", **{**perfect, **o}).sum(-1).sum(1).mean() * STEP / 1000)
            chain = [("flat, level, unshaded, at label efficiency", yearly(site, ms, flat)), ("curved and sloping skin", e() / k), ("shade from other parts", e(shaded=True) / k),
                     ("shallow-angle reflection", e(shaded=True, glancing=True) / k), ("cell heat (cold air gives a gain)", e(shaded=True, glancing=True, heat=True) / k),
                     ("weakest cell, tiles with bypass", e(shaded=True, glancing=True, heat=True, mode="tile with bypass") / k), ("dirt, wiring, controllers, age", e(shaded=True, glancing=True, heat=True, mode="tile with bypass"))]
            for n, v in chain: put("loss_chain", v, "kWh/day", site, state, lab, "mean", "mid", "all", n)
            for mode in ("every cell alone", "tile with bypass", "tile, no bypass", "half-wing string"): put("wiring", e(shaded=True, glancing=True, heat=True, mode=mode), "kWh/day", site, state, lab, "mean", "mid", "all", mode)
    # 5. by part, heading and bank
    w = Wiring(M.P, M.use["mid"], M.part, "tile with bypass"); tp = np.empty(w.nt, object); tp[w.tile] = short[w.i]
    for site in SITES:
        e = sum(M.power(site, m, "mean", "parked", "mid").sum(1).mean(0) * STEP / 1000 * DAYS[m] / 365 for m in range(12))
        for p in ("wing", "hull"): put("energy_by_part", e[tp == p].sum(), "kWh/day", site, "parked", "year", "mean", "mid", p)
    noon = [24]
    for site, m in (("galapagos", 2), ("st_louis", 5), ("st_louis", 11), ("bergen", 11)):
        for bank in (-25., 0., 25.):
            for h in (0, 90, 180, 270):
                v = M.power(site, m, "good", "cruise", "mid", headings=[h], bank=bank)[0].sum(-1)
                put("bank", v[23:25].mean() / 1000, "kW", site, "cruise", MONTHS[m], "good", "mid", "all", f"noon, heading {h}, bank {bank:+.0f} deg")
    # 6. what is left after carrying the panels
    for l in LEVELS:
        m, dw, dd, total = M.carry(l)
        for n, v, u in (("installed panel weight", m, "kg"), ("power to carry that weight", dw / 1000, "kW"), ("power for added drag", dd / 1000, "kW"), ("total electric cruise power without panels", total / 1000, "kW")): put("carrying_cost", v, u, state="cruise", level=l, item=f"{n}, {M.speed:.0f} knots")
        for site in SITES:
            km = answer[site, "parked", "mean", l] * BATTERY_RETURN / (total / 1000) * M.speed * 1.852
            put("distance", km, "km", site, "parked", "year", "mean", l, "all", "electric cruise bought by one average parked day, before panel weight and drag")
            v = answer[site, "six", {"low": "poor", "mid": "mean", "high": "good"}[l], l]; put("net_cruise_power", v - (dw + dd) / 1000, "kW", site, "cruise", "year", {"low": "poor", "mid": "mean", "high": "good"}[l], l, "all", "09:00 to 15:00, after weight and drag")
    # 7. checks
    wing_plan = 2 * B * B * (K["BOOM_Y"] * K["ROOT"] + (.485 - K["BOOM_Y"]) * (K["ROOT"] + K["TIP"] + .002) / 2 + .015 * (K["TIP"] + .002 + .8 * K["TIP"]) / 2)
    seen = (M.area * M.N[:, 2])[M.top & ~M.covered & (short == "wing")].sum(); nac = 2 * 2 * .0325 * B * K["ROOT"] * B
    put("check", wing_plan, "m2", item="wing plan area by hand"); put("check", seen, "m2", item="wing area found by the scan, engine covers and buried root left out"); put("check", nac, "m2", item="most that two engine covers could hide, by hand")
    for site in SITES:
        put("check", 100 * max(abs(light(site, m, k, "parked")[2]) for m in range(12) for k in skies), "%", site, item="largest gap between published total and direct plus scattered, before scaling"); put("check", 100 * abs(np.average([light(site, m, "mean", "parked")[2] for m in range(12)], weights=[SITES[site]["mean"][m][0] for m in range(12)])), "%", site, item="same gap over the average year")
    rng = np.random.default_rng(3); pool = np.where(M.use["high"] > 0)[0]; same = err = n = 0; k = np.array([M.shade.names.index(p) for p in M.part])
    for az, el in ((20, 15), (75, 30), (110, 50), (200, 10), (300, 25), (340, 60)):
        a, e = math.radians(az), math.radians(el); s = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)]); c = rng.choice(pool, 120, False)
        x = exact_view(M, s, c); v = (M.shade.view(s, M.P[c], M.N[c], k[c]) > .01).astype(float); same += (x == v).sum(); err += (v - x).sum(); n += len(c)
    put("check", 100 * same / n, "%", item="cells where quick shade and exact ray test agree"); put("check", 100 * err / n, "%", item="average extra light in the quick shade method")
    put("check", 100 * M.shade.blade_share, "%", item="share of propeller disc filled by blades")
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow("table site state month sky level part item hour value unit".split()); w.writerows(rows)
    return rows


def show(rows):
    pick = lambda **k: [r for r in rows if all(r[dict(table=0, site=1, state=2, month=3, sky=4, level=5, part=6, item=7)[a]] == b for a, b in k.items())]
    print("Usable area, m2 (low / mid / high):", " / ".join(pick(table="usable_area", part="all", level=l)[0][9] for l in LEVELS))
    print("\nParked, kWh per day      low    mid   high   (average weather; low to high is the panel layout)")
    for s, m in (("galapagos", "year"), ("st_louis", "year"), ("st_louis", "Jun"), ("st_louis", "Dec"), ("bergen", "year"), ("bergen", "Dec")):
        print(f"  {s:10} {m:5}", *(f"{float(pick(table='energy_per_day', site=s, state='parked', month=m, sky='mean', level=l, item='average of 8 headings')[0][9]):7.2f}" for l in LEVELS))
    for t in ("cruise_power", "distance", "net_cruise_power", "carrying_cost", "check"):
        print(f"\n{t}"); [print("  ", *(c for c in r[1:] if c != "")) for r in rows if r[0] == t]


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--stl", help="folder of STL files from concept.py"); a.add_argument("--speed", type=float, default=115, help="cruise speed in knots, true")
    a.add_argument("--out", default=str(HERE / "sun_results.csv")); o = a.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        if not o.stl: subprocess.run([sys.executable, str(CONCEPT), "--out", tmp], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        show(run(Model(o.stl or tmp + "/stl", o.speed), o.out))
