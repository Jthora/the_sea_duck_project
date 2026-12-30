"""AP-033: where does the hydrogen go after a survivable crash?   python analysis/AP-033_crash-cloud/crash.py   about 1 minute
Uses the spill model tested in V-23. Everything marked est is our estimate. Writes results/crash.json and results/openings.png."""
import json, math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "validation/V-23_hydrogen-spill"), str(ROOT / "analysis/AP-026_breakthrough-sea-duck")]
from spill import *
import tank as TK
AIR = Air(300., .8); RHO_H = P * MH / (R * 300)                          # 27 degC and 80% humidity, est for both coasts; kg of hydrogen in 1 m3 at air temperature
CLS = {1: ("B", "F"), 5: ("D",), 12: ("D",)}                             # weather classes: light wind can be sunny (B) or a clear night (F)
LFL, HOT = .04, .15                                                      # burns at all; burns fast enough to do damage (est)
HOLD, DOOR = 36.1, 1.5                                                   # m3 from AP-019 flooding.json; m2 of one open side door, est


def cloud(e, wind_, secs, kg=None, col=8, **kw):
    """Range over weather classes and over two pictures: a steady cloud that keeps low, and one round cloud that lifts off. col 8 = near the ground, 4 = at any height."""
    far, hot, tops, stay, burn, fast = [], [], [], [], [], []
    for c in CLS[wind_]:
        r = plume(e, AIR, wind_, c, .02, x_end=3000., floor=.02, **kw); g = reach(r, .02, col); far.append(g); hot.append(reach(r, HOT, col)); near = r[r[:, 0] <= max(g, 1)]
        stay.append(secs + float(np.sum(np.diff(near[:, 0]) / np.maximum(near[1:, 7], .05)))); tops.append(max([x[1] + x[2] for x in r if x[4] >= LFL] or [0]))
        kgs = [(r[k, 3], e / max(r[k, 7], .05) * (r[k + 1, 0] - r[k, 0])) for k in range(len(r) - 1)]; burn.append(sum(m for x, m in kgs if LFL <= x <= .75)); fast.append(sum(m for x, m in kgs if HOT <= x <= .6))
        if kg:
            f = puff(kg, AIR, wind_, c, .02, dilution=2., liquid=False); low = f[(f[:, 5] >= .02) & (f[:, 2] <= f[:, 3])]; far.append(float((low[:, 1] + low[:, 3]).max())); tops.append(float(max(x[2] + x[3] for x in f if x[5] >= LFL)))
    lim = kg or 1e9; two = lambda v: [round(min(v)), round(max(v))]
    return dict(gusts_reach_m=two(far), above_15pct_m=two(hot), top_m=two(tops), flammable_for_s=two(stay), burnable_kg=round(min(max(burn), lim), 1), fast_burning_kg=round(min(max(fast), lim), 1))


def torn(kg, ground, wind_, spill_s=10.):                                # est: a torn tank empties in about 10 s, range 3 to 60
    p = pool(kg, spill_s, ground, dt=.05); boil = float(p[-1, 0]); return dict(hydrogen_kg=kg, surface=ground, spill_s=spill_s, wind_ms=wind_, pool_radius_m=round(float(p[:, 1].max()), 1), boil_off_s=round(boil), **cloud(kg / boil, wind_, boil, kg))


def pipe(mm, wind_, dp=1e5, kg=821):
    a = math.pi / 4 * (mm / 1e3) ** 2; full = .61 * a * math.sqrt(2 * 67 * dp); e = .7 * full     # est: 1 bar push; 0.7 because some of the liquid flashes to gas, range 0.3 to 1
    return dict(pipe_mm=mm, wind_ms=wind_, kg_s=round(e, 2), minutes_to_empty=round(kg / e / 60, 1), spilled_if_shut_in_2_s_kg=round(e * 2 + a * 8 * 67, 1), **cloud(e, wind_, 2., col=4, height=4.5, thrust=e * e / (67 * a)))


