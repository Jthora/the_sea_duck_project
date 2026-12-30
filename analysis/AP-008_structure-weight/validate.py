"""AP-008: predicts wings, tails and one hull of real aircraft, then compares.   python3 validate.py [--freeze]"""
import csv, json, math, pathlib, sys, time
import sizing as Z
HERE = pathlib.Path(__file__).resolve().parent
I = json.load(open(HERE / "inputs/real_aircraft.json"))


def surface(span, S, load_N, m, taper=.6, tc=.12, **k):
    """A tail surface is sized as a small wing that carries load_N (limit) and no fuel."""
    return Z.wing(dict(span=span, S=S, taper=taper, tc=tc, y_side=.1, kg=1, cases=[dict(lift_n=load_N / Z.G, inertia_n=0)], place="tail", rib=.4, box=.45, flap=0, aileron=.35, guess=8 * S, **k), m)


def predict():
    m, out = Z.MAT["metal 1941"], {}
    for n, a in I["wings"].items():
        a = dict(a); vc, vd = a.pop("VC_kt"), a.pop("VD_kt"); n1 = a.pop("limit_n", None) or max(Z.manoeuvre_n(a["kg"]), Z.gust_n(a["kg"], a["S"], a["span"], vc, Z.slope(a["span"], a["S"])))
        a["cases"] = [dict(lift_n=n1, inertia_n=n1, VD=vc, cm=.05), dict(lift_n=1, inertia_n=1, VD=vd, cm=.05), dict(lift_n=.67, inertia_n=a.pop("landing_n", 3.0))]
        if "strut_angle_deg" in a: a["strut_angle"] = math.radians(a.pop("strut_angle_deg"))
        r = Z.wing(a, m); r["limit_n"] = n1; out[n + " wing"] = r
    for n, t in I["tails"].items():
        q = t["load_psf"] if "load_psf" in t else None; tot = {}
        for s in t["surfaces"]:
            r = surface(s["span"], s["S"], s["load_psf"] * 47.88 * s["S"], m, fabric=t.get("fabric", False))
            for k, v in r["parts"].items(): tot.setdefault(k, [0, 0]); tot[k] = [tot[k][0] + v[0], tot[k][1] + v[1]]
        out[n + " tail"] = dict(parts=tot, kg=sum(v[0] for v in tot.values()))
    out["PBY-5A hull"] = Z.hull(I["hull"], m)
    return out


if __name__ == "__main__":
    P = predict()
    if '--v2' in sys.argv: Z.version2(); P = predict()
    for n, r in P.items(): Z.show(n + (f" (limit load factor {r['limit_n']:.2f})" if "limit_n" in r else ""), r)
    LB = .45359237; w, h = P["PBY-5A wing"]["parts"], P["PBY-5A hull"]["parts"]; F = Z.NONOPT; A = I["pby_actual_lb"]
    def row(n, p, a): print(f"  {n:58}{p:8.0f}{a:8.0f}{100 * (p / a - 1):+7.0f}%")
    print(f"\nAGAINST THE REAL WEIGHTS, kg{'':32}predicted  actual   miss")
    fuel_etc = sum(A["wing_not_structure"].values())
    row("PBY-5A wing, whole group", P["PBY-5A wing"]["kg"], 2060.8); row("PBY-5A wing without tank, armour, de-icer, nacelle parts", P["PBY-5A wing"]["kg"], (4543.3 - fuel_etc) * LB)
    row("Metro II wing", P["Metro II wing"]["kg"], 619.5); row("CV-600 wing", P["CV-600 wing"]["kg"], 1845.1)
    row("PBY-5A tail", P["PBY-5A tail"]["kg"], 234.2); row("Metro II tail (areas are rule-of-thumb)", P["Metro II tail"]["kg"], 169.0); row("CV-600 tail (areas are rule-of-thumb)", P["CV-600 tail"]["kg"], 498.0)
    row("PBY-5A hull structure", P["PBY-5A hull"]["kg"], sum(A["hull_structure"].values()) * LB)
    print("  PBY-5A item by item, without the 1.35 factor, because its fittings and rivets are listed separately")
    H = A["hull_structure"]
    for n, p, a in (("wing covers and spars", w["covers"][0] + w["spar webs"][0], A["wing"]["beams"] + A["wing"]["stringers"] + A["wing"]["covering"]), ("wing ribs (the real ones are open trusses)", w["ribs"][0], A["wing"]["ribs"]), ("wing leading edge", w["leading edge"][0], A["wing"]["leading edge"]), ("struts", w["struts"][0], 225.4),
                    ("hull bottom plating", h["bottom plating"][0], H["bottom plating"]), ("hull side and deck plating", h["side and roof skin"][0], H["side and deck plating"]), ("hull bottom stringers", h["bottom stringers"][0], H["bottom stringers"]), ("hull side and deck stringers", h["side and roof stringers"][0], H["deck stringers"] + H["longerons"]),
                    ("hull frames, all", h["bottom frames"][0] + h["side and roof frames"][0], H["belt frames"] + H["non-watertight bulkheads"]), ("hull watertight bulkheads", h["watertight bulkheads"][0], H["watertight bulkheads"])): row(n, p / F, a * LB)
    pl = P["PBY-5A hull"]["plating"]; fw = [t for x, p, t, q in pl if x < 7.67]; af = [t for x, p, t, q in pl if 7.67 < x < 12.38]
    print(f"  Bottom sheet: ahead of the step {1e3*sum(fw)/len(fw):.2f} mm against 1.45 mm (0.057 in); behind it {1e3*sum(af)/len(af):.2f} against 1.02 mm (0.040 in); sides 0.80 against 0.76 mm (0.030 in)")
    f = HERE / "results/frozen_prediction.json"
    if "--freeze" in sys.argv and not f.exists():
        json.dump(dict(frozen=time.strftime("%Y-%m-%d %H:%M:%S %Z"), kg={n: {k: round(v[0], 1) for k, v in r["parts"].items()} | {"total": round(r["kg"], 1)} for n, r in P.items()}, pby_bottom_plating_mm=[(round(x, 1), round(t * 1e3, 2)) for x, p, t, w in P["PBY-5A hull"]["plating"]]), open(f, "w"), indent=1); print("frozen", f.name)
