"""V-19: checks the seal, then scores.    python3 validation/V-19_wing-and-wheels/score.py     writes result.json"""
import hashlib, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; LB = .45359237
for line in (HERE / "sealed.txt").read_text().splitlines()[1:]: h, f = line.split("  "); assert hashlib.sha256((ROOT / f).read_bytes()).hexdigest() == h, f + " changed after sealing"
P = json.load(open(HERE / "prediction.json"))
PUBLISHED = {"Do X wing, struts and upper wing": 7559.4,                       # NACA AC 109, p. 4 (16,665 lb) and p. 15 (7,559.4 kg)
             "C-141A wheels": 10529 * LB, "C-133B wheels": 11062 * LB, "C-5A wheels": 37628 * LB}      # NASA CR-151970, table 5.2, PDF page 170
SAID = {"Do X wing, struts and upper wing": P["wing_kg"]["Do X"]["total"], **{f"{k} wheels": v["total"] for k, v in P["gear_kg"].items()}}
r = {k: dict(predicted_kg=SAID[k], published_kg=round(v), miss_percent=round(100 * (SAID[k] / v - 1), 1), counts=k[:4] != "C-5A") for k, v in PUBLISHED.items()}
for v in r.values(): v["within_15"] = abs(v["miss_percent"]) <= 15
g = P["gear_kg"]["C-141A"]; parts = {"tyres, wheels, brakes": (g["rolling"], 4092 * LB), "legs, main and nose": (g["main_legs"] + g["nose"], 5229 * LB), "folding jacks and controls": (g["folding"], 1208 * LB)}
out = dict(seal="unchanged", marks=r, all_counted_marks_met=all(v["within_15"] for v in r.values() if v["counts"]), C_141A_parts={k: dict(predicted_kg=a, published_kg=round(b), miss_percent=round(100 * (a / b - 1))) for k, (a, b) in parts.items()},
           upper_wing=dict(assumed_kg_per_m2=20, published_kg_per_m2=18))
(HERE / "result.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
