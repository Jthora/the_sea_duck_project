"""Run each engineering tool on a small problem with a known answer.

    source tools/setup/activate.sh && python tools/setup/check_tools.py

A pass means the tool is installed and gives a sane answer. It does NOT mean the
tool is good enough for design. That needs the cases in validation/README.md.
"""
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
TOOLS = Path(os.environ.get("SEA_DUCK_TOOLS", Path.home() / "sea-duck-tools"))
CHECKS = []


def check(fn):
    CHECKS.append(fn)
    return fn


def near(value, target, tolerance, unit=""):
    ok = bool(abs(value - target) <= tolerance)
    return ok, f"{value:.4g} (expected {target:.4g} ± {tolerance:.2g}{unit})"


def run(cmd, text=None, timeout=100):
    return subprocess.run(cmd, input=text, capture_output=True, text=True,
                          timeout=timeout, errors="replace")


@check
def build123d():
    """Box with a hole: volume after saving and reloading a STEP file."""
    from build123d import Box, Cylinder, export_step, import_step
    export_step(Box(10, 20, 30) - Cylinder(2, 30), "part.step")
    return near(import_step("part.step").volume, 6000 - math.pi * 4 * 30, 0.01, " mm3")


@check
def calculix_gmsh():
    """Cantilever beam: tip deflection against F L^3 / 3 E I."""
    import gmsh
    length, b, h, e, force = 1.0, 0.05, 0.1, 70e9, 1000.0
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.occ.addBox(0, 0, 0, length, b, h)
    gmsh.model.occ.synchronize()
    gmsh.option.setNumber("Mesh.MeshSizeMax", 0.03)
    gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.model.mesh.generate(3)
    tags, xyz, _ = gmsh.model.mesh.getNodes()
    nodes = {int(t): xyz[3 * i:3 * i + 3] for i, t in enumerate(tags)}
    elements = gmsh.model.mesh.getElements(3)[2][0].reshape(-1, 10)
    gmsh.finalize()
    fixed = [t for t, p in nodes.items() if abs(p[0]) < 1e-9]
    tip = [t for t, p in nodes.items() if abs(p[0] - length) < 1e-9]
    lines = ["*NODE"] + [f"{t},{p[0]:.9g},{p[1]:.9g},{p[2]:.9g}" for t, p in nodes.items()]
    lines.append("*ELEMENT,TYPE=C3D10,ELSET=E")
    for i, n in enumerate(elements, 1):
        n = [int(x) for x in n]
        n[8], n[9] = n[9], n[8]  # Gmsh and CalculiX order these two differently
        lines.append(",".join(map(str, [i] + n)))
    lines += ["*NSET,NSET=FIX"] + [f"{t}," for t in fixed]
    lines += ["*NSET,NSET=TIP"] + [f"{t}," for t in tip]
    lines += ["*MATERIAL,NAME=AL", "*ELASTIC", f"{e},0.33",
              "*SOLID SECTION,ELSET=E,MATERIAL=AL", "*BOUNDARY", "FIX,1,3",
              "*STEP", "*STATIC", "*CLOAD"]
    lines += [f"{t},3,{-force / len(tip)}" for t in tip]
    lines += ["*NODE PRINT,NSET=TIP", "U", "*END STEP"]
    Path("beam.inp").write_text("\n".join(lines) + "\n")
    exe = shutil.which("ccx") or str(TOOLS / "conda/envs/ccx/bin/ccx")
    run([exe, "beam"])
    rows = [r.split() for r in Path("beam.dat").read_text().splitlines()]
    moves = [float(r[3]) for r in rows if len(r) == 4 and r[0].isdigit()]
    hand = -force * length ** 3 / (3 * e * b * h ** 3 / 12) * 1e3
    return near(1e3 * sum(moves) / len(moves), hand, abs(hand) * 0.02, " mm")


@check
def aerosandbox():
    """Rectangular wing, aspect ratio 10: lift slope against Helmbold's formula."""
    import aerosandbox as asb
    import numpy as np
    section = asb.Airfoil("naca0012")
    wing = asb.Wing(symmetric=True, xsecs=[asb.WingXSec([0, y, 0], 1, 0, section) for y in (0, 5)])
    plane = asb.Airplane(wings=[wing])
    lift = [float(np.squeeze(asb.VortexLatticeMethod(
        plane, asb.OperatingPoint(velocity=50, alpha=a)).run()["CL"])) for a in (0, 4)]
    return near((lift[1] - lift[0]) / math.radians(4),
                2 * math.pi * 10 / (2 + math.sqrt(104)), 0.4, " per rad")


@check
def neuralfoil():
    """NACA 0012 at 4 degrees: lift close to thin-airfoil theory (2 pi alpha)."""
    import aerosandbox as asb
    r = asb.Airfoil("naca0012").get_aero_from_neuralfoil(alpha=4.0, Re=6e6, mach=0.0)
    return near(float(r["CL"].item() if hasattr(r["CL"], "item") else r["CL"]),
                2 * math.pi * math.radians(4), 0.03)


@check
def openplaning():
    """Planing boat: 60,000 lb, 14 ft beam, 10 degree V, 40 knots. Trim near 2.3 degrees.

    From Savitsky (1964). Inputs and answer were recalled, not reread: confirm them.
    """
    from openplaning import PlaningBoat
    ft = 0.3048
    boat = PlaningBoat(40 * 0.514444, 60000 * 4.44822, 14 * ft, 29 * ft, 2 * ft,
                       0.25 * 60 * ft, 10, 4, 0.5 * ft, 0)
    boat.get_steady_trim()
    return near(boat.tau, 2.3, 0.3, " deg")


