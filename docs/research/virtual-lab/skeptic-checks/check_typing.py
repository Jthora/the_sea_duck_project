"""Compares the skeptic's retyped rows with the project's typed tables. Plain Python, one second.

    python3 docs/research/virtual-lab/skeptic-checks/check_typing.py

The skeptic typed from the page images first and opened the project's values afterwards. Prints values compared and every difference.
"""
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent; V = HERE.parents[3] / "validation"
rows = lambda f: [l.split() for l in (HERE / f).read_text().splitlines() if l.strip() and l[0] != "#"]
same = lambda a, b: a == b or abs(float(a) - float(b)) < 1e-9
total = bad = 0
def check(table, n, pairs):
    global total, bad; miss = [(k, a, b) for k, a, b in pairs if not same(a, b)]; total += len(pairs); bad += len(miss)
    print(f"{table:22}{n:4} rows{len(pairs):5} values{len(miss):4} differ", *[f"\n      {k}: skeptic {a}, project {b}" for k, a, b in miss])

pairs = []; P = {(r["trim_deg"], r["load_lb"], r["speed_fps"], r["resistance_lb"]): r for r in csv.DictReader(open(V / "V-01_s40-hull/tn512_table2.csv"))}; R = rows("retyped_tn512.txt")
near = lambda r: min((q for q in P.values() if (q["trim_deg"], q["load_lb"]) == (r[0], r[1])), key=lambda q: (abs(float(q["speed_fps"]) - float(r[2])), abs(float(q["resistance_lb"]) - float(r[3]))))
for r in R:
    q = near(r); k = " ".join(r[:3]); m = r[4].rstrip("+")
    pairs += [(k + " speed", r[2], q["speed_fps"]), (k + " drag", r[3], q["resistance_lb"]), (k + " moment", m, q["moment_lbft"]), (k + " on stop", str(int(r[4].endswith("+"))), q["moment_on_stop"]), (k + " draft", r[5], q["draft_step_in"])]
check("TN 512, Table II", len(R), pairs)

T = [l.split() for l in (V / "library/T02_tn2876-planing-plate/sealed/raw/table1_typed.txt").read_text().splitlines() if l.strip() and l[0] != "#"]; R = rows("retyped_tn2876.txt")
check("TN 2876, Table I", len(R), [(f"row {r[0]} column {i}", a, b) for r in R for i, (a, b) in enumerate(zip(r[1:], T[int(r[0]) - 1]))])

I, M = ({r["run"]: r for r in csv.DictReader(l for l in open(V / "V-04_weighted-wing-flutter" / f) if l[0] != "#")} for f in ("inputs/runs.csv", "measured.csv")); pairs = []; R = rows("retyped_tn1594.txt")
for r in R:
    i, m = I[r[0]], M[r[0]]; k = "run " + r[0]; pairs += [(k + " density", r[3], i["density_slug_ft3"]), (k + " speed", r[4], m["speed_fps"])]
    if i["station_in"]: pairs.append((k + " station", r[2].replace("-", "0"), i["station_in"]))
    pairs.append((k + " frequency", r[5].replace("-", "0"), m["frequency_Hz"] or "0")); pairs.append((k + " event", "0" if r[6] == m["event"] else "1", "0")); pairs.append((k + " weight", "0" if r[1].lower() == (i["weight"] or "none").lower() else "1", "0"))
    lines = " ".join(r[7:]).split("|")[1:]
    for j, c in enumerate(("first_bending_Hz", "second_bending_Hz", "first_torsion_Hz")):          # the project used the first line, or the average, or left it out
        got = [l.split()[j] for l in lines]; got = [g for g in got if g != "NC"]; mine = "0"
        if i[c]: mine = next((g for g in got if same(g, i[c])), got[0] if got else "0")
        elif got: print(f"      note: run {r[0]} {c} left empty, the source prints {got}")
        pairs.append((f"{k} {c}", mine, i[c] or "0"))
check("TN 1594, Table II", len(R), pairs)

A, B = ({l.split()[0]: l.split() for l in (V / "library/T04_tn2662-shear-web-beams" / f).read_text().splitlines() if l.strip() and l[0] != "#"} for f in ("inputs/beams_typed.txt", "sealed/raw/table2_typed.txt")); pairs = []; R = rows("retyped_tn2662.txt")
for r in R:
    c = r.index("|"); a, b = A[r[0]], B[r[0]]
    pairs += [(f"{r[0]} column {i}", x.replace("-", "0") if x == "-" else x, y if y not in ("-", "none") else "0") for i, (x, y) in enumerate(zip(r[1:c], a[1:c]), 1)] + [(r[0] + " load", r[c + 1], b[1]), (r[0] + " stress", r[c + 2], b[2]), (r[0] + " failure", "0" if r[c + 3] in " ".join(b[3:]) else "1", "0")]
check("TN 2662, Tables 1, 2", len(R), pairs)
print(f"{'All':22}{'':9}{total:5} values{bad:4} differ: {100 * bad / total:.2f}%")

T = V / "library/T01_tn635-savoia-hull"; run = {r["run"]: r for r in csv.DictReader(open(T / "inputs/runs_fixed_trim.csv"))}; real = {r["run"]: r for h in ("practice", "held-back") for r in csv.DictReader(open(T / f"sealed/{h}/results_fixed_trim.csv")) if r["resistance_lb"]}; d = []
for t, w, v, y in ([float(x) for x in r] for r in rows("reread_tn635.txt")):
    k = min((k for k in real if float(run[k]["trim_deg"]) == t and float(run[k]["load_lb"]) == w), key=lambda k: abs(float(run[k]["speed_fps"]) - v)); d.append((float(real[k]["resistance_lb"]) - y, float(run[k]["speed_fps"]) - v, k))
print(f"TN 635 graphs, {len(d)} drag readings by a second reader: typical difference {(sum(a * a for a, *_ in d) / len(d)) ** .5:.2f} lb, largest {max(d, key=lambda q: abs(q[0]))[0]:+.2f} lb ({max(d, key=lambda q: abs(q[0]))[2]}); speed, largest {max((b for _, b, _ in d), key=abs):+.1f} ft/s")
