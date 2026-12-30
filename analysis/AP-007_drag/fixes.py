"""What each drag fix saves, in m2, fuel and distance. Python 3.9, standard library only.
    python3 fixes.py [inputs/concept.json] [--write]          the default is AP-005's best candidate
Fixes are added one after another, so no saving is counted twice. Every kg penalty and every changed setting is an estimate."""
import copy, json, math, sys
import drag as D
V = json.load(open(D.HERE / "results/validation.json")); EXT = 1.15                    # between the bare sum (1.0) and the sum scaled by the misses (1.26)

def fuel(f, b, nm=600, w0=6900., kt=130, e=.75, reserves=True):
    """Fuel in kg, copied from AP-001 and AP-005: 10,000 ft, 10 kt headwind, 10% extra, 100 nm to an alternate, 45 minutes holding."""
    v = kt * .5144; qd = .5 * .905 * v * v; i, full = .24, 626; s = .353 * 400 / (i * full + (1 - i) * 400); w = w0; hrs = lambda n: n / (kt - 10)
    for h in ([.75, hrs(100)] if reserves else []) + [hrs(nm * (1.1 if reserves else 1))]:
        for _ in range(40): w += 2 * s * (i * full + (1 - i) * (qd * f + (w * 9.81) ** 2 / (qd * math.pi * b * b * e)) * v / .82 / 2000) * h / 40
    return w / .99 - w0
def at_limit(f, b, nm=600, W=8618., **k):
    """Fuel when takeoff weight is exactly the limit."""
    lo, hi = 3000., W
    for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if m + fuel(f, b, nm, m, **k) < W else (lo, m)
    return W - lo
def reach(f, b, load, W=8618., **k):
    """Distance in nm for a fixed fuel load with full reserves."""
    lo, hi = 0., 3000.
    for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if fuel(f, b, m, W - load, **k) < load else (lo, m)
    return lo

body = lambda a, n: next(x for x in a["bodies"] if x["name"] == n)
def cowl(a): n = body(a, "nacelles"); n["frontal_m2"], n["wet_m2"] = .80, 14.0
def seal(a): a["gap_fix"], a["door_fix"] = .5, .4
def fillets(a): [j.update(faired=1) for j in a["joints"]]; [s.update(faired=1) for s in a["struts"]]
def screen(a): body(a, "hull")["windscreen_cd"] = .07
def aerials(a): a["aerial_fix"] = .6
def cooling(a): a["engines"].update(recovery=.6, misc=.7)
def edge(a): h = body(a, "hull"); h["base_m2"] *= .3; h["wet_m2"] += 6; h["length_m"] += .8
def fins(x):
    def f(a): body(a, "hull")["upsweep_fix"] = x
    return f
def long_stern(a):
    h = body(a, "hull")
    if h["aft_m"] < 6: h["wet_m2"] += (6.5 - h["aft_m"]) * 5; h["length_m"] += 6.5 - h["aft_m"]; h["aft_m"] = 6.5
def hull(step, chine):
    def f(a): body(a, "hull").update(step=step, chines=chine)
    return f
def smooth(a): [s.update(skin="smooth") for s in a["surfaces"] + a["bodies"]]
def laminar(w, t=0):
    def f(a): a["surfaces"][0]["laminar"] = w; [s.update(laminar=t) for s in a["surfaces"][1:]]
    return f
def suction(a): h = body(a, "hull"); h["upsweep_fix"] = .35; h["base_m2"] = 0
CASES = {"PROVEN": [("Engine cowls 1.0 m wide instead of 1.5 m", cowl, 0, "needs a compact sand and spray separator in the intake"), ("Sealed control gaps and door edges", seal, 8, "seals wear and hide corrosion; inspect every year"),
   ("Blunt rear end drawn to an edge", edge, 25, "0.8 m longer; a more complex door"), ("Smooth fillets at tail and strut joints", fillets, 5, "covers must come off for inspection"),
   ("Rounded, faired windscreen", screen, 5, "curved glass costs more"), ("Ducted cooling air and rear-facing exhausts", cooling, 6, "needs an engine cooling test"),
   ("Fewer, blade-shaped aerials", aerials, 0, "some radios need outside aerials"), ("One pair of fins on the stern", fins(.9), 3, "spray, docks and cargo handling")],
 "IMPROVED": [("Longer, gentler stern (concept only)", long_stern, 60, "moves weight back; worse for balance"), ("Stern fins shaped by tunnel test", fins(.75), 2, "some fin layouts raised drag"),
   ("Faired step and rounded bow edges", hull(.3, .6), 15, "takeoff run, bouncing and spray all need a tank test"), ("Bonded or filled skin joints", smooth, 10, "harder to repair in the field"),
   ("Smooth (laminar) flow over 10% of the wing, on average", laminar(.10), 0, "lost in rain, salt and insects; must still fly safely without it")],
 "RADICAL": [("Step that folds away in flight", hull(0, .3), 60, "moving parts under water load"), ("Smooth flow over 28% of wing, 20% of tail", laminar(.28, .20), 20, "limit: XFOIL gives a perfectly clean section 36% less drag, and propeller wash spoils 30% of the wing"),
   ("Air jets or suction around the stern", suction, 40, "uses about 10 kW and fails to a draggier shape")]}

