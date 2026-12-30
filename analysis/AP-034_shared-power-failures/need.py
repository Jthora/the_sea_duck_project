"""AP-034: shaft power the fuel cell version needs to climb after a failure, with one propeller stopped or with both still turning.

    source tools/setup/activate.sh; python analysis/AP-034_shared-power-failures/need.py      seconds; writes results/need.json
"""
import json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-025_propulsion-crossover"))
import crossover as C
C.start(); A, TR, X, G = C.A, C.TR, C.X, C.TR.G
T = json.load(open(HERE.parent / "AP-026_breakthrough-sea-duck/results/variants.json"))["tank"]
P, limit, parts, f = C.aircraft("fc_shared", "breakthrough", weight="likely", h2=821, over=dict(tank=float(T["tank"]), pod_drag=float(T["pod_drag"]))); d = C.base(17000, A.named("CT7-9C"), "likely")[0]; e = P.e


def slope(kg, cl, ratios, kw, extra_cd, extra_m2, engines):
    """AP-018's climb sum (30 C, sea level). engines 2: both propellers share kw, none is feathered and no rudder is needed."""
    S, b, W, rho = d["area_m2"], d["span_m"], kg * G, X.HOT["rho"]; vs = math.sqrt(2 * W / (rho * S * cl)); disc = math.pi * d["prop_m"] ** 2 / 4; best = -99
    for r in ratios:
        v = r * vs; q = .5 * rho * v * v; th = A.thrust(v, kw / engines / .7457, d["prop_m"], d["prop_q"], rho, engines); one = engines == 1
        best = max(best, 100 * (th - q * (f + extra_cd * S + (.06 * disc if one else 0) + extra_m2) * (1.03 if one else 1) - W * W / (q * math.pi * b * b * .75)) / W)
    return best
R = lambda a, z: [a + (z - a) * i / 6 for i in range(7)]; gear = .9 * (d["water_kg"] / X.REF) ** (2 / 3); land = limit * d["land"]
RULES = {"wheels down, 0%": (limit, 1.9, [1.1], .015, gear, 0.), "after takeoff, 2.4%": (limit, 1.9, R(1.13, 1.6), .015, 0, 2.4), "wheels and flaps up, 1.2%": (limit, 1.5, R(1.18, 1.7), 0, 0, 1.2), "go-around, 2.1%": (land, 2.2 / 1.21, R(1.2, 1.4), .02, 0, 2.1)}
out = {}
for n, (kg, cl, rr, cd, m2, want) in RULES.items():
    row = {}
    for eng in (1, 2):
        lo, hi = 200., 4000.
        for _ in range(30): m = (lo + hi) / 2; lo, hi = (lo, m) if slope(kg, cl, rr, m, cd, m2, eng) >= want else (m, hi)
        row["one propeller" if eng == 1 else "both propellers"] = round(hi)
    out[n] = row; print(n, row)
res = dict(status="estimate, not approved for any use", takeoff_kg=round(limit), shaft_kw_needed=out, one=max(r["one propeller"] for r in out.values()), both=max(r["both propellers"] for r in out.values()), motor_kw=e.kw, installed_electric_kw=round(e.total), electric_to_shaft=round(e.shaft, 4)); print({k: v for k, v in res.items() if k != "shaft_kw_needed"})
(HERE / "results/need.json").write_text(json.dumps(res, indent=1) + "\n")
