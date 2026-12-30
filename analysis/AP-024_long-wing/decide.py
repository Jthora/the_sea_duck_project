"""AP-024 part 5: is the longer wing still better once its own metal is counted?

    source tools/setup/activate.sh
    python analysis/AP-024_long-wing/decide.py       40 s; needs results/loads.json and spray.json; writes results/decide.json

Uses the generator of AP-022 as it is. Only the wing's weight, and later the spray strips, are swapped while this script runs.
"""
import json, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-022_generator-2"))
import generate2 as G2
X = G2.X; ORIG, DRAG = X.weigh, X.drag; SWAP = dict(wing=None, plus=0., strips=0., area=0.)
L = json.load(open(HERE / "results/loads.json")); S = json.load(open(HERE / "results/spray.json")); ST = S["long"]["strips"]; ASPECT = dict(long=12, short=10.25)


def weigh(p, b, lam, d):
    g = ORIG(p, b, lam, d); new = (g["wing"] if SWAP["wing"] is None else SWAP["wing"]) + SWAP["plus"]; e = new - g["wing"]; g["wing"] = new; g["transport_rules_allowance"] += .04 * e; g["growth"] += .05 * 1.04 * e      # the generator's own shares for transport rules and growth
    if SWAP["strips"]: g["spray_strips"] = SWAP["strips"]
    return g


X.weigh = weigh; X.drag = lambda *a: DRAG(*a) + SWAP["area"]
def fly(aspect, wing=None, plus=0., strips=False, engine="CT7-9C", **what):
    G2.ready(); SWAP.update(wing=wing, plus=plus, strips=ST["fitted_kg"] if strips else 0., area=ST["drag_m2"] if strips else 0.); keep = dict(G2.WHATIF); G2.WHATIF.update(what)
    try: r = G2.one(17000, G2.named(engine), aspect)
    finally: G2.WHATIF.update(keep)
    c = G2.cargo(r["trips"]); return dict(expected=c[1], strict=c[0], bad_day=c[2], takeoff_kg=r["climb_limited_kg"], empty_kg=r["empty_kg"])


def pair(long, short, **k): a, b = fly(12, **long, **k), fly(10.25, **short, **k); return dict(long=a, short=b, longer_wing_brings_kg={q: a[q] - b[q] for q in ("expected", "strict", "bad_day")})


if __name__ == "__main__":
    W = L["wings"]; base = L["generator_wing_kg"]["short"]; D = L["difference_kg"]; now = {}; lim = lambda m: dict(wing=W["long"][m]["wing_kg"]); shr = lambda m: dict(wing=W["short"][m]["wing_kg"])
    now["Generator's own wing weights"] = pair({}, {}); now["Difference from loads, carbon"] = pair(dict(wing=base + D["carbon 2026"]["whole_wing"]), {}); now["Difference from loads, metal"] = pair(dict(wing=base + D["metal"]["whole_wing"]), {}); now["Both wings from loads, carbon"] = pair(lim("carbon 2026"), shr("carbon 2026")); now["Both wings from loads, metal"] = pair(lim("metal"), shr("metal"))
    now["Difference from loads, metal, half as much again"] = pair(dict(wing=base + 1.5 * D["metal"]["whole_wing"]), {}); now["Metal difference, with spray strips"] = pair(dict(wing=base + D["metal"]["whole_wing"]), {}, strips=True); now["Generator's weights, with spray strips"] = pair({}, {}, strips=True); now["Kinder climb rule of V-15"] = pair({}, {}, climb=True)
    out = dict(status="estimate, not approved for any use", cases=now, break_even_kg={})
    for q in ("expected", "strict", "bad_day"):
        goal = now["Generator's own wing weights"]["short"][q]; lo, hi = 0., 2000.
        for _ in range(8): m = (lo + hi) / 2; lo, hi = (m, hi) if fly(12, plus=m)[q] > goal else (lo, m)
        out["break_even_kg"][q] = round(D["generator_carbon"] + lo)          # how much heavier than the short wing the long one may be
    out["other_lengths_generator_weights"] = {str(a): dict(span_m=round((a * 17000 / 165) ** .5, 1), **fly(a)) for a in (11, 13, 14)}; out["short_wing_with_PW119C"] = fly(10.25, engine="PW119C")
    (HERE / "results/decide.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    for k, v in now.items(): print(k, v)
    print({k: v for k, v in out.items() if k not in ("cases", "status")})
