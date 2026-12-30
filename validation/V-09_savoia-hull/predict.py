"""V-09: predict the Savoia S-55-X hull (library test T01) from its shape and another hull's tank test. 10 seconds.

    source tools/setup/activate.sh && python validation/V-09_savoia-hull/predict.py            # prints only
    ... predict.py --save      writes predictions/ with the time. Refuses to replace a saved prediction.

Reads only T01's inputs/ folder and S-40 data.
"""
import csv, datetime, hashlib, math, pathlib, sys
import numpy as np, method as m
from scipy.optimize import brentq
HERE = pathlib.Path(__file__).parent; T01 = m.ROOT / "validation/library/T01_tn635-savoia-hull/inputs"


def savoia():
    r = [x for x in csv.DictReader(open(T01 / "offsets_m.csv"))]; f = lambda x, k: float(x[k]) if x[k] else 0.
    rows = [(f(x, "x_from_bow_m") + (1e-5 if x["station"] == "19A" else 0), [(f(x, "deck_half_breadth_m"), f(x, "deck_m")), (f(x, "chine_half_breadth_m"), f(x, "chine_m")), (0, f(x, "keel_m"))]) for x in r if x["station"] != "AP"]
    keel, chine = .23571, .24130                                     # station 19F: the chine is 5.6 mm lower than the keel
    return m.Hull("S-55-X", .3617, .94056, keel, .9406, 0, 3.35, (.0008, keel + .0460), rows)
    # deadrise 0: the real bottom is hollow, about -2 degrees, and the formulas start at 0


def main(save):
    new, old, tank = savoia(), m.s40(), m.Tank(); fwd, up = new.centre; a = math.radians(new.keel_angle)
    lcg, vcg = fwd * math.cos(a) + up * math.sin(a), -fwd * math.sin(a) + up * math.cos(a)
    main_, plain, form = [], [], []
    for r in csv.DictReader(open(T01 / "runs_fixed_trim.csv")):
        t, L, v = float(r["trim_deg"]), float(r["load_N"]), float(r["speed_m_s"]); p = m.transfer(tank, old, new, t, L, v)
        main_.append((r["run"], round(p["R"] / m.LB, 2), round(p["M"] / m.LB / m.FT, 1), round(p["spread"] * p["R"] / m.LB, 2), "outside" if p["outside"] else "inside"))
        plain.append((r["run"], round(p["plain"] / m.LB, 2)))
        f = m.formula(new.b, 0, t + new.keel_angle, L / new.w3, v / math.sqrt(m.G * new.b), m.NU, new.forebody)
        if f and f[2]:
            fx, fz = new.centre_at(t); R = f[0] * L; form.append((r["run"], round(R / m.LB, 2), round((L * new.b * f[1] - fx * L - fz * R) / m.LB / m.FT, 1)))
    free, last = [], 3.
    for v in range(2, 49, 2):
        L = 81.5 * (1 - (v / 48.5) ** 2) * m.LB; g = lambda t: m.transfer(tank, old, new, t, L, v * m.FT)["M"]; ts = np.arange(-3, 12.1, .5); y = [g(t) for t in ts]
        i = [k for k in range(len(ts) - 1) if y[k] > 0 >= y[k + 1]]                       # steady balance: nose-up moment falls as trim rises
        i.sort(key=lambda k: abs(ts[k] - last)); t = brentq(g, ts[i[0]], ts[i[0] + 1], xtol=.02) if i else (12. if y[-1] > 0 else -3.)
        last = t                                                      # with several balance points, stay near the last one
        free.append((v, round(m.transfer(tank, old, new, t, L, v * m.FT)["R"] / m.LB, 2), round(t, 1), "balance" if i else "no balance found"))
    sets = {"1_tank_plus_corrections": (("run", "resistance_lb", "moment_lbft", "spread_lb", "S-40 range"), main_),
            "2_plain_tank_scaling": (("run", "resistance_lb"), plain), "3_planing_formulas_only": (("run", "resistance_lb", "moment_lbft"), form),
            "4_free_to_pitch": (("speed_fps", "resistance_lb", "trim_deg", "note"), free)}
    if not save:
        for k, (h, rows) in sets.items(): print(k, len(rows)); [print(*x) for x in (rows if k[0] == "4" else rows[::12])]
        return
    d = HERE / "predictions"; d.mkdir(exist_ok=True); now = datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    for k, (h, rows) in sets.items():
        p = d / f"{k}.csv"
        if p.exists(): sys.exit(f"{p.name} is already saved. Predictions are never replaced.")
        with open(p, "w", newline="") as f: f.write(f"# saved {now}, {k}, before any T01 result was opened\n"); w = csv.writer(f); w.writerow(h); w.writerows(rows)
        print(hashlib.sha256(p.read_bytes()).hexdigest(), p.name)


if __name__ == "__main__": main("--save" in sys.argv)
