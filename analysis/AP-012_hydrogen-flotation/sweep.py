"""AP-012, second part: is it the hydrogen that helps, or only the shape? Sponsons of several sizes on the kerosene aircraft.

    python analysis/AP-012_hydrogen-flotation/sweep.py      40 s, writes results/sweep.json
"""
import json, math, multiprocessing
import compare as A
H, K = A.H, A.K; big = dict(A.SP)
SIZES = ((1.25, 1.30, .30), (1.25, 1.30, .45), (1.25, 1.30, .60), (1.0, 1.0, .45), (.80, .80, .45), (.80, .80, .60), (.60, .70, .45))


def one(size):
    wide, high, zb = size; A.SP.update(big, wide=wide, high=high); D, f = A.build(); w, drag = f["sponson_weight_both_kg"], f["sponson_drag_m2"]; base = A.loadings(D["Kerosene only"])[0]["AP-001"]
    add = [(w, 8.0, 0, zb + high / 2), (-A.FLOATS, 7.95, 0, 1.6), (-44, 8.5, 0, .8)]; net = sum(a[0] for a in add); B = A.body(zb, False)
    (kg, c), (e, ce) = (A.cg([(m, base[k][1][0], 0, base[k][1][2]), *add]) for m, k in ((8618 - net, "full"), (6200, "empty"))); arm = lambda m, g, a: H.settle(B, B.V, m, g, a)[0]
    return dict(wide_m=wide, high_m=high, bottom_above_keel_m=zb, each_m3=round(B.volume("sponson R"), 2), sponsons_both_kg=w, net_weight_kg=round(net), drag_added_m2=drag, range_with_1000_kg_nm=round(K.longest_trip({**A.P, "takeoff_kg": 8618}, A.F0 + drag, A.SPAN, 6200 + net, 1000) or 0),
                stiffness_full_m=round(arm(kg, c, 2.) / math.sin(math.radians(2)), 2), stiffness_empty_m=round(arm(e, ce, 2.) / math.sin(math.radians(2)), 2), lean_25_kt_wind_deg=A.lean(B, {}, kg, c, A.wind(kg, c)), lean_25_kt_wind_empty_deg=A.lean(B, {}, e, ce, A.wind(e, ce)),
                righting_at_10_deg_kNm=round(arm(kg, c, 10.) * kg * H.G / 1000, 1), two_middle_cells_lost_deg=A.lean(B, {"sponson R2": 0, "sponson R3": 0}, kg, c))


if __name__ == "__main__":
    with multiprocessing.Pool(3) as pool: rows = pool.map(one, SIZES, chunksize=1)
    for r in rows: print(json.dumps(r))
    (A.HERE / "results/sweep.json").write_text(json.dumps(dict(status="estimate, not approved for any use", rows=rows), indent=1, default=float) + "\n")
