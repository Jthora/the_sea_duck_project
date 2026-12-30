"""V-14: predict seven empty weights with AP-001 version 2, unchanged.   python3 predict.py [--write]

Two adjustments, both decided before looking: a pure flying boat has no wheels, so its landing-gear line is removed (beaching gear is not part of
empty weight); a three-engine aircraft has its engine, nacelle, propeller and engine-system lines multiplied by 3/2.
No growth, no small-parts line and no allowance for rules, because these are finished aircraft.
"""
import csv, datetime, hashlib, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / "analysis/AP-001_empty-weight"))
from inputs import AIRCRAFT
from weights_v1 import calibrate
from weights_v2 import predict
F, _ = calibrate()


def groups(a):
    g = predict(a, F)
    if not a["wheels"]: g.pop("gear")
    for n in ("engines", "nacelles", "propellers", "propulsion_systems"): g[n] *= a["engines"] / 2
    return g


if __name__ == "__main__":
    P = {n: groups(a) for n, a in AIRCRAFT.items()}; keys = list(dict.fromkeys(k for g in P.values() for k in g)); rows = [["aircraft", "group", "gross_kg", "predicted_empty_kg", "pass_low_kg", "pass_high_kg"] + keys]
    for n, g in P.items():
        W, e = AIRCRAFT[n]["mtow_kg"], sum(g.values()); rows.append([n, AIRCRAFT[n]["group"], round(W), round(e), round(e - .03 * W), round(e + .03 * W)] + [round(g.get(k, 0)) for k in keys]); print(f"{n:24}{W:8.0f}{e:8.0f}{e / W:7.1%}")
    if "--write" in sys.argv:
        with open(HERE / "predictions.csv", "w", newline="") as h: csv.writer(h, lineterminator="\n").writerows(rows)
        root = HERE.parents[1]; files = [HERE / "predictions.csv", HERE / "inputs.py", HERE / "predict.py", root / "analysis/AP-001_empty-weight/weights_v1.py", root / "analysis/AP-001_empty-weight/weights_v2.py", root / "analysis/AP-001_empty-weight/inputs/calibration.json", root / "data/group-weights.csv"]
        (HERE / "frozen.txt").write_text("Frozen " + datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z") + ", before any of the seven empty weights was opened.\nPass mark: each prediction within 3 points of gross weight (predicted minus published, divided by gross).\nVerdict on the method: passed only if all five aircraft in the main group pass. The two outside the 10 to 30 tonne range are reported separately.\n\n" + "".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(root)}\n" for f in files)); print("frozen")
