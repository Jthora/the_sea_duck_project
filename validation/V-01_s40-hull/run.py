"""V-01: planing-hull formulas (OpenPlaning, after Savitsky) against the 1933 tank test of the Sikorsky S-40 hull.

    source tools/setup/activate.sh && python validation/V-01_s40-hull/run.py

The tank held the model at a set trim and load and measured drag and pitching moment. We do the
same: hold trim, find the depth that carries the load, then compare. Nothing is fitted.
"""
import csv, json, pathlib, warnings
import numpy as np
warnings.filterwarnings("ignore")
from openplaning import PlaningBoat
from scipy.optimize import brentq
HERE = pathlib.Path(__file__).parent
IN, FT, LB = .0254, .3048, 4.44822
BEAM, FOREBODY = 17.86 * IN, 50.42 * IN          # TN 512, page 2
RHO, NU = 63.5 * .45359 / FT ** 3, 1.4e-5 * FT ** 2   # tank water, Table II heading
WB3 = 63.5 * (17.86 / 12) ** 3                   # lb, turns forces into coefficients


def predict(trim, load_lb, speed_fps, beam=BEAM, deadrise=22, lcg=4.25 * IN, vcg=14.56 * IN, rho=RHO, nu=NU):
    """Drag (N) and nose-up moment (N m) about the test's moment point, or None when the load cannot be carried."""
    b = PlaningBoat(speed_fps * FT, load_lb * LB, beam, lcg, vcg, .25 * FOREBODY, deadrise, 0, 0, 0,
                    ahr=0, tau=trim, rho=rho, nu=nu)
    s, c = np.sin(np.radians(trim)), np.cos(np.radians(trim))
    def lift(keel_wet):
        b.z_wl = (lcg + vcg * c / s - keel_wet) * s
        b.get_forces()
        return b.hydrodynamic_force[1] + b.skin_friction[1] - load_lb * LB
    try:
        k = brentq(lift, .02 * beam, 12 * beam)
    except ValueError:
        return None
    lift(k)
    # Air drag of the model is in the tank readings: 70 sq ft full size, coefficient 0.19 (TN 512, page 9).
    air = .5 * 1.225 * (speed_fps * FT) ** 2 * .19 * 70 / 49 * FT ** 2
    return dict(R=b.hydrodynamic_force[0] + b.skin_friction[0] + air, M=b.hydrodynamic_force[2] + b.skin_friction[2],
                keel=b.L_K, lam=b.lambda_W, area=b.wetted_bottom_area, cf=b.C_f)


