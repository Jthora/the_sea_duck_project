"""AP-030: does models/large/large.py still give exactly the kerosene aircraft it gave before the hydrogen versions were added?

    source tools/setup/activate.sh
    python analysis/AP-030_two-versions-one-airframe/same_as_before.py      about 1 min; writes results/same_as_before.json

Runs the old program, taken from Git, beside the new one and compares every number, every solid and the STEP file.
"""
import hashlib, json, pathlib, re, subprocess, sys, tempfile, types
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; BEFORE = "99359e0"; FILE = "models/large/large.py"; sys.path.insert(0, str(ROOT / "models/large"))


def program(text, name): m = types.ModuleType(name); m.__file__ = str(ROOT / FILE); exec(compile(text, FILE, "exec"), m.__dict__); return m


if "--one" not in sys.argv: print("comparing, about a minute")
old = program(subprocess.run(["git", "-C", str(ROOT), "show", f"{BEFORE}:{FILE}"], capture_output=True, text=True, check=True).stdout, "old"); new = program((ROOT / FILE).read_text(), "new"); R = dict(old_version=BEFORE, numbers={}, solids={})
for n, f in {"long wing": lambda m: m.current("long"), "short wing": lambda m: m.current("short"), "AP-019's aircraft": lambda m: m.chosen(17000), "14 tonnes": lambda m: m.chosen(14000)}.items():
    a, b = (json.dumps(m.report(f(m)), sort_keys=True) for m in (old, new)); R["numbers"][n] = dict(same=a == b, figures=len(re.findall(r"-?\d+\.?\d*", a)))
def solids(m):
    """Every solid's volume, box and middle, and the STEP file without its time stamp."""
    from build123d import Compound, export_step
    P = m.build(m.current("long"), 0.); facts = {}
    for n, p in P.items(): p.label = n; q = p.bounding_box(); c = p.center(); facts[n] = [p.volume, *q.min, *q.max, c.X, c.Y, c.Z]
    with tempfile.TemporaryDirectory() as d: f = pathlib.Path(d) / "x.step"; export_step(Compound(children=list(P.values())), str(f)); text = re.sub(r"'\d{4}-\d\d-\d\dT[^']*'", "'time'", f.read_text())
    return dict(facts=facts, step=hashlib.sha256(text.encode()).hexdigest())
if "--one" in sys.argv: print(json.dumps(solids(dict(old=old, new=new)[sys.argv[-1]]))); sys.exit()
a, b = (json.loads(subprocess.run([sys.executable, __file__, "--one", w], capture_output=True, text=True, check=True).stdout.splitlines()[-1]) for w in ("old", "new"))      # one process each, because the STEP writer numbers parts through a whole session
R["solids"] = dict(count=len(a["facts"]), same_names=list(a["facts"]) == list(b["facts"]), same_volumes_places_and_sizes=a["facts"] == b["facts"], step_file_same_except_its_time_stamp=a["step"] == b["step"], step_sha256_without_time=b["step"])
R["all_the_same"] = all(v["same"] for v in R["numbers"].values()) and a == b; print(json.dumps(R, indent=1)); (HERE / "results/same_as_before.json").write_text(json.dumps(R, indent=1) + "\n")
