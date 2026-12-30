"""V-10: predict NACA's V-bottom planing plate (library test T02). 5 seconds.

    source tools/setup/activate.sh && python validation/V-10_planing-plate/predict.py [--save]

Method 1 is OpenPlaning (Savitsky's formulas) with its default settings. Method 2 is Shuford's formula, written
from memory of NACA TN 3939 and not checked against the paper. Reads only T02's inputs/ folder.
"""
import csv, datetime, hashlib, math, pathlib, sys, warnings
from scipy.optimize import brentq
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "validation/V-01_s40-hull"))
warnings.filterwarnings("ignore")
from openplaning import PlaningBoat
B, BETA, RHO, NU = .1016, 20., 1015.6, 9.801e-7
RUNS = ROOT / "validation/library/T02_tn2876-planing-plate/inputs/runs.csv"


def boat(trim, V, keel):
    """OpenPlaning's forces when the keel is wet over `keel` metres. Moments about the keel at the back edge."""
    b = PlaningBoat(V, 1, B, 0, 0, 1, BETA, 0, 0, 0, ahr=0, tau=trim, rho=RHO, nu=NU); b.z_wl = -keel * math.sin(math.radians(trim)); b.get_forces()
    return dict(L=b.hydrodynamic_force[1] + b.skin_friction[1], R=b.hydrodynamic_force[0] + b.skin_friction[0], keel=b.L_K / B, chine=b.L_C / B, lam=b.lambda_W, cp=b.lcp / B)


def shuford(trim, V, lam):
    t, be, A, q = math.radians(trim), math.radians(BETA), 1 / lam, .5 * RHO * V * V; S = lam * B * B
    a = .5 * math.pi * A * t / (1 + A) * math.cos(t) ** 2 * (1 - math.sin(be)); c = 4 / 3 * math.sin(t) ** 2 * math.cos(t) ** 3 * math.cos(be)
    cf = .075 / (math.log10(V * lam * B / NU) - 2) ** 2; F = q * cf * S / math.cos(be); N = q * S * (a + c)
    k = math.tan(be) / math.tan(t) / math.pi / 2
    return dict(L=N - F * math.sin(t), R=N * math.tan(t) + F * math.cos(t), keel=lam + k, chine=max(0, lam - k), lam=lam, cp=lam * (.875 * a + .5 * c) / (a + c))


def solve(f, load, hi):
    return f(brentq(lambda x: f(x)["L"] - load, .01 * hi, hi))


def main(save):
    out = {"1_openplaning": [], "2_shuford": []}; head = "run resistance_lb mean_wet_length_beams keel_wet_length_beams chine_wet_length_beams centre_of_pressure_from_stern_beams limits".split()
    for r in csv.DictReader(open(RUNS)):
        t, L, V, cv = float(r["trim_deg"]), float(r["load_N"]), float(r["speed_m_s"]), float(r["speed_coefficient"])
        for k, f, hi in (("1_openplaning", lambda x: boat(t, V, x), 20 * B), ("2_shuford", lambda x: shuford(t, V, x), 60)):
            try: p = solve(f, L, hi)
            except ValueError: print(k, r["run"], "no solution"); continue
            out[k].append((r["run"], round(p["R"] / 4.44822, 2), *(round(p[c], 2) for c in ("lam", "keel", "chine", "cp")), "inside" if p["lam"] <= 4 and cv <= 13 else "outside"))
    now = datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z"); d = HERE / "predictions"
    for k, rows in out.items():
        if not save: print(k, len(rows), sum(x[-1] == "inside" for x in rows)); [print(*x) for x in rows[::12]]; continue
        d.mkdir(exist_ok=True); p = d / f"{k}.csv"
        if p.exists(): sys.exit(f"{p.name} is already saved. Predictions are never replaced.")
        with open(p, "w", newline="") as f: f.write(f"# saved {now}, {k}, before any T02 result was opened. Expected error: 10% inside limits, 20% outside\n"); w = csv.writer(f); w.writerow(head); w.writerows(rows)
        print(hashlib.sha256(p.read_bytes()).hexdigest(), p.name)


if __name__ == "__main__": main("--save" in sys.argv)
