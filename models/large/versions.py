"""Hydrogen versions of the larger Sea Duck: what is added to large.py, and nothing else.

    python models/large/large.py --version fuel_cell          F2 of AP-026: shared fuel cells, 821 kg of hydrogen
    python models/large/large.py --version hydrogen_turbine   H1 of AP-026: turboprops that burn hydrogen, 1,431 kg

The kerosene aircraft never reads this file. Metres, kilograms, axes as in large.py. "est" marks our own estimate.
Tank sizes come from analysis/AP-026_breakthrough-sea-duck/tank.py, tank weights from its results/variants.json.
"""
import importlib.util, json, math, pathlib
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[2]; AP26 = ROOT / "analysis/AP-026_breakthrough-sea-duck"

# ---- zones that a broken part may cross, from the FAA's guidance. Angles are each side of the plane in which the part turns.
BLADE = (5., 15.)            # propeller: 5 degrees for straight blades, AC 25.905-1 section 6a. 15 is our wider check; the same AC reports up to 25 degrees FORWARD for swept, wide composite blades
DISC = (3., 5., 15.)         # turbine and compressor: a third of a disc, a middle-sized piece, small pieces. AC 20-128A section 9
HALF_BLADE, HALF_DISC = .17, .05                                     # half the depth of a blade at the root, and of a disc, est
CORE = 47 * .0254            # T700 gas generator with its power turbine: 47 in long (AP-030). It is the rear part of the CT7-9C, whose gearbox sits in front
ROTORS = dict(compressor=(.33, .54), gas_generator_turbine=(.70, .77), power_turbine=(.83, .91))      # share of CORE from its front, read by eye from figure 1 of NASA CR-159586, about +-0.03. We assume that the CT7-9C's core has the same proportions
WING_TOP = .095              # highest point of the wing section above its own reference line, as a share of the chord: 3% camber and 15% thickness, est

VERSIONS = dict(
    fuel_cell=dict(code="F2", row="F2", name="Hydrogen fuel cells", inside_d=1.8, clear=("propeller", 15.), shield=None),
    hydrogen_turbine=dict(code="H1", row="H1", name="Hydrogen turboprops", inside_d=2.6, clear=("power_turbine", 5.), shield="small turbine pieces, 15 degrees"))
SHARED = dict(wing_forward=-.20, wheel_pct=40., track=4.40)          # wing 0.20 m and main wheels 0.29 m further back than AP-024, wheels 0.10 m further apart. AP-030: with these the kerosene and fuel cell versions both balance
COVER_STOP = dict(kerosene=55., fuel_cell=45., hydrogen_turbine=35.)  # largest opening of the rear cover in degrees that keeps 0.10 m to the pod, rounded down. AP-030
GAP_OVER_WING = .30          # clear height between wing and pod, est: air and leaked gas must pass


def _tank():
    k = importlib.util.spec_from_file_location("ap026_tank", AP26 / "tank.py"); m = importlib.util.module_from_spec(k); k.loader.exec_module(m); return m


def zones(s, version):
    """Every turning part: name -> (y, z, front x, rear x, angles to check)."""
    out = {}
    for side, q in (("right", 1), ("left", -1)):
        out[f"propeller_{side}"] = (q * s.by, s.pz, s.px - HALF_BLADE, s.px + HALF_BLADE, BLADE)
        if version != "fuel_cell":
            x0 = s.px + .15 + s.engine["l"] - CORE
            for n, (a, b) in ROTORS.items(): out[f"{n}_{side}"] = (q * s.by, s.pz, x0 + a * CORE - HALF_DISC, x0 + b * CORE + HALF_DISC, DISC)
    return out


def ahead_or_behind(zone, angle, pts):
    """Distance along x of each point from the zone. Positive: behind it. Negative, both signs: ahead or inside."""
    y, z, x0, x1, _ = zone; r = np.hypot(pts[:, 1] - y, pts[:, 2] - z) * math.tan(math.radians(angle)); return np.where(pts[:, 0] > (x0 + x1) / 2, pts[:, 0] - x1 - r, x0 - r - pts[:, 0])


