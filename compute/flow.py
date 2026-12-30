#!/usr/bin/env python3
"""Prepares, runs, pauses and reports water-flow simulations with OpenFOAM.

    python3 compute/flow.py list
    python3 compute/flow.py trial  dtc-coarse                # builds the case, times 40 steps, estimates the rest
    python3 compute/flow.py run    dtc-coarse --minutes 60   # runs for an hour, saves and stops; repeat to continue
    python3 compute/flow.py stop   dtc-coarse                # from another terminal: saves and stops
    python3 compute/flow.py report dtc-coarse --share        # also saves the result in compute/results/
    python3 compute/flow.py next                             # for a scheduler: one short, polite session on the next unfinished job
    python3 compute/flow.py compare dtc-coarse               # puts the results of both programs side by side

Options: --cores 4   --minutes 60   --gentle (gives way to other programs)   --fresh (deletes the old case first)
         --backend fast (PhysForge's changed solver, kept in its own folder; the default is OpenFOAM's own)
         --max-temp 85 (saves and stops at that temperature in °C)   --keep-free 4 (GB of memory to leave for others)
For next: --max-load 0.7 (share of the cores already busy)   --max-hours 12
Exit codes: 0 did some work, 3 nothing left to do, 75 busy so try later, anything else is a fault.
Only one simulation runs at a time.
Needs OpenFOAM and Python 3.8 or newer. Results go to output/compute/, which Git ignores.
"""
import argparse, fcntl, json, math, os, pathlib, platform, re, shutil, signal, subprocess, sys, time
import cases

ROOT = cases.ROOT; OUT = ROOT / "output/compute"
BOOK = json.loads((ROOT / "compute/jobs.json").read_text()); JOBS = BOOK["jobs"]
IMAGE = "opencfd/openfoam-default:2512"        # has both ARM and Intel/AMD versions, 386 MB to download
stamp = lambda: time.strftime("%Y-%m-%d %H:%M %Z")
FAST = ROOT / "physforge/work/bin/interFoamFast"
SOLVERS = {"openfoam": "interFoam", "fast": "'%s'" % FAST}
folder = lambda name, backend: OUT / (name if backend == "openfoam" else name + "-" + backend)


def lock(name):
    """Holds a lock that ends by itself when the last program holding it ends, even after a crash or a power cut."""
    OUT.mkdir(parents=True, exist_ok=True); f = open(str(OUT / (name + ".lock")), "w")
    try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); return f
    except OSError: print("Busy: another simulation is running in this copy of the project"); sys.exit(75)


def revision():
    """The versions of the project and of PhysForge that made a result. A plus sign means files were changed since."""
    out = {}
    for name, d in (("sea_duck", ROOT), ("physforge", ROOT / "physforge")):
        if not (d / ".git").exists(): continue
        g = lambda *c: subprocess.run(["git", "-C", str(d)] + list(c), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True).stdout.strip()
        out[name] = g("rev-parse", "--short", "HEAD") + ("+" if g("status", "--porcelain", "-uno") else "")
    return out


def openfoam():
    """Finds OpenFOAM: a command you name, an installed copy, or a container."""
    if os.environ.get("OPENFOAM_CMD"): return os.environ["OPENFOAM_CMD"].split(), "chosen by OPENFOAM_CMD"
    for v in ("openfoam2606", "openfoam2512", "openfoam2506", "openfoam2412", "openfoam2206", "openfoam"):
        if shutil.which(v): return [v], v
    for app in sorted(pathlib.Path.home().glob("sea-duck-tools/openfoam/*.app")) + sorted(pathlib.Path("/Applications").glob("OpenFOAM*.app")):
        return [str(app / "Contents/Resources/etc/openfoam")], app.stem
    if shutil.which("docker"):
        return ["docker", "run", "--rm", "--init", "--user", "%d:%d" % (os.getuid(), os.getgid()), "-e", "HOME=/tmp",
                "-v", "%s:%s" % (ROOT, ROOT), "-w", str(ROOT), "--entrypoint", "/usr/bin/openfoam2512", IMAGE], "container " + IMAGE
    sys.exit("OpenFOAM was not found. See compute/README.md, step 3.")


