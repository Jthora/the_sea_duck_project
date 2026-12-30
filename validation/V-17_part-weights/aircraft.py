"""V-17: sizes and loads of the test aircraft. Written before their part weights were opened.

T = design-data rows of NASA CR-151970 (tables 5.x), read by a script that hid every weight row. est = our estimate or recalled public figure.
"""
FT2, LB = .092903, .45359237
W = lambda span, S, taper, tc, side, kg, n, vc, vd, points, fuel, fy, brk=0, **k: dict(span=span, S=S, taper=taper, tc=tc, y_side=side, kg=kg, limit_n=n, VC_kt=vc, VD_kt=vd, points=points, fuel_kg=fuel, fuel_y=fy, y_break=brk, **k)

BLIND = {
 # T: takeoff weight, area, wing length against width, taper, thickness, ultimate load factor, tail areas, body skin area. est: the rest
 "C-130A": dict(wing=W(40.36, 1808 * FT2, .44, .147, 1.6, 108000 * LB, 3.0, 250, 290, [(4.9, 1750), (10.1, 1750)], 8000, (2, 18), 5.6),
    tail=[(16.05, 545 * FT2, 80, 1), (7.0, 300 * FT2, 70, 1)], body=dict(kg=108000 * LB, wet=3339 * FT2, length=29.0, radius=2.15, psi=7.5, n_ult=4.5, floor_m2=48, floor_kg_m2=25, big_doors_m2=22, doors=4, windows=10, cockpit=150, gear_on_body=True), gear=(108000 * LB, 1.3, "straight", "low")),
 "C-130E": dict(wing=W(40.36, 1808 * FT2, .44, .147, 1.6, 155000 * LB, 2.5, 250, 290, [(4.9, 1800), (10.1, 1800)], 20000, (2, 18), 5.6),
    tail=[(16.05, 545 * FT2, 80, 1), (7.0, 300 * FT2, 70, 1)], body=dict(kg=155000 * LB, wet=3339 * FT2, length=29.0, radius=2.15, psi=7.5, n_ult=3.75, floor_m2=48, floor_kg_m2=25, big_doors_m2=22, doors=4, windows=10, cockpit=150, gear_on_body=True), gear=(155000 * LB, 1.3, "straight", "low")),
 "F-28": dict(wing=W(23.57 / .961, 822 * FT2, .361, .129, 1.65, 62000 * LB, 3.44, 330, 390, [], 5000, (1.7, 9), flap=.2),       # span over cos 16 degrees
    tail=[(8.64, 210 * FT2, 80, 1), (5.0, 132 * FT2, 70, 1.2)], body=dict(kg=62000 * LB, wet=214, length=24.55, radius=1.65, psi=7.45, n_ult=5.16, floor_m2=42, floor_kg_m2=6, doors=4, windows=44), gear=(62000 * LB, 1.5, "straight", "high")),
}
# Known before the test: these set the constants, so they prove nothing
import json, pathlib
R = json.load(open(pathlib.Path(__file__).resolve().parents[2] / "analysis/AP-008_structure-weight/inputs/real_aircraft.json"))
def old(n):
    a = dict(R["wings"][n]); a.setdefault("limit_n", None)
    if "strut_angle_deg" in a: a["strut_angle"] = __import__("math").radians(a.pop("strut_angle_deg"))
    return a
TAILS = lambda n: [(s["span"], s["S"], s["load_psf"], 1) for s in R["tails"][n]["surfaces"]]
KNOWN = {
 "PBY-5A": dict(wing=old("PBY-5A"), tail=TAILS("PBY-5A"), fabric=True, hull=R["hull"], gear=(13263, 1.6, "arms", "low")),
 "CV-600": dict(wing=old("CV-600"), tail=TAILS("CV-600"), body=dict(kg=20956, wet=165, length=24.1, radius=1.4, psi=4.16, n_ult=3.75, floor_m2=42, floor_kg_m2=6, doors=3, windows=40), gear=(20956, 1.9, "straight", "high")),
 "Metro II": dict(wing=old("Metro II"), tail=TAILS("Metro II"), body=dict(kg=5670, wet=76, length=17, radius=.84, psi=7, n_ult=4.4, floor_m2=14, floor_kg_m2=6, doors=2, windows=20, cockpit=80), gear=(5670, 1.35, "straight", "high")),
}
