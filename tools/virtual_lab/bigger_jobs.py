#!/usr/bin/env python3
"""Runs the optional larger jobs listed by lab.py cards. Nobody has to run them. Plain Python; the card names the other tools.

    source tools/setup/activate.sh
    python3 tools/virtual_lab/bigger_jobs.py v05-all-beams                  # Ctrl-C stops; the same command carries on
    python3 tools/virtual_lab/bigger_jobs.py v05-four-bays
    python3 tools/virtual_lab/bigger_jobs.py s40-hump-12mm-deeper trial     # then: run --minutes 60, stop, report

The s40 jobs use compute/flow.py unchanged, with its own options. The only difference is how deep the hull sits.
Results go to output/, which Git ignores. Saved predictions and results in validation/ are never touched.
"""
import json, os, pathlib, shutil, subprocess, sys
import lab
ROOT = lab.ROOT; JOBS = json.loads((lab.HERE / "jobs.json").read_text(encoding="utf-8"))["jobs"]; V05 = "validation/V-05_thin-web-beams"


def beams(name):
    """A lasting copy of V-05 in output/. Its predict.py keeps each finished beam, so it can be stopped at any time."""
    env = lab.tools(); python = lab.python_for([], env)[0]; work = ROOT / "output/virtual_lab" / name
    if not shutil.which("ccx", path=env.get("PATH")): sys.exit("CalculiX (ccx) is missing. See tools/setup/README.md")
    if not work.exists():
        for d in (V05, "validation/library"): shutil.copytree(ROOT / d, work / d, ignore=lab.SKIP)
        (work / V05 / "runs.jsonl").unlink()
    if name == "v05-four-bays":
        code = "import sys,json; sys.path.insert(0, %r); import fe_model as F; b = F.beams()['II-25-8S']; r, _ = F.solve(b, F.size(b), 'work', limit=6*3600, bays=4); open('result.json', 'w').write(json.dumps(r, indent=1)); print(json.dumps(r, indent=1))" % str(work / V05)
        sys.exit(subprocess.run([python, "-c", code], cwd=str(work), env=env).returncode)
    r = subprocess.run([python, V05 + "/predict.py"], cwd=str(work), env=env).returncode
    if r: sys.exit(r)
    n, bad = lab.differ(ROOT / V05 / "runs.jsonl", work / V05 / "runs.jsonl", .005); print(f"{n // 2} beams run again. {len(bad)} values differ from the saved ones by more than 0.5%", *bad, sep="\n   ")


def deeper(name, rest):
    """compute/flow.py with one extra job, whose hull is lowered by the card's change."""
    sys.path.insert(0, str(ROOT / "compute")); import cases, flow
    down = JOBS[name]["change"]["deeper_m"]; base = JOBS[name]["change"]["same_as"]; old = cases.tank_point
    flow.JOBS[name] = dict(flow.JOBS[base], question=JOBS[name]["question"])
    def lower(job): t = old(job); t["draft"] += down; return t
    cases.tank_point = lower; sys.argv = ["compute/flow.py", (rest or ["trial"])[0], name] + rest[1:]; flow.main()


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in JOBS: sys.exit(__doc__ + "\nJobs: " + ", ".join(JOBS))
    try: deeper(a[0], a[1:]) if "deeper_m" in JOBS[a[0]].get("change", {}) else beams(a[0]) if a[0].startswith("v05") else sys.exit(f"{a[0]} has no input files yet. " + JOBS[a[0]]["input_files"])
    except KeyboardInterrupt: sys.exit("Stopped. Finished parts are kept.")
