"""Rebuild the data files of test T04 from the typed tables, and check the typing.

Run:  python3 validation/library/T04_tn2662-shear-web-beams/scripts/build.py
It prints checks only, never a measured result.
Held back: every third beam in the order of the table, starting with the first.
"""
import csv
from pathlib import Path
T = Path(__file__).resolve().parents[1]
rows = lambda p: [l.split() for l in open(T/p) if l.strip() and l[0] != "#"]
def write(p, head, body):
    with open(T/p, "w", newline="") as h:
        w = csv.writer(h, lineterminator="\n"); w.writerow(head); w.writerows(body)
A, R = rows("inputs/beams_typed.txt"), {r[0]: r for r in rows("sealed/raw/table2_typed.txt")}
def flange(n):
    if n[:2] == "IV": return "steel, see figure 9(a)"
    if n[:4] == "I-40": return "2 steel angles 2x2x1/4" if n in ("I-40-1D","I-40-2D") else "2 steel angles 3x3x5/16"
    q = "1/4" if n in ("II-25-2S","II-25-4S","II-25-7S","II-25-8S","III-25-1S","III-25-3S","III-25-5S","III-25-8S") else "3/16"
    return "2 24S-T angles 2x2x"+q
beams, out, bad = [], {"practice":[], "held-back":[]}, []
for i, r in enumerate(A):
    n, (he,hu,t,d,au,ae,q,qe,rho) = r[0], map(float, r[1:10]); s = "held-back" if i % 3 == 0 else "practice"
    if abs(au/(d*t)-q) > .012*q: bad.append(f"{n} area ratio {au/(d*t):.3f}, printed {q}")
    if abs(ae/(d*t)-qe) > .012*qe: bad.append(f"{n} effective area ratio {ae/(d*t):.4f}, printed {qe}")
    kip, ksi = map(float, R[n][1:3])
    if abs(kip/(he*t)-ksi) > max(.012*ksi, .055/(he*t)+.05): bad.append(f"{n} stress and load disagree")
    rr = "" if r[10] == "-" else r[10]
    beams.append([n,s,he,hu,t,d,au,ae,rho,rr,r[11],flange(n),r[12],r[13],r[14],r[15]] + [f"{v*.0254:.4g}" for v in (he,hu,t,d)] + [f"{v*.0254**2:.4g}" for v in (au,ae)])
    seen = " ".join(R[n][3:]); word = next(k for k in ("forced crippling","upright column","flange","web","none") if seen.startswith(k))
    out[s].append([n,kip,ksi,f"{kip*4.4482216:.1f}",f"{ksi*6.894757:.1f}",word,seen[len(word):].strip(" ,()")])
write("inputs/beams.csv", ["beam","set","effective_depth_in","upright_length_in","web_thickness_in","upright_spacing_in","upright_area_sq_in","effective_upright_area_sq_in","upright_radius_of_gyration_in","rivet_ratio","omega_d","flanges","web_metal","upright_metal","upright_type","upright_section_in","effective_depth_m","upright_length_m","web_thickness_m","upright_spacing_m","upright_area_m2","effective_upright_area_m2"], beams)
for s in out: write(f"sealed/{s}/results.csv", ["beam","highest_load_kip","highest_shear_stress_ksi","highest_load_kN","highest_shear_stress_MPa","failure_seen","note"], out[s])
print(len(beams), "beams | practice", len(out["practice"]), "| held back", len(out["held-back"]), f"({len(out['held-back'])/len(beams):.0%})")
print("source or typing disagreements:", bad or "none")
