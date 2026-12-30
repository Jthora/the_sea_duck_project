"""Independent recheck of AP-010's PROVEN aircraft. Plain Python 3.9, about 15 seconds:  python3 recheck.py
Uses none of the group's formulas. It reads only the finished weights, the hull stations and the table of real aircraft.
Everything marked est is the skeptic's estimate. Screening only; nothing here is approved for building or flying."""
import csv, json, math, pathlib, random
ROOT = pathlib.Path(__file__).resolve().parents[3]; G = 9.80665; KT = .514444; W0 = 8618.
P = json.load(open(ROOT / "analysis/AP-010_light-airframe/results/aircraft.json"))["PROVEN"]
HULL = json.load(open(ROOT / "analysis/AP-006_hull-shape/inputs/stern_deck.json"))["hull_stations_m"]
E0, F0 = P["empty_kg"], P["drag_m2"]


# ---------------------------------------------------------------- 1. empty weight
def weight():
    print(f"1. EMPTY WEIGHT. AP-010 PROVEN: {E0:,.0f} kg = {E0 / W0:.1%} of takeoff weight")
    real = [  # name, empty kg, takeoff kg, note
        ("CL-215, land limit", 12763.6, 19731, "weighed 1972, data/group-weights.csv"), ("CL-215, water limit", 12763.6, 17100, "same aircraft"),
        ("PBY-5A at its design weight", 9262.4, 13262.6, "itemised 1941 weights"), ("Goose", 2461, 3629, "published"),
        ("Twin Otter 300-G, amphibious floats", 3888, 5670, "maker's sheet, July 2026: equipped empty"), ("Mallard", 4241, 5783, "published"),
        ("G-111 Albatross, civil", 9979, 13882, "published, no interior"), ("Seastar, 4,600 kg", 3289, 4600, "derived"), ("Seastar, 5,100 kg", 3800, 5100, "maker, 9 seats")]
    for n, e, w, s in sorted(real, key=lambda r: r[1] / r[2]): print(f"   {n:38}{e / w:6.1%}  ->{W0 * e / w:6.0f} kg at our weight   {s}")
    v = [e / w for _, e, w, _ in real]; m = sum(v) / len(v); print(f"   average {m:.1%} -> {m * W0:,.0f} kg. Lower published figures, not used: Turbo Goose 53% (one secondary source), HU-16 61%, PBY-5A 59% (both military overload)")
    sky = 5080 + 708 * W0 / 5670 + 100; print(f"   SkyCourier (real, 8,618 kg, 5,080 kg empty) + Wipaire's 708 kg Twin Otter float exchange scaled by weight + 100 kg est = {sky:,.0f} kg ({sky / W0:.1%})")
    miss = {"Arava": -4.7, "SkyCourier": -5.1, "Seastar 5,100 kg": -8.0, "Seastar 4,600 kg": -.6, "Twin Otter": -.6, "Skyvan": -.6, "CL-215": .9}      # AP-001 blind_test.py and extra_check.py, points; minus = predicted too light
    a = sum(miss.values()) / len(miss); b = (miss["Arava"] + miss["SkyCourier"] + miss["Seastar 5,100 kg"]) / 3
    print(f"   AP-001's formulas on the seven aircraft designed after 1960: {a:+.1f} points = {-a / 100 * W0:+.0f} kg on ours. On the twin-boom freighter, the one with our weight and the newest composite amphibian: {b:+.1f} points = {-b / 100 * W0:+.0f} kg")
    left = {"wheels 3.6 m apart: longer legs, bigger wells": (40, 100, 200), "loose ramps (member 5: 50 to 75 kg) and kneeling do not fit in 50 kg": (20, 45, 80), "stern cover edge frames, seals, actuators, second lock": (20, 45, 90),
            "0.8 m tail edge: 6 m2 of skin at PBY weight, less the 25 kg allowed": (0, 38, 60), "unusable fuel and oil": (20, 35, 50), "stiffer booms against flutter": (0, 40, 100), "growth 10% instead of 5%": (0, .05 * E0 / 1.05, .10 * E0 / 1.05)}
    back = {"propellers at the certified weight (member 5)": (60, 77 * 1.05, 90), "wheels nearer to float-kit weights (half of member 5's 180 kg)": (0, 90 * 1.05, 260)}
    print("   Left out, kg, low / middle / high, all est:"); [print(f"      {n:76}{x[0]:5.0f}{x[1]:6.0f}{x[2]:6.0f}") for n, x in left.items()]
    print("   Taken off too timidly, kg:"); [print(f"      {n:76}{x[0]:5.0f}{x[1]:6.0f}{x[2]:6.0f}") for n, x in back.items()]
    mid = E0 + sum(x[1] for x in left.values()) - sum(x[1] for x in back.values()); print(f"   AP-010 corrected item by item: {mid:,.0f} kg ({mid / W0:.1%})")
    est = [m * W0, sky, E0 - a / 100 * W0, mid]; best = sum(est) / 4; print(f"   four routes {', '.join(f'{x:,.0f}' for x in est)} -> skeptic's estimate {best:,.0f} kg ({best / W0:.1%})"); return best


