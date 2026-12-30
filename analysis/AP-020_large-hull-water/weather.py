"""AP-020 part 5b: how often is sheltered Santa Cruz calm enough, if the limit depends on how long the waves are?

    python3 analysis/AP-020_large-hull-water/weather.py       about 10 s, needs internet, plain Python; writes results/weather.json

Same public wave model and same day counting as AP-014, for a 5 hour flight (650 nm at 145 knots, rounded up). Only a place and dates are sent.
Limits (est, from spray_waves.py): 0.45 m when the waves pass every 4 to 7 seconds, because that length throws this hull about; 0.8 m otherwise.
"""
import json, pathlib, sys, urllib.request
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-014_cargo-first")); import importlib.util
spec = importlib.util.spec_from_file_location("ap014_weather", HERE.parent / "AP-014_cargo-first/weather.py"); A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A); A.FLIGHT = 5
PLACES = {k: v for k, v in A.PLACES.items() if "Galapagos" in k}
if __name__ == "__main__":
    out = {}
    for n, (la, lo) in PLACES.items():
        h, t = [], []
        for y in (2023, 2024, 2025):
            with urllib.request.urlopen(f"https://marine-api.open-meteo.com/v1/marine?latitude={la}&longitude={lo}&hourly=wave_height,wave_period&start_date={y}-01-01&end_date={y}-12-31", timeout=60) as r: q = json.load(r)["hourly"]; h += q["wave_height"]; t += q["wave_period"]
        lim = [None if a is None or b is None else (.45 if 4 <= b < 7 else .8) for a, b in zip(h, t)]; share = [None if a is None or l is None else a / l for a, l in zip(h, lim)]; ok = [(a, b) for a, b in zip(h, t) if a is not None and b is not None]; ok.sort()
        out[n] = dict(hours=len(ok), median_height_m=ok[len(ok) // 2][0], median_period_s=sorted(b for _, b in ok)[len(ok) // 2], share_of_hours_with_4_to_7_s=round(sum(4 <= b < 7 for _, b in ok) / len(ok), 3),
                      limit_depends_on_period=A.study(round(lo / 15), share, 1.0, .25), plain_1_0_m=A.study(round(lo / 15), h, 1.0, .2), plain_0_45_m=A.study(round(lo / 15), h, .45, .1))
        print(n, json.dumps(out[n]))
    (HERE / "results/weather.json").write_text(json.dumps(dict(status="wave model, not measurements", source="Open-Meteo marine model, hourly 2023-2025, CC BY 4.0", places=out), indent=1) + "\n")
