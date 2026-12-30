"""AP-014: is checking the waves before takeoff enough? Counts days, not hours.

    python3 analysis/AP-014_cargo-first/weather.py        about 20 s, needs internet, plain Python; writes results/weather.json

Significant wave height, hourly, 2023 to 2025, from the public Open-Meteo marine model (a model, not buoys; grid about 5 to 9 km).
Only a place and dates are sent. Daylight is taken as 7 to 17 local solar time. A flight of 300 nm at 120 kt over the ground takes 2.5 h.
The check at takeoff is the modelled wave height at that moment, so it stands for a live buoy reading at the landing place, not a forecast.
"""
import concurrent.futures as cf, json, pathlib, urllib.request
HERE = pathlib.Path(__file__).resolve().parent
PLACES = {"Bahamas bank": (24.5, -77.0), "Santa Cruz, Galapagos, sheltered north side": (-.45, -90.3), "Santa Cruz-Floreana channel, Galapagos": (-1.0, -90.4), "San Cristobal-Santa Cruz channel, Galapagos": (-.8, -89.9), "Cocos Island, north side": (5.6, -87.05), "The Minch, Scotland": (58.1, -6.0)}
FLIGHT, STAY = 3, 2                       # hours in the air, rounded up; hours needed on the water to unload and leave


def get(item):
    n, (la, lo) = item; h = []
    for y in (2023, 2024, 2025):
        u = f"https://marine-api.open-meteo.com/v1/marine?latitude={la}&longitude={lo}&hourly=wave_height&start_date={y}-01-01&end_date={y}-12-31"
        with urllib.request.urlopen(u, timeout=60) as r: h += json.load(r)["hourly"]["wave_height"]
    return n, round(lo / 15), h


def study(shift, h, limit, margin):
    """Leave only in daylight, when the reading at the landing place is under limit - margin. Then look at what really happens."""
    ok = lambda i: h[i] is not None and h[i] <= limit; go_days = days = goes = bad_land = bad_leave = 0; wait = longest = 0
    for d in range(1, len(h) // 24 - 1):
        hours = [d * 24 + t - shift for t in range(7, 17 - FLIGHT - STAY + 1)]; hours = [i for i in hours if 0 <= i < len(h) - 8 and h[i] is not None]
        if not hours: continue
        days += 1; g = [i for i in hours if h[i] <= limit - margin]; good = [i for i in g if all(ok(i + FLIGHT + k) for k in range(STAY + 1))]
        go_days += bool(good); wait = 0 if good else wait + 1; longest = max(longest, wait); goes += len(g); bad_land += sum(not ok(i + FLIGHT) for i in g); bad_leave += sum(ok(i + FLIGHT) and not all(ok(i + FLIGHT + k) for k in range(STAY + 1)) for i in g)
    return dict(days=days, usable_days_pct=round(100 * go_days / days, 1), longest_wait_days=longest, too_rough_on_arrival_pct=round(100 * bad_land / goes, 2) if goes else None, too_rough_before_leaving_pct=round(100 * bad_leave / goes, 2) if goes else None)


if __name__ == "__main__":
    with cf.ThreadPoolExecutor(3) as ex: data = list(ex.map(get, PLACES.items()))
    R = dict(status="wave model, not measurements", source="Open-Meteo marine model, hourly 2023-2025", places={})
    for n, s, h in data:
        R["places"][n] = dict(place=PLACES[n], hours=len(h), missing=sum(v is None for v in h), **{f"limit {l} m, leave below {l - m:.1f} m": study(s, h, l, m) for l in (.6, 1.0, 1.5) for m in (0, .2)})
        print(n); [print("   ", k, v) for k, v in R["places"][n].items() if k.startswith("limit")]
    (HERE / "results/weather.json").write_text(json.dumps(R, indent=1) + "\n")
