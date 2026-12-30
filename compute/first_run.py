#!/usr/bin/env python3
"""First session on a new computer: tests what is installed and saves one small private result.

    python3 compute/first_run.py               about 10 minutes; uses a quarter of the cores and up to about 2 GB of memory
    python3 compute/first_run.py --cores 4
    python3 compute/first_run.py --share       also puts a copy without private details in compute/results/, ready to read and commit

It installs nothing and changes no setting. Anything missing is skipped, and the last lines say how to add it.
Exit codes: 0 nothing failed, 1 a test failed or missed its mark. Skipped tests are listed and do not count as passes.
"""
import argparse, json, os, pathlib, re, shutil, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; OUT = ROOT / "output/compute"


def call(title, cmd, minutes):
    print("\n== %s" % title, flush=True); t = time.time()
    try: p = subprocess.run([str(c) for c in cmd], cwd=str(ROOT), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, timeout=60 * minutes)
    except subprocess.TimeoutExpired: print("Stopped after %d minutes" % minutes); return None, "stopped after %d minutes" % minutes
    print(p.stdout.strip()[-1800:], flush=True); print("(%.0f seconds)" % (time.time() - t)); return p.returncode, p.stdout


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--cores", type=int, default=max(1, (os.cpu_count() or 4) // 4)); a.add_argument("--share", action="store_true"); a = a.parse_args()
    py, todo = sys.executable, []; r = dict(date=time.strftime("%Y-%m-%d %H:%M %Z"), cores_used=a.cores)

    call("What this computer has", [py, HERE / "check_computer.py"], 2)
    found = json.loads((OUT / "computer.json").read_text())["found"]
    r["computer"] = {k: found[k] for k in ("Processor type", "System", "Cores in use", "Memory, GB", "NVIDIA ARM system", "CUDA", "OpenFOAM", "Load now") if k in found}

    gpu = OUT / "gpu-env/bin/python"; card = found.get("CUDA", "no")[0] != "n"; qualify = ROOT / "physforge/tools/qualify.py"
    if not qualify.exists(): todo.append("Memory, CUDA and water-solver tests: git submodule update --init")
    else:
        code, text = call("Memory, CUDA and the water solver", [py, qualify] + (["--python", gpu] if gpu.exists() else []), 45)
        m = re.search(r"Private report: (\S+)", text)
        if m: sys.path.insert(0, str(qualify.parent)); import qualify as q; full = json.loads((ROOT / "physforge" / m.group(1)).read_text()); r["qualify"] = {k: v for k, v in full.items() if k in q.SHARED | {"cuda_really_ran"}}
        r["qualify_exit_code"] = code

    if card and gpu.exists():
        code, _ = call("Flow on the graphics card, with an exact answer to compare", [gpu, HERE / "gpu_speed.py", "--largest", "192", "--require-cuda"], 10)
        r["graphics_flow"] = json.loads((OUT / "gpu_speed.json").read_text()) if code in (0, 2) else "did not finish"; r["graphics_flow_exit_code"] = code
    elif card: todo.append("Graphics-card flow test: bash compute/install_linux.sh gpu")

    code, text = call("OpenFOAM: water collapsing in a tank", [py, HERE / "flow.py", "run", "dam-break"], 5)
    r["dam_break"] = "passed" if code == 0 and re.search(r"passed\s+True", text) else ("OpenFOAM not found" if "not found" in text else "busy" if code == 75 else "failed")
    if r["dam_break"] == "passed":
        if r["computer"].get("OpenFOAM") == "not found": r["computer"]["OpenFOAM"] = "container or OPENFOAM_CMD"
        code, text = call("OpenFOAM: a two-minute trial of the ship hull", [py, HERE / "flow.py", "trial", "dtc-coarse", "--cores", a.cores, "--gentle"], 20)
        r["ship_trial"] = [l.strip() for l in text.splitlines() if "second" in l or "hour" in l][-4:]; r["ship_trial_finished"] = code == 0
    elif r["dam_break"] == "OpenFOAM not found": todo.append("OpenFOAM: bash compute/install_linux.sh openfoam   (asks before using administrator rights)")

    r["skipped"] = todo; name = "first-run-%s.json" % time.strftime("%Y-%m-%d-%H%M"); text = json.dumps(r, indent=1, ensure_ascii=False) + "\n"
    OUT.mkdir(parents=True, exist_ok=True); (OUT / name).write_text(text); print("\n== Finished\nPrivate result: output/compute/" + name)
    if a.share: (HERE / "results" / name).write_text(text); print("Copy to read and then commit: compute/results/" + name)
    for t in todo: print("To add  " + t)
    if r["dam_break"] == "passed": print("Next: let a scheduler call  python3 compute/flow.py next --minutes 30 --keep-free 4 --max-load 0.7 --max-hours 12 --max-temp 85")
    bad = r.get("qualify_exit_code", 0) not in (0,) or r.get("graphics_flow_exit_code", 0) != 0 or r["dam_break"] == "failed" or r.get("ship_trial_finished") is False
    if bad: print("Something failed or missed its mark. Read the text above.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__": main()
