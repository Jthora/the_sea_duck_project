"""AP-014: the wing, engine and cruise speed that carry the most cargo.

    source tools/setup/activate.sh
    python analysis/AP-014_cargo-first/wing.py            about 1 minute, writes results/wing.json

Tries every mix of engine, wing area, span, struts and cruise speed on the slim aircraft. AP-010's weights and drag see each change: a smaller
wing lands faster, so the hull bottom gets heavier. Every choice must climb at 2.0% on one engine at 30 C at full weight, keep 25% spare
thrust to liftoff, and stall at 65 knots or less with landing flap. Screening only.
"""
import itertools, json, math, multiprocessing, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "AP-013_card-gains"), str(HERE.parent / "AP-010_light-airframe")]
import gains as A
M, K, P0 = A.M, A.K, dict(A.P); TOP = 8618
ENGINES = {"PT6A-60A": (783, 783, .95), "PT6A-65B": (875, 875, 1.0)}      # takeoff kW, continuous kW, share left at 30 C (EASA IM.E.078; the 5% is est)
W0 = sum(M.weights(P0, K.set_shape(P0)).values()); D0 = M.drag_area(P0, P0["span_m"])


def shape(engine, area, span, braced):
    p = M.params("PROVEN", nose_cut_m=1.10, engine=engine, wing_area_m2=area, span_m=span, braced=braced); b = K.set_shape(p); g = M.weights(p, b); return p, 1.05 * (sum(g.values()) - W0), M.drag_area(p, b) - D0, g


def water(o):
    """Least spare thrust to liftoff, or -99 where the towing-tank data do not reach, which counts as a fail."""
    try: return A.water(o)[1]
    except KeyError: return -99


def one(c):
    engine, area, span, braced = c; pw, size, hot = ENGINES[engine]; p, dkg, dd, g = shape(*c); A.P.clear(); A.P.update(p); o = {**A.BASE, "kg": dkg, "drag": dd, "span": span, "power": pw, "size": size, "hot": hot}; rows = []
    climb = A.air(o, TOP, True); spare = water(o); v = A.stall(o); lim = TOP if climb >= 2 else A.hot_weight(o)
    for kt in (110, 120, 130, 140, 150):
        A.P["cruise_kt"] = kt; q = .5 * .905 * (kt * .5144) ** 2; cl = TOP * 9.81 / (q * area)
        if cl > 1.0: continue                                            # est: keeps well clear of the stall in cruise
        rows.append(dict(engine=engine, wing_area_m2=area, span_m=span, struts=braced, cruise_kt=kt, empty_kg=round(6200 + dkg), drag_m2=round(2.6 + dd, 2), climb_hot_pct=round(climb, 2), spare_thrust_pct=round(float(spare)), stall_kt=round(v, 1), hot_limit_kg=round(lim), cargo_300_nm=round(A.cargo(o, 300)), cargo_300_nm_hot=round(A.cargo(o, 300, lim)), cargo_600_nm=round(A.cargo(o, 600)), range_1000_kg_nm=round(A.trip(o, 1000)), wing_kg=round(g["wing"]), hull_kg=round(g["body"])))
    return rows


if __name__ == "__main__":
    grid = list(itertools.product(ENGINES, (45., 50., 55., 61., 67.), (21., 23., 25., 27., 29., 31.), (True, False)))
    with multiprocessing.Pool(3) as pool: rows = [r for q in pool.map(one, grid, chunksize=4) for r in q]
    ok = lambda r: r["climb_hot_pct"] >= 2 and r["spare_thrust_pct"] >= 25 and r["stall_kt"] <= 65; good = sorted((r for r in rows if ok(r)), key=lambda r: -r["cargo_300_nm"]); now = {e: next(r for r in rows if (r["engine"], r["wing_area_m2"], r["span_m"], r["struts"], r["cruise_kt"]) == (e, 61., 25., True, 130)) for e in ENGINES}
    R = dict(status="estimate, not approved for any use", tried=len(rows), passed=len(good), now=now, best=good[:6], best_for_each_engine={e: next((r for r in good if r["engine"] == e), None) for e in ENGINES}, best_600_nm=max(good, key=lambda r: r["cargo_600_nm"]), best_without_struts=next((r for r in good if not r["struts"]), None))
    (HERE / "results/wing.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); print(len(rows), len(good)); [print(k, json.dumps(R[k])) for k in ("now", "best_for_each_engine", "best_600_nm", "best_without_struts")]; [print(json.dumps(r)) for r in good[:6]]
