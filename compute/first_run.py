#!/usr/bin/env python3
"""First session on a new computer: tests what is installed and saves one small result file to share.

    python3 compute/first_run.py               about 5 minutes; uses a quarter of the cores and up to about 1 GB of memory
    python3 compute/first_run.py --cores 4

It installs nothing and changes no setting. Anything missing is skipped, and the last lines say how to add it.
The result goes in compute/results/ and leaves out the computer's name and model.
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
    a.add_argument("--cores", type=int, default=max(1, (os.cpu_count() or 4) // 4)); a = a.parse_args()
    py, todo = sys.executable, []; r = dict(date=time.strftime("%Y-%m-%d %H:%M %Z"), cores_used=a.cores)

    call("What this computer has", [py, HERE / "check_computer.py"], 2)
    found = json.loads((OUT / "computer.json").read_text())["found"]
    r["computer"] = {k: found[k] for k in ("Processor type", "System", "Cores in use", "Memory, GB", "NVIDIA ARM system", "CUDA", "OpenFOAM", "Load now") if k in found}

    memory = ROOT / "physforge/tools/memory_speed/run.sh"
    if not memory.exists(): todo.append("Memory test: git submodule update --init")
    elif not shutil.which("cc"): todo.append("Memory test: it needs a C compiler (Ubuntu package build-essential)")
    else:
        code, text = call("Memory speed of the processor and the graphics card", ["bash", memory], 5)
        r["memory_speed"] = [l for l in text.splitlines() if "GB/s" in l or "skipped" in l or "FAIL" in l or "fault" in l.lower() or "error" in l.lower()][:12]; r["memory_test_finished"] = code == 0

    gpu = OUT / "gpu-env/bin/python"
    if gpu.exists():
        code, _ = call("Flow on the graphics card, with an exact answer to compare", [gpu, HERE / "gpu_speed.py", "--largest", "192"], 10)
        r["graphics_flow"] = json.loads((OUT / "gpu_speed.json").read_text()) if code == 0 else "did not finish"
        water = ROOT / "physforge/solver/dam_break.py"
        if water.exists():
            code, text = call("Collapsing water on the graphics card, compared with a 1952 experiment", [gpu, water, "--width", "32", "64", "96", "--out", OUT / "water_column.json"], 15)
            r["water_column"] = json.loads((OUT / "water_column.json").read_text()) if code == 0 else "did not finish"
    else: todo.append("Graphics-card flow test: bash compute/install_linux.sh gpu")

    code, text = call("OpenFOAM: water collapsing in a tank", [py, HERE / "flow.py", "run", "dam-break"], 5)
    r["dam_break"] = "passed" if code == 0 and re.search(r"passed\s+True", text) else ("OpenFOAM not found" if "not found" in text else "failed")
    if r["dam_break"] == "passed":
        if r["computer"].get("OpenFOAM") == "not found": r["computer"]["OpenFOAM"] = "container or OPENFOAM_CMD"
        code, text = call("OpenFOAM: a two-minute trial of the ship hull", [py, HERE / "flow.py", "trial", "dtc-coarse", "--cores", a.cores, "--gentle"], 20)
        r["ship_trial"] = [l.strip() for l in text.splitlines() if "second" in l or "hour" in l][-4:]; r["ship_trial_finished"] = code == 0
    elif r["dam_break"] == "OpenFOAM not found": todo.append("OpenFOAM: bash compute/install_linux.sh openfoam   (asks before using administrator rights)")

    r["skipped"] = todo; f = HERE / "results" / ("first-run-%s.json" % time.strftime("%Y-%m-%d-%H%M")); f.parent.mkdir(exist_ok=True); f.write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n")
    print("\n== Finished\nSaved to %s. Read it, then share it." % f.relative_to(ROOT))
    for t in todo: print("To add  " + t)
    if r["dam_break"] == "passed": print("Next: let a scheduler call  python3 compute/flow.py next --minutes 30 --keep-free 4 --max-load 0.7 --max-hours 12")


if __name__ == "__main__": main()
