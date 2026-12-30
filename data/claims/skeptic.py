"""The skeptic's own sums for the claims check. They repeat claims without using the first checker's scripts.

    python3 data/claims/skeptic.py               plain Python 3.9, a few seconds
    source tools/setup/activate.sh
    python data/claims/skeptic.py --takeoff      also tries AP-005's takeoff sum with other guesses, about 5 seconds

Everything here is calculated or estimated. Nothing was measured, and nothing is approved for building or flying."""
import csv, math, pathlib, random, re, sys
sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[2]
G, KT, RHO, W0 = 9.80665, .514444, 1.225, 8618.


def draw():
    ids = [r["id"] for r in csv.DictReader(open(ROOT / "data/claims/claims.csv"))][:80]
    print("RANDOM 20, seed 20261229:", " ".join(sorted(random.Random(20261229).sample(ids, 20))))


# ---- cargo: constant airspeed, fuel flow proportional to the power of the moment, solved backwards from landing
def fuel_flow(kw_each, full=626., idle=.24, sfc=.353, at=400.):
    """Two engines, kg/h. Straight line through idle and one maker's point; the project's own engine data."""
    return 2 * sfc * at * (idle * full + (1 - idle) * kw_each) / (idle * full + (1 - idle) * at)


def cargo(empty, f, nm, span, W=W0, kt=130, wind=10, crew=200, rho=.905, e=.75, eta=.82, extra=.10, alt=100, hold=.75, full=626.):
    v = kt * KT; q = .5 * rho * v * v; hours = (nm * (1 + extra) + alt) / (kt - wind) + hold
    w, dt = W * .99, hours / 400                       # 1% for taxi and climb
    for _ in range(400):
        drag = q * f + (w * G) ** 2 / (q * math.pi * span ** 2 * e); w -= fuel_flow(drag * v / eta / 2000, full) * dt
    return w - empty - crew


def needed(kg, nm, f=2.6): return cargo(0, f, nm, 25.) - kg


# ---- one engine: ideal propeller with a quality factor, best speed between 1.2 and 1.8 times the stall
def climb(f, span, prop, W=W0, kw=783., rho=RHO, S=61., clmax=1.9, quality=.74, e=.75, dead=.015, still=0.):
    A = math.pi * prop ** 2 / 4; vs = math.sqrt(2 * W * G / (rho * S * clmax)); best = -99
    for i in range(61):
        v = vs * (1.2 + .01 * i); lo, hi = 0., 60e3
        for _ in range(50):
            T = (lo + hi) / 2; w = (-v + math.sqrt(v * v + 2 * T / rho / A)) / 2
            lo, hi = (T, hi) if T * (v + w) < quality * kw * 1000 else (lo, T)
        q = .5 * rho * v * v; best = max(best, (T - q * (f + dead * S + still * A) - (W * G) ** 2 / (q * math.pi * span ** 2 * e)) / (W * G))
    return 100 * best                                  # dead: rudder and flaps; still: stopped propeller, per m2 of its circle. Both estimates


# ---- floating: straight-sided sections straight from the concept script
def float_angle(kg, xg, zg, span=22.9):
    t = (ROOT / "models/concept/concept.py").read_text(); num = lambda s: [tuple(float(v) for v in re.findall(r"\d*\.\d+", r.replace("STEP_X", "0.385"))) for r in re.findall(r"\(([^()]*)\)", s)]
    fore, aft = (num(re.search(r"^%s = \[(.*?)\]\n" % n, t, re.S | re.M).group(1)) for n in ("FORE", "AFT"))
    def area(r, z):                                    # both sides, below height z; shoulder to roof taken as straight
        A = M = 0.; p = [(r[1], 0.), (r[3], r[2]), (r[5], r[4]), (r[6], r[4] * .5)]
        for (a, ya), (b, yb) in zip(p, p[1:]):
            for i in range(12):
                z0, z1 = a + (b - a) * i / 12, a + (b - a) * (i + 1) / 12; top = min(z, z1)
                if top > z0: m = (z0 + top) / 2; d = 2 * (top - z0) * (ya + (yb - ya) * (m - a) / (b - a)); A += d; M += d * m
        return A, M
    st = [[tuple(v * span for v in r) for r in part] for part in (fore, aft)]
    def push(level, tan):
        V = X = Z = 0.
        for part in st:
            for p, q in zip(part, part[1:]):
                for i in range(8):
                    u = (i + .5) / 8; r = [a + (b - a) * u for a, b in zip(p, q)]; dx = (q[0] - p[0]) / 8; A, M = area(r, level + (r[0] - xg) * tan); V += A * dx; X += A * dx * r[0]; Z += M * dx
        return V, X / max(V, 1e-9), Z / max(V, 1e-9)
    def level(tan):
        lo, hi = -3., 6.
        for _ in range(26): m = (lo + hi) / 2; lo, hi = (m, hi) if push(m, tan)[0] * 1000 < kg else (lo, m)
        return lo
    lo, hi = -.2, .4
    for _ in range(18): t_ = (lo + hi) / 2; V, xb, zb = push(level(t_), t_); lo, hi = (t_, hi) if xb - xg < (zg - zb) * t_ else (lo, t_)
    return math.degrees(math.atan(lo)), level(lo)


