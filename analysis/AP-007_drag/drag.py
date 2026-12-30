"""AP-007: zero-lift drag of an aircraft, part by part. Python 3.9, standard library only.

    python3 drag.py inputs/twin-otter.json        one aircraft, every part
    python3 drag.py --test                        all real aircraft, prediction beside published value

Drag area (D/q, m2) is the size of a flat plate with a drag coefficient of 1 and the same drag. Drag caused by lift is
left out. Method constants are in K and were frozen before any published answer was looked up: see results/frozen.json.
"""
import json, math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
FT2 = .09290304

K = {   # name: (value, where it comes from)
 "step": (.15, "share of plain hull drag. NACA TN 1307 abstract: fairing the step cut whole-hull drag 11%, so 0.11/0.74"),
 "chines": (.20, "share of plain hull drag. TN 1307: complete fairing cut 26%, so the rest is 0.15/0.74"),
 "float": (1.00, "extra share for a side float, two or three times a smooth body. Raymer's rule, recalled"),
 "flush": (.10, "extra friction, flush rivets plus lap joints. NACA SR-76: flush rivets 6%, laps about 9%, on a 1.5 m chord; reduced for longer parts (est)"),
 "brazier": (.22, "extra friction, raised rivets plus laps. NACA SR-76: 27% for rivets; reduced for longer parts (est)"),
 "smooth": (.03, "extra friction, bonded or filled skin (est)"),
 "gaps_controls": (.075, "share of all friction. McKinney 1975: tail gaps 5%, ailerons 2 to 3%"),
 "gaps_doors": (.03, "share of all friction. McKinney 1975: unsealed wheel doors 1.2 to 7%"),
 "aerials": (.025, "m2, aerials, probes, lights, wipers, drains. McKinney 1975: 4.8% of a fighter's drag, scaled up (est)"),
 "upsweep": (3.83, "Raymer eq. 12.36: 3.83 u^2.5 x frontal area, u = slope of the body centreline in radians"),
 "base": (.13, "blunt rear end, coefficient on its own area. Hoerner's usual range 0.10 to 0.15, recalled"),
 "piston_cooling": (4.9e-7, "Raymer: ft2 = 4.9e-7 x bhp x T^2 / (density ratio x speed), recalled"),
 "turboprop_cooling": (.25, "share of piston cooling left for oil cooler and accessories (est)"),
 "engine_misc": (2e-4, "Raymer: ft2 per bhp for intake lips, exhausts, cowl leaks, recalled"),
}
k = lambda n: K[n][0]


def air(alt_m):
    T = 288.15 - .0065 * alt_m; p = 101325 * (T / 288.15) ** 5.2559; rho = p / 287.053 / T
    return rho, 1.458e-6 * T ** 1.5 / (T + 110.4), T


def cf(re, laminar=0.):
    """Flat-plate friction, Prandtl-Schlichting; 'laminar' is the share of length before the flow turns turbulent."""
    t = lambda r: .455 / math.log10(r) ** 2.58
    if laminar <= 0: return t(re)
    r = re * laminar; return t(re) - laminar * t(r) + laminar * 1.328 / math.sqrt(r)


wing_ff = lambda tc: 1 + 2 * tc + 60 * tc ** 4                       # Hoerner
body_ff = lambda f: .9 + 5 / f ** 1.5 + f / 400                      # Raymer
corner = lambda t, tc: max(0, 17 * tc ** 2 - .05) * t * t            # Hoerner, one wing or strut meeting a wall