# ---------------------------------------------------------------- 2. cargo: energy sum written from scratch, in steps of 5 nm
def cargo(empty, f, nm, W=W0, b=25., kw=783, e=.75, eta=.82, kt=130, wind=10, crew=200, spare=.10, alt=100, hold=.75, rho=.905):
    w = W * .99; v = kt * KT; q = .5 * rho * v * v
    def burn(w, h): pw = (q * f + (w * G) ** 2 / (q * math.pi * b * b * e)) * v / eta / 2000; idle = .24 * 626 * kw / 783; return 2 * h * .353 * 400 / (.24 * 626 + .76 * 400) * (idle + .76 * pw)    # maker's fuel line, two points
    for miles in (nm * (1 + spare), alt):
        n = max(1, round(miles / 5)); h = miles / n / (kt - wind)
        for _ in range(n): w -= burn(w - burn(w, h) / 2, h)
    for _ in range(9): w -= burn(w, hold / 9)
    return w - empty - crew


def check_cargo(best):
    print("\n2. CARGO"); print("   First on a real aircraft: Twin Otter 300-G on amphibious floats, maker's sheet, 45 minutes in reserve. Drag from its own 162 kt top speed at 10,000 ft (est 80% propeller, 430 kW left at height)")
    v = 162 * KT; q = .5 * .905 * v * v; f = 2 * 430e3 * .8 / v / q - (5300 * G) ** 2 / (q * q * math.pi * 19.81 ** 2 * .76)
    for nm, pub in ((100, 1271), (250, 1038)): c = cargo(3888, f, nm, 5670, 19.81, 462, .76, .8, 160, 0, 90, 0, 0); print(f"      {nm} nm: calculated {c:,.0f} kg, maker {pub:,} kg ({c - pub:+.0f}); drag area {f:.2f} m2")
    out = {}
    for n, e, f in (("AP-010 PROVEN", E0, F0), ("AP-010's own middle draw", 5985, 2.57), ("skeptic", best, 2.6)):
        out[n] = [cargo(e, f, r) for r in (200, 300, 600)]; print(f"   {n:26}{e:6,.0f} kg {f:.2f} m2: " + ", ".join(f"{r} nm {c:,.0f} kg" for r, c in zip((200, 300, 600), out[n])))
    x = [cargo(e, f, 250, spare=0, alt=0) for e, f in ((E0, F0), (best, 2.6))]; print(f"   250 nm on the maker's rule (45 minutes only), share of takeoff weight that is cargo: Twin Otter 1,038 kg, {1038 / 5670:.1%}; AP-010 PROVEN {x[0]:,.0f} kg, {x[0] / W0:.1%}; skeptic {x[1]:,.0f} kg, {x[1] / W0:.1%}")
    r = cargo(E0, F0, 200, spare=0, alt=0, hold=0) - cargo(E0, F0, 200); print(f"   reserves alone take {r:.0f} kg of cargo; with 45 minutes only, 200 nm gives {cargo(E0, F0, 200, spare=0, alt=0):,.0f} kg")


