"""How likely is each solar result? Draws every uncertain input at random, many times. Plain Python, a few seconds.

Run:  python3 models/energy/random_draws.py [number of draws]

Each input is drawn from a triangle between its low and high values, peaking at the middle one, with no link
between inputs. Real inputs are linked (better cells usually weigh less), so the spread is only a guide.
Rebuilt 2026-12-29 because the solar skeptic's version was not saved. Uses the equations in range.py.
"""
import random, sys
import range as sea_range   # this folder's range.py

CASES = sea_range.CASES
KT = 115


def main(n):
    ends = {c: sea_range.load(c) for c in CASES}
    names = [k for k, m in ends["middle"].items() if len({ends[c][k] for c in CASES}) > 1]
    random.seed(1)
    for kind in ("hydrogen", "turboprop", "hydrogen+battery"):
        for area in (None, 8):
            fixed = {} if area is None else {"usable_panel_area_m2": area}
            gain = lambda v: sea_range.one(v, kind, KT)["extra_km_if_simply_heavier"]
            out = []
            for _ in range(n):
                v = dict(ends["middle"])
                for k in names:
                    lo, mid, hi = (ends[c][k] for c in CASES)
                    v[k] = random.triangular(min(lo, hi), max(lo, hi), mid)
                if sea_range.condition({**v, **fixed}, KT): out.append(gain({**v, **fixed}))
            out.sort(); q = lambda p: out[int(p * len(out))]
            named = " / ".join(f"{gain({**ends[c], **fixed}):+.1f}" for c in CASES)
            print(f"{kind:17} {'all panels' if area is None else '8 m2':10} 1 in 10, middle, 9 in 10: {q(.1):+.1f} / {q(.5):+.1f} / {q(.9):+.1f} km"
                  f"   best {out[-1]:+.1f}   gains range in {100 * sum(x > 0 for x in out) / len(out):.0f}% of draws"
                  f"   named low / middle / high {named}   dropped {n - len(out)}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 5000)