@check
def jsbsim():
    """Dropped ball: speed after one second against g x t."""
    os.environ["JSBSIM_DEBUG"] = "0"
    import jsbsim
    log = os.dup(1)
    null = os.open(os.devnull, os.O_WRONLY)
    os.dup2(null, 1)  # JSBSim prints notes directly to the terminal
    try:
        jsbsim.FGJSBBase().debug_lvl = 0
        sim = jsbsim.FGFDMExec(None)
        sim.set_debug_level(0)
        sim.load_model("ball")
        for name, value in (("ic/h-sl-ft", 1000), ("ic/vt-fps", 0), ("ic/lat-gc-deg", 45)):
            sim[name] = value
        sim.run_ic()
        start = sim["velocities/v-down-fps"]
        while sim.get_sim_time() < 1.0:
            sim.run()
        speed, elapsed = sim["velocities/v-down-fps"] - start, sim.get_sim_time()
    finally:
        os.dup2(log, 1)
    return near(speed / elapsed, 32.17, 0.35, " ft/s2")


@check
def openmdao():
    """Find the bottom of (x - 3)^2 + 1."""
    import openmdao.api as om
    p = om.Problem(reports=False)
    p.model.add_subsystem("c", om.ExecComp("y=(x-3)**2+1"), promotes=["*"])
    p.driver = om.ScipyOptimizeDriver(disp=False)
    p.model.add_design_var("x")
    p.model.add_objective("y")
    p.setup()
    p.run_driver()
    return near(float(p["x"].item()), 3, 1e-4)


@check
def pypk():
    """AGARD 445.6 wing: the package's own flutter case, expected near 289 m/s."""
    out = run([sys.executable, "-W", "ignore", str(TOOLS / "src/pypk/tests/agard.py")])
    return "All tests ok" in out.stdout, "own test case, flutter speed 289-290 m/s"


@check
def sdpm():
    """T-tail air forces: the package's own Van Zyl case."""
    env_path = f"{Path(sys.executable).parent}:{os.environ['PATH']}"
    out = subprocess.run([sys.executable, "-W", "ignore",
                          str(TOOLS / "src/sdpm/sdpm/tests/vanzyl.py")],
                         capture_output=True, text=True, timeout=100,
                         env={**os.environ, "PATH": env_path})
    return "All tests are OK" in out.stdout, "own T-tail test case"


@check
def strictdoc():
    """Export this project's requirements without errors."""
    root = Path(__file__).resolve().parents[2]
    out = run([str(Path(sys.executable).parent / "strictdoc"), "export", str(root),
               "--output-dir", str(Path.cwd() / "sdoc")])
    return out.returncode == 0, "requirements exported"


@check
def esp():
    """Engineering Sketch Pad: 2 x 3 x 4 box with a 1 x 1 x 4 slot removed."""
    exe = shutil.which("serveESP")
    if not exe:
        return None, "not on the path"
    Path("box.csm").write_text(
        "box 0 0 0 2 3 4\nbox 0 0 0 1 1 4\nsubtract\nassert 20 @volume 1e-6\nend\n")
    out = run([exe, "-batch", "box.csm"])
    text = out.stdout + out.stderr
    ok = "error" not in text.lower() and "completed successfully" in text
    return ok, "volume 20 checked inside ESP" if ok else text[-160:]


@check
def avl():
    """Rectangular wing, aspect ratio 10: lift slope against Helmbold's formula."""
    exe = shutil.which("avl")
    if not exe:
        return None, "not on the path"
    Path("wing.avl").write_text(
        "wing\n0.0\n0 0 0\n10.0 1.0 10.0\n0.25 0 0\nSURFACE\nwing\n10 1.0 30 1.0\n"
        "YDUPLICATE\n0\nSECTION\n0 0 0 1.0 0\nSECTION\n0 5 0 1.0 0\n")
    out = run([exe, "wing.avl"], "OPER\nA A 4\nX\n\n\nQUIT\n").stdout
    lift = re.search(r"CLtot\s*=\s*([-\d.]+)", out)
    if not lift:
        return False, "no answer"
    return near(float(lift[1]) / math.radians(4),
                2 * math.pi * 10 / (2 + math.sqrt(104)), 0.4, " per rad")


@check
def xfoil():
    """NACA 0012 at 4 degrees, Reynolds number 6 million: lift near 2 pi alpha.

    "PLOP, G F" turns graphics off. Without it XFOIL needs XQuartz and stops.
    """
    exe = shutil.which("xfoil")
    if not exe:
        return None, "not on the path"
    out = run([exe], "PLOP\nG F\n\nNACA 0012\nOPER\nVISC 6e6\nITER 100\nALFA 4\n\nQUIT\n").stdout
    lift = re.findall(r"CL\s*=\s*([-\d.]+)", out)
    if not lift:
        return False, "no answer"
    return near(float(lift[-1]), 2 * math.pi * math.radians(4), 0.03)


def main():
    wanted = set(sys.argv[1:])
    failed = 0
    with tempfile.TemporaryDirectory() as folder:
        os.chdir(folder)
        for fn in CHECKS:
            if wanted and fn.__name__ not in wanted:
                continue
            try:
                ok, note = fn()
            except Exception as error:  # report every tool, even if one breaks
                ok, note = False, f"{type(error).__name__}: {str(error)[:160]}"
            failed += ok is not True
            word = {True: "PASS", False: "FAIL", None: "MISSING"}[ok]
            print(f"{word:8}{fn.__name__:16}{note}", flush=True)
        os.chdir("/")
    print(f"\n{'All tools passed.' if not failed else f'{failed} need attention.'}")
    return failed


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
