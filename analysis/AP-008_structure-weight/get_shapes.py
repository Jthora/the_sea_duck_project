"""Copies the two AP-005 shapes into plain numbers, so that everything else here runs with standard Python.
    source tools/setup/activate.sh && python analysis/AP-008_structure-weight/get_shapes.py      (AP-005 is read, never changed)"""
import json, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; A5 = HERE.parents[0] / "AP-005_closure"; sys.path.insert(0, str(A5))
import closure as K
out = {}
for n, f in (("concept", "concept.json"), ("best candidate", "best_candidate.json")):
    p = K.load(A5 / "inputs" / f); b = K.set_shape(p); C = K.C; ST = K.ST
    rows = [[round(v * b, 4) for v in r] for r in C.FORE + C.AFT]; wet, w, d = K.hull_size(b)
    g = K.groups(p, b)
    out[n] = dict(span=b, S=p["wing_area_m2"], root=C.ROOT * b, tip=C.TIP * b, boom_y=C.BOOM_Y * b, wing_x=C.WING_X * b, tail_x=ST.TAIL_X * b, SH=ST.SH, SV=ST.SV, braced=p["braced"], hull_rows=rows, x_step=C.STEP_X * b,
                  hull_wet=wet, hull_w=w, hull_d=d, drag=K.drag_area(p, b), wing_z=C.WING_Z * b, float_y=C.FLOAT_Y * b, groups={k: round(v, 1) for k, v in g.items()}, empty=round(sum(g.values()) * (1 + p["growth"])))
    print(n, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in out[n].items() if k != "hull_rows"})
json.dump(out, open(HERE / "inputs/our_shapes.json", "w"), indent=1)
