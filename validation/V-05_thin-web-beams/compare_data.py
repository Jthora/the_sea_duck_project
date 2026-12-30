"""V-05: one row per beam with both errors in per cent. Used by plot.py; run alone, it splits the score by what really failed."""
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent; T = HERE.parent / "library/T04_tn2662-shear-web-beams/sealed"
def load_all():
    P = {k: {r["beam"]: r for r in csv.DictReader(open(HERE / f"prediction_{f}.csv").read().splitlines()[1:])} for k, f in (("fe", "calculix"), ("hand", "hand"))}
    if not (HERE / "result_held-back.json").exists(): raise SystemExit("Run compare.py on both halves first")
    return [dict(beam=r["beam"], part=part, seen=r["failure_seen"].strip(), **{k: 100 * (float(p[r["beam"]]["highest_load_kip"]) / float(r["highest_load_kip"]) - 1) for k, p in P.items()}) for part in ("practice", "held-back") for r in csv.DictReader(open(T / part / "results.csv"))]
if __name__ == "__main__":
    R = load_all()
    for s in sorted({r["seen"] for r in R}):
        q = [r for r in R if r["seen"] == s]; print(f"{s:18}{len(q):3} beams", *(f"| {k}: average {sum(r[k] for r in q)/len(q):+5.1f}%, average size {sum(abs(r[k]) for r in q)/len(q):4.1f}%, range {min(r[k] for r in q):+.0f} to {max(r[k] for r in q):+.0f}%" for k in ("fe", "hand")))
