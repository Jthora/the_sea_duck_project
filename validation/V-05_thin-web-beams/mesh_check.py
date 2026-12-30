"""V-05: do a finer mesh, a slower push or other starting waves change the answer?   python mesh_check.py   (one case at a time; run again until it prints nothing)
The two-bay cases (bays=2) for I-40-1D and III-25-7D were run by hand and are already in mesh_check.jsonl."""
import json
import fe_model as F
from predict import HERE, WORK
OUT = HERE / "mesh_check.jsonl"; B = F.beams()
CASES = [(b, *c) for b in ("IV-72-2S", "I-25-3D") for c in (("standard", 1, {}), ("coarse, 1.5 x size", 1.5, {}), ("fine, 0.6 x size", .6, {}), ("ten times less mass, so a slower push", 1, dict(heavy=.1)), ("web waves 2 x, upright bow 3 x", 1, dict(wave=1., bow=3e-3)))]
# Added after the comparison with the measurements, to look for the cause of the misses. They change nothing in the saved prediction.
# II-25-8S with four bays was stopped after 25 minutes, unfinished.
CASES = [("I-40-1D", "four bays, long slanting bow", 1, dict(bays=4)), ("II-25-8S", "fine, 0.6 x size", .6, {}), ("II-25-8S", "web waves 2 x, upright bow 3 x", 1, dict(wave=1., bow=3e-3))] + CASES
if __name__ == "__main__":
    have = {(r["beam"], r["case"]) for r in map(json.loads, OUT.read_text().splitlines())} if OUT.exists() else set()
    for b, name, s, kw in CASES:
        if (b, name) in have: continue
        e = F.size(B[b]); r, _ = F.solve(B[b], e * s, WORK, patch=e if s < 1 else 1, limit=7200, **kw); r = dict(case=name, **r)
        with open(OUT, "a") as f: f.write(json.dumps(r) + "\n")
        print(f"{b:11}{name:38}{r['load_kip']:9.2f} kip  highest {r['highest_force_kip']:8.2f}  {r['failure']:18}{r['elements']:6d} elements {r['seconds']:5d} s", flush=True); break
