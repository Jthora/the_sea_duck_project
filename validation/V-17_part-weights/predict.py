"""V-17: predict part weights.   python3 validation/V-17_part-weights/predict.py [--seal]      a few seconds"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; METHOD = ROOT / "analysis/AP-023_part-by-part-weight/method.py"; sys.path[:0] = [str(HERE), str(METHOD.parent)]
import method as M, aircraft as A
Z = M.Z


def one(a):
    w = dict(a["wing"]); mat = "metal 1941"        # the older alloys, as in AP-008
    if w["limit_n"] is None: w["limit_n"] = max(Z.manoeuvre_n(w["kg"]), Z.gust_n(w["kg"], w["S"], w["span"], w["VC_kt"], Z.slope(w["span"], w["S"])))
    r = dict(wing=M.wing(w, mat), tail=M.tail(a["tail"], mat, a.get("fabric", False)), body=M.land_body(**a["body"]) if "body" in a else Z.hull(a["hull"], Z.MAT[mat])["kg"], gear=M.gear(*a["gear"])["total"]); r["structure"] = sum(r.values()); return {k: round(v) for k, v in r.items()}


if __name__ == "__main__":
    out = dict(pass_mark="wing, body and gear each within 15%, the four groups together within 8%", blind={n: one(a) for n, a in A.BLIND.items()}, not_blind={n: one(a) for n, a in A.KNOWN.items()}); print(json.dumps(out, indent=1))
    if "--seal" in sys.argv:
        f = HERE / "prediction.json"; assert not f.exists(), "already sealed"; f.write_text(json.dumps(out, indent=1) + "\n"); now = subprocess.run(["date"], capture_output=True, text=True).stdout.strip(); s = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        (HERE / "sealed.txt").write_text(f"Sealed {now}, before the part weights were opened\n" + "".join(f"{s(p)}  {p.relative_to(ROOT)}\n" for p in (f, METHOD, HERE / "aircraft.py", ROOT / "analysis/AP-008_structure-weight/sizing.py"))); print((HERE / "sealed.txt").read_text())