# ---------------------------------------------------------------- 3. drag from real aircraft skin
def drag():
    p = P["params"]; b = 25.; hull = 102.; wing = 2.04 * (61 - 2.44 * 2.1); sh, sv = 14.7 * .8, 12.6 * .8; nac, boom = 2 * 14., 2 * math.pi * .55 * 9
    s = hull + wing + 2.04 * (sh + sv) + nac + boom; print(f"\n3. DRAG. Our skin, about {s:.0f} m2 (hull 102, wing {wing:.0f}, tails {2.04 * (sh + sv):.0f}, cowls and booms {nac + boom:.0f}, est)")
    for n, c in (("C-119, twin booms", .0057), ("DC-3 (recalled answer)", .0062), ("PBY-5A", .0082), ("Twin Otter, fixed wheels", .0089), ("CL-215, fixed floats", .0090)): print(f"      as dirty as the {n:28}{s * c:.2f} m2")
    print(f"   AP-010: 2.78 m2 before fixes, {F0:.2f} after. With AP-007's full miss (1.26 instead of 1.15): {(F0 - .05) / 1.15 * 1.26 + .05:.2f}. If half the sealing, fillet and cooling gains fade in salt: {F0 + .5 * (.063 + .074 + .030):.2f}")


# ---------------------------------------------------------------- 4. floating, own polygons
def half_area(r, z):                                # area and first moment of one station below height z, both sides
    x, k, cy, cz, sy, sz, t = r; pts = [(k, 0.), (cz, cy), (sz, sy)] + [(sz + (t - sz) * u / 8, sy * max(0, 1 - (u / 8) ** 2) ** (1 / 2.6)) for u in range(1, 9)]; A = M = 0.
    for (a, ya), (c, yc) in zip(pts, pts[1:]):
        if z <= a or c - a < 1e-9: continue
        top = min(z, c); yt = ya + (yc - ya) * (top - a) / (c - a); h = top - a; A += h * (ya + yt); M += h * (ya + yt) * (a + top) / 2
    return A, M
def fine(n=6):
    out = []
    for a, b in zip(HULL, HULL[1:]): out += [[p + (q - p) * i / n for p, q in zip(a, b)] for i in range(n)]
    return out + [HULL[-1]]
ST = fine()
def balance(kg, xg, zg):
    def fill(lev, tan):
        V = X = Z = 0.; last = None
        for r in ST:
            A, M = half_area(r, lev + (r[0] - xg) * tan); now = (r[0], A, M)
            if last: d = now[0] - last[0]; V += d * (A + last[1]) / 2; X += d * (A * now[0] + last[1] * last[0]) / 2; Z += d * (M + last[2]) / 2
            last = now
        return V, X / V if V else 0, Z / V if V else 0
    def level(tan):
        lo, hi = -2., 5.
        for _ in range(30): m = (lo + hi) / 2; lo, hi = (m, hi) if fill(m, tan)[0] < kg / 1000 else (lo, m)
        return lo
    lo, hi = -.3, .4
    for _ in range(22): t = (lo + hi) / 2; V, xb, zb = fill(level(t), t); lo, hi = (t, hi) if (xb - xg) < (zg - zb) * t else (lo, t)
    return level(lo), lo
def add(*it): m = sum(i[0] for i in it); return m, sum(i[0] * i[1] for i in it) / m, sum(i[0] * i[2] for i in it) / m
def floating():
    c = P["details"]["balance layout"]["loadings"]; print("\n4. FLOATING, fresh water, still. Deck 1.348 m above the keel (AP-006), ending 13.345 m from the nose; AP-010 adds a 0.10 m lip that is not in its test instructions. Rule: 0.30 m")
    x7, x0 = c["cargo in place, trip fuel"]["x"], c["empty"]["x"]; full = lambda e: (e, x0, 2.38)
    for n, m in (("500 kg cargo, 200 nm fuel (AP-010's model test)", (c["cargo in place, trip fuel"]["kg"], x7, 2.46)), ("8,618 kg, same balance point", (W0, x7, 2.46)), ("8,618 kg, balance point 0.11 m further back", (W0, x7 + .11, 2.46)),
                 ("loading: empty, 400 kg fuel, 500 kg pallet at the deck edge", add(full(E0), (400, 7.6, 3.4), (500, 12.65, 1.95))), ("loading: empty, 400 kg fuel, 1,000 kg at the deck edge", add(full(E0), (400, 7.6, 3.4), (1000, 12.65, 1.95)))):
        d, t = balance(*m); edge = 1.348 - (d + (13.345 - m[1]) * t); door = 1.348 - (d + (8.95 - m[1]) * t); print(f"   {n:62}{m[0]:6,.0f} kg {math.degrees(math.atan(t)):+5.1f} deg, deck edge {edge:+.3f} m, top of lip {edge + .1:+.3f} m, hold floor at the inner door {door:+.2f} m")


