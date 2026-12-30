"""Shared by the AP-020 scripts: opens the AP-018 generator, unchanged, and builds the 17 tonne aircraft."""
import hashlib, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; GEN = HERE.parent / "AP-018_aircraft-generator"; sys.path[:0] = [str(GEN), str(HERE.parent / "AP-008_structure-weight")]
import candidates as C                                             # AP-018's named aircraft; brings levers and generate with it
X, K, M, G, KT, LB = C.X, C.X.K, C.X.M, 9.80665, .514444, .45359237
PUB = json.load(open(HERE / "inputs/published.json")); SEA = 1025.0                      # kg per m3
STAMP = {p: hashlib.sha256((GEN / p).read_bytes()).hexdigest()[:12] for p in ("generate.py", "candidates.py", "levers.py")}      # which generator gave these numbers


def package(run=17000, **extra):
    """AP-018's PACKAGE aircraft, engine resized by AP-018's own rule unless kw is given."""
    if X.VOL is None: X.volumes(); K.HOOK.clear()
    c = {"run_kg": run, "prop_q": .80, **C.WING, **C.kit(run, "PACKAGE"), **extra}; c["kw"] = c.get("kw") or C.L.climb_kw(c)
    if c["kw"] > 1300: c["engine_kg"] = .27 * c["kw"]
    return c


def hull(lam):
    """The slim hull's own sizes at this scale. Width is across the chines, the sharp lower corners that shed water."""
    r = [[v * lam for v in q] for q in X.STATIONS]; step = min(r, key=lambda q: abs(q[0] - 8.016 * lam)); post = min(r, key=lambda q: abs(q[0] - 12.736 * lam))
    return dict(rows=r, beam=2 * max(q[2] for q in r), fore=step[0], aft=post[0] - step[0], beta=math.degrees(math.atan2(step[3] - step[1], step[2])), step=step[0], post=post[0])


def save(name, data): (HERE / "results").mkdir(exist_ok=True); (HERE / "results" / name).write_text(json.dumps(dict(status="estimate, not approved for any use", generator=STAMP, **data), indent=1, default=float) + "\n")
