"""V-07: XFOIL and NeuralFoil against wind-tunnel tests of the NACA 0012 wing section.

    source tools/setup/activate.sh && python validation/V-07_naca-0012/run.py

Reynolds number 6 million. Two cases: a smooth section (Abbott and von Doenhoff) and one
with grit glued on to force turbulent flow (Ladson, NASA TM-4074).
"""
import csv, json, pathlib, re, shutil, subprocess, sys, tempfile, time, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = pathlib.Path(__file__).parent
RE, MACH = 6e6, 0.15
ALPHAS = np.arange(-4, 20.01, 1.0)


def table(name):
    rows = list(csv.reader(open(HERE / name)))[1:]
    return np.array(rows, float)


def xfoil(trip):
    exe = shutil.which("xfoil") or sys.exit("Run: source tools/setup/activate.sh")
    with tempfile.TemporaryDirectory() as d:
        # PPAR sets 240 panels. XTR forces turbulent flow from a chosen place on the chord.
        cmd = (f"PLOP\nG F\n\nNACA 0012\nPPAR\nN 240\n\n\nOPER\nVISC {RE:g}\nMACH {MACH}\nITER 200\n"
               f"VPAR\nXTR {trip} {trip}\n\nPACC\npolar.txt\n\nASEQ 0 -4 -1\nINIT\nASEQ 0 20 1\nPACC\n\nQUIT\n")
        subprocess.run([exe], input=cmd, capture_output=True, text=True, cwd=d, timeout=200, errors="replace")
        rows = [r.split() for r in (pathlib.Path(d) / "polar.txt").read_text().splitlines()]
    data = np.array([[float(r[0]), float(r[1]), float(r[2])] for r in rows if len(r) >= 7 and re.fullmatch(r"-?\d+\.\d+(E[-+]\d+)?", r[0])])
    return data[np.unique(data[:, 0], return_index=True)[1]]


def neuralfoil(trip):
    import aerosandbox as asb
    r = asb.Airfoil("naca0012").get_aero_from_neuralfoil(
        alpha=ALPHAS, Re=RE, mach=MACH, xtr_upper=trip, xtr_lower=trip, model_size="xxxlarge")
    return np.c_[ALPHAS, r["CL"], r["CD"]]


def slope(a, cl):
    m = (a >= -4.3) & (a <= 8.3)
    return np.polyfit(a[m], cl[m], 1)[0]


def main():
    ladson, smooth_cl, smooth_cd = table("ladson_tm4074.csv")[:, 1:], table("abbott_lift.csv"), table("abbott_drag.csv")
    # Ladson's section stalls between 17 and 18 degrees. Only points before the stall count for drag.
    tests = {"tripped": dict(trip=0.05, lift=ladson[:, :2], drag=ladson[ladson[:, 0] < 17.9, 1:]),
             "smooth": dict(trip=1.0, lift=smooth_cl, drag=smooth_cd)}
    out, curves = {}, {}
    for case, t in tests.items():
        for name, tool in (("XFOIL", xfoil), ("NeuralFoil", neuralfoil)):
            start = time.time(); c = tool(t["trip"]); took = time.time() - start
            curves[case, name] = c
            # Drag is compared at equal lift, over the unstalled range 0 to 1.2.
            pre = c[: c[:, 1].argmax() + 1]
            use = (t["drag"][:, 0] >= -.03) & (t["drag"][:, 0] <= 1.2)
            err = 100 * (np.interp(t["drag"][use, 0], pre[:, 1], pre[:, 2]) / t["drag"][use, 1] - 1)
            s, st = slope(c[:, 0], c[:, 1]), slope(*t["lift"].T)
            top, topt = c[:, 1].max(), t["lift"][:, 1].max()
            out[f"{case} {name}"] = dict(
                lift_slope_per_deg=round(s, 4), test_slope=round(st, 4), slope_error_pct=round(100 * (s / st - 1), 1),
                drag_error_mean_pct=round(err.mean(), 1), drag_error_at_zero_lift_pct=round(err[abs(t["drag"][use, 0]).argmin()], 1), drag_error_worst_pct=round(err[abs(err).argmax()], 1),
                points_within_10pct=f"{(abs(err) <= 10).sum()} of {len(err)}",
                max_lift=round(top, 3), test_max_lift=round(topt, 3), max_lift_error_pct=round(100 * (top / topt - 1), 1),
                lift_pass=bool(abs(s / st - 1) <= .05), drag_pass=bool((abs(err) <= 10).all()), seconds=round(took, 2))
    (HERE / "result.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(2, 2, figsize=(10, 8))
    for i, (case, t) in enumerate(tests.items()):
        ax[i, 0].plot(*t["lift"].T, "o", ms=4, c="#333", label="Wind tunnel")
        ax[i, 1].plot(*t["drag"].T, "o", ms=4, c="#333", label="Wind tunnel")
        for name, col, st in (("XFOIL", "#0B5563", "-"), ("NeuralFoil", "#E8593B", "--")):
            c = curves[case, name]
            ax[i, 0].plot(c[:, 0], c[:, 1], st, c=col, label=name); ax[i, 1].plot(c[:, 1], c[:, 2], st, c=col, label=name)
        ax[i, 0].set(xlabel="Angle to the air, degrees", ylabel="Lift coefficient", xlim=(-5, 20), ylim=(-.6, 2), title=f"Lift, {case}")
        ax[i, 1].set(xlabel="Lift coefficient", ylabel="Drag coefficient", xlim=(-.6, 1.8), ylim=(0, .03), title=f"Drag, {case}")
    for a in ax.flat: a.grid(alpha=.3); a.legend(fontsize=8)
    fig.suptitle("NACA 0012, Reynolds number 6 million"); fig.tight_layout(); fig.savefig(HERE / "comparison.png", dpi=110)


if __name__ == "__main__":
    main()