if __name__ == "__main__":
    files = [x for x in sys.argv[1:] if x.endswith(".json")]; a = json.load(open(D.HERE / (files[0] if files else "inputs/best_candidate.json"))); b = a["span_m"]
    raw = D.drag(a)[1]; f0 = raw * EXT; F0 = at_limit(f0, b); slope = (at_limit(f0 + .05, b) - at_limit(f0 - .05, b)) / 10; far = lambda f: reach(f, b, F0); nm = (far(f0 - .05) - far(f0 + .05)) / 10
    out = dict(aircraft=a["name"], start_m2=f0, fuel_600nm_kg=F0, per_dm2=dict(fuel_kg=slope, nm=nm), cases={})
    print(f"{a['name']}: start from {f0:.2f} m2 (bare sum {raw:.2f}). Fuel for 600 nm with reserves {F0:.0f} kg at 8,618 kg takeoff weight.\nEach 0.01 m2 (1 dm2) saved is worth {slope:.2f} kg of fuel, or {nm:.2f} nm on the same fuel.")
    for kt in (100, 115, 130, 145): print(f"  at {kt} kt the same trip needs {at_limit(f0, b, kt=kt):.0f} kg")
    x = copy.deepcopy(a); last = raw; kg = 0
    for case, L in CASES.items():
        print(f"\n{case}{'' if case == 'PROVEN' else ' (added to the rows above)'}\n  {'fix':55}{'m2 saved':>9}{'range':>14}{'fuel kg':>9}{'added kg':>9}{'net kg':>8}"); rows = []
        for n, fn, k, why in L:
            fn(x); now = D.drag(x)[1]; s = last - now; last = now; kg += k if s > 1e-6 else 0; k = k if s > 1e-6 else 0
            if s < 1e-6: continue
            rows.append(dict(fix=n, m2=s * EXT, low=s, high=s * 1.26, fuel_kg=s * EXT * 100 * slope, added_kg=k, penalty=why)); print(f"  {n:55}{s * EXT:9.3f}{s:7.3f}-{s * 1.26:.3f}{s * EXT * 100 * slope:9.1f}{k:9.0f}{s * EXT * 100 * slope - k:+8.0f}   {why}")
        f1 = last * EXT; T = raw - last; F1 = at_limit(f1, b); out["cases"][case] = dict(rows=rows, drag_m2=f1, saved_m2=T * EXT, saved_low=T, saved_high=T * 1.26, fuel_saved_kg=F0 - F1, added_kg=kg, nm_gain=far(f1) - far(f0))
        print(f"  {case} total: {f1:.2f} m2, saved {T * EXT:.2f} ({T:.2f} to {T * 1.26:.2f}); fuel {F0 - F1:.0f} kg less, parts {kg:.0f} kg more, net {F0 - F1 - kg:+.0f} kg of cargo; or {far(f1) - far(f0):.0f} nm further")
    fr = sum(2 * (1 + .2 * s["tc"]) * s["exposed_m2"] * D.cf(3.58e6 * s["chord_m"]) for s in a["surfaces"]) + sum(q.get("n", 1) * q["wet_m2"] * D.cf(3.58e6 * q["length_m"]) for q in a["bodies"]); print(f"\nFloor for this skin area with turbulent flow, nothing but friction: {fr:.2f} m2"); out["friction_floor_m2"] = fr
    print("\nWHAT FEATURES COST (each alone, against the start)"); ref = a["reference"]; P = D.drag(a)[0]; g = lambda *n: sum(P.get(i, 0) for i in n) * EXT
    def alt(fn): y = copy.deepcopy(a); fn(y); return (D.drag(y)[1] - raw) * EXT
    def fixed(y): y["bluff"] = [q for q in y["bluff"] if q["name"] != "stowed floats"]; y["bodies"].append(dict(name="side floats", n=2, wet_m2=ref["fixed_float_wet_m2"], length_m=3.8, frontal_m2=ref["fixed_float_frontal_m2"], float=True, skin="flush")); y["struts"].append(dict(name="float struts", n=4, length_m=1.6, chord_m=.3, tc=.30, ends=2))
    def brace(y): y["struts"].append(dict(name="wing struts", n=2, length_m=3.8, chord_m=.40, tc=.25, ends=2)) if not a["struts"] else y.update(struts=[])
    feat = {"fixed floats instead of folding ones": alt(fixed), ("adding wing struts" if not a["struts"] else "removing the wing struts"): alt(brace), "hull step and chines": g("hull step", "hull chines"), "rear opening: upswept stern and blunt end": g("upswept stern", "blunt rear end"), "twin booms and their tail joints": g("booms", "tail joints"), "propeller wash": g("propeller wash")}
    for n, v in feat.items(): print(f"  {n:46}{v:+7.3f} m2 {v * 100 * slope:+7.0f} kg of fuel on 600 nm")
    out["features_m2"] = feat; print("\nLIFT DRAG (span efficiency 0.75 before)")
    for n, bb, e, k in (("winglets: efficiency 0.75 to 0.79 (est)", b, .79, 40), ("2 m more span, same area", b + 2, .75, 110)): s = F0 - at_limit(f0, bb, e=e); print(f"  {n:46} fuel {s:5.0f} kg less, structure about {k} kg more (est), net {s - k:+.0f} kg")
    if "--write" in sys.argv: json.dump(out, open(D.HERE / f"results/fixes_{(files[0] if files else 'best_candidate').split('/')[-1].replace('.json', '')}.json", "w"), indent=1)