def main():
    rows = [r for r in csv.DictReader(open(HERE / "tn512_table2.csv"))]
    out = []
    for r in rows:
        t, w, v, R, M = (float(r[k]) for k in ("trim_deg", "load_lb", "speed_fps", "resistance_lb", "moment_lbft"))
        cv = v / np.sqrt(32.174 * 17.86 / 12); p = predict(t, w, v)
        if p is None: continue
        q = .5 * RHO * (v * FT) ** 2
        out.append(dict(trim=t, load=w, speed=v, cv=cv, cd=w / WB3, R=R, Rp=p["R"] / LB, M=M, Mp=p["M"] / (LB * FT),
                        stop=int(r["moment_on_stop"]), keel_over_forebody=p["keel"] / FOREBODY, lam=p["lam"],
                        extra_area=(R * LB - p["R"]) / (q * p["cf"]) / FT ** 2))
    col = lambda k, m=None: np.array([o[k] for o in out])[slice(None) if m is None else m]
    err = 100 * (col("Rp") / col("R") - 1)
    fits = (col("keel_over_forebody") <= 1) & (col("lam") <= 4)
    cv, ld, tr = col("cv"), col("load"), col("trim")
    groups = {
        "all points": np.ones(len(out), bool),
        "below the hump, Cv under 2": cv < 2,
        "hump, Cv 2 to 3": (cv >= 2) & (cv < 3),
        "planing, Cv 3 to 5": (cv >= 3) & (cv < 5),
        "fast planing, Cv 5 and over": cv >= 5,
        "planing, load 40 lb and over, trim 5 to 7 deg": (cv >= 3) & (ld >= 40) & (tr >= 5) & (tr <= 7),
        "fast and light, Cv 5+, load 20 lb and under": (cv >= 5) & (ld <= 20)}
    res = {}
    for k, m in groups.items():
        f = m & fits; mo = f & (col("stop") == 0)
        res[k] = dict(points=int(m.sum()), inside_method_limits=int(f.sum()))
        if f.sum():
            res[k].update(drag_error_mean_pct=round(err[f].mean(), 1), drag_error_rms_pct=round(np.sqrt((err[f] ** 2).mean()), 1),
                drag_error_range_pct=[round(err[f].min(), 1), round(err[f].max(), 1)], within_15pct=int((abs(err[f]) <= 15).sum()),
                moment_error_mean_lbft=round((col("Mp") - col("M"))[mo].mean(), 1), extra_wet_area_ft2_mean=round(col("extra_area")[f].mean(), 2))
    # Trend: does the method choose the same best trim as the tank?
    best = {}
    for load, v0 in ((40, 30.5), (40, 35), (40, 45), (60, 30.3), (60, 35), (20, 36), (20, 50)):
        near = [o for o in out if o["load"] == load and abs(o["speed"] - v0) < 1.9]
        by = {}
        for o in near: by.setdefault(o["trim"], []).append((o["R"], o["Rp"]))
        if len(by) >= 3:
            best[f"{load} lb near {v0} ft/s"] = dict(tank_best_trim=min(by, key=lambda t: np.mean([x[0] for x in by[t]])),
                method_best_trim=min(by, key=lambda t: np.mean([x[1] for x in by[t]])))
    result = dict(groups=res, best_trim_deg=best, afterbody_bottom_area_ft2=round(31.79 * 15.8 / 144 / np.cos(np.radians(22)), 2))
    (HERE / "result.json").write_text(json.dumps(result, indent=2) + "\n"); print(json.dumps(result, indent=2))
    with open(HERE / "comparison.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(out[0]); w.writerows([[round(x, 3) for x in o.values()] for o in out])

    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(2, 2, figsize=(11, 8.5))
    cols = {20: "#E8593B", 40: "#0B5563", 60: "#C58B00", 80: "#7A4EAB"}
    for a, trim in zip((ax[0, 0], ax[0, 1]), (5, 7)):
        for load, c in cols.items():
            o = [x for x in out if x["trim"] == trim and x["load"] == load]
            a.plot([x["speed"] for x in o], [x["R"] for x in o], "o", ms=4, c=c, label=f"{load} lb, tank")
            v = np.linspace(8, 56, 60); P = [predict(trim, load, s) for s in v]
            ok = [p is not None and p["keel"] <= FOREBODY and p["lam"] <= 4 for p in P]
            y = np.array([p["R"] / LB if p else np.nan for p in P])
            a.plot(v, np.where(ok, y, np.nan), "-", c=c, label=f"{load} lb, method"); a.plot(v, y, ":", lw=.8, c=c)
        a.axvspan(0, 3 * np.sqrt(32.174 * 17.86 / 12), color="#999", alpha=.13)
        a.set(xlabel="Model speed, ft/s (grey: not yet fully planing)", ylabel="Drag, lb", xlim=(5, 57), ylim=(0, 26), title=f"Drag at {trim} degrees nose-up")
    ax[0, 0].legend(fontsize=7, ncol=2)
    s = ax[1, 0].scatter(cv[fits], err[fits], c=ld[fits], s=16, cmap="viridis"); ax[1, 0].axhline(0, c="k", lw=.8); ax[1, 0].axhspan(-15, 15, color="g", alpha=.1)
    fig.colorbar(s, ax=ax[1, 0], label="Load, lb"); ax[1, 0].set(xlabel="Speed coefficient Cv", ylabel="Drag error, percent (method minus tank)", title="Where the method fails", ylim=(-90, 60))
    m = fits & (col("stop") == 0); ax[1, 1].scatter(col("M")[m], col("Mp")[m], c=cv[m], s=16, cmap="plasma"); ax[1, 1].plot([-60, 60], [-60, 60], "k", lw=.8)
    ax[1, 1].set(xlabel="Moment in the tank, lb ft (nose-up positive)", ylabel="Moment from the method, lb ft", title="Pitching moment", xlim=(-60, 70), ylim=(-60, 70))
    for a in ax.flat: a.grid(alpha=.3)
    fig.suptitle("Sikorsky S-40 hull, 1/7 model: NACA TN 512 tank test against planing formulas"); fig.tight_layout(); fig.savefig(HERE / "comparison.png", dpi=110)


if __name__ == "__main__":
    main()
