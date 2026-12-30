"""Sorts the gap between the 7,220 kg concept and the weight we need into four causes. Plain Python 3.9:

    python3 data/claims/weight_gap.py

It reads AP-010's list of steps and the skeptic's list of left-out parts, and adds nothing of its own except the sorting.
All weights are kg and include the growth allowance. Everything here is calculated or estimated; nothing was weighed."""
import csv, pathlib, sys
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "analysis/AP-010_light-airframe/skeptic")); import recheck

START, PLAN = 7220, 6197                          # AP-001 concept; skeptic's average of four routes (6,200 in the decisions table)
# How each step in AP-010's waterfall.csv is sorted here. "given up" means the aircraft loses a comfort, a kit or an ability.
SORT = {"Structure averaged": "corrected estimate", "Slim hull": "real saving", "Longer legs": "real saving", "Struts": "real saving",
        "Smaller propellers": "real saving", "Bare hold": "left ashore or given up", "No hold heating": "left ashore or given up", "No central hydraulics": "real saving",
        "Built-in ramp": "left ashore or given up", "Anchor kit": "left ashore or given up", "Carbon wing": "real saving", "Parts that lower drag": "real saving"}
# Middle values from recheck.py, function weight(), all estimates. The first five belong to the new shape only.
LATER = [("Legs 3.6 m apart", 100, "real saving"), ("Loose ramps and kneeling that did not fit in 50 kg", 45, "real saving"), ("Stern cover edge, seals, locks", 45, "real saving"),
         ("Tail edge skin", 38, "real saving"), ("Stiffer booms", 40, "real saving"), ("Unusable fuel and oil", 35, "corrected estimate"), ("Growth 10% instead of 5%", 281, "corrected estimate"),
         ("Propellers at certified weight", -81, "corrected estimate"), ("Wheels nearer to float-kit weights", -94, "corrected estimate")]


def needed(cargo, nm, drag=2.6):
    """Heaviest empty weight that still carries the cargo, with the skeptic's cargo sum."""
    lo, hi = 3000., 8500.
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if recheck.cargo(m, drag, nm) > cargo else (lo, m)
    return lo


def main():
    rows, seen = [], False
    for r in csv.DictReader(open(ROOT / "analysis/AP-010_light-airframe/results/waterfall.csv")):
        if r["kind"] == "total": break
        if r["kind"] == "start": continue
        rows.append((r["step"], int(r["kg"]), next(v for k, v in SORT.items() if r["step"].startswith(k))))
    rows += LATER; built = START + sum(r[1] for r in rows)
    print(f"{'step':58}{'kg':>6}  sorted as")
    for n, kg, k in rows: print(f"{n:58}{kg:+6}  {k}")
    tot = {}
    for _, kg, k in rows: tot[k] = tot.get(k, 0) + kg
    tot["unexplained"] = PLAN - built
    print(f"\n7,220 kg concept to the {PLAN:,} kg planning weight ({PLAN - START:+,} kg)")
    for k, v in tot.items(): print(f"   {k:28}{v:+6}")
    print(f"   Item by item it comes to {built:,} kg. The other {PLAN - built:+} kg comes from averaging in three outside comparisons, not from any part.")
    carbon = next(r[1] for r in rows if r[0].startswith("Carbon"))
    print(f"   Carbon parts are {carbon} of the real saving, the least certain row. Without them the real saving is {tot['real saving'] - carbon:+}.")
    print("\nWhat each mission needs, 2.6 m2 of drag area, full reserves")
    for cargo, nm in ((500, 200), (1000, 300), (1000, 600)):
        n = needed(cargo, nm); print(f"   {cargo:>5,} kg over {nm} nm: {n:,.0f} kg or less. Concept over by {START - n:,.0f}; planning weight {'over by' if PLAN > n else 'under by'} {abs(PLAN - n):,.0f}")
    like = 6876 * 1.10 + 35 + 65 - 94
    print(f"\nFair comparison: 7,220 kg allows 5% growth, {PLAN:,} kg allows 10%. The concept with the same growth, unusable fuel, structure and wheel corrections would be about {like:,.0f} kg.")


if __name__ == "__main__": main()
