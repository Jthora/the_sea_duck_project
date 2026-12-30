"""AP-014: does one guessed propeller number decide which engine is best?

    source tools/setup/activate.sh
    python analysis/AP-014_cargo-first/propeller.py        a few seconds, writes results/propeller.json

The climb sums say how much of a perfect propeller's thrust a real one gives while climbing. AP-010 guessed 0.74. This varies only that number.
"""
import json, sys
sys.dont_write_bytecode = True
import wing as W
A, P0 = W.A, W.P0
CASES = {"PT6A-60A, 25 m wing": ("PT6A-60A", 61., 25., True), "PT6A-65B, 25 m wing": ("PT6A-65B", 61., 25., True), "PT6A-60A, 27 m wing": ("PT6A-60A", 61., 27., True)}
if __name__ == "__main__":
    R = dict(status="estimate, not approved for any use", cases=[])
    for n, c in CASES.items():
        for f in (.70, .74, .78, .80, .82, .85):
            pw, size, hot = W.ENGINES[c[0]]; p, dkg, dd, _ = W.shape(*c); A.P.clear(); A.P.update({**p, "climb_propeller_quality": f}); o = {**A.BASE, "kg": dkg, "drag": dd, "span": c[2], "power": pw, "size": size, "hot": hot}; A.P["cruise_kt"] = 120
            climb = A.air(o, W.TOP, True); lim = W.TOP if climb >= 2 else A.hot_weight(o); R["cases"].append(dict(aircraft=n, factor=f, climb_hot_pct=round(climb, 2), cargo_300_nm_normal_kg=round(A.cargo(o, 300)), cargo_300_nm_hot_kg=round(A.cargo(o, 300, lim)))); print(R["cases"][-1])
    (W.HERE / "results/propeller.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
