"""AP-023: weigh an aircraft part by part. Constants come from loads, from geometry, or from three aircraft whose part weights we already knew.

The wing, tail, booms and water hull use the load sums of AP-008 version 2 (sizing.py), unchanged and only read.
"known" marks a constant set from the PBY-5A, CV-600 or Metro II part weights in data/group-weights.csv. "est" marks our estimate.
SI units: kg, m, N, Pa. Python 3.9 and its standard library are enough. Not for design: nothing here may be built.
"""
import json, math, pathlib, sys
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "analysis/AP-008_structure-weight"))
import sizing as Z
Z.version2(); G = Z.G; AL = 2780.

# ---- known: set from the three aircraft, before any other part weight was opened
TAIL_METAL = 1.65        # known: AP-008's tail sums were 45% and 35% light on the Metro II and CV-600 with metal skins, and right for the PBY-5A's fabric
BODY_K = .86             # known: middle of CV-600 and Metro II for land_body below
ROLL = dict(high=.011, low=.0165)      # tyres, wheels, brakes, share of takeoff weight. low = large soft tyres. known (PBY-5A main wheels) and est
LEG = dict(straight=.0085, arms=.0215) # leg weight per kg of aircraft and metre of leg. known: CV-600, PBY-5A
NOSE = dict(straight=.0055, arms=.0095); FOLD = dict(straight=.0040, arms=.0067)      # nose leg with its wheel; jacks, locks and lines. PBY-5A 125 and 89 kg known; straight est


def wing(a, mat="metal"):
    """a: as AP-008's Z.wing, plus VC_kt, VD_kt and limit_n. Includes flaps, ailerons and struts."""
    a = dict(a); vc, vd, n = a.pop("VC_kt"), a.pop("VD_kt"), a.pop("limit_n"); a.setdefault("cases", [dict(lift_n=n, inertia_n=n, VD=vc, cm=.05), dict(lift_n=1, inertia_n=1, VD=vd, cm=.05), dict(lift_n=.67, inertia_n=a.pop("landing_n", 3.0))])
    return Z.wing(a, Z.MAT[mat])["kg"]


def surface(span, S, psf, mat="metal", fabric=False, taper=.6, tc=.12):
    """One tail surface under a limit load of psf pounds per square foot."""
    return Z.wing(dict(span=span, S=S, taper=taper, tc=tc, y_side=.1, kg=1, cases=[dict(lift_n=psf * 47.88 * S / G, inertia_n=0)], place="tail", rib=.4, box=.45, flap=0, aileron=.35, guess=8 * S, fabric=fabric), Z.MAT[mat])["kg"]
def tail(parts, mat="metal", fabric=False): return sum(surface(b, S, p, mat, fabric) * f for b, S, p, f in parts) * (1 if fabric else TAIL_METAL)


def land_body(kg, wet, length, radius, psi, n_ult, floor_m2, floor_kg_m2, big_doors_m2=0, doors=3, windows=0, cockpit=120, gear_on_body=False):
    """Fuselage of a landplane: skin from cabin pressure, bending and least thickness, then frames, then fixed items."""
    p = psi * Z.PSI; t = max(.9e-3, p * radius / 90e6) * 1.35; M = n_ult * .55 * kg * G * length / 8; t += .35 * M / (math.pi * radius ** 2 * 250e6)       # est: 90 MPa for long fatigue life, 55% of the weight in the body
    shell = wet * (AL * t + 2.0 * radius / 1.5) * Z.NONOPT
    return BODY_K * (shell + floor_m2 * floor_kg_m2 + 35 * big_doors_m2 + 45 * doors + 2.5 * windows + cockpit + .0024 * kg + (.004 * kg if gear_on_body else 0) + .3 * wet)       # est


def gear(kg, leg_m, kind="straight", tyres="high"):
    """Main and nose wheels, legs, brakes and folding jacks. Wells and doors are counted with the body."""
    r = dict(rolling=ROLL[tyres] * kg, main_legs=LEG[kind] * kg * leg_m, nose=NOSE[kind] * kg, folding=FOLD[kind] * kg); r["total"] = sum(r.values()); return r
