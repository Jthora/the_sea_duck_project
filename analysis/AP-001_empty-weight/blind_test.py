"""Runs frozen version 1 on aircraft it was not fitted to.  python3 blind_test.py [--write]"""
import csv, datetime, json, subprocess, sys
from weights_v1 import HERE, ROOT, calibrate, predict
if subprocess.run([sys.executable, str(HERE / "freeze.py")]).returncode: sys.exit("Method changed since freezing.")
f, s = calibrate(); inp = json.load(open(HERE / "inputs/blind.json"))["aircraft"]
OUT = HERE / "results/blind_predictions_v1.json"
pred = {n: {k: round(v, 1) for k, v in predict(a, f).items()} for n, a in inp.items()}
if "--write" in sys.argv:
    OUT.write_text(json.dumps({"predicted_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "unit": "kg", "groups": pred,
                               "total": {n: round(sum(g.values()), 1) for n, g in pred.items()}}, indent=1))
assert json.loads(OUT.read_text())["groups"] == pred, "stored predictions differ from a fresh run"
pub = HERE / "inputs/published.json"
print(f"{'':32}{'predicted':>10}{'published':>10}{'miss, points':>13}")
for n, g in pred.items():
    P = sum(g.values()); W = inp[n]["mtow_kg"]
    if not pub.exists(): print(f"{n:32}{P:10.0f}"); continue
    for label, kg in json.load(open(pub))[n].items():
        if label != "note": print(f"{n:32}{P:10.0f}{kg:10.0f}{100 * (P - kg) / W:+13.1f}  {label}")
