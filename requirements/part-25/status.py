"""Show each design-driving transport rule beside the generator's latest check for one aircraft.

    python3 requirements/part-25/status.py              17 tonnes, near-term improvements
    python3 requirements/part-25/status.py 15000 PLAIN  another weight and kit (PLAIN, PACKAGE or FUTURE)

"met" means met on paper in a first check. It never means that the aircraft complies with the rule.
"""
import csv, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; W, KIT = (int(sys.argv[1]), sys.argv[2]) if len(sys.argv) > 2 else (17000, "PACKAGE")
rows = json.load(open(HERE.parents[1] / "analysis/AP-018_aircraft-generator/results/candidates.json"))["rows"]
found = [r for r in rows if r["run_kg"] == W and r["kit"] == KIT and not r["change"]]
if not found: sys.exit("No such aircraft. Weights: 8618, 12000, 15000, 17000, 20000. Kits: PLAIN, PACKAGE, FUTURE.")
checks = found[0]["checks"]; n = {"met": 0, "MISSED": 0, "no check": 0}
for r in csv.DictReader(open(HERE / "design-driving.csv")):
    hit = {k: v for k, v in checks.items() if r["generator_check"] and r["generator_check"] in k}; word = "no check" if not hit else "met" if all(v[2] for v in hit.values()) else "MISSED"; n[word] += 1
    print(f"{r['section']:50} {r['topic'][:38]:38} {word:9} {'; '.join(f'{k}: {v[0]}' for k, v in hit.items()) or r['status']}")
print(f"\n{W} kg, {KIT}: {n['met']} met on paper, {n['MISSED']} missed, {n['no check']} without an automatic check yet.")
states = {}
for r in csv.DictReader(open(HERE / "all-sections.csv")): s = r["state"].split(":")[0]; states[s] = states.get(s, 0) + 1
print("All sections of Part 25: " + ", ".join(f"{v} {k}" for k, v in states.items()) + ".")
