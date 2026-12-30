#!/usr/bin/env python3
"""Runs the published tests in validation/ again, from start to finish. Plain Python 3.9, nothing to install for this file.

    python3 tools/virtual_lab/lab.py list               # every case, what it needs and how long it takes
    python3 tools/virtual_lab/lab.py run V-10           # one case
    python3 tools/virtual_lab/lab.py run all            # every case, one after another
    python3 tools/virtual_lab/lab.py report             # the scoreboard on screen; add --save to write validation/scoreboard.csv
    python3 tools/virtual_lab/lab.py cards              # larger jobs that nobody has to run

For each case it: checks the fingerprints of the saved prediction; makes a temporary copy of the project; makes the prediction
again there and compares it with the saved one; scores the SAVED prediction again; reads the result against the pass mark.
Your own files are never changed, except by report --save. Options for run: --keep leaves the temporary copy for a look.
Exit code: 0 all is well (a missed pass mark is a result, not a fault), 1 something broke or no longer repeats.
"""
import csv, hashlib, json, os, pathlib, re, shutil, signal, subprocess, sys, threading, time
ROOT = pathlib.Path(__file__).resolve().parents[2]; HERE = ROOT / "tools/virtual_lab"; OUT = ROOT / "output/virtual_lab"
BOARD = ROOT / "validation/scoreboard.csv"
COPY = ["analysis", "data", "models", "validation", "tools/setup"]                       # about 15 MB
SKIP = shutil.ignore_patterns("__pycache__", ".DS_Store", "open-inventions", "*.blend", "*.glb", "*.jpg")
CASES = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
stamp = lambda: time.strftime("%Y-%m-%d %H:%M %Z")
sha = lambda b: hashlib.sha256(b).hexdigest()


# ---------- fingerprints ----------
def seals(case, root=ROOT):
    """Returns (number that hold, list of remarks, True if nothing is broken). Each fingerprint must also stand in the record made at the time."""
    good, notes, fine = 0, [], True
    for path, s in case.get("seals", {}).items():
        data = (root / path).read_bytes(); now = sha(data); record = s.get("record")
        if record and s["sha256"] not in (root / record).read_text(encoding="utf-8"): notes.append(f"{path}: fingerprint is missing from {record}"); fine = False
        elif now == s["sha256"]: good += 1
        elif s.get("bytes") and sha(data[:s["bytes"]]) == s["sha256"]: good += 1; notes.append(f"{path}: lines were added at the end later; the sealed part is unchanged")
        else: notes.append(f"{path}: CHANGED since it was sealed"); fine = False
    if case.get("library"):
        lib = root / "validation/library"
        for line in (lib / "fingerprints.txt").read_text().splitlines():
            h, name = line.split(None, 1)
            if not name.startswith(case["library"]): continue
            if sha((lib / name).read_bytes()) == h: good += 1
            else: notes.append(f"library/{name}: CHANGED since it was sealed"); fine = False
    return good, notes, fine


