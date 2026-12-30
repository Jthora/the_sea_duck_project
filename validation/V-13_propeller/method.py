"""The NASA / Hamilton Standard propeller method (NASA CR-2066), run from NASA's own Aviary code without installing Aviary.

    python validation/V-13_propeller/method.py        known-answer check, 1 s

aviary/hamilton_standard.py is an unchanged copy (Apache 2.0, see aviary/LICENSE) from
https://github.com/OpenMDAO/Aviary at commit ccda6ce7a623ee2245efd008830d47784fa4de6c.
SHA-256 7d48accaaa32f1e56d31a3a3601a45e31f21ba3247af8548403d60404a8ce028.
Coefficients: CT = thrust / (rho n^2 D^4), CP = power / (rho n^3 D^5), J = speed / (n D), n in turns per second.
"""
import contextlib, importlib.util, io, math, pathlib, sys, types, warnings
import numpy as np
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).parent


def _load():
    """Aviary's file expects the OpenMDAO framework. The arithmetic does not need it, so give it empty stand-ins."""
    class Names:
        def __getattr__(self, k): return Names2(k)
    class Names2(str):
        def __new__(cls, k): return str.__new__(cls, k)
        def __getattr__(self, k):
            if k.startswith("__"): raise AttributeError(k)
            return Names2(f"{self}.{k}")
    fake = {n: types.ModuleType(n) for n in ("openmdao", "openmdao.api", "aviary", "aviary.variable_info", "aviary.variable_info.enums", "aviary.variable_info.functions", "aviary.variable_info.variables")}
    om = fake["openmdao.api"]; om.ExplicitComponent = object; om.Group = object; om.AnalysisError = ValueError; fake["openmdao"].api = om
    fake["aviary.variable_info.enums"].Verbosity = types.SimpleNamespace(DEBUG=99, BRIEF=-1)
    for f in ("add_aviary_input", "add_aviary_option", "add_aviary_output"): setattr(fake["aviary.variable_info.functions"], f, None)
    for c in ("Aircraft", "Dynamic", "Mission", "Settings"): setattr(fake["aviary.variable_info.variables"], c, Names2(c))
    old = {n: sys.modules.get(n) for n in fake}; sys.modules.update(fake)
    try:
        spec = importlib.util.spec_from_file_location("hamilton_standard", HERE / "aviary/hamilton_standard.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    finally:
        for n, o in old.items(): sys.modules.pop(n) if o is None else sys.modules.__setitem__(n, o)
    return m


HS = _load(); _plain = HS._unint; _over = {"power": [], "thrust": []}; _side = ["power"]
def _watched(xa, ya, x):
    """Same lookup, but remember when it runs off the top of a table, where the method silently holds the last value."""
    if xa is HS.CPEC: _side[0] = "power"
    if xa is HS.CTEC: _side[0] = "thrust"; _over["thrust"].clear()   # a new trial value of thrust; only the last trial counts
    y, flag = _plain(xa, ya, x)
    if flag == 2: _over[_side[0]].append((float(xa[-1]), float(x)))
    return y, flag
HS._unint = _watched


def ct(blades, af, cli, j, cp, mach=0., tip_mach=.5):
    """Thrust coefficient of the propeller alone. Returns (CT with tip losses, True if every table lookup stayed inside its table)."""
    c = object.__new__(HS.HamiltonStandard); A, D, S = HS.Aircraft, HS.Dynamic, HS.Settings
    c.options = {"num_nodes": 1, A.Engine.Propeller.NUM_BLADES: blades, S.VERBOSITY: 0}
    i = {A.Engine.Propeller.ACTIVITY_FACTOR: np.array([float(af)]), A.Engine.Propeller.INTEGRATED_LIFT_COEFFICIENT: np.array([float(cli)]), "advance_ratio": np.array([max(j, 1e-6)]), "power_coefficient": np.array([float(cp)]), D.Atmosphere.MACH: np.array([float(mach)]), "tip_mach": np.array([float(tip_mach)])}
    o = {"thrust_coefficient": np.zeros(1), "comp_tip_loss_factor": np.zeros(1)}; [v.clear() for v in _over.values()]; said = io.StringIO()
    with contextlib.redirect_stdout(said), warnings.catch_warnings():
        warnings.simplefilter("ignore"); c.compute(i, o)
    return float(o["thrust_coefficient"][0] * o["comp_tip_loss_factor"][0]), not any(_over.values()) and not said.getvalue()


# Share of thrust left after the body behind the propeller, typed from InstallLoss in Aviary's propeller_performance.py (same commit).
_SQ = [0, .04, .08, .12, .16, .20, .24, .28, .32, .50]; _ZJ = [0, .5, 1, 2, 3, 4, 5]
_BLOCK = np.array([[1, 1, 1, 1, 1, 1, 1], [.992, .991, .988, .983, .976, .970, .963], [.986, .982, .977, .965, .953, .940, .927], [.979, .974, .967, .948, .929, .908, .887], [.972, .965, .955, .932, .905, .872, .835], [.964, .954, .943, .912, .876, .834, .786], [.955, .943, .928, .892, .848, .801, .751], [.948, .935, .917, .872, .820, .763, .706], [.940, .924, .902, .848, .790, .726, .662], [.904, .875, .835, .740, .655, .560, .464]])
def body(d_body, d_prop, j):
    s = min((d_body / d_prop) ** 2, .5); z = min((1 - .254 * s) * j, 5)
    return float(np.interp(s, _SQ, [np.interp(z, _ZJ, r) for r in _BLOCK]))


def share(j, cp, c_t):
    """Share of ideal thrust, exactly as used by thrust_2 in analysis/AP-002: ideal power for this thrust over real power."""
    if c_t <= 0: return 0.
    w = (-j + math.sqrt(j * j + 8 * c_t / math.pi)) / 2      # CT = (pi/2) (J + w) w
    return c_t * (j + w) / cp


if __name__ == "__main__":
    ok = True
    for j, cp, m, tm, want in ((.0066, .2352, .001509, 1.2094, .2763), (.8295, .2352, .1887, 1.2094, .2052), (1.9908, .2553, .4976, 1.3290, .1158 * .9818)):
        got, inside = ct(4, 114, .5, j, cp, m, tm); ok &= abs(got / want - 1) < 1e-3; print(f"J {j:.3f}: ours {got:.4f}, NASA's test file {want:.4f}")
    sys.path.insert(0, str(HERE.parents[1] / "analysis/AP-002_hull-and-takeoff"))
    try:                                                     # the share must send thrust_2 back to the same thrust
        import takeoff as T
        v, d, n, rho = 50., 3.6, 20., 1.164; cp = 1475e3 / (rho * n ** 3 * d ** 5); c, _ = ct(6, 110, .5, v / n / d, cp); th = c * rho * n ** 2 * d ** 4; back = T.thrust_2(v, 1475e3 / T.HP, d, share(v / n / d, cp, c), rho, 1); ok &= abs(back / th - 1) < 1e-3; print(f"thrust {th:.0f} N, and thrust_2 returns {back:.0f} N")
    except ImportError as e: print("skipped the thrust_2 check:", e)
    print("PASS" if ok else "FAIL"); sys.exit(not ok)
