"""Turn AP-005's two aircraft into part lists for drag.py. Reads AP-005, changes nothing there.
    source tools/setup/activate.sh; python analysis/AP-007_drag/shapes.py        writes inputs/concept.json and inputs/best_candidate.json"""
import json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "analysis/AP-005_closure"))
import closure as Q
C, ST = Q.C, Q.ST; r2 = lambda v: round(v, 3)

def tube(rows, b):                                       # skin of a round body from (x, radius) rows
    return sum(math.pi * (p[1] + q[1]) * b * math.hypot((q[0] - p[0]) * b, (q[1] - p[1]) * b) for p, q in zip(rows, rows[1:]))

def section_area(r, b, n=400):
    k, cy, cz, sy, sz, t = r[1:]; a = 0
    for i in range(n):
        z = k + (i + .5) * (t - k) / n
        y = cy * (z - k) / (cz - k) if z < cz else cy + (sy - cy) * (z - cz) / (sz - cz) if z < sz else sy * max(0, 1 - ((z - sz) / (t - sz)) ** 2) ** (1 / 2.6)
        a += 2 * y * (t - k) / n
    return a * b * b

def make(path, name, shed):
    p = Q.load(path); b = Q.set_shape(p); wet, w, d = Q.hull_size(b); S = p["wing_area_m2"]; s0 = 22.9
    front = max(section_area(r, b) for r in C.FORE); end = C.AFT[-1]; mid = lambda r: (r[1] + r[6]) / 2 * b; start = C.AFT[0]
    nac = [(.266, .0275), (.272, .0305), (.295, .0325), (.35, .0325), (.42, .0275), (.48, .0205)]; boom = [(.48, .0205), (.55, .0170), (.70, .0130), (.858, .0095), (.8695, .004)]
    fl = [(.300, .002), (.312, .0095), (.345, .0150), (.385, .0160), (.430, .0120), (.467, .002)]; chord = S / b; tc = ST.TAIL_C * b
    a = dict(name=name, source="AP-005 parameter file through closure.set_shape; estimates marked est in shapes.py", condition=dict(kt=130, alt_m=3048, kg=p["takeoff_kg"]), span_m=b, wing_area_m2=S,
      surfaces=[dict(name="wing", exposed_m2=r2(S - C.ROOT * b * w), chord_m=r2(chord), tc=.15, skin="flush", wash=.3),
        dict(name="tailplane", exposed_m2=r2(ST.SH), chord_m=r2(tc), tc=.11, q=1.05, skin="flush", wash=.5), dict(name="two fins", exposed_m2=r2(ST.SV), chord_m=r2(tc * 1.4), tc=.11, q=1.05, skin="flush", wash=.6)],
      bodies=[dict(name="hull", wet_m2=r2(wet), length_m=r2(end[0] * b), frontal_m2=r2(front), skin="flush", hull=True, rise_m=r2(mid(end) - mid(start)), aft_m=r2((end[0] - start[0]) * b), base_m2=r2(section_area(end, b)), windscreen_m2=1.1, windscreen_cd=.12),
        dict(name="nacelles", n=2, wet_m2=r2(tube(nac, s0)), length_m=r2(.214 * s0), frontal_m2=r2(math.pi * (.0325 * s0) ** 2), nacelle=True, q=1.3, skin="flush", wash=1),
        dict(name="booms", n=2, wet_m2=r2(tube(boom, s0)), length_m=r2(.39 * s0), frontal_m2=r2(math.pi * (.0205 * s0) ** 2), nacelle=True, q=1.1, skin="flush", wash=1)],
      struts=[], joints=[dict(name="tail joints", n=12, chord_m=r2(tc * 1.4), tc=.11)], bluff=[dict(name="stowed floats", n=2, frontal_m2=.25, cd=.08)],
      engines=dict(n=2, kw=Q.ENGINES[p["engine"]][1], type="turboprop", prop_m=p["propeller_m"]),
      reference=dict(fixed_float_wet_m2=r2(tube(fl, s0)), fixed_float_frontal_m2=r2(math.pi * 1.12 * (.016 * s0) ** 2), ap005_drag_area_m2=r2(Q.drag_area(p, b)), hull_width_m=r2(w), hull_depth_m=r2(d), step_depth_m=r2((C.AFT[0][1] - C.FORE[-1][1]) * b)))
    if p["braced"]: a["struts"].append(dict(name="wing struts", n=2, length_m=3.8, chord_m=.40, tc=.25, ends=2))      # est: hull shoulder to the wing just outside each boom
    json.dump(a, open(HERE / "inputs" / shed, "w"), indent=1)

make(None, "Concept as drawn", "concept.json"); make(ROOT / "analysis/AP-005_closure/inputs/best_candidate.json", "AP-005 best candidate", "best_candidate.json")
