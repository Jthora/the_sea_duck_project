"""Write properties.json: parahydrogen from CoolProp 8.2 (Leachman et al. 2009 equation of state). Needed only to rebuild the table: pip install coolprop."""
import json, pathlib
from CoolProp.CoolProp import PropsSI as P
F = "ParaHydrogen"; HERE = pathlib.Path(__file__).resolve().parent
def r(v, n=6): return float(f"{v:.{n}g}")
T = [round(14 + .25 * i, 2) for i in range(65)]                      # 14 to 30 K, saturation line
sat = {k: [r(P(n, "T", t, "Q", q, F)) for t in T] for k, n, q in (("p", "P", 0), ("rho_l", "D", 0), ("rho_v", "D", 1), ("h_l", "H", 0), ("h_v", "H", 1), ("u_l", "U", 0), ("u_v", "U", 1), ("cp_l", "C", 0), ("k_l", "L", 0), ("mu_l", "V", 0), ("beta_l", "isobaric_expansion_coefficient", 0))}
TV = [14 + i for i in range(0, 27)] + [45, 50, 60, 80, 100, 150, 200, 300]; PV = [50e3, 100e3, 150e3, 200e3, 300e3, 400e3, 500e3, 600e3, 700e3, 800e3]      # vapour
gas = {k: [] for k in ("rho", "cp", "h", "u", "k", "mu", "beta")}
for t in TV:
    row = {k: [] for k in gas}
    for p in PV:
        ts = P("T", "P", p, "Q", 1, F); a = ("T", max(t, ts + 1e-4), "P", p, F)      # below the boiling point the row repeats the saturated value
        for k, n in (("rho", "D"), ("cp", "C"), ("h", "H"), ("u", "U"), ("k", "L"), ("mu", "V"), ("beta", "isobaric_expansion_coefficient")): row[k].append(r(P(n, *a)))
    for k in gas: gas[k].append(row[k])
json.dump(dict(source=__doc__, T=T, sat=sat, TV=TV, PV=PV, gas=gas), open(HERE / "properties.json", "w"))
