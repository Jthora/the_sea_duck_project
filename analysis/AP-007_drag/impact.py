"""AP-005's own checks repeated with this package's drag areas. Changes nothing in AP-005.
    source tools/setup/activate.sh; python analysis/AP-007_drag/impact.py      also writes results/impact.txt"""
import json, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "analysis/AP-005_closure"))
import closure as Q
out = []
def say(t): print(t); out.append(t)
for n, path in (("concept", None), ("best_candidate", ROOT / "analysis/AP-005_closure/inputs/best_candidate.json")):
    p = Q.load(path); b, f5, g, e = Q.quick(p); r = json.load(open(HERE / f"results/fixes_{n}.json")); say(f"{p['name']}: empty {e:,.0f} kg")
    say(f"  {'drag used':34}{'m2':>6}{'cargo 200 nm':>14}{'cargo 600 nm':>14}{'empty for 1,000 kg, 600 nm':>28}{'climb, one engine':>19}{'least spare thrust on water':>29}")
    for lab, f, k in [("AP-005", f5, 0), ("this study, as drawn", r["start_m2"], 0), ("bare sum of parts", r["start_m2"] / 1.15, 0), ("scaled fully by the misses", r["start_m2"] / 1.15 * 1.26, 0)] + [(c.lower() + " fixes", v["drag_m2"], v["added_kg"]) for c, v in r["cases"].items()]:
        need = p["takeoff_kg"] - p["people_kg"] - 1000 - (p["takeoff_kg"] - p["people_kg"] - e - k - Q.most_cargo(p, f, b, e + k, 600)); t = Q.takeoff(p, f, b)
        say(f"  {lab:34}{f:6.2f}{Q.most_cargo(p, f, b, e + k, 200):11.0f} kg{Q.most_cargo(p, f, b, e + k, 600):11.0f} kg{need:25.0f} kg{Q.climb_one_engine(p, f, b):17.1f}% {t['least_spare']:27.0f}%{'' if t['lifts_off'] else '  does not leave the water'}")
(HERE / "results/impact.txt").write_text("\n".join(out) + "\n")
