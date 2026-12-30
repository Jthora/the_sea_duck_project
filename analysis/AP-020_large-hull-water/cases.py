"""AP-020 part 2: three ways to use the islands, priced in cargo with the AP-018 generator.

    source tools/setup/activate.sh && python analysis/AP-020_large-hull-water/cases.py      under a minute; writes results/cases.json
"""
from common import *
import loads as W


def fly(run, water, land, **extra):
    c = package(run, water=water / run, land=land / run, **extra); r = X.evaluate(c); d = X.design(**c)
    r["guayaquil_589nm"] = X.fly(d, r["drag_m2"], r["empty_kg"], X.MISSIONS["expected"], 589); return r


def hull_metal(size, take, land): return W.hull_kg(land, hull((size / 8618) ** (1 / 3)), take)[0]["kg"]


def by_loads(r, land_on_water):
    """The same aircraft with the hull's weight CHANGE since 13.6 t taken from water loads (loads.py) instead of AP-018's formula. 1.09 = 4% transport-rule allowance and 5% growth, as in AP-018."""
    size = r["water_kg"]; ref = fly(17000, 13600, 16150, kw=r["kw"])["groups_kg"]["body"]; add = 1.09 * ((hull_metal(size, size, land_on_water) - hull_metal(13600, 13600, 13600)) - (r["groups_kg"]["body"] - ref))
    q = fly(17000, size, r["land_kg"], kw=r["kw"], kg=C.kit(17000, "PACKAGE")["kg"] + add); q["added_for_loads_kg"] = round(add); return q


def settle(run, land_too, **extra):
    """Smallest water limit that lets every trip leave the island (land_too: and arrive) on water with all its cargo."""
    w = .8 * run
    for _ in range(7):
        r = fly(run, w, w if land_too else .95 * run, **extra); t = r["trips"].values(); need = max(q["arrive_kg" if land_too else "leave_island_kg"] for q in t)
        if land_too:                                               # the water limit also caps the arrival weight, so ask what the trip would like without that cap
            free = fly(run, w, .95 * run, **extra)["trips"].values(); need = max(q["arrive_kg"] for q in free)
        if abs(need - w) < 8: break
        w = need + 3
    return r


def line(name, r): e = {n: q["cargo_kg"] for n, q in r["trips"].items()}; x = r["trips"]["expected"]; print(f"{name:66} water {r['water_kg']} land {r['land_kg']} empty {r['empty_kg']} drag {r['drag_m2']} cargo s/e/a {e['strict']}/{e['expected']}/{e['adverse']} Guayaquil {r['guayaquil_589nm']['cargo_kg']} arrive {x['arrive_kg']} leave {x['leave_island_kg']} hull {r['hull_m']} kw {r['kw']} added {r.get('added_for_loads_kg', '-')} fails {r['fails']}")


def main():
    out = {}
    for run in (17000, 15000):
        g = {}; lo = 8618 * (12000 / 8618 if run == 17000 else 1.24)
        g["a. runway in, runway out, hull as in b"] = b = settle(run, False)
        g["a. runway in, runway out, smallest hull that floats it with fuel but no cargo"] = fly(run, lo, .95 * run)
        g["b. runway in, water out"] = b
        g["c. water in with cargo, water out"] = c = settle(run, True)
        g["b's aircraft, but landing on water with cargo"] = fly(run, b["water_kg"], b["water_kg"], kw=b["kw"])
        if run == 17000:
            g["b, hull weight by loads"] = by_loads(b, b["water_kg"]); g["c, hull weight by loads"] = by_loads(c, c["water_kg"])
            g["d. b's hull, with frames strong enough to land at c's weight"] = d = by_loads(b, c["water_kg"])
        for w in range(int(.8 * run), int(c["water_kg"]) + 1, 500): g[f"c with a water limit of {w} kg"] = fly(run, w, w)
        g["b with 13.6 t (AP-018 as published)" if run == 17000 else "b with 80% (AP-018 as published)"] = p = fly(run, .8 * run, .95 * run)
        g["the same, 100 kg heavier"] = fly(run, .8 * run, .95 * run, kg=C.kit(run, "PACKAGE")["kg"] + 100, kw=p["kw"])
        out[run] = g; print(f"\n{run} kg on a runway"); [line(n, r) for n, r in g.items()]
        print("cost of one tonne of water limit: empty", (c["empty_kg"] - b["empty_kg"]) / (c["water_kg"] - b["water_kg"]) * 1e3, "kg, cargo", (c["trips"]["expected"]["cargo_kg"] - b["trips"]["expected"]["cargo_kg"]) / (c["water_kg"] - b["water_kg"]) * 1e3)
    save("cases.json", dict(cases=out))


if __name__ == "__main__": main()
