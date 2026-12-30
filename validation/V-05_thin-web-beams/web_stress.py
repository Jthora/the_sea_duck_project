"""V-05: measured web shear stress at failure, set against the 125 MPa that analysis/AP-008 allows in stiffened webs. Plain Python."""
import csv
import fe_model as F
from compare_data import T
B = F.beams(); M = 6.894757; R = []
for part in ("practice", "held-back"):
    for r in csv.DictReader(open(T / part / "results.csv")):
        b = B[r["beam"]]; R.append((float(r["highest_load_kip"]) / b["he"] / b["t"] * M, b["name"], b["Ae"] / b["d"] / b["t"], b["tu"] / b["t"], r["failure_seen"], b["web"]))
R.sort(); low = [r for r in R if r[0] < 125]
print(f"{len(low)} of {len(R)} beams failed below 125 MPa")
for s, n, a, u, f, m in R: print(f"{n:11}{s:6.0f} MPa  upright area ratio {a:.2f}  upright/web thickness {u:.1f}  {m:10} {f}")
