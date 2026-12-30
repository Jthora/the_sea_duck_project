"""AP-034: remove every part and every place of the shared power system, one at a time and in pairs, and see whether the aircraft can still climb.

    python3 analysis/AP-034_shared-power-failures/search.py      a few seconds, plain Python; writes results/search.json

A layout is a list of parts. Each part names its place and what it needs: a list of groups, and in each group one working member is enough.
Failure kinds: "lost" (stops), "short" (also drags down the bus it touches, unless its guard works), "stuck" (a guard that will not act; nobody notices until it is needed).
"""
import itertools, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; N = json.load(open(HERE / "results/need.json")); ONE, BOTH, MOTOR, CHAIN = N["one"], N["both"], N["motor_kw"], N["electric_to_shaft"]


class Layout:
    def __init__(s, name, where, power, shared_software=False, one_outlet=False, one_coolant=False, dump=2): s.name, s.where, s.power, s.parts = name, where, power, {}; s.build(shared_software, one_outlet, one_coolant)
    def add(s, name, place, *needs, kind="lost", guard=None, bus=None): s.parts[name] = dict(place=place, needs=[g if isinstance(g, (list, tuple)) else [g] for g in needs], short=kind == "short", guard=guard, bus=bus)
    def build(s, soft, one_outlet, one_coolant):
        """where: the place of each section, such as left, right, hull front."""
        a = s.add; a("tank", "pod"); n = len(s.where)
        for k in ("A", "B")[:1 if one_outlet else 2]: a(f"outlet {k}", "pod", "tank"); a(f"tank pressure control {k}", "pod")
        outs = ["outlet A"] if one_outlet else ["outlet A", "outlet B"]; press = ["tank pressure control A"] if one_outlet else ["tank pressure control A", "tank pressure control B"]
        if soft: a("shared controller software", "everywhere")
        if one_coolant: a("shared coolant loop", s.where[0])
        for i, pl in enumerate(s.where, 1):
            a(f"feed valve {i}", "pod", outs, press); a(f"feed line {i}", pl, f"feed valve {i}"); a(f"air supply {i}", pl); a(f"cooling {i}", pl, *(["shared coolant loop"] if one_coolant else [])); a(f"controller {i}", pl, *(["shared controller software"] if soft else []))
            a(f"stack {i}", pl, f"feed line {i}", f"air supply {i}", f"cooling {i}", f"controller {i}"); a(f"converter {i}", pl, f"stack {i}", kind="short", guard=f"converter switch {i}", bus=f"bus {i}"); a(f"converter switch {i}", pl); a(f"bus {i}", pl, kind="lost")
        for m in ("left", "right"):
            a(f"motor {m}", m)
            for w in (1, 2):
                for i in range(1, n + 1): a(f"diode {m}{w}-{i}", m, kind="short", guard=f"fuse {m}{w}-{i}", bus=f"bus {i}"); a(f"fuse {m}{w}-{i}", m)
                a(f"inverter {m}{w}", m, f"motor {m}", kind="short", guard=None, bus=None)
    def dead(s, lost, stuck=()):
        """Everything that stops, given the first failures. A short takes its bus with it only when its guard is stuck."""
        lost = set(lost)
        for x in list(lost):
            p = s.parts[x]
            if p["short"] and p["bus"] and p["guard"] and p["guard"] in stuck: lost.add(p["bus"])
        while True:
            new = {k for k, p in s.parts.items() if k not in lost and any(all(m in lost for m in g) for g in p["needs"])}
            if not new: return lost
            lost |= new
    def power_left(s, lost, stuck=()):
        """Shaft kW of the left and right propeller. An inverter needs one bus that is alive, with stack, converter and diode working."""
        d = s.dead(lost, stuck); n = len(s.where); live = [i for i in range(1, n + 1) if not {f"stack {i}", f"converter {i}", f"bus {i}"} & d]; cap = {}
        for m in ("left", "right"): cap[m] = sum(MOTOR / 2 for w in (1, 2) if f"inverter {m}{w}" not in d and any(f"diode {m}{w}-{i}" not in d for i in live))
        have = sum(s.power[i - 1] for i in live) * CHAIN; both = min(cap["left"], have / 2) + min(cap["right"], have / 2); l = min(cap["left"], have / 2 + max(0, have / 2 - cap["right"])); r = min(cap["right"], have / 2 + max(0, have / 2 - cap["left"])); return l, r
    def climbs(s, lost, stuck=()):
        """Margin in kW. Uneven power needs more: from the both-turning figure to the one-stopped figure in proportion (est)."""
        l, r = s.power_left(lost, stuck); t = l + r; uneven = abs(l - r) / t if t else 1; return t - (BOTH + (ONE - BOTH) * uneven), t
    def places(s): return sorted({p["place"] for p in s.parts.values()} - {"everywhere"})
    def run(s):
        guards = [k for k in s.parts if k.startswith(("fuse", "converter switch"))]; real = [k for k in s.parts if k not in guards]; one, zone, hidden, pair = {}, {}, {}, 0
        for k in real: one[k] = s.climbs([k])
        for z in s.places(): zone["everything in: " + z] = s.climbs([k for k, p in s.parts.items() if p["place"] == z])
        for g in guards:
            for k in real:
                if s.parts[k]["guard"] == g: hidden[f"{k} shorts while {g} is stuck"] = s.climbs([k], [g])
        bad2 = [(a, b) for a, b in itertools.combinations(real, 2) if s.climbs([a, b])[0] < -1 and one[a][0] >= -1 and one[b][0] >= -1]; zero2 = [p for p in bad2 if s.climbs(p)[1] < 1]
        f = lambda d: {k: dict(margin_kw=round(m), shaft_kw_left=round(t)) for k, (m, t) in d.items() if m < -1}
        allm = {**one, **zone, **hidden}; ok = {k: v for k, v in allm.items() if k not in ("tank", "everything in: pod")}; worst = min(ok, key=lambda k: ok[k][0]); return dict(installed_kw=round(sum(s.power)), sections=s.where, parts=len(s.parts), fails_after_one_part=f(one), fails_after_losing_a_place=f(zone), fails_with_one_hidden_fault=f(hidden), pairs_that_fail=len(bad2), pairs_with_no_thrust=len(zero2), pairs_tried=len(real) * (len(real) - 1) // 2, worst_other_than_tank=dict(what=worst, margin_kw=round(ok[worst][0]), shaft_kw_left=round(ok[worst][1])))


def smallest(where):
    """Least installed power, equal sections, that survives every part and place except the tank and pod."""
    lo, hi = 1000., 6000.
    for _ in range(24):
        m = (lo + hi) / 2; L = Layout("x", where, [m / len(where)] * len(where)); r = L.run(); lo, hi = (lo, m) if r["worst_other_than_tank"]["margin_kw"] >= 0 else (m, hi)
    return round(hi)


if __name__ == "__main__":
    P = N["installed_electric_kw"]; eq = lambda n: [P / n] * n
    L = [("two halves, shared software, outlet and coolant", ["left", "right"], eq(2), dict(shared_software=True, one_outlet=True, one_coolant=True)), ("two halves, nothing shared but the tank", ["left", "right"], eq(2), {}), ("three sections, one in the hull", ["left", "right", "hull"], eq(3), {}),
         ("four sections, two in each nacelle", ["left", "right", "left", "right"], eq(4), {}), ("four sections, two in separate hull bays", ["left", "right", "hull front", "hull rear"], eq(4), {}), ("four sections, all in one hull bay", ["hull"] * 4, eq(4), {})]
    out = {}
    for n, w, p, k in L:
        r = Layout(n, w, p, **k).run(); r["least_installed_kw"] = smallest(w); out[n] = r; print(f'\n{n}: {r["installed_kw"]} kW, least that works {r["least_installed_kw"]} kW; pairs that fail {r["pairs_that_fail"]} of {r["pairs_tried"]}, with no thrust {r["pairs_with_no_thrust"]}')
        for k2 in ("fails_after_one_part", "fails_after_losing_a_place", "fails_with_one_hidden_fault"): print("  ", k2, {a: b["margin_kw"] for a, b in list(r[k2].items())[:9]}, len(r[k2]))
        print("   worst other than tank:", r["worst_other_than_tank"])
    (HERE / "results/search.json").write_text(json.dumps(dict(status="estimate, not approved for any use", need=dict(one_stopped=ONE, both_turning=BOTH), layouts=out), indent=1) + "\n")