def drag(a, change=None):
    """Return parts {name: m2}, total, and the total without propeller wash."""
    c = a["condition"]; rho, mu, T = air(c["alt_m"]); V = c["kt"] * .514444; rem = rho * V / mu; P, wash, fric = {}, 0, 0
    def put(name, v, w=0):
        nonlocal wash; P[name] = P.get(name, 0) + v; wash += v * w
    for s in a.get("surfaces", []):
        tc = s["tc"]; f = 2 * (1 + .2 * tc) * s["exposed_m2"] * cf(rem * s["chord_m"], s.get("laminar", 0)); fric += f
        put(s["name"], f * wing_ff(tc) * s.get("q", 1), s.get("wash", 0)); put("rivets and joints", f * k(s["skin"]) * (1 - s.get("laminar", 0)))
    for b in a.get("bodies", []):
        n = b.get("n", 1); A = b["frontal_m2"]; d = math.sqrt(4 * A / math.pi); fr = b["length_m"] / d; f = n * b["wet_m2"] * cf(rem * b["length_m"], b.get("laminar", 0)); fric += f
        plain = f * (1 + .35 / fr if b.get("nacelle") else body_ff(fr)) * b.get("box", 1) * b.get("q", 1); w = b.get("wash", 0)
        put(b["name"], plain, w); put("rivets and joints", f * k(b["skin"]))
        if b.get("hull"): put("hull step", plain * k("step") * b.get("step", 1)); put("hull chines", plain * k("chines") * b.get("chines", 1))
        if b.get("float"): put(b["name"], plain * k("float"))
        if b.get("rise_m"): put("upswept stern", n * k("upsweep") * math.atan(b["rise_m"] / b["aft_m"]) ** 2.5 * A * b.get("upsweep_fix", 1))
        if b.get("base_m2"): put("blunt rear end", n * k("base") * b["base_m2"], w)
        if b.get("windscreen_m2"): put("windscreen", b["windscreen_m2"] * b["windscreen_cd"])
    for s in a.get("struts", []):
        f = 2 * s["length_m"] * s["chord_m"] * cf(rem * s["chord_m"]) * s["n"]; fric += f
        put(s["name"], f * wing_ff(s["tc"]) + s["n"] * s.get("ends", 2) * corner(s["chord_m"] * s["tc"], s["tc"]) * (1 - .7 * s.get("faired", 0)), s.get("wash", 0))
    for j in a.get("joints", []): put(j["name"], j["n"] * corner(j["chord_m"] * j["tc"], j["tc"]) * (1 - .7 * j.get("faired", 0)))
    for w in a.get("bluff", []): put(w["name"], w["n"] * w["frontal_m2"] * w["cd"])
    e = a["engines"]; hp = e["kw"] / .7457; cool = k("piston_cooling") * hp * (T * 1.8) ** 2 / (rho / 1.225 * V / .3048) * FT2 * (1 if e["type"] == "piston" else k("turboprop_cooling"))
    put("cooling air", e["n"] * cool * e.get("recovery", 1)); put("intakes and exhausts", e["n"] * k("engine_misc") * hp * FT2 * e.get("misc", 1))
    put("control gaps", fric * k("gaps_controls") * a.get("gap_fix", 1)); put("doors and leaks", fric * k("gaps_doors") * a.get("door_fix", 1)); put("aerials and probes", k("aerials") * a.get("aerial_fix", 1))
    still = sum(P.values()); q = .5 * rho * V * V; W = c["kg"] * 9.80665; b2 = a["span_m"] ** 2
    push = still + W * W / (q * q * math.pi * b2 * a.get("e", .78)); P["propeller wash"] = wash * push / (e["n"] * math.pi * e["prop_m"] ** 2 / 4)
    return P, still + P["propeller wash"], still


def show(a):
    P, tot, still = drag(a); S = a["wing_area_m2"]; print(f"{a['name']}: drag area {tot:.2f} m2, CD0 {tot / S:.4f} on {S} m2 (without propeller wash {still / S:.4f})")
    for n, v in sorted(P.items(), key=lambda t: -t[1]): print(f"  {n:28}{v:7.3f} m2 {100 * v / tot:5.1f}%")
    return P, tot, still


if __name__ == "__main__":
    if "--test" in sys.argv:
        pub = json.load(open(HERE / "inputs/published.json")); miss = []
        print(f"{'aircraft':28}{'predicted CD0':>14}{'published':>11}{'miss':>8}  note")
        for n, r in pub["aircraft"].items():
            a = json.load(open(HERE / "inputs" / (n + ".json"))); _, t, s = drag(a); x = (s if r.get("no_wash") else t) / a["wing_area_m2"]; m = 100 * (x / r["cd0"] - 1)
            if r["counts"]: miss.append(m)
            print(f"{a['name']:28}{x:14.4f}{r['cd0']:11.4f}{m:+7.0f}%  {r['short']}")
        mu = sum(miss) / len(miss); sd = math.sqrt(sum((m - mu) ** 2 for m in miss) / (len(miss) - 1)); print(f"counted aircraft: {len(miss)}, average miss {mu:+.0f}%, spread {sd:.0f}% (one standard deviation)")
    else: show(json.load(open(HERE / (sys.argv[1] if len(sys.argv) > 1 else "inputs/concept.json"))))
