"""V-05: predicts the strength of the 34 thin-web beams of test T04. Reads the library's inputs/ folder only.

    source tools/setup/activate.sh
    python validation/V-05_thin-web-beams/predict.py            # hand formulas now, then CalculiX beam by beam; safe to stop and restart
    python validation/V-05_thin-web-beams/predict.py --hand     # hand formulas only, 1 second, plain Python
    python validation/V-05_thin-web-beams/predict.py --freeze   # writes the dated prediction files once every beam is done

Each finished beam is kept in runs.jsonl, so a restart carries on. About 5 minutes a beam on 4 processor cores, 0.5 GB of memory.
"""
import json, pathlib, sys, time
import fe_model as F, hand_formulas as H
HERE = pathlib.Path(__file__).resolve().parent; RUNS = HERE / "runs.jsonl"; WORK = HERE.parents[1] / "output/validation/V-05"
KN = 4.4482216
def done(): return {r["beam"]: r for r in map(json.loads, RUNS.read_text().splitlines())} if RUNS.exists() else {}
def stamp(): return time.strftime("%Y-%m-%d %H:%M %Z")
def save(name, method, rows, spread):
    f = HERE / name
    if f.exists(): sys.exit(f"{name} is already frozen; it is never rewritten")
    f.write_text(f"# saved {stamp()}, {method}\nbeam,highest_load_kip,failure_seen,highest_load_kN,low_kip,high_kip\n" + "".join(f"{n},{p:.3f},{m},{p*KN:.2f},{p*(1-spread):.2f},{p*(1+spread):.2f}\n" for n, p, m in rows)); print("saved", name)


if __name__ == "__main__":
    B = F.beams()
    if "--hand" in sys.argv: [print(f"{n:11}{p['load_kip']:8.2f} kip  {p['failure']}") for n, p in ((n, H.predict(b)) for n, b in B.items())]; sys.exit()
    if "--freeze" in sys.argv:
        R = done(); miss = [n for n in B if n not in R]
        if miss: sys.exit(f"not finished: {miss}")
        if not (HERE / "prediction_hand.csv").exists(): save("prediction_hand.csv", "NACA diagonal-tension formulas recalled from textbooks; not blind because NACA partly fitted them to these beams", [(n, p["load_kip"], p["failure"]) for n, p in ((n, H.predict(b)) for n, b in B.items())], .15)
        save("prediction_calculix.csv", "CalculiX 2.24 one repeating bay with typical metal strengths; no adjustment", [(n, R[n]["load_kip"], R[n]["failure"]) for n in B], .15); sys.exit()
    todo = [a for a in sys.argv[1:] if a in B] or list(B)
    for n in todo:
        if n in done(): continue
        r, h = F.solve(B[n], F.size(B[n]), WORK, limit=7200); r["finished"] = stamp(); r["curve"] = [[float(f"{x:.4g}") if x is not None else None for x in c[:3]] for c in h[::max(1, len(h) // 40)]]
        with open(RUNS, "a") as f: f.write(json.dumps(r) + "\n")
        print(f"{n:11}{r['load_kip']:8.2f} kip  {r['failure']:18}{r['seconds']:5d} s  {r['stopped']}", flush=True)
        if "--one" in sys.argv: break