def capsule(x0, L, r, z, n=90, m=48):
    u = np.linspace(0, L, n); q = np.where(u < r, np.sqrt(np.maximum(0, r * r - (r - u) ** 2)), np.where(u > L - r, np.sqrt(np.maximum(0, r * r - (u - L + r) ** 2)), r)); a = np.linspace(0, 2 * math.pi, m, endpoint=False)
    return np.stack([np.repeat(x0 + u, m), np.outer(q, np.cos(a)).ravel(), z + np.outer(q, np.sin(a)).ravel()], 1)


class Pod:
    """The tank above the wing, its streamlined cover and its two mounts."""
    def __init__(p, s, version, inside_d=None, front=None, clear=None, gap=GAP_OVER_WING):
        v = VERSIONS[version]; row = json.load(open(AP26 / "results/variants.json"))["variants"][v["row"]]; p.rows = {w: row[w] for w in ("likely", "planning")}; p.parts = row["likely"]["parts_kg"]
        p.h2, p.kg = row["likely"]["hydrogen_kg"], row["likely"]["tank_kg"]; T = _tank(); p.sums = t = T.tank(p.h2, inside_d or v["inside_d"]); p.r = t["inside_d_m"] / 2 + .08; p.L = t["straight_m"] + 2 * p.r; p.R = p.r + .05; p.length = t["pod_length_m"]; p.drag = T.pod_drag(t)
        p.z = s.wz + WING_TOP * s.root + gap + p.R; name, angle = clear or v["clear"]; zone = zones(s, "kerosene" if name != "propeller" else version)[name + "_right"]
        if front is None:                                           # slide the tank back until all of it is behind the chosen zone
            c = capsule(20., p.L, p.r, p.z); front = 20. - float(ahead_or_behind(zone, angle, c).min())
        p.x0, p.x1 = front, front + p.L; p.nose = front - .38 * (p.length - p.L); p.tail = p.nose + p.length; p.x = (p.x0 + p.x1) / 2; p.volume = None
    def radius(p, x):
        """Outside of the pod: a rounded nose, a straight middle and a long tail."""
        a, b = p.x0 + p.r, p.x1 - p.r; x = np.asarray(x, float); nose = 1 - np.clip((a - x) / (a - p.nose), 0, 1) ** 2; tail = 1 - np.clip((x - b) / (p.tail - b), 0, 1) ** 2; return p.R * np.where(x < a, np.sqrt(np.maximum(nose, 0)), np.where(x > b, np.maximum(tail, 0) ** .75, 1.))
    def points(p, n=120, m=48): x = np.linspace(p.nose, p.tail, n); r = p.radius(x); a = np.linspace(0, 2 * math.pi, m, endpoint=False); return np.stack([np.repeat(x, m), np.outer(r, np.cos(a)).ravel(), p.z + np.outer(r, np.sin(a)).ravel()], 1)


# ---- fuel cells and radiators, F2 only
MODULE = dict(kw=80, m3=.890 * .630 * .690, m3_flat=1.270 * .630 * .410, kg=250, kg_flat=240)      # Toyota's two packaged fuel cell modules, target values in its announcement of 2021, with pumps and air supply. AP-030 gives the link
MOTOR = (.90, .25)           # length with its reduction gear, and radius, est for 1,394 kW at 12 kW/kg
def radiator_face(heat_kw, coolant_c, air_c=30., used=.60, speed=12., rho=1.165): return heat_kw / (used * 1.006 * rho * speed * (coolant_c - air_c))
# m2 of radiator facing the air. used: share of the possible heating of the air that is reached, est 0.5 to 0.7. speed: air speed at the radiator, m/s, est 8 to 16. 1.006 kJ/kg/K and 1.165 kg/m3 for air at 30 C


class Power:
    def __init__(w, s, kw, heat, coolant=160.):
        w.kw, w.heat, w.coolant = kw, heat, coolant; w.x0 = s.px + .15 + MOTOR[0] + .05; w.x1 = s.wx - .10 * s.root - .05; w.r = s.nac_r - .08; w.room = math.pi * w.r ** 2 * .85 * (w.x1 - w.x0)      # one nacelle, m3. est: 85% of the round space can be used
        w.face = radiator_face(heat / 2, coolant); w.core_w = 2 * s.nac_r - .02; w.core_h = w.face / w.core_w; w.core_x = 7.35 + (s.px - 5.8346); w.core_z = s.pz - .05 - s.nac_r - w.core_h / 2 + .06