def main():
    draw()
    print("\nCARGO, kg (C01, X01, C02, C03, W10)")
    for n, e, f, b in (("concept, 2.1 m2", 7220, 2.1, 22.9), ("concept, 3.2 m2", 7220, 3.2, 22.9), ("slim shape, 2.6 m2", 6197, 2.6, 25.)):
        print(f"   {n:22}" + ", ".join(f"{r} nm {cargo(e, f, r, b):,.0f}" for r in (200, 300, 600)))
    print(f"   best trial (C04), 7,059 kg empty: {cargo(7059, 2.35, 200, 25.):,.0f} kg at 2.35 m2, {cargo(7059, 3.2, 200, 25.):,.0f} kg at 3.2 m2, over 200 nm")
    print(f"   heaviest empty weight for 500 kg over 200 nm, 25 m span: {cargo(0, 2.6, 200, 25.) - 500:,.0f} kg at 2.6 m2, {cargo(0, 3.2, 200, 25.) - 500:,.0f} kg at 3.2 m2")
    print(f"   heaviest empty weight for 1,000 kg, slim shape: 300 nm {needed(1000, 300):,.0f} kg, 600 nm {needed(1000, 600):,.0f} kg")

    print("\nTWIN OTTER CHECK (C05). recheck.py works the drag out from a guessed 430 kW at 162 kt, then asks for fuel at 160 kt: the guess goes in and comes out")
    sys.path.insert(0, str(ROOT / "analysis/AP-010_light-airframe/skeptic")); import recheck as R
    def sheet(kw): v = 162 * KT; q = .5 * .905 * v * v; return 2 * kw * 1e3 * .8 / v / q - (5300 * G) ** 2 / (q * q * math.pi * 19.81 ** 2 * .76)
    theirs = lambda f, nm, W, kt: R.cargo(3888, f, nm, W, 19.81, 462, .76, .8, kt, 0, 90, 0, 0)
    mine = lambda f, nm, W, kt: cargo(3888, f, nm, 19.81, W, kt, 0, 90, .905, .76, .8, 0, 0, .75, 626 * 462 / 783)      # same line, but 0.353 kg/kWh at 400 kW for this smaller engine too
    for kw in (380, 430, 480):
        f = sheet(kw); print(f"   {kw} kW each, {f:.2f} m2: cargo against the maker at 100 and 250 nm: recheck.py " + ", ".join(f"{theirs(f, n, 5670, 160) - m:+.0f}" for n, m in ((100, 1271), (250, 1038))) + " kg; my reading of the fuel line " + ", ".join(f"{mine(f, n, 5670, 160) - m:+.0f}" for n, m in ((100, 1271), (250, 1038))) + " kg")
    print("   The same sheet's third figure, not used before: 705 nm with standard tanks, no cargo, at long-range cruise (speed not given)")
    for kt in (110, 120, 130, 140):
        out = []
        for fn in (theirs, mine):
            lo, hi = 100., 2000.
            for _ in range(30): m = (lo + hi) / 2; lo, hi = (m, hi) if fn(sheet(430), m, 3888 + 90 + 1168, kt) > 0 else (lo, m)
            out.append(lo)
        print(f"      {kt} kt: recheck.py {out[0]:.0f} nm ({out[0] / 705 - 1:+.0%}), mine {out[1]:.0f} nm ({out[1] / 705 - 1:+.0%})")

    print("\nONE ENGINE, climb gradient at 15 C (K05, X01). First without, then with, AP-005's allowance for the stopped propeller (0.06 of its circle)")
    for n, f, b, d in (("concept 2.1 m2", 2.1, 22.9, 3.32), ("concept 3.2 m2", 3.2, 22.9, 3.32), ("slim 2.6 m2", 2.6, 25., 2.69), ("slim 2.6 m2 on a 30 C day", 2.6, 25., 2.69)):
        r = RHO * (288 / 303 if "30" in n else 1); print(f"   {n:28}" + ", ".join(f"propeller quality {k:.2f}: {climb(f, b, d, quality=k, rho=r):.1f} or {climb(f, b, d, quality=k, rho=r, still=.06):.1f}%" for k in (.70, .74, .78)))

    print("\nFLOATING (F01), 8,618 kg")
    for x in (8.0, 8.13, 8.26): a, d = float_angle(W0, x, 2.4); print(f"   balance point {x:.2f} m: {a:.1f} degrees tail-down, {d:.2f} m deep at the balance point")

    vs = lambda cl: math.sqrt(2 * W0 * G / (RHO * 61 * cl)) / KT; lb = W0 / .45359237
    print("\nWATER LOADS by hand (S06, S07), dead rise 19 degrees")
    for c0, c1 in ((2.2, 1.9), (1.8, 1.6)):
        n = .012 * vs(c0) ** 2 / (math.tan(math.radians(19)) ** (2 / 3) * lb ** (1 / 3)); p = .00213 * vs(c1) ** 2 / math.tan(math.radians(19))
        print(f"   lift limits {c0} landing, {c1} takeoff: {n:.2f} g, {p:.0f} psi = {p * 6.894757:.0f} kPa at the step")

    print("\nTANK DATA (T03)")
    r = [x for x in csv.DictReader(open(ROOT / "validation/V-01_s40-hull/comparison.csv")) if float(x["cv"]) >= 5]; e = sorted(100 * (float(x["Rp"]) / float(x["R"]) - 1) for x in r)
    print(f"   {len(r)} fast readings: average {sum(e) / len(e):+.0f}%, middle {e[len(e) // 2]:+.0f}%, from {e[0]:+.0f} to {e[-1]:+.0f}%")

    miss = [-4.7, -.6, -4.3, 20.8, 10.3, -.3, .9, -5.1, 7.6, -.6]; m = sum(miss) / 10; sd = math.sqrt(sum((x - m) ** 2 for x in miss) / 9)
    print(f"\nWEIGHT METHOD on ten aircraft: average {m:+.1f}, spread {sd:.1f} points = {sd / 100 * W0:.0f} kg on ours; without the Goose {math.sqrt(sum((x - (sum(miss) - 20.8) / 9) ** 2 for x in miss if x != 20.8) / 8):.1f} points")
    print("\nCHANCE of 500 kg over 200 nm (C06, W07). The published 81% uses a 500 kg spread and a guessed 0.85 for things nobody calculated")
    c0, slope = cargo(0, 2.6, 200, 25.), (cargo(0, 2.8, 200, 25.) - cargo(0, 2.4, 200, 25.)) / .4; full = W0 - 200
    for best in (6197, 6305, 6700):
        for spread in (500, 730):
            g = random.Random(4); hit = sum(full - (full - c0 - slope * g.gauss(0, .22)) * g.gauss(1, .04) - g.gauss(best, spread) >= 500 for _ in range(40000)) / 40000
            print(f"   empty {best:,} kg, spread {spread} kg: {hit:.0%}, times 0.85 = {.85 * hit:.0%}; 80% range {best - 1.2816 * spread:,.0f} to {best + 1.2816 * spread:,.0f} kg")

    print("\nRANGE WITH NO RESERVE (E05), 1,000 kg aboard, 198 kg of fuel, turboprop")
    for f in (2.1, 3.2):
        v = 130 * KT; q = .5 * .905 * v * v; kw = (q * f + (8500 * G) ** 2 / (q * math.pi * 22.9 ** 2 * .75)) * v / .82 / 2000
        print(f"   {f} m2: {198 / fuel_flow(kw) * 130 * 1.852:.0f} km with the cruise fuel line; {198 / (2 * kw * .353) * 130 * 1.852:.0f} km if fuel per kW never rises at low power")

    if "--takeoff" in sys.argv:
        sys.path.insert(0, str(ROOT / "analysis/AP-005_closure")); import closure as Q
        print("\nTAKEOFF of the concept (T01, T02) with AP-005's own sum and other guesses. Propeller quality near liftoff: takeoff.py uses 0.70, stability.py 0.74")
        for n, ch in (("as published", {}), ("propeller 0.66", dict(propeller_quality=.66)), ("propeller 0.74", dict(propeller_quality=.74)), ("propeller 0.78", dict(propeller_quality=.78)), ("lift limit 2.1", dict(clmax_takeoff=2.1)),
                      ("hull drag 1.00, not 1.15", dict(hull_drag_factor=1.0)), ("propeller 0.74 and hull 1.00", dict(propeller_quality=.74, hull_drag_factor=1.0))):
            out = []
            for f in (2.1, 3.2):
                p = {**Q.load(None), **ch, "drag_area_m2": f}; b = Q.quick(p)[0]; t = Q.takeoff(p, f, b); out.append(f"{f} m2: " + (f"leaves in {t['run_m']:,.0f} m, least spare {t['least_spare']:.0f}%" if t["lifts_off"] else "does not leave"))
            print(f"   {n:32}" + "; ".join(out))
        for m in ("members", "closure", "takeoff"): sys.modules.pop(m, None)
        sys.path.insert(0, str(ROOT / "analysis/AP-010_light-airframe")); import members as M; K = M.K; K.load(); M.switch(); s = M.params("PROVEN", nose_cut_m=1.0); b = K.set_shape(s)
        print("   Slim shape with the wider of AP-010's two hull-width rules (T05). The target is 25% spare")
        for k in (.66, .70, .74): t = K.takeoff({**s, "planing_beam_m": 2.62, "hull_drag_factor": 1.3225, "propeller_quality": k}, 2.6, b); print(f"      propeller {k:.2f}, 2.6 m2: " + (f"{t['run_m']:,.0f} m, least spare {t['least_spare']:.0f}%" if t["lifts_off"] else "does not leave"))


if __name__ == "__main__": main()
