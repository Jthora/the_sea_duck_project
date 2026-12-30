"""V-22: compare the sealed prediction with NASA's measured rates.    python3 validation/V-22_sealed-hydrogen-tank/score.py    writes result.json"""
import hashlib, json, pathlib
H = pathlib.Path(__file__).resolve().parent
for line in (H / "prediction.sha256").read_text().split("\n"):
    if line.strip(): h, n = line.split(); assert hashlib.sha256((H / n).read_bytes()).hexdigest() == h, n + " changed since sealing"
P = json.load(open(H / "prediction.json")); PSI = 6.894757
BIG = [.223, 3.47, 8.14, 2.72, 6.07, 3.82, 8.21]                                   # kPa/h, NASA TM-105411 table 1
SMALL = [1.23, 2.04, 4.78, 3.5, 3.6, 11.3, 13.5, 17.0, 19.3, 23.6, 30.3]            # psi/min, NASA TN D-5196 table I; test 2 of the 55.9 cm sphere (1.41) left out, it was seen
TO300 = {1: 25.2, 3: 15.7, 4: 5.7}                                                 # minutes to 300 kPa, 55.9 cm sphere, read off figures 5, 7 and 8 (about +-0.7 min)
def score(pred, meas, mixed=None):
    e = [p / m - 1 for p, m in zip(pred, meas)]; f = [max(p / m, m / p) for p, m in zip(pred, meas)]
    return dict(average_miss_pct=round(100 * sum(map(abs, e)) / len(e), 1), lean_pct=round(100 * sum(e) / len(e), 1), worst_factor=round(max(f), 2), passed=sum(map(abs, e)) / len(e) <= .25 and max(f) <= 1.6), [round(100 * x, 1) for x in e]
a, ea = score([c["kPa_per_h"] for c in P["cases"]], BIG); m, em = score([c["mixed_kPa_per_h"] for c in P["cases"]], BIG); b, eb = score([c["kPa_per_min"] for c in P["small_spheres"]], [x * PSI for x in SMALL])
rows = [dict(heat_flux_W_m2=c["heat_flux_W_m2"], fill=c["fill"], predicted=c["kPa_per_h"], measured=x, miss_pct=e, mixed_sum=c["mixed_kPa_per_h"], mixed_miss_pct=g) for c, x, e, g in zip(P["cases"], BIG, ea, em)]
srow = [dict(diameter_m=c["diameter_m"], test=c["test"], fill=c["fill"], wet_W_m2=c["wet_W_m2"], predicted=c["kPa_per_min"], measured=round(x * PSI, 1), miss_pct=e) for c, x, e in zip(P["small_spheres"], SMALL, eb)]
t = {str(c["test"]): dict(predicted_min=c["minutes_to_300_kPa"], measured_min=TO300[c["test"]], measured_over_predicted=round(TO300[c["test"]] / c["minutes_to_300_kPa"], 2)) for c in P["small_spheres"] if c["diameter_m"] > .5}
json.dump(dict(tank_4_89_m3=a, well_mixed_sum_same_tests=m, small_spheres=b, rows_4_89_m3_kPa_per_h=rows, rows_small_spheres_kPa_per_min=srow, minutes_to_300_kPa_55_9_cm_sphere=t), open(H / "result.json", "w"), indent=1)
print("4.89 m3 tank", a); print("well-mixed sum", m); print("small spheres", b); [print(r) for r in rows + srow]; print(t)
