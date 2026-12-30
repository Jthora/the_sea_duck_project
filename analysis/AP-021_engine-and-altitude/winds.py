"""AP-021: winds and temperatures over San Cristobal from NOAA balloon records, and the oxygen two pilots need.

    curl -L -o ECM00084008-data.txt.zip https://www.ncei.noaa.gov/data/integrated-global-radiosonde-archive/access/data-por/ECM00084008-data.txt.zip
    unzip ECM00084008-data.txt.zip
    python3 analysis/AP-021_engine-and-altitude/winds.py ECM00084008-data.txt       a few seconds, plain Python; writes results/winds.json
"""
import json, math, pathlib, sys
COURSE = 98                                                       # degrees true, San Cristobal to Guayaquil, rounded
def main(path):
    wind = {p: [] for p in (70000, 50000, 40000)}; temp = {p: [] for p in wind}; years = set()
    for l in open(path):
        if l[0] == "#": year = int(l[13:17]); continue
        p = int(l[9:15])
        if p in wind and l[0] == "1":
            t, d, s = int(l[22:27]), int(l[40:45]), int(l[46:51])
            if t > -8000: temp[p].append(t / 10)
            if d >= 0 and s >= 0: wind[p].append(s / 10 / .51444 * math.cos(math.radians(d - COURSE))); years.add(year)
    out = {"years": [min(years), max(years)], "unit": "knots against the flight home (minus = helping)"}
    for p, w in wind.items():
        w.sort(); q = lambda f: round(w[int(f * (len(w) - 1))], 1); h = 44330.8 * (1 - (p / 101325) ** .190263); t = sum(temp[p]) / len(temp[p])
        out[f"{p // 100} hPa"] = dict(standard_height_m=round(h), balloons=len(w), mean=round(sum(w) / len(w), 1), median=q(.5), one_day_in_ten_below=q(.1), one_day_in_ten_above=q(.9), temperature_c=round(t, 1), hotter_than_standard_c=round(t - 15 + .0065 * h, 1))
    out["oxygen"] = {f"{h} m": oxygen(h) for h in (4500, 5400, 6000)}; r = pathlib.Path(__file__).resolve().parent / "results/winds.json"; r.write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
def oxygen(h, hours=9, crew=2):
    """14 CFR 25.1443(a), steady-flow masks: 149 mm Hg of oxygen in the windpipe at 15 litres a minute of body-warm, damp breath."""
    b = 760 * (1 - .0065 * h / 288.15) ** 5.25588; need = 149 / (b - 47); add = (need - .2095) / (1 - .2095); flow = 15 * add * (b - 47) / 760 * 273.15 / 310.15; litres = flow * 60 * hours * crew; return dict(litres_per_minute_each=round(flow, 2), litres_total=round(litres), gas_kg=round(litres * 1.429 / 1000, 1))
if __name__ == "__main__": main(sys.argv[1])
