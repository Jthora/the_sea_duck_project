"""Version 2 on seven more aircraft. NOT blind: the published weights were seen first, and body sizes,
engine weights, propellers and fuel are estimates from general knowledge. Inputs were set once and not adjusted.
Weights, spans, areas and lengths: data/comparable-aircraft.csv."""
import csv
from weights_v1 import ROOT, calibrate
from weights_v2 import predict
from weights_v1 import predict as v1
K = "body_width_m body_depth_m taper thickness braced max_kt fuel_capacity_kg engine_dry_kg blades prop_m crew seats cabin_length_m hull freight_body".split()
EST = {("Cessna SkyCourier", "408 Freighter"): (2.2, 2.2, .7, .15, 1, 210, 2189, 221, 4, 2.8, 2, 0, 7.1, 0, 1),
       ("CASA C-212", "Series 300"): (2.3, 2.3, .6, .15, 0, 200, 1600, 175, 4, 2.79, 2, 0, 6.1, 0, 1),
       ("Short Skyvan", "SC.7 Series 3"): (2.2, 2.2, 1, .15, 1, 175, 1060, 152, 3, 2.59, 2, 0, 5.7, 0, 1),
       ("Grumman G-21 Goose", "JRF-5"): (1.52, 1.9, .5, .15, 0, 175, 600, 290, 2, 2.59, 2, 6, 3.5, 1, 0),
       ("Grumman G-73 Mallard", "G-73 piston"): (1.83, 2.1, .5, .18, 0, 187, 1036, 422, 3, 2.74, 2, 10, 5, 1, 0),
       ("Grumman HU-16 Albatross", "HU-16B long wing"): (2.41, 2.7, .5, .16, 0, 205, 4558, 666, 3, 3.35, 5, 10, 8, 1, 0),
       ("Canadair CL-215", "CL-215-1A10"): (2.5, 2.9, 1, .17, 0, 165, 4255, 1084, 3, 4.34, 2, 0, 9.4, 1, 0)}
f, _ = calibrate(); out = {}
if __name__ == "__main__": print(f"{'':38}{'predicted':>10}{'published':>10}{'share':>8}{'miss v2':>9}{'miss v1':>9}")
for r in csv.DictReader(open(ROOT / "data/comparable-aircraft.csv")):
    k = (r["aircraft"], r["variant"])
    if k in EST:
        a = dict(zip(K, EST[k])); W = float(r["mtow_land_kg"])
        a.update(mtow_kg=W, span_m=float(r["span_m"]), wing_area_m2=float(r["wing_area_m2"]), body_length_m=float(r["length_m"]), engine_kw=float(r["power_per_engine_kw"]),
                 cruise_kt_eas=.85 * a["max_kt"], cabin_psi=0, nacelle_m=1.0, retracting_floats=False, gear_in_nacelle=False)
        e = float(r["empty_weight_kg"]); p = sum(predict(a, f).values()); out[k[0]] = 100 * (p - e) / W
        if __name__ == "__main__": print(f"{k[0] + ', ' + k[1]:38}{p:10.0f}{e:10.0f}{e / W:8.0%}{out[k[0]]:+9.1f}{100 * (sum(v1(a, f).values()) - e) / W:+9.1f}")
if __name__ == "__main__":
    h = [out[n] for n in out if n[:3] in ("Gru", "Can")]; l = [v for n, v in out.items() if n[:3] not in ("Gru", "Can")]
    print(f"average, four amphibians {sum(h) / 4:+.1f}; three freighters {sum(l) / 3:+.1f} points")