def zone(v, leak, area, h, u, fan=0., secs=600., dcp=.3):
    """One well-mixed space with a low and a high opening of `area` m2 each, h m apart. leak in kg/s. Returns the settled share, seconds above 4% and 15% after the leak stops, and kg held."""
    q = leak / RHO_H; x = t = 0.; dt = min(.05, v / max(q, .01) / 20)
    def flow(x): return math.sqrt((.6 * area / 2 ** .5) ** 2 * (2 * G * h * .93 * x + dcp * u * u) + fan ** 2)
    while t < secs: x += dt * (q * (1 - x) - flow(x) * x) / v; t += dt
    peak, t4, t15, s = x, 0., 0., 0.
    while x > LFL and s < 7200: x += dt * -flow(x) * x / v; s += dt; t15 = s if x > HOT else t15; t4 = s
    return dict(share_pct=round(100 * peak, 2), held_kg=round(peak * v * RHO_H, 3), above_4_s=round(t4), above_15_s=round(t15))


def hold(outside, secs, u, through):
    """The hold breathes a cloud in. through: air blows in at one end and out at the other; otherwise one open door only."""
    q = (.6 * DOOR / 2 ** .5 * u * .3 ** .5) if through else .025 * DOOR * u + .02          # est: usual one-sided ventilation rule
    x = outside * (1 - math.exp(-q * secs / HOLD)); left = lambda lim: round(HOLD / q * math.log(x / lim)) if x > lim else 0
    return dict(cloud_outside_pct=round(100 * outside), cloud_lasts_s=round(secs), wind_ms=u, openings="both ends" if through else "one door", inside_pct=round(100 * x, 1), kg=round(x * HOLD * RHO_H, 2), still_above_4_s=left(LFL), still_above_15_s=left(HOT))


def panel_area(v, p_kpa=10., wrinkle=2.):
    """Vent area in m2 that keeps a 30% hydrogen flame below p_kpa: gas made by the flame equals gas leaving. Flame speed 2.3 m/s, expansion 6.9, flame as large as the room walls (est)."""
    return 4.84 * v ** (2 / 3) * 2.3 * wrinkle * 5.9 / (.6 * math.sqrt(2 * p_kpa * 1e3 / .85))


def room_pressure(v, a, wrinkle): return .5 * .85 * (4.84 * v ** (2 / 3) * 2.3 * wrinkle * 5.9 / (.6 * a)) ** 2 / 1e3


def radiation(mw, share, kw=5.): return math.sqrt(mw * 1e3 * share / (4 * math.pi * kw))


