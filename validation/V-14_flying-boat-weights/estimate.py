"""V-14: a likely, low and high empty weight for AP-018's 15 and 17 tonne PACKAGE cases.

    source tools/setup/activate.sh
    python validation/V-14_flying-boat-weights/estimate.py       about 10 seconds; writes estimate.json

Runs AP-018 unchanged, reads the plain formula weights it starts from, and adds up its extras again. The choices below are judgement, made after the
scores were known. They are not a new method, and nothing in AP-001 or AP-018 is altered.
"""
import json, pathlib, statistics, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / "analysis/AP-018_aircraft-generator"))
import candidates as C
X, plain = C.X, {}
_predict = X.predict
def spy(a, f): g = _predict(a, f); plain.clear(); plain.update(g); return g
X.predict = spy
K = json.load(open(HERE / "more_checks.json")); S = json.load(open(HERE / "result.json"))["scores"]
NEAR = [v["miss_points"] for v in K["hulls"].values()] + [v["miss_points"] for v in K["booms"].values()] + [S["Martin PBM-5A Mariner"]["miss_points"], -3.0]      # last: IAI Arava, AP-001 version 2
MID, PBM, UF1 = statistics.median(NEAR), S["Martin PBM-5A Mariner"]["miss_points"], max(NEAR)
out = {"near_misses_points": sorted(NEAR), "median": MID}
print("misses of the nine nearest aircraft, points:", sorted(NEAR), "median", MID)
for w in (15000, 17000):
    r = C.one((w, "PACKAGE", {})); g, p = r["groups_kg"], dict(plain); base = sum(p.values()); kit = r["inputs"]["kg"]
    carbon = sum(p[k] - g[k] for k in ("wing", "tail", "booms", "nacelles", "floats")); bare = sum(p[k] - g[k] for k in ("furnishings", "air_and_ice", "mooring")); fit = g["salt_protection"] + g["legs_kneeling_ramps"] + kit; rules = g["transport_rules_allowance"]
    likely = base - .5 * carbon - bare + fit + rules - MID / 100 * w      # half the carbon saving; no small parts; growth replaced by the measured median miss
    low = base - carbon - bare + fit - UF1 / 100 * w                       # all the carbon saving, no rules allowance, our formula as heavy as on the UF-1
    high = 1.05 * (base - bare + fit + rules - PBM / 100 * w)              # no carbon saving, formula as light as on the PBM-5A, 5% growth
    d = X.design(**r["inputs"]); cargo = lambda e: {m: X.fly(d, r["drag_m2"], e, X.MISSIONS[m])["cargo_kg"] for m in ("strict", "expected")}
    q = dict(generator_kg=r["empty_kg"], formulas_all_metal_kg=round(base), carbon_saving_taken_kg=round(carbon), bare_cabin_saving_kg=round(bare), salt_legs_and_package_kg=round(fit), rules_kg=rules, small_parts_kg=g["small_parts_left_out"], growth_kg=g["growth"],
             likely_kg=round(likely, -1), low_kg=round(low, -1), high_kg=round(high, -1), cargo_650_nm_kg={k: cargo(v) for k, v in dict(generator=r["empty_kg"], low=low, likely=likely, high=high).items()}); out[str(w)] = q; print(w, json.dumps(q, indent=1))
(HERE / "estimate.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
