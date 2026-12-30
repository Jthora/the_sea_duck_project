"""How much does the V-13 score depend on what we fed in? Made after the results were known, so not blind. Nothing here changes the prediction.

    python validation/V-13_propeller/after.py        1 s
"""
import csv
import numpy as np
import method as M, predict as P
points = [x for x in csv.DictReader(open(M.HERE / "comparison.csv")) if x["group"] == "scored"]; af, cli = P.shape()
def score(af=af, cli=cli, body=True, power=1.):
    e = []
    for x in points:
        b, j, cp = int(x["blades"]), float(x["J"]), float(x["CP"]) * power
        e.append(100 * (M.ct(b, af, cli, j, cp, j * P.RPM / 60 * P.D / 340, .47)[0] * (M.body(P.BODY, P.D, j) if body else 1) / float(x["CT_measured"]) - 1))
    return f"average size {np.mean(np.abs(e)):.1f}%, signed average {np.mean(e):+.1f}%, worst {max(e, key=abs):+.1f}%"
for name, k in (("as sealed", {}), ("no loss to the housing", dict(body=False)), ("design lift 0.40", dict(cli=.4)), ("design lift 0.60", dict(cli=.6)), ("activity factor 90", dict(af=90.)), ("power read 1% low", dict(power=1.01)), ("power read 1% high", dict(power=.99))): print(f"{name:24}", score(**k))
