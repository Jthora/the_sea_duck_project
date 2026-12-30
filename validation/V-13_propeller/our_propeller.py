"""Share of ideal thrust (prop_q) and cruise efficiency for a propeller of our size, from the method that V-13 tested.

    python validation/V-13_propeller/our_propeller.py        about 15 s, writes prop_q.csv, cruise_efficiency.csv and summary.json

Every value here is an estimate. Nobody has chosen a propeller yet, so the range covers ordinary choices of blade.
"""
import csv, json, math
import numpy as np
import method as M
LIKELY = dict(af=100., cli=.50, tip=225., body=1.0)          # blade width, curve, tip speed (m/s), engine housing (m): our guesses at an ordinary design
LOW_HIGH = dict(af=(85., 125.), cli=(.40, .60), tip=(205., 240.), body=(.8, 1.2))
MISS = {"climb": (.07, .07), "slow": (.12, .08)}             # share of error allowed for the method itself, down and up; see README
R_AIR, P0 = 287.05, 101325.


def point(b, d, kw, v, rho, a, af, cli, tip, body):
    n = tip / math.pi / d; j = v / n / d; cp = kw * 1e3 / (rho * n ** 3 * d ** 5); c, inside = M.ct(b, af, cli, j, cp, v / a, tip / a); c *= M.body(body, d, j)
    return M.share(j, cp, c), c * rho * n ** 2 * d ** 4, j * c / cp, inside, cp / b / (af / 100), cp / max(j, 1e-3) ** 3


def spread(which, miss, *where, base=LIKELY):
    """Likely value, and a range from changing one guess at a time, added as independent errors to the method's own miss."""
    mid = point(*where, **base); lo = up = 0.
    for k, ends in LOW_HIGH.items():
        if k == "tip" and base is not LIKELY: ends = (180., 225.)
        d = [point(*where, **{**base, k: e})[which] - mid[which] for e in ends]; lo += min(0, *d) ** 2; up += max(0, *d) ** 2
    return mid, mid[which] - math.sqrt(lo + (miss[0] * mid[which]) ** 2), mid[which] + math.sqrt(up + (miss[1] * mid[which]) ** 2)


def air(alt, dev=0.):
    t = 288.15 - .0065 * alt; p = P0 * (t / 288.15) ** 5.2559; t += dev; return p / R_AIR / t, math.sqrt(1.4 * R_AIR * t)


if __name__ == "__main__":
    rows = []; S = {}
    for b in (5, 6):
        for d in (3.2, 3.6, 4.0):
            for kw in (1250, 1475, 1700):
                for degc in (15, 30):
                    rho, a = air(0, degc - 15)
                    for v in (0, 10, 20, 30, 40, 45, 50, 55, 60):
                        kind = "climb" if v >= 45 else "slow"; mid, lo, hi = spread(0, MISS[kind], b, d, kw, v, rho, a)
                        rows.append(dict(use=kind, blades=b, diameter_m=d, shaft_power_kW=kw, air_C=degc, speed_m_s=v, prop_q=round(mid[0], 3), prop_q_low=round(lo, 3), prop_q_high=round(min(hi, .92), 3), thrust_N=round(mid[1]), efficiency=round(mid[2], 3), CP_per_blade_area=round(mid[4], 3), inside_method_tables=int(mid[3])))
    with open(M.HERE / "prop_q.csv", "w", newline="") as fh: w = csv.DictWriter(fh, rows[0]); w.writeheader(); w.writerows(rows)
    for v in (0, 10, 20, 30, 40, 45, 50, 55, 60):
        r = [x for x in rows if x["speed_m_s"] == v]; q = [x["prop_q"] for x in r]; m = [x["prop_q"] for x in r if x["diameter_m"] == 3.6 and x["shaft_power_kW"] == 1475]
        S[f"{v} m/s"] = dict(middle=round(float(np.mean(m)), 3), lowest_likely=min(q), highest_likely=max(q), low=min(x["prop_q_low"] for x in r), high=max(x["prop_q_high"] for x in r), middle_low=round(float(np.mean([x["prop_q_low"] for x in r if x["diameter_m"] == 3.6 and x["shaft_power_kW"] == 1475])), 3), middle_high=round(float(np.mean([x["prop_q_high"] for x in r if x["diameter_m"] == 3.6 and x["shaft_power_kW"] == 1475])), 3), out_of_tables=sum(1 - x["inside_method_tables"] for x in r), of=len(r)); print(v, S[f"{v} m/s"])
    print("\nThe aircraft generator's own rule: diameter = 2.69 m x sqrt(kW / 783), 30 C"); rho, a = air(0, 15)
    for b in (5, 6):
        for kw in (1250, 1475, 1700):
            d = 2.69 * math.sqrt(kw / 783); q = {}
            for v in (5, 10, 20, 30, 40, 45, 50, 55, 60): m, lo, hi = spread(0, MISS["climb" if v >= 45 else "slow"], b, d, kw, v, rho, a); q[v] = [round(m[0], 3), round(lo, 3), round(min(hi, .92), 3)]
            S[f"generator rule, {b} blades, {kw} kW, {d:.2f} m"] = q; print(b, kw, round(d, 2), {v: x[0] for v, x in q.items()}, "climb average", [round(float(np.mean([q[v][i] for v in (45, 50, 55, 60)])), 3) for i in range(3)])
    base = {**LIKELY, "tip": 200.}; cr = []
    for b in (5, 6):
        for d in (3.2, 3.6, 4.0):
            for alt in (3000, 6000):
                for kt in (130, 140, 150):
                    for kw in (500, 750, 1000):
                        rho, a = air(alt); mid, lo, hi = spread(2, (.05, .03), b, d, kw, kt * .514444, rho, a, base=base)
                        cr.append(dict(blades=b, diameter_m=d, altitude_m=alt, speed_kt=kt, shaft_power_kW=kw, efficiency=round(mid[2], 3), low=round(lo, 3), high=round(min(hi, .92), 3), inside_method_tables=int(mid[3])))
    with open(M.HERE / "cruise_efficiency.csv", "w", newline="") as fh: w = csv.DictWriter(fh, cr[0]); w.writeheader(); w.writerows(cr)
    for alt in (3000, 6000):
        for kw in (500, 750, 1000):
            r = [x for x in cr if x["altitude_m"] == alt and x["shaft_power_kW"] == kw]; m = [x for x in r if x["diameter_m"] == 3.6]; S[f"cruise {alt} m, {kw} kW"] = dict(middle=round(float(np.mean([x["efficiency"] for x in m])), 3), lowest_likely=min(x["efficiency"] for x in r), highest_likely=max(x["efficiency"] for x in r), low=round(float(np.mean([x["low"] for x in m])), 3), high=round(float(np.mean([x["high"] for x in m])), 3)); print(alt, kw, S[f"cruise {alt} m, {kw} kW"])
    (M.HERE / "summary.json").write_text(json.dumps(dict(status="estimate, not approved for any use", guesses=LIKELY, tried=LOW_HIGH, **S), indent=1) + "\n")
