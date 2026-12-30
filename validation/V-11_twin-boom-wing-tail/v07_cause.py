"""Why did V-07 miss? Compare our tools with a review of many wind tunnels and with full flow simulations.

    source tools/setup/activate.sh && python validation/V-11_twin-boom-wing-tail/v07_cause.py     # a few seconds

Review: W. J. McCroskey, NASA TM-100019, 1987, equations 1 to 3 (best fits to the most careful NACA 0012 tests).
Simulations: CFL3D with the Spalart-Allmaras model, free air, Mach 0.15, from NASA's turbulence modelling site.
"""
import importlib.util, json, math, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
s = importlib.util.spec_from_file_location("v07", HERE.parent / "V-07_naca-0012/run.py"); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
RE, M = 6e6, .15; beta = math.sqrt(1 - M * M)
fit = dict(slope=(.1025 + .00485 * math.log10(RE / 1e6)) / beta, cd_tripped=.0017 + .91 / math.log10(RE) ** 2.58, cd_smooth=.0044 + .018 * RE ** -.15)
out = {"review, lift slope per degree near zero lift": round(fit["slope"], 4), "review, zero-lift drag, tripped": round(fit["cd_tripped"], 5), "review, zero-lift drag, smooth": round(fit["cd_smooth"], 5),
       "simulation, lift at 10 degrees": 1.0909, "simulation, zero-lift drag, fully turbulent": .00819, "simulation, drag at 10 degrees": .01231}
for case, trip in (("tripped", .05), ("smooth", 1.0)):
    for name, tool in (("XFOIL", v.xfoil), ("NeuralFoil", v.neuralfoil)):
        c = tool(trip); m = (c[:, 0] >= -2) & (c[:, 0] <= 4); sl = np.polyfit(c[m, 0], c[m, 1], 1)[0]; cd0 = float(np.interp(0, c[:, 0], c[:, 2]))
        out[f"{name}, {case}"] = dict(slope=round(sl, 4), slope_against_review_pct=round(100 * (sl / fit["slope"] - 1), 1), lift_at_10=round(float(np.interp(10, c[:, 0], c[:, 1])), 3),
            zero_lift_drag=round(cd0, 5), drag_against_review_pct=round(100 * (cd0 / fit["cd_" + case] - 1), 1), drag_at_10=round(float(np.interp(10, c[:, 0], c[:, 2])), 5))
for f, col in (("ladson_tm4074.csv", 1), ("abbott_lift.csv", 0)):
    t = v.table(f); a, cl = t[:, col], t[:, col + 1]; m = (a >= -4.3) & (a <= 8.3); out[f"tunnel, {f}, slope against review, %"] = round(100 * (np.polyfit(a[m], cl[m], 1)[0] / fit["slope"] - 1), 1)
import aerosandbox as asb                                          # calmer air (high number) lets the flow stay smooth for longer
for n in (9, 7, 5, 3): out[f"NeuralFoil smooth, zero-lift drag with turbulence setting {n}"] = round(float(np.squeeze(asb.Airfoil("naca0012").get_aero_from_neuralfoil(alpha=0., Re=RE, mach=M, n_crit=n, model_size="xxxlarge")["CD"])), 5)
(HERE / "v07_cause.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
