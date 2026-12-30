"""V-23: compare the sealed prediction with the measurements, typed in after sealing.
    python3 validation/V-23_hydrogen-spill/score.py"""
import hashlib, json, math, pathlib, statistics as st
H = pathlib.Path(__file__).resolve().parent; P = json.loads((H / "prediction.json").read_text())
for line in (H / "prediction.sha256").read_text().splitlines():
    s, f = line.split(); assert hashlib.sha256((H / f).read_bytes()).hexdigest() == s, f + " changed after sealing"
# Highest hydrogen reading (% by volume) in the 30, 50 and 100 m rows, before any ignition. FFI 20/03101 sections 2.3.1 to 2.3.7 and appendix A. None = no sensors in the wind there
ROWS = {"1": (1.8, .6, .5), "2": (4.2, None, None), "3": (6.3, 3.3, 1.4), "4": (17.2, 6.5, 1.1), "5": (7.7, 2.3, None), "6": (21.0, 1.8, None), "7": (2.7, None, None)}


def distance(row):
    """Farthest point with 4%: straight line in log-log between rows. A string means only a limit is known."""
    pts = [(x, c) for x, c in zip((30, 50, 100), row) if c is not None]
    if pts[0][1] < 4: return "under 30"
    for (a, ca), (b, cb) in zip(pts, pts[1:]):
        if ca >= 4 > cb: return a * (b / a) ** (math.log(ca / 4) / math.log(ca / cb))
    return pts[-1][0] * (pts[-1][1] / 4) ** (1 / 1.3)                     # test 2 only: one row, so carried on with the fall-off of test 3


res, ratios = {}, []
for n, row in ROWS.items():
    p = P["ffi"][n]; d = distance(row); q = p["flammable_gusts_reach_m"]; ok = q <= 45 if isinstance(d, str) else .5 <= q / d <= 2
    res[n] = dict(predicted_m=q, measured_m=d if isinstance(d, str) else round(d, 1), ratio=None if isinstance(d, str) else round(q / d, 2), passed=ok, fire_test=n in "56")
    ratios += [(n, x, p["gust_share_pct"][str(x)], c, p["gust_share_pct"][str(x)] / c) for x, c in zip((30, 50, 100), row) if c]
main = [r["passed"] for r in res.values() if not r["fire_test"]]; lr = [abs(math.log(r[4])) for r in ratios]; gm = math.exp(st.mean(math.log(r[3]) for r in ratios))
z = P["ri5707_3_litres"]; w = P["juelich_water"]
out = dict(distance_test=dict(rows=res, passed=f"{sum(main)} of {len(main)}", met=sum(main) >= 4),
           mark_was_loose="A constant guess of 42 m for every test would also have passed all five.",
           gas_share_check=dict(readings=len(ratios), typical_factor=round(math.exp(st.mean(lr)), 2), worst_factor=round(math.exp(max(lr)), 2), within_factor_2=sum(x <= math.log(2) for x in lr), typical_factor_of_a_constant_guess=round(math.exp(st.mean(abs(math.log(gm / r[3])) for r in ratios)), 2), rows=[dict(test=r[0], at_m=r[1], predicted=r[2], measured=r[3]) for r in ratios]),
           duration_test=dict(predicted_s=z["flammable_for_s"], measured="22% hydrogen near the ground at 6 s, and the graph ends at about 6.5 s. The report never says when the cloud became safe.", met=False),
           not_counted=dict(top_of_3_litre_cloud_m=dict(predicted=z["flammable_top_m"], measured="at least 4.1; the highest sensor hung at about 4.0 m"), pool_radius_on_water_m=dict(predicted=w["largest_radius_m"], measured=[.4, .6]), nasa_boil_off_s=dict(predicted=P["nasa_test_6"]["boil_off_s"], measured=43)),
           passed=False, why="The sealed mark needs both tests. The distance test was met. The duration test could not be, because the chosen report does not give the end of the cloud.")
(H / "result.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
