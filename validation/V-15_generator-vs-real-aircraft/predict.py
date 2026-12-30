"""V-15, part 1: run AP-018's own climb and fuel functions on real twin turboprops, before opening the published answers.

    source tools/setup/activate.sh
    python validation/V-15_generator-vs-real-aircraft/predict.py          a few seconds; prints the table
    python validation/V-15_generator-vs-real-aircraft/predict.py --write  also writes results/prediction.json (frozen, do not repeat)

Each aircraft gets only weight, wing, power, propeller size and top cruise speed (inputs.json). Its drag area is worked out from that speed
with the generator's own power-at-height and propeller rules, so a drag error cannot hide a performance error, or the other way round.
"""
import json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / "analysis/AP-018_aircraft-generator"))
import generate as X
G, MI = X.G, X.MI
ISA = dict(rho=1.225, power=1.)


def rho_at(ft): return 1.225 * (1 - 6.8756e-6 * ft) ** 4.2559


def drag_from_speed(a):
    """Drag area from top cruise speed at 95% of the takeoff limit, with the generator's power at height."""
    rho = rho_at(a["cruise_ft"]); v = a["cruise_kt"] * .5144; q = .5 * rho * v * v; kw = 2 * X.FULL * a["cont_kw"] / 783 * rho / X.AIR
    return (kw * 1000 * MI["prop_efficiency"] / v - (.95 * a["mtow_kg"] * 9.81) ** 2 / (q * math.pi * a["span_m"] ** 2 * MI["span_efficiency"])) / q


def as_design(a, air):
    return dict(span_m=a["span_m"], area_m2=a["area_m2"], run_kg=a["mtow_kg"], land_kg=a["mtow_kg"], cont_kw=a["cont_kw"], prop_m=a["prop_m"], prop_q=.80, sfc=1., rest=0, air=air)


def climb(a, f, q=.80):
    """Slope in percent and rate in ft/min on one engine, sea level, 15 C: flaps set for takeoff at 1.13 to 1.6 Vs, and flaps up."""
    d = {**as_design(a, X.AIR), "prop_q": q}; R = [1.13 + (1.6 - 1.13) * i / 6 for i in range(7)]; out = {}
    out["takeoff_flap_pct"] = X.gradient(d, f, a["mtow_kg"], a["cl_takeoff"], R, a["oei_kw"], .015, a.get("gear_m2", 0), ISA)
    out["flaps_up_pct"] = X.gradient(d, f, a["mtow_kg"], a["cl_clean"], R, a["cont_kw"], 0, a.get("gear_m2", 0), ISA)
    best = 0
    for r in [1.13 + .04 * i for i in range(25)]:
        v = r * math.sqrt(2 * a["mtow_kg"] * G / (1.225 * a["area_m2"] * a["cl_clean"])); best = max(best, X.gradient(d, f, a["mtow_kg"], a["cl_clean"], [r], a["cont_kw"], 0, a.get("gear_m2", 0), ISA) / 100 * v * 196.85)
    out["flaps_up_best_ft_min"] = best; return out


def reach(a, f, payload, reserve, speed):
    """Still-air distance in nm, one leg, from the takeoff limit or full tanks, using the generator's burn()."""
    rho = rho_at(a["trip_ft"]); d = as_design(a, rho); full = X.FULL * a["cont_kw"] / 783 * rho / X.AIR; k = 1 - MI["climb_taxi_share"] - (.003 if rho < X.AIR else 0); top = min(a["mtow_kg"], a["empty_kg"] + payload + a["fuel_kg"]); best = (0, 0)
    for kt in ([a["cruise_kt"]] if speed == "fast" else range(110, int(a["cruise_kt"]) + 1, 5)):
        v = kt * .5144; q = .5 * rho * v * v
        if a["mtow_kg"] * 9.81 / (q * a["area_m2"]) > 1.05: continue
        end = X.burn(d, f, a["empty_kg"] + payload, [(None, reserve[0]), (reserve[1], 0)], kt, 0, rho, full); lo, hi = 0., 4000.
        for _ in range(30): m = (lo + hi) / 2; lo, hi = (m, hi) if X.burn(d, f, end, [(m, 0)], kt, 0, rho, full) / k < top else (lo, m)
        if lo > best[0]: best = (lo, kt)
    return best


def main():
    A = json.load(open(HERE / "inputs.json"))["aircraft"]; out = {}
    for n, a in A.items():
        f = drag_from_speed(a); c = climb(a, f); r = {}
        for p in a["payloads_kg"]:
            for name, res in dict(no_reserve=(0, 0), min45=(.75, 0), min45_and_100nm=(.75, 100)).items():
                for s in ("fast", "best"): x, kt = reach(a, f, p, res, s); r[f"{p} kg, {name}, {s}"] = [round(x), round(kt)]
        out[n] = dict(drag_m2=round(f, 2), cd0=round(f / a["area_m2"], 4), climb={k: round(v, 2) for k, v in c.items()}, climb_prop_074={k: round(v, 2) for k, v in climb(a, f, .74).items()}, range_nm=r)
        print(n, out[n]["drag_m2"], out[n]["cd0"], out[n]["climb"], out[n]["climb_prop_074"]); [print("   ", k, v) for k, v in r.items()]
    if "--write" in sys.argv: (HERE / "results/prediction.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__": main()
