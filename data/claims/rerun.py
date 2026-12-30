"""Reruns the scripts behind the project's main numbers and compares them with claims.csv. Nothing in the project is changed.

    python3 data/claims/rerun.py            plain Python 3.9, about 12 seconds
    source tools/setup/activate.sh
    python data/claims/rerun.py --all       needs the engineering tools, about 3 minutes, one job at a time, under 1 GB

It copies the scripts to a temporary folder first, because several of them overwrite their own result files.
A match shows that a number repeats. It does not show that the number is right."""
import argparse, json, pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[2]
A1, A2, A3, A5, A7, A8, A10 = ("analysis/" + n for n in ("AP-001_empty-weight", "AP-002_hull-and-takeoff", "AP-003_stability-and-loads", "AP-005_closure", "AP-007_drag", "AP-008_structure-weight", "AP-010_light-airframe"))
AT32 = f"{A5}/closure.py inputs/concept_at_3.2.json"; CAND32 = f"{A5}/closure.py inputs/candidate_at_3.2.json"
N = r"([-+]?[\d,]*\.?\d+)"
# claim id, needs the engineering tools, script and arguments, pattern with one number, value stated in the project, allowed difference
CHECKS = [
    ("W01", 0, f"{A1}/sea_duck.py", rf"EMPTY, central\s+{N}", 7220, 1), ("W02", 0, f"{A1}/sea_duck.py", rf"80% range {N}", 6230, 5),
    ("W03", 0, f"{A1}/sea_duck.py", rf"needed for 1,000 kg over 600 nm: {N}", 5775, 1), ("W04", 0, f"{A1}/blind_test.py", rf"Arava 201\s+[\d,]+\s+[\d,]+\s+{N}", -4.7, .05),
    ("W04", 0, f"{A1}/blind_test.py", rf"Seastar new version, 5,100 kg\s+[\d,]+\s+[\d,]+\s+{N}", -8.0, .05), ("W05", 0, f"{A1}/sea_duck.py", rf"spread {N} points", 8.5, .05),
    ("W06", 0, f"{A8}/ours.py", rf"concept, sized\s+\d+\s+\d+\s+\d+\s+{N}", 2096, 1), ("W07", 0, f"{A10}/skeptic/recheck.py", rf"skeptic's estimate {N}", 6197, 1),
    ("W09", 0, f"{A1}/sea_duck.py", rf"'concept as drawn': {N}", 11450, 1), ("W12", 0, "data/airframe/equipment_diet.py", rf"PROVEN\s+corrected\s+{N}", 444, 1),
    ("W10", 0, "data/claims/weight_gap.py", rf"1,000 kg over 600 nm: {N}", 5690, 5),
    ("D01", 0, f"{A7}/validate.py", rf"Concept as drawn\s+.*plan with {N}", 3.2, .05), ("D02", 0, f"{A7}/drag.py --test", rf"average miss {N}%", -20, .5),
    ("C02", 0, f"{A10}/skeptic/recheck.py", rf"skeptic\s+6,197 kg 2\.60 m2: 200 nm {N}", 1326, 5), ("C03", 0, f"{A10}/skeptic/recheck.py", rf"skeptic\s+6,197 kg 2\.60 m2: .*?600 nm {N}", 490, 5),
    ("C05", 0, f"{A10}/skeptic/recheck.py", rf"100 nm: calculated {N}", 1287, 1), ("C06", 0, f"{A10}/skeptic/recheck.py", rf"PROVEN: .*\(a\) {N}%, \(b\) \d+%, \(c\) \d+%$", 81, 1),
    ("C09", 0, "tools/sizing/sea_duck_sizing.py --cargo 1000", rf"1,000\s+won't close\s+[\d,]+ kg\s+{N}", 8249, 1),
    ("K05", 0, f"{A10}/skeptic/recheck.py", rf"2\.6 m2: {N}%\. 2\.6 m2, 30 C", 2.0, .05), ("M04", 0, "models/systems/electrical_sizing.py", rf'"essential_average_w": {N}', 786, 1),
    ("E05", 1, "models/energy/run_all.py --no-sun", rf"empty 7,220 kg: .* turboprop {N} km", 239, 1), ("E01", 0, "docs/research/calculations/technology-cards/savings.py", rf"cautious .*step-by-step {N}%", 7, .5),
    ("C01", 1, f"{A5}/closure.py", rf"best estimate\s+7,220\s+[-\d]+\s+[-\d]+\s+{N}", 345, 1), ("W08", 1, f"{A5}/closure.py", rf"Takeoff weight for 1,000 kg over 600 nm\s+{N}", 10213, 2),
    ("F01", 1, f"{A5}/closure.py", rf"at the balance point, {N} deg", 9.1, .1), ("F02", 1, f"{A5}/closure.py", rf"rear opening above still water\s+{N} m", -.66, .01), ("F04", 1, f"{A5}/closure.py", rf"finds a floating position\s+{N} of 12", 10, 0),
    ("S01", 1, f"{A3}/stability.py", rf'"with_hull_pct_chord": {N}', 62.3, .2), ("S05", 1, f"{A3}/flutter.py", rf'"sideways_twist_flutter_kt": {N}', 404, 2), ("S04", 1, f"{A3}/structure.py", rf'"1\.6 mm skin".*?"wrinkling_load_factor_real_tube": {N}', .67, .01),
    ("T01", 1, f"{A2}/takeoff.py", rf'"base": .*?"least_spare_after_hump_pct": {N}', 3, .5), ("T04", 1, f"{A2}/takeoff.py", rf'"time_s": {N}', 38, .1),
    ("C04", 1, f"{A5}/closure.py inputs/best_candidate.json", rf"Most cargo over 200 nm\s+{N}", 501, 1), ("C04", 1, CAND32, rf"Most cargo over 200 nm\s+{N}", 389, 2), ("X01", 1, AT32, rf"best estimate\s+7,220\s+[-\d]+\s+[-\d]+\s+{N}", 197, 5),
    ("X02", 1, AT32, rf"pass, {N} miss", 16, 0), ("T03", 1, "validation/V-01_s40-hull/run.py", rf'"fast planing, Cv 5 and over".*?"drag_error_mean_pct": {N}', -75, .1), ("M05", 1, "validation/V-07_naca-0012/run.py", rf'"slope_error_pct": {N}', 6.4, .05),
    ("G01", 1, "analysis/AP-009_configurations/configs.py", rf"twin boom, rear ramp\s+\d+\s+[\d.]+\s+\d+\s+{N}", 1231, 2), ("G01", 1, "analysis/AP-009_configurations/configs.py", rf"single body, side door\s+\d+\s+[\d.]+\s+\d+\s+{N}", 1648, 2),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--all", action="store_true"); full = ap.parse_args().all
    bad = 0; out = {}
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        for d in ("analysis", "data", "models", "tools", "validation", "docs/research"): shutil.copytree(ROOT / d, t / d, ignore=shutil.ignore_patterns("__pycache__", "*.png", "*.html", "*.stl", "*.step"))
        for old, new, add in (("concept", "concept_at_3.2", 3.2), ("best_candidate", "candidate_at_3.2", 2.95)):     # 2.95 for the concept shape becomes 3.2 on the candidate
            p = json.load(open(t / A5 / f"inputs/{old}.json")); p["drag_area_m2"] = add; json.dump(p, open(t / A5 / f"inputs/{new}.json", "w"))
        for cid, tools, cmd, pat, want, tol in CHECKS:
            if tools and not full: continue
            if cmd not in out:
                print("  running", cmd, flush=True); script, *args = cmd.split()
                r = subprocess.run([sys.executable, str(t / script), *args], cwd=t, capture_output=True, text=True); out[cmd] = r.stdout; r.returncode and print("   failed:", r.stderr.strip().splitlines()[-1:])
            m = re.search(pat, out[cmd], re.S if '"' in pat else re.M); got = float(m.group(1).replace(",", "")) if m else None
            ok = got is not None and abs(got - want) <= tol; bad += not ok
            print(f"{'ok  ' if ok else 'MISS'} {cid}  stated {want:>9,}  now {got if got is not None else 'not found'}")
    print(f"\n{sum(1 for c in CHECKS if full or not c[1]) - bad} numbers repeat, {bad} do not"); sys.exit(bool(bad))


if __name__ == "__main__": main()