if __name__ == "__main__":
    out = {"status": "estimate, not approved for any use"}; g = TK.tank(821, 1.8); L, D = g["pod_length_m"], g["pod_diameter_m"]; tank_v = math.pi * (.9 + .08) ** 2 * g["straight_m"] + 4 / 3 * math.pi * .98 ** 3
    free = .72 * math.pi / 4 * D * D * L - tank_v; out["pod"] = dict(length_m=L, diameter_m=D, free_space_m3=round(free, 1))
    out["torn_open"] = [torn(k, s, u) for k in (821, 400) for s in ("concrete", "water") for u in (1, 5, 12)]
    out["torn_open_slow_60_s"] = [torn(821, "concrete", u, 60.) for u in (1, 5, 12)]
    out["pipe"] = [pipe(d, u) for d in (25, 50) for u in (1, 5, 12)]
    V = max(free, 2.)
    out["pod_fairing"] = [dict(leak_g_s=l, opening_each_m2=a, wind_ms=u, **zone(V, l / 1e3, a, 1.8, u)) for a in (.002, .02, .1) for l in (.1, 1, 10) for u in (0, 1, 5, 12)]
    out["nacelle_3_m3"] = [dict(leak_g_s=l, opening_each_m2=a, wind_ms=u, **zone(3., l / 1e3, a, 1.0, u)) for a in (.002, .02, .1) for l in (.1, 1, 10) for u in (0, 1, 5, 12)]
    out["opening_for_1_g_s_below_1pct_in_still_air_m2"] = round(next(a for a in np.arange(.01, 5, .01) if zone(V, .001, a, 1.8, 0)["share_pct"] <= 1.), 2)
    out["fan_for_1_g_s_below_1pct_m3_s"] = round(.001 / RHO_H * 99, 2)
    out["gap_under_pod"] = [dict(gap_m=h, wind_ms=u, clears_in_s=round(3 * 2.9 / (.5 * u), 1), kg_if_30pct=round(D * 2.9 * h * .3 * RHO_H, 2), **{f"share_pct_at_{l:g}_kg_s": round(100 * l / RHO_H / (l / RHO_H + .5 * u * h * L), 1) for l in (.001, .01, .77)}) for h in (.35, 1.) for u in (1, 5, 12)]      # est: three air changes over 2.9 m of wing chord, half the wind speed in the gap
    out["hold"] = [hold(.52, t, u, th) for t in (20, 60) for u in (1, 5, 12) for th in (False, True)]      # 52%: the share NASA measured near the ground out to 10 m, V-23
    out["blow_out"] = dict(pod_area_m2_for_10_kPa=[round(panel_area(V, 10, w), 1) for w in (1, 2, 4)], hold_area_m2_for_10_kPa=[round(panel_area(HOLD, 10, w), 1) for w in (1, 2, 4)], ffi_box_24m3_with_3_7_m2_kPa=[round(room_pressure(24, 3.68, w)) for w in (1, 2, 3, 4)], ffi_measured="above 200 kPa in test 14")
    boil = out["torn_open"][1]["boil_off_s"]; hy = 821 * 120 / boil; k = {}
    for depth in (.003, .01, .03): a = 3844 / 800 / depth; mw = a * .039 * 43; k[f"{depth * 1000:.0f} mm deep"] = dict(area_m2=round(a), burns_s=round(depth * 800 / .039), megawatts=round(mw), five_kw_m2_at_m=[round(radiation(mw, s)) for s in (.1, .3)])
    out["fire"] = dict(hydrogen=dict(energy_gj=round(821 * .12), burns_about_s=boil, megawatts=round(hy), five_kw_m2_at_m=[round(radiation(hy, s)) for s in (.05, .15)]), kerosene_3844_kg=dict(energy_gj=round(3844 * .043), by_depth=k))
    (HERE / "results/crash.json").write_text(json.dumps(out, indent=1) + "\n")
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7.6, 4.4), dpi=130); A = np.geomspace(.002, 1, 28)
    for l, c in ((.1, "#7fb2d9"), (1, "#2f78b7"), (10, "#12395e")): y = [zone(V, l / 1e3, a, 1.8, 0)["share_pct"] for a in A]; ax.plot(A, y, color=c, lw=2.4); ax.text(1.08, y[-1], f"{l:g} g/s leak", color=c, va="center", fontsize=10)
    for y, t in ((4, "burns above 4%"), (15, "damaging blast above about 15%")): ax.axhline(y, color="#b5522b", lw=1.1, ls="--"); ax.text(.0021, y * 1.07, t, color="#b5522b", fontsize=9)
    ax.set(xscale="log", yscale="log", xlim=(.002, 1), ylim=(.4, 100), xlabel="Size of the low opening, and of the high one (m²)", ylabel="Hydrogen in the pod's skin space (%)"); ax.set_xticks([.002, .01, .1, 1], ["0.002", "0.01", "0.1", "1"]); ax.set_yticks([1, 4, 15, 100], ["1", "4", "15", "100"]); ax.minorticks_off()
    ax.set_title("Openings alone do not keep the pod safe in still air", loc="left", fontsize=12); [ax.spines[k].set_visible(False) for k in ("top", "right")]; ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(HERE / "results/openings.png")
    for key, v in out.items(): print(key); [print("  ", x) for x in v] if isinstance(v, list) else print("  ", v)
