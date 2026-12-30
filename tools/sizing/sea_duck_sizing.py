#!/usr/bin/env python3
"""First-pass weight and range calculator for a full-scale Sea Duck.

Answers: "to carry this cargo along this route, how heavy is the aircraft?"

    python3 tools/sizing/sea_duck_sizing.py
    python3 tools/sizing/sea_duck_sizing.py --cargo 1500 --headwind 20

Method
  * Takeoff weight = empty aircraft + people + cargo + fuel, solved for weight.
  * Empty weight follows a trend fitted to real aircraft (REFERENCES).
  * Fuel uses the Breguet range equation. Its aerodynamic efficiency (L/D) is
    worked backwards from published ranges, so it is an "effective" value.
  * An aircraft is sized by its hardest stretch between refuelling stops.

Warning: results are hopeful. For 1,000 kg over a 695 nm leg this gives 8,249 kg.
The part-by-part check in analysis/AP-005_closure needs 10,213 kg for 600 nm.

Not modelled: takeoff and water performance, engine-out flight, cargo-bay
dimensions, balance, hull loads, cost. This is a screening tool. It must not be
used for flight planning.
"""
from __future__ import annotations

import argparse
import math
from dataclasses import dataclass, replace
from statistics import mean, median, stdev


def linear_regression(xs, ys):
    """Slope and intercept of the best straight line. Written out so the Python 3.9 that ships with macOS works."""
    mx, my = mean(xs), mean(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return slope, my - slope * mx


LB = 0.45359237           # kg per lb
KM = 1 / 1.852            # nautical miles per km
MI = 1.609344 / 1.852     # nautical miles per statute mile
AVGAS_LB_PER_GAL = 6.0
AVGAS_KG_PER_L = 0.72
BREGUET = 325.9           # nm, for power-specific fuel use in lb/hp/hr
MAX_WEIGHT_KG = 50_000    # just past the heaviest reference; beyond is guesswork
NORMAL_CATEGORY_KG = 19_000 * LB  # 14 CFR 23.2005 maximum takeoff weight


@dataclass(frozen=True)
class Engine:
    prop_efficiency: float
    fuel_use: float  # lb/hp/hr


# Typical textbook-level assumptions, not data for a chosen engine.
ENGINES = {"piston": Engine(0.80, 0.46), "turboprop": Engine(0.82, 0.58)}


@dataclass(frozen=True)
class Reference:
    """Published figures. Wikipedia unless noted; read 2026-12-29."""
    name: str
    empty: float              # kg
    gross: float              # kg, maximum takeoff
    engine: str = "piston"
    range_nm: float | None = None
    fuel: float | None = None  # kg, for the published range
    start: float | None = None  # kg, takeoff weight for that range if not gross


REFERENCES = [
    Reference("Gweduck (gweduck.com)", 4000 * LB, 6300 * LB, "piston", 1320,
              200 * AVGAS_LB_PER_GAL * LB),
    Reference("Grumman Goose", 5425 * LB, 8000 * LB),
    # Maker figures for the current version. The often-quoted 2,900 kg is the
    # minimum design weight in the EASA data sheet, not an empty weight.
    Reference("Dornier Seastar (new)", 3800, 5100, "turboprop"),
    Reference("Sikorsky S-38", 6548 * LB, 10479 * LB),
    Reference("PBY Catalina", 20910 * LB, 35420 * LB, "piston", 2520 * MI,
              1850 * AVGAS_LB_PER_GAL * LB),
    Reference("HU-16B Albatross", 22883 * LB, 37500 * LB, "piston", 2850 * MI,
              1675 * AVGAS_LB_PER_GAL * LB),
    Reference("BV 138", 11770, 17650),
    Reference("Canadair CL-215", 12160, 19731, "piston", 2094 * KM,
              5910 * AVGAS_KG_PER_L, 12160 + 5910 * AVGAS_KG_PER_L + 1587),
    Reference("Canadair CL-415", 30000 * LB, 43850 * LB, "turboprop",
              2427 * KM, 4650),
    Reference("C-82 Packet (landplane)", 32500 * LB, 54000 * LB),
    Reference("ShinMaywa US-2", 25630, 47700, "turboprop"),
]
ALBATROSS = next(r for r in REFERENCES if r.name.startswith("HU-16"))

PLACES = {
    "St. Louis": (38.749, -90.370),
    "New Orleans": (29.993, -90.258),
    "Cozumel": (20.522, -86.926),
    "San Salvador": (13.441, -89.056),
    "Liberia CR": (10.593, -85.544),
    "Panama City": (8.973, -79.556),
    "Guayaquil": (-2.157, -79.884),
    "Floreana": (-1.275, -90.489),   # Puerto Velasco Ibarra: assumed no fuel
    "San Cristobal": (-0.910, -89.617),
}
NO_FUEL = {"Floreana"}
ROUTES = {
    "Nonstop": ["St. Louis", "Floreana", "San Cristobal"],
    "Central America": ["St. Louis", "New Orleans", "San Salvador", "Floreana",
                        "San Cristobal"],
    "Via Guayaquil": ["St. Louis", "New Orleans", "Cozumel", "Liberia CR",
                      "Panama City", "Guayaquil", "Floreana", "San Cristobal"],
}


@dataclass(frozen=True)
class Mission:
    cargo: float = 1000       # kg: placeholder 800 vehicle + 200 loading gear
    people: float = 200       # kg: two crew with personal gear
    cruise: float = 160       # knots
    headwind: float = 10      # knots
    contingency: float = 0.10  # extra share of trip distance
    alternate: float = 100    # nm to a backup landing place
    hold_hours: float = 0.75
    takeoff_burn: float = 0.01  # share of weight burned per takeoff and climb


@dataclass(frozen=True)
class Design:
    lift_drag: float
    empty_shift: float = 0    # added to the fitted empty-weight fraction
    engine: str = "turboprop"


def distance(a, b):
    """Great-circle distance in nautical miles."""
    la1, lo1, la2, lo2 = map(math.radians, (*PLACES[a], *PLACES[b]))
    h = (math.sin((la2 - la1) / 2) ** 2
         + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2)
    return 2 * 3440.065 * math.asin(math.sqrt(h))


def legs(stops):
    return [(a, b, distance(a, b)) for a, b in zip(stops, stops[1:])]


def stretches(stops):
    """Group legs into (names, miles, takeoffs) flown on one load of fuel."""
    out, names, miles, takeoffs = [], [stops[0]], 0.0, 0
    for _, b, nm in legs(stops):
        names.append(b)
        miles += nm
        takeoffs += 1
        if b not in NO_FUEL:
            out.append((names, miles, takeoffs))
            names, miles, takeoffs = [b], 0.0, 0
    if takeoffs:
        raise ValueError("route must end somewhere with fuel")
    return out


def range_constant(engine, lift_drag):
    e = ENGINES[engine]
    return BREGUET * e.prop_efficiency / e.fuel_use * lift_drag


def implied_lift_drag(ref):
    start = ref.start or ref.gross
    return ref.range_nm / (range_constant(ref.engine, 1)
                           * math.log(start / (start - ref.fuel)))


def fuel_fraction(miles, takeoffs, mission, design):
    """Fuel, including reserves, as a share of takeoff weight."""
    m = mission
    if m.headwind >= m.cruise:
        raise ValueError("headwind must be below cruise speed")
    ground = miles * (1 + m.contingency) + m.alternate
    air = ground * m.cruise / (m.cruise - m.headwind) + m.hold_hours * m.cruise
    k = range_constant(design.engine, design.lift_drag)
    return 1 - (1 - m.takeoff_burn) ** takeoffs * math.exp(-air / k)


def hardest(stops, mission, design):
    return max((fuel_fraction(nm, n, mission, design), names, nm)
               for names, nm, n in stretches(stops))


def fit_empty_fraction():
    """Fit empty fraction against log weight. Returns slope, intercept, scatter."""
    x = [math.log(r.gross) for r in REFERENCES]
    y = [r.empty / r.gross for r in REFERENCES]
    slope, intercept = linear_regression(x, y)
    return slope, intercept, stdev(b - slope * a - intercept
                                   for a, b in zip(x, y))


SLOPE, INTERCEPT, SCATTER = fit_empty_fraction()


def empty_fraction(weight, design):
    return SLOPE * math.log(weight) + INTERCEPT + design.empty_shift


def size(stops, mission, design):
    """Lightest workable takeoff weight in kg, or None if none is found."""
    ff = hardest(stops, mission, design)[0]
    fixed = mission.cargo + mission.people

    def spare(w):
        return w * (1 - empty_fraction(w, design) - ff) - fixed

    lo = fixed
    while spare(lo) < 0:
        hi = lo * 1.02
        if hi > MAX_WEIGHT_KG:
            return None
        if spare(hi) >= 0:
            for _ in range(50):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if spare(mid) >= 0 else (mid, hi)
            return hi
        lo = hi
    return lo


def albatross_cargo(stops, mission):
    """Cargo (kg) a stock HU-16B could carry; negative means it cannot go."""
    design = Design(implied_lift_drag(ALBATROSS), engine="piston")
    fuel = hardest(stops, mission, design)[0] * ALBATROSS.gross
    if fuel > ALBATROSS.fuel:
        return -1.0
    return ALBATROSS.gross - ALBATROSS.empty - mission.people - fuel


def scenarios(engine):
    ld = [implied_lift_drag(r) for r in REFERENCES if r.range_nm]
    return {"Best": Design(max(ld), -SCATTER, engine),
            "Typical": Design(median(ld), 0, engine),
            "Worst": Design(min(ld), SCATTER, engine)}


def show(weight):
    return "won't close" if weight is None else f"{weight:,.0f} kg"


def report(mission, engine):
    cases = scenarios(engine)
    print("REAL AIRCRAFT CHECK")
    print(f"{'':26}{'Takeoff kg':>11}{'Empty':>8}{'Trend':>8}{'L/D':>7}")
    for r in REFERENCES:
        ld = f"{implied_lift_drag(r):.1f}" if r.range_nm else "-"
        print(f"{r.name:26}{r.gross:11,.0f}{r.empty / r.gross:8.0%}"
              f"{empty_fraction(r.gross, Design(1)):8.0%}{ld:>7}")
    print(f"Typical miss from trend: +/-{SCATTER:.1%} of takeoff weight")

    print(f"\nMISSION: {mission.cargo:,.0f} kg cargo, {mission.people:,.0f} kg "
          f"people, {mission.headwind:g} kt headwind, {engine}")
    for name, stops in ROUTES.items():
        total = sum(nm for *_, nm in legs(stops))
        _, names, nm = hardest(stops, mission, cases["Typical"])
        print(f"\n{name}: {total:,.0f} nm total")
        print("  " + ", ".join(f"{b} {d:,.0f}" for _, b, d in legs(stops)))
        print(f"  Hardest stretch on one fuel load: {' > '.join(names)}"
              f" = {nm:,.0f} nm")
        for label, d in cases.items():
            w = size(stops, mission, d)
            ff = hardest(stops, mission, d)[0]
            note = (" (above 19,000 lb normal-category limit)"
                    if w and w > NORMAL_CATEGORY_KG else "")
            print(f"  {label:8}{show(w):>13}  fuel {ff:.0%}{note}")
        c = albatross_cargo(stops, mission)
        print("  Stock HU-16B Albatross: "
              + (f"about {c:,.0f} kg cargo" if c > 0 else "cannot do it"))

    print("\nThese weights are hopeful: a part-by-part check comes out much heavier."
          "\nSee analysis/AP-005_closure/README.md. Use this to compare routes.")
    print("\nCARGO VS TAKEOFF WEIGHT (typical case)")
    print(f"{'Cargo':>8}" + "".join(f"{n:>18}" for n in ROUTES))
    for cargo in (300, 500, 800, 1000, 1500, 2000):
        m = replace(mission, cargo=cargo)
        print(f"{cargo:8,}" + "".join(
            f"{show(size(s, m, cases['Typical'])):>18}" for s in ROUTES.values()))


def main():
    p = argparse.ArgumentParser(description="First-pass Sea Duck sizing.")
    for f in ("cargo", "people", "cruise", "headwind", "alternate"):
        p.add_argument(f"--{f}", type=float, default=getattr(Mission, f))
    p.add_argument("--engine", choices=ENGINES, default="turboprop")
    a = vars(p.parse_args())
    engine = a.pop("engine")
    if a["headwind"] >= a["cruise"]:
        p.error("--headwind must be below --cruise")
    report(Mission(**a), engine)


if __name__ == "__main__":
    main()
