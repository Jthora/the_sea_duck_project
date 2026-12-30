"""AP-020 parts 4 and 5: spray, rear-hull length, propeller clearance and waves, from published NACA tests.

    source tools/setup/activate.sh && python analysis/AP-020_large-hull-water/spray_waves.py     3 seconds; writes results/spray_waves.json
"""
from common import *
import numpy as np, sizing as Z
FT = .3048; KS = PUB["parkinson"]["k"]; GRADES = list(KS.items())


def grade(k):
    """Parkinson's lines are averages for boats of each kind, so a hull usually falls between two of them."""
    for n, v in GRADES:
        if abs(k / v - 1) < .04: return n
    lo = [n for n, v in GRADES if v < k]; hi = [n for n, v in GRADES if v > k]; return f"between {lo[-1]} and {hi[0]}" if lo and hi else "better than very light" if hi else "worse than excessive"


def spray_k(kg, beam, fore): c = kg / (SEA * beam ** 3); return c, c / (fore / beam) ** 2


def crest(kg, B, px, area):
    """Top of the main spray sheet where it passes px metres ahead of the step: speed, distance out, height above the keel (NACA ARR 5A02, hull 6.19 beams long)."""
    q = PUB["spray_crest_L_over_b_6.19"]; best = None
    for u in np.linspace(1.5, 12, 211):
        c = kg / (SEA * B ** 3)
        for _ in range(8): v = math.sqrt(u * c ** (1 / 3) * G * B); c = max(.05, (kg - .5 * 1.225 * v * v * area * 1.4 / G) / (SEA * B ** 3))
        x, y, z = (float(np.interp(u, q["u"], q[a])) for a in "xyz"); x, y, z = x * B * c ** (1 / 3), y * B * c ** (1 / 3), z * B * c
        if best is None or abs(x - px) < best[0]: best = (abs(x - px), v / KT, y, z)
    return best[1:]


def crest_at_propeller(kg, d, h, b):
    """That sheet against the propeller circle."""
    B = h["beam"]; px, py, pz, R = h["step"] - K.C.PROP_X * b, K.C.BOOM_Y * b, K.C.ENGINE_Z * b, d["prop_m"] / 2; kt, y, z = crest(kg, B, px, d["area_m2"])
    tip = pz - R; inside = abs(y - py) < R; edge = pz - math.sqrt(R * R - (y - py) ** 2) if inside else None
    return dict(speed_kt=kt, sheet_top_out_from_centre_m=y, sheet_top_above_keel_m=z, lowest_blade_tip_above_keel_m=tip, propeller_centre_out_m=py, propeller_edge_there_m=edge, gap_m=(edge if edge is not None else tip) - z, gap_to_tip_m=tip - z)


def main():
    out = dict(limits=KS, boats={}, ours=[]); 
    for n, q in PUB["boats"].items(): c, k = spray_k(q["lb"] * LB, q["beam_ft"] * FT, q["fore_ft"] * FT); out["boats"][n] = dict(load_coefficient=c, fore_over_beam=q["fore_ft"] / q["beam_ft"], k=k, grade=grade(k)); print(n, {a: round(v, 4) if isinstance(v, float) else v for a, v in out["boats"][n].items()})
    a = PUB["albatross_propeller"]; tip = a["clearance_above_keel_in"] * .0254; out["albatross_same_sum"] = []
    for w in (22600, 26000):
        for px in (2.6, 3.6): kt, y, z = crest(w * LB, 7.917 * FT, px, 822 * FT * FT); r = dict(lb=w, propeller_ahead_of_step_m_est=px, speed_kt=kt, sheet_top_m=z, tip_m=tip, gap_to_tip_m=tip - z); out["albatross_same_sum"].append(r); print("Albatross", {k: round(v, 2) for k, v in r.items()})
    for size in (13600, 13900, 15100, 17000):
        d = X.design(**package(water=size / 17000)); p, b, lam = X.shape(d); h = hull(lam)
        for kg in sorted({size, 13600, 15100, 17000}):
            if kg < size: continue
            c, k = spray_k(kg, h["beam"], h["fore"]); s = crest_at_propeller(kg, d, h, b); r = dict(hull_sized_for_kg=size, water_kg=kg, beam_m=h["beam"], fore_m=h["fore"], aft_m=h["aft"], fore_over_beam=h["fore"] / h["beam"], aft_over_beam=h["aft"] / h["beam"], load_coefficient=c, k=k, grade=grade(k), rear_hull_ratio=c / (h["aft"] / h["beam"]), rear_hull_ratio_by_area=c / (h["aft"] / h["beam"]) * (2 / 3) / .924, width_for_satisfactory_m=h["beam"] * max(1, k / KS["satisfactory"]), nose_longer_for_satisfactory_m=h["fore"] * (max(1, k / KS["satisfactory"]) ** .5 - 1), rear_longer_for_usual_m=h["beam"] * c / .30 - h["aft"], propeller=s)
            out["ours"].append(r); print(size, kg, {q: round(v, 3) if isinstance(v, float) else v for q, v in r.items() if q not in ("propeller", "hull_sized_for_kg", "water_kg")}, {q: None if v is None else round(v, 2) for q, v in s.items()})
    # rear_hull_ratio_by_area: our rear hull fills 92.4% of its length times width (from the stations); a pointed one about two thirds (est), so ours carries as much as a longer pointed one.
    # Waves. Froude scaling: the same hull shape, larger by the cube root of weight, feels the same g in waves larger by the same ratio.
    w = PUB["albatross_waves"]; out["waves"] = []; S = 17000 / 165
    for kg in (13900, 15100):
        n = Z.water_n(kg, Z.stall_kt(kg, S, 2.2), 20.1); up = (kg / (w["weight_lb"] * LB)) ** (1 / 3)
        for hname, ft in (("0.76 m (2.5 ft)", 2.5), ("1.42 m (4.7 ft)", 4.7)):
            for lm, lo, mid, hi in w["landings"][hname]:
                L = lm * w["scale"] * FT * up; r = dict(landing_kg=kg, rule_step_g=n, wave_height_m=ft * FT * up, wave_length_m=L, period_s=math.sqrt(2 * math.pi * L / G), low_g=lo, middle_g=mid, high_g=hi, middle_within_rule=mid <= n, highest_within_rule=hi <= n, highest_within_ultimate=hi <= 1.5 * n); out["waves"].append(r); print({a: round(v, 2) if isinstance(v, float) else v for a, v in r.items()})
    save("spray_waves.json", out)


if __name__ == "__main__": main()
