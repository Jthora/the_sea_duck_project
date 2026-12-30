"""V-19: predict one strut-braced wing and three sets of wheels that fold into a body.

    python3 validation/V-19_wing-and-wheels/predict.py            a few seconds, standard library only
    python3 validation/V-19_wing-and-wheels/predict.py --seal     once only: writes prediction.json and sealed.txt

The method is AP-023's method.py, unchanged. TM = NACA TM 546. AC = NACA AC 109. T = NASA CR-151970, table 5.2, PDF page 170, design rows only.
est = our estimate, made before the weights were opened.
"""
import hashlib, json, math, pathlib, subprocess, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; METHOD = ROOT / "analysis/AP-023_part-by-part-weight/method.py"; sys.path.insert(0, str(METHOD.parent))
import method as M
Z, LB, KT = M.Z, .45359237, .514444

DOX = dict(span=48., S=48 * 9.5, taper=1.,        # TM p. 3: rectangular, 48 m by 9.5 m
  tc=.135,                                        # TM p. 6: middle spar 1.2 m deep; 0.08 m added for the covering, est
  box=.59, rib=.83, fabric=True,                  # TM p. 6-7: three spars 2.8 m apart; three small girders between ribs 3.3 m apart; linen
  aileron=.053,                                   # TM p. 8: two of 12 by 1 m, with small balancers
  y_side=1.75,                                    # AC p. 14: hull 3.5 m wide
  kg=46000., limit_n=5 / 1.5,                     # TM p. 3: 46,000 kg and a breaking load of 5 times that. 1.5 between limit and breaking load
  landing_n=8 / 1.5,                              # TM p. 4: 8 for striking the water
  VC_kt=214 / 1.852, VD_kt=1.25 * 214 / 1.852,    # AC p. 14: 214 km/h; dive speed est
  points=[(2.28, 1450), (6.84, 1450), (11.4, 1450)],   # AC p. 15 engines, propellers, housings; upper wing 800 kg est. Six housings spread over 22.8 m
  strut_y=10.5, strut_angle=math.radians(27), strut_split=3, strut_thick=.20)      # TM p. 6 and 9; foot on the stub 4.2 m out and 3.2 m below the wing, est
STRUT_LENGTH = math.hypot(10.5 - 4.2, 3.2); UPPER = 22.8 * 1.75 * 20.              # TM p. 3 sizes; 20 kg per m2 est

GEAR = {  # T: takeoff weight, tyre pressure. Leg from pivot to axle: est
 "C-141A": (316100 * LB, 1.6, "straight", "high"), "C-133B": (286000 * LB, 1.3, "straight", "low"), "C-5A": (728000 * LB, 1.8, "straight", "low")}
MARK = "The Do X wing, the C-141A wheels and the C-133B wheels each within 15%. The C-5A is reported but does not count: it kneels and steers all its wheels, which the method leaves out"
SEEN = ["Do X: NOT strictly blind. A masking script failed on AC p. 15. The wing line stayed hidden, but the weights of every other group and the total showed, so the wing could be found by subtraction. We did not do that sum before sealing. Engine, propeller and housing weights from that page are used as loads",
        "C-141A, C-133B, C-5A: weight rows were masked and not seen. The AI may remember published figures from its training"]
RULE = "The planning weight may fall only if all three pass, and then only for the part that the test covers"


def dox(**change):
    a = {**DOX, **change}; vc, vd, n = a.pop("VC_kt"), a.pop("VD_kt"), a.pop("limit_n")
    a["cases"] = [dict(lift_n=n, inertia_n=n, VD=vc, cm=.05), dict(lift_n=1, inertia_n=1, VD=vd, cm=.05), dict(lift_n=.67, inertia_n=a.pop("landing_n"))]
    r = Z.wing(a, Z.MAT["metal 1941"]); st = r.get("strut_kg", 0); inner = (a.get("strut_y", 0) - a["y_side"]) / math.cos(a.get("strut_angle", 0))
    short = st * STRUT_LENGTH / inner if st else 0             # method.py draws a strut from the side of the hull. This one starts on the stub, so it is shorter
    return dict(main_wing=r["kg"] - st, struts=short, upper_wing=UPPER, total=r["kg"] - st + short + UPPER)


if __name__ == "__main__":
    out = dict(pass_mark=MARK, decision_rule=RULE, seen_before_sealing=SEEN, wing_kg={"Do X": {k: round(v) for k, v in dox().items()}}, gear_kg={k: {a: round(b) for a, b in M.gear(*v).items()} for k, v in GEAR.items()},
               sensitivity_of_Do_X_kg={k: round(dox(**v)["total"]) for k, v in {"landing 3 g": dict(landing_n=3.), "ribs 0.5 m apart": dict(rib=.5), "box half the chord": dict(box=.47), "metal skin behind the rear spar": dict(fabric=False)}.items()})
    print(json.dumps(out, indent=1))
    if "--seal" in sys.argv:
        f = HERE / "prediction.json"; assert not f.exists(), "already sealed"; f.write_text(json.dumps(out, indent=1) + "\n"); s = lambda p: hashlib.sha256(p.read_bytes()).hexdigest(); now = subprocess.run(["date"], capture_output=True, text=True).stdout.strip()
        (HERE / "sealed.txt").write_text(f"Sealed {now}\n" + "".join(f"{s(p)}  {p.relative_to(ROOT)}\n" for p in (f, pathlib.Path(__file__).resolve(), METHOD, ROOT / "analysis/AP-008_structure-weight/sizing.py")))