OF, OF_NAME = None, None


def foam(case, command, log=None, check=True):
    """Runs one OpenFOAM command inside the case folder."""
    full = OF + ["-c", "cd '%s' && %s" % (case, command)]
    if not log: return subprocess.run(full, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout
    print("  " + command.split(" > ")[0], flush=True)
    with open(case / log, "w") as f: code = subprocess.run(full, stdout=f, stderr=subprocess.STDOUT).returncode
    if code and check: sys.exit("Failed: %s\nThe last lines of %s:\n%s" % (command, case / log, "".join(open(case / log).readlines()[-15:])))


def free_gb():
    if sys.platform == "linux":
        return int(re.search(r"MemAvailable:\s+(\d+)", open("/proc/meminfo").read()).group(1)) / 1048576
    t = subprocess.run(["vm_stat"], stdout=subprocess.PIPE, universal_newlines=True).stdout
    page = int(re.search(r"page size of (\d+)", t).group(1))
    return sum(int(re.search(k + r":\s+(\d+)", t).group(1)) for k in ("Pages free", "Pages inactive", "Pages purgeable")) * page / 1e9


def used_gb(case):
    """Memory of the running solver, from the process list. Not available inside a container."""
    t = subprocess.run(["ps", "-axo", "rss=,command="], stdout=subprocess.PIPE, universal_newlines=True).stdout
    return sum(int(l.split()[0]) for l in t.splitlines() if re.search(r"^\s*\d+\s+(\S*/)?interFoam\w*'?( |$)", l)) / 1048576


def hottest():
    v = []
    for z in pathlib.Path("/sys/class/thermal").glob("thermal_zone*/temp"):
        try: v.append(int(z.read_text()) / 1000)
        except (OSError, ValueError): pass
    return max(v) if v else None


def build(name, case, cores, backend="openfoam"):
    job = JOBS[name]; print("Building %s with %s" % (name, OF_NAME), flush=True)
    tut = {"dam": "laminar/damBreak/damBreak"}.get(job["case"], "RAS/DTCHull")
    foam(ROOT, "cp -R $FOAM_TUTORIALS/multiphase/interFoam/%s '%s' && chmod -R u+w '%s'" % (tut, case, case))
    if not (case / "system/controlDict").exists(): sys.exit("OpenFOAM's tutorial files are missing. Install the full package, not only the solvers.")
    if job["case"] == "dtc":
        cases.dtc(case, job)
        foam(case, "mkdir -p constant/triSurface && cp $FOAM_TUTORIALS/resources/geometry/DTC-scaled.stl.gz constant/triSurface/")
    if job["case"] == "s40": cases.s40(case, job)
    if job["case"] == "dam":
        cases.swap(case / "system/controlDict", (r"^startFrom\s.*", "startFrom latestTime;"))
    else:
        foam(case, "surfaceFeatureExtract", "log.features")
    foam(case, "blockMesh", "log.blockMesh")
    if job["case"] != "dam":
        for i in range(1, 7):
            foam(case, "topoSet -dict system/topoSetDict.%d" % i, "log.topoSet%d" % i)
            foam(case, "refineMesh -dict system/refineMeshDict -overwrite", "log.refineMesh%d" % i)
        foam(case, "snappyHexMesh -overwrite", "log.snappyHexMesh")
    foam(case, "checkMesh", "log.checkMesh", check=False)
    foam(case, "rm -rf 0 && cp -R 0.orig 0")
    foam(case, "setFields", "log.setFields")
    t = (case / "log.checkMesh").read_text(); cells = int(re.search(r"^\s+cells:\s+(\d+)", t, re.M).group(1))
    if cores > 1:
        (case / "system/decomposeParDict").write_text("FoamFile { version 2.0; format ascii; class dictionary; object decomposeParDict; }\n"
                                                      "numberOfSubdomains %d;\nmethod scotch;\n" % cores)
        foam(case, "decomposePar -force", "log.decomposePar")
        foam(case, "mpirun -np %d renumberMesh -overwrite -parallel" % cores, "log.renumberMesh")
    state = dict(job=name, backend=backend, revision=revision(), cells=cells, cores=cores, openfoam=OF_NAME, built=stamp(), mesh_faults=not re.search("Mesh OK", t), sessions=[])
    save(case, state); print("  %s cells" % format(cells, ",")); return state


def save(case, state): (case / "run.json").write_text(json.dumps(state, indent=1) + "\n")


def load(case):
    if not (case / "run.json").exists(): sys.exit("%s has not been built yet. Start with: python3 compute/flow.py trial %s" % (case.name, case.name))
    return json.loads((case / "run.json").read_text())


def set_stop(case, value): cases.swap(case / "system/controlDict", (r"^stopAt\s.*", "stopAt          %s;" % value))


def steps(text):
    """Pairs of (step, elapsed seconds) from a solver log. ExecutionTime counts processor time only, which would
    look far too short when a graphics card does the work, so we read ClockTime. It is rounded to whole seconds."""
    out, now = [], None
    for line in text.splitlines():
        if line.startswith("Time = "): now = line[7:].strip()
        elif line.startswith("ExecutionTime = ") and now: out.append((float(now), float(line.split("ClockTime =")[1].split()[0]))); now = None
    return out


def go(name, case, state, minutes, gentle, trial=0, max_temp=0, keep_free=0, held=None):
    job = JOBS[name]; cores = state["cores"]; end = job.get("iterations", 1)
    if (case / "RUNNING").exists(): print("  The last session ended without saving. Continuing from the save before it.")
    solver = SOLVERS[state.get("backend", "openfoam")]; n = len(state["sessions"]) + 1; log = case / ("log.solver.%d" % n)
    set_stop(case, "endTime"); (case / "RUNNING").write_text(stamp())
    run = "exec " + ("nice -n 15 " if gentle else "") + ("mpirun -np %d %s -parallel" % (cores, solver) if cores > 1 else solver)
    began, t0, peak, hot, asked = stamp(), time.time(), 0, None, ""
    env = dict(os.environ, OMP_NUM_THREADS="1")
    f = open(str(log), "w"); p = subprocess.Popen(OF + ["-c", "cd '%s' && %s" % (case, run)], stdout=f, stderr=subprocess.STDOUT, env=env, start_new_session=True, pass_fds=[held.fileno()] if held else [])
    def ask(why):
        nonlocal asked
        if not asked: asked = why; print("  Saving and stopping: " + why, flush=True); set_stop(case, "writeNow")
    signal.signal(signal.SIGINT, lambda *a: ask("you pressed Ctrl-C")); signal.signal(signal.SIGTERM, lambda *a: ask("asked to stop"))
    print("Running on %d cores since %s" % (cores, began), flush=True); shown = 0
    while p.poll() is None:
        time.sleep(2); peak = max(peak, used_gb(case)); h = hottest(); hot = h if hot is None or (h and h > hot) else hot
        s = steps(log.read_text()[-400000:]) if trial or time.time() - shown > 60 else []
        if s and time.time() - shown > 60:
            shown = time.time(); left = ""
            if job["case"] != "dam" and len(s) > 5: left = ", about %.1f hours left" % ((end - s[-1][0]) * (s[-1][1] - s[0][1]) / (len(s) - 1) / 3600)
            print("  step %g of %g%s" % (s[-1][0], end, left), flush=True)
        if trial and len(s) >= trial: ask("the trial is finished")
        if minutes and time.time() - t0 > minutes * 60: ask("%g minutes are up" % minutes)
        if max_temp and h and h > max_temp: ask("the computer reached %.0f °C" % h)
        if keep_free and free_gb() < keep_free / 2: ask("other programs need the memory")
    f.close(); (case / "RUNNING").unlink(); text = log.read_text(); s = steps(text)
    if len(s) < 2: sys.exit("The solver stopped early. The last lines of %s:\n%s" % (log, text[-1500:]))
    rate = (s[-1][1] - s[len(s) // 4][1]) / max(1, len(s) - 1 - len(s) // 4)
    state["sessions"].append(dict(start=began, finish=stamp(), hours=round((time.time() - t0) / 3600, 3), steps=len(s), last=s[-1][0],
                                  seconds_per_step=round(rate, 3), peak_GB=round(peak, 2) or None, hottest_C=hot, gentle=gentle, stopped_because=asked or None, revision=revision(), clean_exit=p.returncode == 0))
    save(case, state)
    done = s[-1][0] >= end - 1e-6
    print("Stopped at step %g of %g. %.2f seconds a step, %.1f GB of memory%s." % (s[-1][0], end, rate, peak, ", %.0f °C at the hottest" % hot if hot else ""))
    if p.returncode and not done: sys.exit("The solver reported a fault. Read %s" % log)
    if job["case"] != "dam" and not done: print("Estimate for the rest: %.1f hours at this speed. Continue with: python3 compute/flow.py run %s --minutes 60" % ((end - s[-1][0]) * rate / 3600, name))
    if done: report(name, case)


def forces(case):
    """Reads the force history. Rows from a restarted session replace overlapping older ones."""
    out = {}
    for kind in ("force", "moment"):
        rows = {}
        for d in sorted((case / "postProcessing/forces").glob("*"), key=lambda d: float(d.name)):
            for p in sorted(d.glob(kind + "*.dat")):
                for line in open(p):
                    if line[0] != "#" and line.strip():
                        v = [float(x) for x in line.replace("(", " ").replace(")", " ").split()]; rows[v[0]] = v[1:]
        out[kind] = rows
    return out


def next_job(a):
    """One session for a scheduler. Never starts when memory is short, the processor is busy or another job is running."""
    held = lock("next"); lock("simulation").close()
    openfoam()          # stops here if it is missing, so that no job gets the blame
    if a.max_temp and (hottest() or 0) > a.max_temp - 10: print("Busy: the computer is at %.0f °C" % hottest()); sys.exit(75)
    cores = a.cores or max(1, (os.cpu_count() or 2) // 4)
    load = os.getloadavg()[1] / (os.cpu_count() or 1)
    if load > a.max_load: print("Busy: %.0f%% of the processor is in use" % (100 * load)); sys.exit(75)
    for name in BOOK["order"]:
        case, job = folder(name, a.backend), JOBS[name]; state = load_quiet(case); size = state["cells"] if state else job["cells_estimate"]
        last = state["sessions"][-1] if state and state["sessions"] else None; end = job.get("iterations", 1)
        if (case / "FAILED").exists(): print("Skipped %s: it failed before. Read %s" % (name, case / "FAILED")); continue
        if last and last["last"] >= end - 1e-6: continue
        if last and job["case"] != "dam" and (end - last["last"]) * last["seconds_per_step"] / 3600 > a.max_hours:
            print("Skipped %s: it needs more than %g hours" % (name, a.max_hours)); continue
        need = max(.3, 2.0 * size / 1e6)
        if free_gb() - need < (4 if a.keep_free is None else a.keep_free): print("Busy: %s needs about %.1f GB of memory and %.1f GB is free" % (name, need, free_gb())); sys.exit(75)
        print("Next job: " + name, flush=True); args = [sys.executable, __file__, "run" if last else "trial", name, "--gentle", "--backend", a.backend, "--minutes", str(a.minutes or 30), "--max-temp", str(a.max_temp), "--keep-free", str(4 if a.keep_free is None else a.keep_free)]
        if not state: args += ["--cores", str(1 if job["case"] == "dam" else cores)] + (["--fresh"] if case.exists() else [])
        child = subprocess.Popen(args); signal.signal(signal.SIGTERM, lambda *_: child.send_signal(signal.SIGTERM)); signal.signal(signal.SIGINT, signal.SIG_IGN)
        code = child.wait(); state = load_quiet(case)
        if code == 75: sys.exit(75)
        if code: case.mkdir(parents=True, exist_ok=True); (case / "FAILED").write_text("%s: exit code %d. Delete this file to try again.\n" % (stamp(), code)); sys.exit(1)
        if state["sessions"][-1]["last"] >= end - 1e-6: report(name, case, share=True)
        return
    print("Nothing left to do"); sys.exit(3)


def load_quiet(case): return json.loads((case / "run.json").read_text()) if (case / "run.json").exists() else None


def report(name, case, share=False):
    job, state = JOBS[name], load(case); out = dict(job=name, backend=state.get("backend", "openfoam"), revision=revision(), question=job["question"], cells=state["cells"], cores=state["cores"], openfoam=state["openfoam"],
        processor=platform.machine(), steps=state["sessions"][-1]["last"] if state["sessions"] else 0, sessions=state["sessions"], reported=stamp())
    if job["case"] == "dam":
        # The tank is open at the top and the splash leaves it after about 0.32 s, so only the time before that counts.
        text = "".join(p.read_text() for p in sorted(case.glob("log.solver.*"))); w = []
        for block in text.split("\nTime = ")[1:]:
            v = re.findall(r"Phase-1 volume fraction = ([\d.e+-]+)", block)
            if v and float(block.split()[0]) <= .3: w.append(float(v[-1]))
        out["water_change_percent"] = round(100 * (w[-1] / w[0] - 1), 4)
        out["passed"] = out["steps"] >= 1 - 1e-6 and abs(out["water_change_percent"]) < .1
    else:
        F = forces(case); t = sorted(F["force"]); tail = t[-max(1, len(t) // 4):]
        mean = lambda kind, i: sum(F[kind][k][i] for k in tail if k in F[kind]) / len(tail)
        drag = [2 * abs(F["force"][k][0]) for k in tail]; avg = sum(drag) / len(drag); half = len(drag) // 2 or 1
        out.update(drag_N=round(avg, 2), pressure_drag_N=round(2 * abs(mean("force", 3)), 2), friction_drag_N=round(2 * abs(mean("force", 6)), 2),
                   drag_swing_percent=round(100 * (max(drag) - min(drag)) / avg, 1),
                   drag_drift_percent=round(100 * (sum(drag[half:]) / len(drag[half:]) / (sum(drag[:half]) / half) - 1), 1) if len(drag) > 3 else None)
        # Settled: the last quarter of the run neither drifts nor swings much, and the run is complete.
        out["settled"] = bool(out["steps"] >= job["iterations"] and abs(out["drag_drift_percent"]) < 2 and out["drag_swing_percent"] < 10)
        limit = BOOK[job["case"]]["pass_percent"]; tank = BOOK["dtc"] if job["case"] == "dtc" else cases.tank_point(job)
        out["tank_drag_N"] = round(tank["drag_N"], 2); out["drag_error_percent"] = round(100 * (avg / tank["drag_N"] - 1), 1); good = [out["drag_error_percent"]]
        if job["case"] == "s40":
            out.update(lift_N=round(2 * mean("force", 2), 1), tank_lift_N=round(tank["lift_N"], 1), nose_up_moment_Nm=round(-2 * mean("moment", 1), 1), tank_moment_Nm=round(tank["moment_Nm"], 1))
            out["lift_error_percent"] = round(100 * (out["lift_N"] / tank["lift_N"] - 1), 1); good.append(out["lift_error_percent"])
        out["within_%d_percent" % limit] = all(abs(g) <= limit for g in good)
        out["passed"] = bool(out["settled"] and out["within_%d_percent" % limit])
    (case / "result.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in out.items():
        if k != "sessions": print("  %-24s %s" % (k, v))
    print("Saved to %s" % (case / "result.json").relative_to(ROOT))
    if share:
        d = ROOT / "compute/results"; d.mkdir(exist_ok=True); p = d / ("%s-%s.json" % (case.name, time.strftime("%Y-%m-%d-%H%M")))
        p.write_text(json.dumps(out, indent=1) + "\n"); print("Shared copy: %s" % p.relative_to(ROOT))


def compare(name):
    """Both programs on the same job. The speeds are fair only if the computer was equally busy in both runs."""
    R = {}
    for b in SOLVERS:
        p = folder(name, b) / "result.json"
        if not p.exists(): sys.exit("No finished result with --backend %s yet" % b)
        R[b] = json.loads(p.read_text())
    a, b = R["openfoam"], R["fast"]; print("%-24s %12s %12s %9s" % ("", "OpenFOAM", "fast", "change"))
    speed = lambda r: sum(s["seconds_per_step"] * s["steps"] for s in r["sessions"]) / sum(s["steps"] for s in r["sessions"])
    a["seconds_per_step"], b["seconds_per_step"] = speed(a), speed(b); far = []
    for k in ("water_change_percent", "drag_N", "lift_N", "nose_up_moment_Nm", "seconds_per_step"):
        if k not in a: continue
        c = 100 * (b[k] / a[k] - 1) if a[k] and not k.endswith("percent") else None; print("%-24s %12.4g %12.4g %9s" % (k, a[k], b[k], "" if c is None else "%+.2f%%" % c))
        if c is not None and k != "seconds_per_step" and abs(c) > 1: far.append(k)
    if (a["cells"], a["cores"]) != (b["cells"], b["cores"]): print("Unfair: the two runs used different grids or cores"); sys.exit(2)
    print("MISS: more than 1% apart in " + ", ".join(far) if far else "PASS: the answers agree within 1%"); sys.exit(2 if far else 0)


def main():
    global OF, OF_NAME
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("action", choices=["list", "trial", "run", "stop", "report", "next", "compare"]); a.add_argument("job", nargs="?")
    a.add_argument("--cores", type=int, default=0); a.add_argument("--minutes", type=float, default=0)
    a.add_argument("--gentle", action="store_true"); a.add_argument("--fresh", action="store_true")
    a.add_argument("--share", action="store_true"); a.add_argument("--keep-free", type=float); a.add_argument("--max-temp", type=float, default=0); a.add_argument("--backend", choices=list(SOLVERS), default="openfoam"); a.add_argument("--max-load", type=float, default=.7)
    a.add_argument("--max-hours", type=float, default=12); a = a.parse_args()
    if a.backend == "fast" and a.action in ("trial", "run", "next") and not FAST.exists(): sys.exit("PhysForge's solver is not built yet. See physforge/README.md")
    if a.action == "list":
        for n, j in JOBS.items():
            p = folder(n, a.backend) / "run.json"; s = json.loads(p.read_text())["sessions"] if p.exists() else []
            print("%-16s %-22s %s" % (n, "step %g of %g" % (s[-1]["last"], j.get("iterations", 1)) if s else "not started", j["question"]))
        return
    if a.action == "next": next_job(a); return
    if a.job not in JOBS: sys.exit("Choose a job from: " + ", ".join(JOBS))
    if a.action == "compare": compare(a.job); return
    case = folder(a.job, a.backend)
    if a.action == "stop": load(case); set_stop(case, "writeNow"); print("It will save and stop after the current step."); return
    if a.action == "report": load(case); report(a.job, case, a.share); return
    held = lock("simulation")
    if a.fresh and case.exists(): shutil.rmtree(str(case))
    OF, OF_NAME = openfoam(); OUT.mkdir(parents=True, exist_ok=True)
    if case.exists() and not (case / "run.json").exists(): sys.exit("An earlier build of this case did not finish. Repeat the command with --fresh.")
    if shutil.disk_usage(str(OUT)).free < 5e9: print("Busy: less than 5 GB of disk is free. Make room first."); sys.exit(75)
    print("%.1f GB of memory free" % free_gb())
    if case.exists():
        state = load(case)
        if a.cores and a.cores != state["cores"]: sys.exit("This case was built for %d cores. Use --fresh to change that." % state["cores"])
    else: state = build(a.job, case, a.cores or (1 if JOBS[a.job]["case"] == "dam" else max(1, (os.cpu_count() or 2) // 2)), a.backend)
    done = state["sessions"] and state["sessions"][-1]["last"] >= JOBS[a.job].get("iterations", 1) - 1e-6
    if done: print("This run is complete."); report(a.job, case); return
    go(a.job, case, state, a.minutes, a.gentle, 40 if a.action == "trial" and JOBS[a.job]["case"] != "dam" else 0, a.max_temp, a.keep_free, held)


if __name__ == "__main__": main()