# ---------------------------------------------------------------- 5. one engine
def climb(W, f, rho=1.225, b=25., S=61., d=2.69, kw=783., fom=.74, cl=1.9, e=.75):
    best = -9; A = math.pi * d * d / 4; vs = math.sqrt(2 * W * G / (rho * S * cl))
    for i in range(13):
        v = vs * (1.2 + .05 * i); pw = fom * kw * 1000; T = pw / v                          # ideal propeller: T (v + w) = quality x power, T = 2 rho A w (v + w)
        for _ in range(60): w = (-v + math.sqrt(v * v + 2 * T / (rho * A))) / 2; T = .5 * T + .5 * pw / (v + w)
        q = .5 * rho * v * v; D = 1.03 * q * (f + .015 * S + .06 * A) + (W * G) ** 2 / (q * math.pi * b * b * e); best = max(best, 100 * (T - D) / (W * G))
    return best
def engine_out(best):
    print("\n5. CLIMB ON ONE ENGINE at 8,618 kg, needs 2.0%"); print(f"   15 C, {F0:.2f} m2: {climb(W0, F0):.1f}% (AP-010 2.3%). 2.6 m2: {climb(W0, 2.6):.1f}%. 2.6 m2, 30 C, full power: {climb(W0, 2.6, 1.225 * 288 / 303):.1f}%; same with 5% less power: {climb(W0, 2.6, 1.225 * 288 / 303, kw=744):.1f}%")
    for n, f, rho, kw in ((f"30 C, full power, {F0:.2f} m2", F0, 1.225 * 288 / 303, 783.), ("30 C, full power, 2.6 m2", 2.6, 1.225 * 288 / 303, 783.), ("30 C, 5% less power (est), 2.6 m2", 2.6, 1.225 * 288 / 303, 744.)):
        lo, hi = 5000., 9500.
        for _ in range(30): m = (lo + hi) / 2; lo, hi = (m, hi) if climb(m, f, rho, kw=kw) > 2 else (lo, m)
        print(f"   heaviest weight that climbs 2.0%, {n}: {min(lo, W0):,.0f} kg, so {max(0, W0 - lo):.0f} kg less cargo or fuel")


# ---------------------------------------------------------------- 6. chances
def chances(best, f0, tag, n=20000):
    r = random.Random(4); goals = {"a": (500, 200), "b": (1000, 300), "c": (1000, 600)}; hit = dict.fromkeys(goals, 0); g = {k: (cargo(0, f0 - .2, v[1]), cargo(0, f0 + .2, v[1])) for k, v in goals.items()}
    for _ in range(n):
        e, f, eta = r.gauss(best, 500), r.gauss(f0, .22), r.gauss(1, .04)               # est: 500 kg, 0.22 m2, 4% of fuel
        for k, (kg, nm) in goals.items(): c = g[k][0] + (g[k][1] - g[k][0]) * (f - f0 + .2) / .4; hit[k] += W0 - 200 - (W0 - 200 - c) * eta - e >= kg
    print(f"   {tag}: {best:,.0f} +- 500 kg, {f0:.2f} +- 0.22 m2: " + ", ".join(f"({k}) {hit[k] / n:.0%}" for k in goals) + ". Times 0.85 (est) for what nobody has calculated (spray, bouncing, narrow-hull takeoff, flutter, wheel legs): " + ", ".join(f"({k}) {.85 * hit[k] / n:.0%}" for k in goals))


if __name__ == "__main__":
    b = weight(); check_cargo(b); drag(); floating(); engine_out(b); print("\n6. CHANCES at 8,618 kg. They do not say whether anyone pays for it or certifies it")
    chances(b, 2.6, "PROVEN"); chances(b - .7 * 520, 2.45, "IMPROVED, if its technology arrives and gives 70% of the promise (est)"); chances(b - .7 * 977, 2.2, "RADICAL, same rule")