# ---------- comparing files ----------
NUMBER = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
def flat(o, at=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from flat(v, f"{at}/{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from flat(v, f"{at}/{i}")
    else: yield at, o


def cells(path, ignore=()):
    """A file as {place: value}. Dates, run times and comment lines are left out, because they always change."""
    text = path.read_text(encoding="utf-8"); drop = set(ignore) | {"seconds", "compared", "saved", "finished"}
    keep = lambda k: not drop & set(k.split("/"))
    if path.suffix == ".json": return {k: v for k, v in flat(json.loads(text)) if keep(k)}
    if path.suffix == ".jsonl": return {k: v for r in map(json.loads, text.splitlines()) for k, v in flat({r["beam"]: {q: r[q] for q in ("load_kip", "failure")}})}
    rows = list(csv.reader(l for l in text.splitlines() if not l.startswith("#")))
    return {f"{i}/{j}": v for i, r in enumerate(rows) for j, v in enumerate(r)}


def step_of(s):
    """Size of the last printed digit: 12.30 gives 0.01."""
    m = re.fullmatch(r"[-+]?\d*(?:\.(\d*))?(?:[eE]([-+]?\d+))?", s.strip())
    return 10.0 ** (int(m.group(2) or 0) - len(m.group(1) or "")) if m else 0.


def differ(old, new, tolerance=.001, part=False, ignore=()):
    """Compares a remade file with the saved one. Returns (values compared, list of differences). part: only the places the new file has."""
    a, b = cells(old, ignore), cells(new, ignore); bad = []; places = b if part else dict.fromkeys(list(a) + list(b))
    for k in places:
        if k not in a or k not in b: bad.append(f"{k}: only in the {'saved' if k in a else 'new'} file"); continue
        x, y = a[k], b[k]
        if x == y: continue
        xs, ys = str(x), str(y)
        if isinstance(x, bool) or isinstance(y, bool) or not (NUMBER.fullmatch(xs.strip()) and NUMBER.fullmatch(ys.strip())): bad.append(f"{k}: {xs[:40]} became {ys[:40]}"); continue
        if abs(float(xs) - float(ys)) > max(tolerance * abs(float(xs)), 1.01 * step_of(xs)): bad.append(f"{k}: {xs} became {ys}")
    return len(places), bad


# ---------- running ----------
def tools():
    """The surroundings that activate.sh sets up, and the Python to use."""
    env = dict(os.environ)
    if shutil.which("bash"):
        r = subprocess.run(["bash", "-c", "source tools/setup/activate.sh >/dev/null 2>&1; env -0"], cwd=str(ROOT), stdout=subprocess.PIPE)
        env = dict(x.split("=", 1) for x in r.stdout.decode(errors="replace").split("\0") if "=" in x)
    env.update(PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg", PYTHONUTF8="1")
    return env


def python_for(needs, env, extra=()):
    """Chooses a Python: the full tool set, the project's small set or this one. Takes the one that lacks least; needs count first, then extra.
    Returns (path, modules it lacks)."""
    ask = "import importlib.util as u, sys; print(*[m for m in sys.argv[1:] if not u.find_spec(m)])"; best = None
    for p in (pathlib.Path(env.get("SEA_DUCK_TOOLS", "")) / "py/bin/python", ROOT / ".venv/bin/python", ROOT / ".venv/Scripts/python.exe", pathlib.Path(sys.executable)):
        if not p.is_file(): continue
        lack = subprocess.run([str(p), "-c", ask] + list(dict.fromkeys([*needs, *extra])), env=env, stdout=subprocess.PIPE).stdout.decode().split(); score = (sum(m in needs for m in lack), len(lack))
        if best is None or score < best[0]: best = (score, str(p), lack)
    return best[1:]


class Watch(threading.Thread):
    """Adds up the memory of a program and everything it starts, twice a second."""
    def __init__(s, pid): super().__init__(daemon=True); s.pid, s.top, s.on = pid, 0, True; s.start()
    def run(s):
        while s.on:
            try: rows = [tuple(map(int, l.split())) for l in subprocess.run(["ps", "-axo", "pid=,ppid=,rss="], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode().splitlines()]
            except (OSError, ValueError): return
            family = {s.pid}; size = 0
            while size != len(family): size = len(family); family |= {p for p, q, _ in rows if q in family}
            s.top = max(s.top, sum(m for p, _, m in rows if p in family) * 1024); time.sleep(.5)


def go(python, args, cwd, env, log):
    """Runs one script. Returns (exit code, seconds, most memory in GB)."""
    t = time.time(); log.write(f"\n$ python {' '.join(args)}\n"); log.flush()
    p = subprocess.Popen([python] + args, cwd=str(cwd), env=env, stdout=log, stderr=subprocess.STDOUT, start_new_session=os.name == "posix"); w = Watch(p.pid)
    try:
        if hasattr(os, "wait4"):
            _, code, use = os.wait4(p.pid, 0); p.returncode = os.WEXITSTATUS(code) if os.WIFEXITED(code) else 1
            single = use.ru_maxrss * (1 if sys.platform == "darwin" else 1024)
        else: p.wait(); single = 0
    except BaseException:
        os.killpg(p.pid, signal.SIGTERM) if os.name == "posix" else p.terminate(); raise
    finally: w.on = False
    return p.returncode, time.time() - t, max(single, w.top) / 1e9


# ---------- pass marks ----------
def value(where, at, worst_of=()):
    for k in at: where = where[k]
    if worst_of: return max((where[k] for k in worst_of), key=abs)
    if isinstance(where, list): return f"{sum(bool(r['passed']) for r in where)} of {len(where)}"
    return where


def judge(case, folder):
    """Reads each pass mark's number from the scored result. Returns a list of (what, value as text, pass mark as text, met or None)."""
    out = []
    for m in case.get("marks", []):
        v = value(json.loads((folder / m["file"]).read_text(encoding="utf-8")), m["at"], m.get("worst_of", ())); u = m.get("unit", ""); show = f"{v:.3g}{u}" if isinstance(v, (int, float)) and not isinstance(v, bool) else str(v) + u
        if "max" in m: ok, want = abs(float(v)) <= m["max"], f"{m['max']}{u} or less"
        elif "min" in m: ok, want = float(v) >= m["min"], f"{m['min']}{u} or more"
        elif "share" in m: a, b = map(int, re.match(r"(\d+) of (\d+)", str(v)).groups()); ok, want = a >= m["share"] * b, "all" if m["share"] == 1 else f"{m['share']:.0%} or more"
        else: ok, want = None, "none set"
        out.append((m["what"], show, want, ok))
    return out


def run(name, keep=False):
    case = CASES[name]; folder = "validation/" + case["folder"]; print(f"\n{name}: {case['title']}"); r = dict(case=name, when=stamp(), seconds=0., memory_gb=0., problems=[]); env = tools()
    good, notes, fine = seals(case); r["seals"] = "none recorded, not a saved prediction" if not case.get("seals") else f"{good} hold" + ("" if fine else ", some BROKEN"); r["seal_notes"] = notes; print(f"   fingerprints: {r['seals']}"); [print("     ", n) for n in notes]
    if not fine: r["problems"] += notes
    python, absent = python_for(case["needs"], env, [m for t in case["stages"] for s in t["steps"] for m in s.get("needs", [])]); have = lambda p: shutil.which(p, path=env.get("PATH"))
    lack = [m for m in case["needs"] if m in absent] + [p for p in case.get("programs", []) if not have(p)]
    if lack: r["status"] = "not run"; print(f"   NOT RUN, tools missing: {', '.join(lack)}. See tools/virtual_lab/README.md"); return r
    work = OUT / f"copy-{name}-{os.getpid()}"; OUT.mkdir(parents=True, exist_ok=True); log = open(OUT / f"{name}.log", "w", encoding="utf-8"); compared = 0; r["differences"] = []; r["left_out"] = []
    try:
        for d in COPY: shutil.copytree(ROOT / d, work / d, ignore=SKIP)
        for stage in case["stages"]:
            shutil.rmtree(work / folder); shutil.copytree(ROOT / folder, work / folder, ignore=SKIP)       # each stage starts from the saved files
            for f in stage.get("remove", []): (work / folder / f).unlink()
            for s in stage["steps"]:
                short = [m for m in s.get("needs", []) if m in absent] + [p for p in s.get("programs", []) if not have(p)]
                if short: r["left_out"].append(s["run"]); print(f"   left out, needs {', '.join(short)}: {s['run']}"); continue
                args = s["run"].split(); code, sec, mem = go(python, [f"{folder}/{args[0]}"] + args[1:], work, env, log); r["seconds"] += sec; r["memory_gb"] = max(r["memory_gb"], mem)
                print(f"   {stage['what']}: {s['run']:42}{sec:7.1f} s{mem:6.2f} GB{'' if code == 0 else '   FAILED'}", flush=True)
                if code: r["problems"].append(f"{s['run']} stopped with an error; see output/virtual_lab/{name}.log"); r["status"] = "failed"; return r
            for c in stage.get("compare", []):
                c = c if isinstance(c, dict) else {"file": c}
                if any(x.split()[0] == c.get("made_by") for x in r["left_out"]): continue
                n, bad = differ(ROOT / folder / c["file"], work / folder / c["file"], c.get("tolerance", .001), c.get("part", False), c.get("ignore", ())); compared += n
                if bad: r["differences"].append(f"{c['file']}: {len(bad)} of {n} values differ, such as {bad[0]}"); print(f"      differs from the saved file: {r['differences'][-1]}")
        r["repeats"] = (f"yes, {compared} values" if not r["differences"] else "no: " + "; ".join(r["differences"])) + (f"; left out: {', '.join(r['left_out'])}" if r["left_out"] else ""); r["problems"] += r["differences"]
        r["marks"] = judge(case, work / folder); r["status"] = "ran"
        for what, got, want, ok in r["marks"]: print(f"      {what}: {got} (mark: {want}){'' if ok is None else '  met' if ok else '  MISSED'}")
        print(f"   repeats the saved numbers: {r['repeats']}\n   verdict: {verdict(case, r)}. {r['seconds']:.0f} s, {r['memory_gb']:.2f} GB"); return r
    finally:
        log.close()
        if keep: print("   copy kept in", work.relative_to(ROOT))
        else: shutil.rmtree(work, ignore_errors=True)


def verdict(case, r):
    marks = [ok for *_, ok in r["marks"] if ok is not None]
    return "compared, no numeric mark" if not marks else "passed" if all(marks) else f"missed ({sum(marks)} of {len(marks)} marks met)"


# ---------- scoreboard ----------
HEAD = "case,title,method,predicted_blind,pass_mark,result,verdict,usable_range,not_for,smallest_computer,run_seconds,peak_memory_gb,fingerprints,repeats_saved_numbers,last_run".split(",")
def board():
    old = {r["case"]: r for r in csv.DictReader(open(BOARD, encoding="utf-8"))} if BOARD.exists() else {}; last = OUT / "last_runs.json"; new = json.loads(last.read_text(encoding="utf-8")) if last.exists() else {}; rows = []
    for n, c in CASES.items():
        r, o = new.get(n), old.get(n, {}); row = dict(case=n, title=c["title"], method=c["method"], predicted_blind=c["blind"], usable_range=c["use"], not_for=c["not_for"], smallest_computer=c["computer"])
        if r and r["status"] == "ran": row.update(pass_mark="; ".join(f"{w}: {want}" for w, _, want, _ in r["marks"]), result="; ".join(f"{w}: {got}" for w, got, _, _ in r["marks"]), verdict=verdict(c, r), run_seconds=round(r["seconds"]), peak_memory_gb=round(r["memory_gb"], 2), fingerprints="; ".join([r["seals"]] + r["seal_notes"]), repeats_saved_numbers=r["repeats"], last_run=r["when"])
        else: row.update({k: o.get(k, "not run yet") for k in HEAD if k not in row})
        rows.append(row)
    return rows


def main():
    a = sys.argv[1:]; what = a[0] if a else ""
    if what == "list":
        for n, c in CASES.items(): print(f"{n:11}{c['title']}\n{'':11}needs: {', '.join(c['needs'] + c.get('programs', [])) or 'plain Python only'} | {c['computer']}")
        print("\nNot built yet:"); [print(f"{n:11}{t}") for n, t in json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["not_built"].items()]
    elif what == "run" and len(a) > 1:
        names = list(CASES) if a[1].lower() == "all" else [n for n in CASES if n.lower() == a[1].lower()]
        if not names: sys.exit(f"No case called {a[1]}. Try: list")
        t = time.time(); last = OUT / "last_runs.json"; bad = []; idle = []
        for n in names:
            r = run(n, "--keep" in a); OUT.mkdir(parents=True, exist_ok=True); L = json.loads(last.read_text(encoding="utf-8")) if last.exists() else {}; L[n] = r; last.write_text(json.dumps(L, indent=1) + "\n", encoding="utf-8")
            if r["problems"]: bad.append(n)
            if r["status"] == "not run": idle.append(n)
        print(f"\n{len(names)} cases, {time.time() - t:.0f} s. Problems: {', '.join(bad) or 'none'}. Not run: {', '.join(idle) or 'none'}. Next: python3 tools/virtual_lab/lab.py report"); sys.exit(bool(bad))
    elif what == "report":
        rows = board()
        for r in rows: print(f"{r['case']:11}{r['verdict']:32}{str(r['run_seconds']):>5} s{str(r['peak_memory_gb']):>6} GB  {r['title']}\n{'':11}{r['result']}")
        if "--save" in a:
            with open(BOARD, "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, HEAD, lineterminator="\n"); w.writeheader(); w.writerows(rows)
            print("\nsaved", BOARD.relative_to(ROOT))
    elif what == "cards":
        B = json.loads((HERE / "jobs.json").read_text(encoding="utf-8")); print(B["note"])
        for n in B["order"]:
            print(f"\n{n}"); [print(f"   {k.replace('_', ' ')}: {v}") for k, v in B["jobs"][n].items() if k != "change"]
    else: sys.exit(__doc__)


if __name__ == "__main__": main()
