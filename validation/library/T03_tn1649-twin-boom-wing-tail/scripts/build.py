"""Rebuild the data files of test T03 from the sealed graph readings, and check the shape.

Run from the repository root (needs numpy):
    python validation/library/T03_tn1649-twin-boom-wing-tail/scripts/build.py
It prints checks only, never a measured result.
"""
import csv, sys
from pathlib import Path
sys.dont_write_bytecode = True
T = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(T.parent/"tools"), str(T/"sealed/raw")]
from graph import Panel
from pixels import PANELS, P
IN, FT = 0.0254, 0.3048
def write(p, head, body):
    with open(T/p, "w", newline="") as h:
        w = csv.writer(h, lineterminator="\n"); w.writerow(head); w.writerows(body)

# ---- shape, model size (printed on figure 3 or table I; "scaled" = measured from the drawing)
S = "TN 1649 PDF "
G = [("wing span",497.14,S+"32",""),("centre-section chord (constant)",68.57,S+"32",""),
 ("centre-section half width",51.43,S+"32","Constant chord out to here"),
 ("outer panel span, each side",197.14,S+"32","Straight taper"),("tip chord",13.71,S+"32",""),
 ("reference chord for pitching moment",46.80,S+"5","Printed as the mean aerodynamic chord, 3.9 ft; it equals area divided by span. The true mean aerodynamic chord of this shape is 53.70 in"),
 ("root leading edge ahead of 0.20-chord line",13.71,S+"32","0.20-chord line has no sweep"),
 ("tip leading edge ahead of 0.20-chord line",2.74,S+"32",""),
 ("moment centre behind root leading edge",2.98+0.25*53.70,S+"24 and 32","DERIVED: 25% of the true mean chord, whose leading edge is 1.74 ft behind the root at full size. The symbol on the drawing measures 16.7 in"),
 ("moment centre, other possible reading",2.98+0.25*46.80,S+"24","If 25% of the printed 46.80 in was meant. Report the pitching moment for both"),
 ("moment centre height above thrust line",0,S+"24",""),
 ("flap span, total",67.30,S+"32","Plain flap on the centre section between the booms"),
 ("flap hinge behind leading edge",0.87*68.57,S+"32","0.87 chord"),
 ("tailplane span",76.88,S+"32","Fits between the fins"),("tailplane chord (constant)",15.48,S+"32","Section not given: assume a thin symmetrical one"),
 ("tailplane reference line behind wing 0.20-chord line",101.61,S+"32","The drawing dimensions the elevator hinge line at half chord: check this against the figure"),
 ("tailplane height above thrust line",19.4,S+"32","ESTIMATE scaled from the drawing, plus or minus 1 in"),
 ("boom centre from middle",41.14,S+"32","Each side; an engine nacelle is on the front"),
 ("inner nacelle centre from middle",13.71,S+"32","Each side"),
 ("propeller plane to rear of fin",151.69,S+"32",""),("propeller diameter",26.0,S+"6","Four blades; removed or windmilling in these runs")]
A = [("wing area",161.6,"sq ft",161.6*FT**2,"m2",S+"5","Reference area"),("aspect ratio",10.6,"-","","",S+"24",""),
 ("outer panel dihedral",-1.7,"deg","","",S+"24","Slightly drooped because the wing is upside down"),("wing twist",0,"deg","","",S+"24",""),
 ("wing chord to thrust line",0,"deg","","",S+"32",""),("root section","NACA 63(4)-020, rear 15% turned down","-","","",S+"24","See section_trace.csv"),
 ("tip section","NACA 65(3)-018, rear 15% turned down","-","","",S+"24",""),
 ("boom angle to thrust line",13,"deg","","",S+"8","Booms rise towards the tail"),
 ("fins, total area, both",400/49,"sq ft",400/49*FT**2,"m2",S+"24","400 sq ft at full size"),("fuselage","none","-","","",S+"32","")]
write("inputs/geometry.csv", ["item","value","unit","value_si","unit_si","source","note"],
  [(n,f"{v:.2f}","in",f"{v*IN:.4f}","m",s,t) for n,v,s,t in G] + [(n,v if isinstance(v,(str,int)) else f"{v:.4g}",u,f"{q:.4g}" if q else "",w,s,t) for n,v,u,q,w,s,t in A])
c0,ct,b0,bo = 68.57,13.71,51.43,197.14
area = 2*(b0*c0+bo*(c0+ct)/2); mac = 2*(b0*c0**2+bo*(c0*c0+c0*ct+ct*ct)/3)/area
print(f"shape check: area {area/144:.1f} sq ft (printed 161.6); mean chord {mac:.2f} in (printed 46.8); span {2*(b0+bo):.2f} in (printed 497.14)")

# ---- readings
FIX = {"A":("removed",0,None),"B":("windmilling",None,5.4)}
got = {}
for name, (_, cx, cy, z, bl, br, tl, tr, xr, yr) in PANELS.items():
    pan = Panel(bl, br, tl, tr, xr, yr); q = name.split("_")[1]; fam = "A" if name[:2] == "19" else "B"
    for k, pts in P[name].items():
        for x, y in pts: got.setdefault((fam, k, q), []).append(pan.value(x, y))
runs = []; res = {"practice":[], "held-back":[]}; n = 0
for (fam, k, q) in sorted(got, key=lambda t:(t[0],t[1],t[2])):
    merged = []
    for a, v in sorted(got[fam,k,q]):
        if merged and a - merged[-1][-1][0] < .3: merged[-1].append((a,v))
        else: merged.append([(a,v)])
    prop, flap, tail = FIX[fam]
    if fam == "A": tail = k
    else: flap = k
    s = "held-back" if (fam == "A" and k in (-3.2,5.8)) or (fam == "B" and k in (30,40)) else "practice"
    for m in merged:
        n += 1; rid = f"W{n:03d}"; a = sum(t[0] for t in m)/len(m); v = sum(t[1] for t in m)/len(m)
        name = {"CL":"lift","CX":"drag","Cm":"pitching moment"}[q]
        runs.append([rid,s,prop,tail,flap,f"{a:.1f}",name]); res[s].append([rid,name,f"{(-v if q=='CX' else v):.4f}"])
write("inputs/runs.csv", ["point","set","propellers","tail_angle_deg","flap_deg","angle_of_attack_deg","coefficient_wanted"], runs)
for s in res: write(f"sealed/{s}/results.csv", ["point","coefficient","value"], res[s])
print(n, "points | practice", len(res["practice"]), "| held back", len(res["held-back"]), f"({len(res['held-back'])/n:.0%})")