def fit(s, version, **over):
    """Give a finished Large aircraft its hydrogen parts."""
    s.version = version; s.pod = Pod(s, version, **over); s.power = Power(s, s.pod.rows["likely"]["fuel_cell_kw"], s.pod.rows["likely"]["heat_at_full_power_kw"]) if version == "fuel_cell" else None; return s


def solid_zone(zone, angle, reach=7.):
    """The space between two cones, as a solid, out to `reach` metres from the shaft."""
    from build123d import Axis, Face, Plane, Pos, Wire, revolve
    y, z, x0, x1, _ = zone; t = reach * math.tan(math.radians(angle)); w = Wire.make_polygon([(x0, 0, 0), (x1, 0, 0), (x1 + t, reach, 0), (x0 - t, reach, 0)], close=True); return Pos(0, y, z) * revolve(Face(w), Axis.X, 360)


def parts(s, inside=True):
    """Solids that only a hydrogen version has."""
    from build123d import Box, Cylinder, Pos, Rot, Solid, Sphere
    import concept as C
    p = s.pod; P = {}; ring = lambda rows, y=0.: C.tube([(x / 22.9, r / 22.9, z / 22.9) for x, r, z in rows], y / 22.9, 22.9, 1.)
    xs = np.r_[p.nose + .004, p.nose + .06, p.nose + .2, np.linspace(p.nose + .45, p.x0 + p.r, 4), np.linspace(p.x1 - p.r, p.tail - .25, 7), p.tail - .02]; P["pod"] = ring([(float(x), max(float(p.radius(x)), .02), p.z) for x in xs])
    top = lambda x, y=0.: s.wz + WING_TOP * s.root - .10
    mount = lambda x, c, z0, y: Solid.loft([C.section(lambda a, h, z=z: (x + a - c / 2, y + h, z), c, .22) for z in (z0, p.z - .80 * p.R)], ruled=True)
    s.mounts = (s.wx - .08 * s.root, s.cover - .30)                  # front mount on the front wing beam. Rear mount on a hull frame just ahead of the rear doors; it passes through the fixed rear part of the wing
    for n, q in (("right", 1), ("left", -1)): P[f"pylon_front_{n}"] = mount(s.mounts[0] + .12, .50, top(0), q * .45); P[f"pylon_rear_{n}"] = mount(s.mounts[1], .28, s.row(s.mounts[1])[5] - .12, q * .45)
    if inside: P["load_tank"] = Pos((p.x0 + p.x1) / 2, 0, p.z) * Rot(0, 90, 0) * Cylinder(p.r, p.L - 2 * p.r) + Pos(p.x0 + p.r, 0, p.z) * Sphere(p.r) + Pos(p.x1 - p.r, 0, p.z) * Sphere(p.r)
    if s.power:
        w = s.power; from build123d import Wire
        for n, q in (("right", 1), ("left", -1)):
            y = q * s.by; zt = s.pz - s.nac_r + .02; rect = lambda x, h, k=1.: Wire.make_polygon([(float(x), float(y + a * w.core_w / 2 * k), float(b)) for a, b in ((-1, zt), (1, zt), (1, zt - h), (-1, zt - h))], close=True)
            P[f"radiator_{n}"] = Solid.loft([rect(w.core_x - .95, .42 * w.core_h, .80), rect(w.core_x - .15, w.core_h), rect(w.core_x + .15, w.core_h), rect(w.core_x + 1.05, .36 * w.core_h, .80)], ruled=True)
            if inside: P[f"load_cells_{n}"] = Pos((w.x0 + w.x1) / 2, y, s.pz - .05) * Rot(0, 90, 0) * Cylinder(w.r, w.x1 - w.x0); P[f"load_motor_{n}"] = Pos(s.px + .15 + MOTOR[0] / 2, y, s.pz) * Rot(0, 90, 0) * Cylinder(MOTOR[1], MOTOR[0])
    return P
