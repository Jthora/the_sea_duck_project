"""Where the coarse S-40 simulation puts the load along the hull. Reads hull faces exported from OpenFOAM.

First export each processor folder of a COPY of the case (OpenFOAM's own tool, a few seconds):
    foamToVTK -case . -latestTime -patches '(hull)' -no-internal -fields '(p_rgh p alpha.water)'
Then: python validation/V-09_savoia-hull/openfoam_loads.py <copy of the case>
x is metres ahead of the step. Whole-hull values are twice the simulated half.
"""
import glob, json, math, pathlib, sys
import numpy as np, vtk, method as m
from vtk.util.numpy_support import vtk_to_numpy as arr
rows = []
for f in glob.glob(sys.argv[1] + "/processor*/VTK/**/hull.vtp", recursive=True):
    r = vtk.vtkXMLPolyDataReader(); r.SetFileName(f); r.Update(); o = r.GetOutput()
    if not o.GetNumberOfCells(): continue
    P = arr(o.GetPoints().GetData()).astype(float); D = [arr(o.GetCellData().GetArray(k)) for k in ("p", "alpha.water")]
    for i in range(o.GetNumberOfCells()):
        c = o.GetCell(i); q = P[[c.GetPointId(j) for j in range(c.GetNumberOfPoints())]]; a = sum(np.cross(q[j], q[(j + 1) % len(q)]) for j in range(len(q))) / 2
        rows.append((*q.mean(0), *a, D[0][i], D[1][i]))
R = np.array(rows); x, A, p, al = R[:, 0], R[:, 3:6], R[:, 6], R[:, 7]; size = np.linalg.norm(A, axis=1); up = A[:, 2] / size          # A points into the hull
F = 2 * p[:, None] * A; bottom = up > .3; tail = x < -.002; step = (abs(x) <= .004) & (abs(A[:, 0]) > .7 * size)
part = lambda k: dict(lift_N=round(float(F[k, 2].sum()), 1), drag_N=round(float(-F[k, 0].sum()), 1), wet_area_m2=round(float(2 * (size * al)[k].sum()), 3), median_face_mm=round(1000 * float(np.median(size[k]) ** .5), 1))
out = {"whole hull, pressure only": part(size > 0), "front bottom": part(bottom & ~tail & ~step), "step face": part(step), "rear bottom": part(bottom & tail), "sides and deck": part(~bottom & ~step)}
out["bottom by position"] = [dict(ahead_of_step_m=round(float(a), 2), lift_N=round(float(F[k, 2].sum()), 1), mean_pressure_Pa=round(float((p * size)[k].sum() / size[k].sum())), water_share=round(float((al * size)[k].sum() / size[k].sum()), 2))
                             for a in np.arange(-1.2, .8, .1) for k in [bottom & ~step & (x >= a) & (x < a + .1)] if k.sum()]
# The planing formulas at the draft the tank measured, for a V bottom that ends at the step.
from openplaning import PlaningBoat
v, t, d = 21 * m.FT, 5., [float(r["draft_step_in"]) for r in m.csv.DictReader(open(m.ROOT / "validation/V-01_s40-hull/tn512_table2.csv")) if (r["trim_deg"], r["load_lb"], r["speed_fps"]) == ("5", "60", "21.0")][0] * m.IN
def lift(d):
    b = PlaningBoat(v, 1, 17.86 * m.IN, 0, 0, 1, 22, 0, 0, 0, ahr=0, tau=t, rho=m.RHO, nu=m.NU_S40); b.z_wl = -d; b.get_forces(); return dict(lift_N=round(float(b.hydrodynamic_force[1] + b.skin_friction[1]), 1), keel_wet_m=round(b.L_K, 2))
out["formulas at the tank's draft"] = dict(draft_mm=round(1000 * d, 1), **lift(d)); out["formulas, 2.5 mm deeper"] = lift(d + .0025)
(pathlib.Path(__file__).parent / "openfoam_loads.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
