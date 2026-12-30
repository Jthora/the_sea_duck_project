"""AP-020 part 3: leaving the island from water. Spare thrust along the whole run, 15 C and 30 C, two propeller factors, light and heavy.

    source tools/setup/activate.sh && python analysis/AP-020_large-hull-water/takeoff.py     about a minute; writes results/takeoff.json, takeoff.csv and takeoff.png
"""
from common import *
import csv, numpy as np
sys.path.insert(0, str(HERE.parents[1] / "validation/V-09_savoia-hull"))
import slim_hull as SH                                             # opens the Savoia tank data; nothing runs until asked
T = K.T; T_S40 = SH.s40_drag; P = PUB["porpoising"]; DAYS = {"15 C": (1.225, 1.0), "30 C": (X.HOT["rho"], X.HOT["power"])}
S40_TOP = .573 * 1.05; TRIMS = (3., 5., 7., 9.)                    # heaviest S-40 load coefficient, plus the 5% the reader allows


def limits(cd, cv, who="general"):
    """Porpoising limits in degrees at this load and speed, or None below the speed where bouncing starts."""
    s = math.sqrt(max(cd, 1e-6)) / cv
    if s > .25: return None
    hi = [min(h, 14) for h in P[who + "_upper"]]; return float(np.interp(s, P["s"], P[who + "_lower"])), float(np.interp(s, P["s"], hi))


def run(kg, d, p, f, b, beam, table=T_S40, day="15 C", q=.80, stable=False, dv=.25):
    """AP-018's takeoff sum (AP-002's method), stepping through speed and keeping every row. stable=True holds the nose inside NACA's bouncing limits."""
    rho, pw = DAYS[day]; Ar = d["area_m2"]; W = kg * G; cl5 = p.get("cl5", 1.26) + .0775 * p["wing_angle_extra_deg"]; ge = 1.92 ** 2 / (1 + 1.92 ** 2); w3 = 1000 * G * beam ** 3; voff = 1.1 * math.sqrt(2 * W / (rho * Ar * p["clmax_takeoff"]))
    cl = lambda t: cl5 + .10 * (t - 5); cda = lambda t: f / Ar + .02 + ge * cl(t) ** 2 / (math.pi * .8 * b * b / Ar); rows = []; v = dv / 2; t = s = 0; out = None; forced = 0
    while v < voff:
        qd = .5 * rho * v * v; opt = []; cv = v / math.sqrt(G * beam)
        for tr in TRIMS:
            load = max(0, W - qd * Ar * cl(tr)); r = table(tr, load / w3, cv)
            if np.isfinite(r):
                lim = limits(load / w3, cv); opt.append((r * w3 * p["hull_drag_factor"], qd * Ar * cda(tr), tr, load, (tr - lim[0], lim[1] - tr) if lim else (99, 99)))
        if not opt: out = v; break
        good = [o for o in opt if min(o[4]) >= 0]; forced += stable and not good
        o = min(good or [max(opt, key=lambda o: min(o[4]))], key=lambda o: o[0] + o[1]) if stable else min(opt, key=lambda o: o[0] + o[1])
        th = T.thrust_2(v, d["kw"] * pw / .7457, d["prop_m"], q - .04, rho); acc = (th - o[0] - o[1]) / kg; rows.append((v, o[0], o[1], th, o[2], o[3], o[3] / w3, cv, o[4][0], o[4][1], t, s))
        if acc <= .02: break
        t += dv / acc; s += v * dv / acc; v += dv
    if not rows: return np.zeros((0, 12)), dict(kg=kg, day=day, prop_q=q, beam_m=round(beam, 2), load_coefficient_at_rest=round(W / w3, 3), lifts_off=None, tank_data_ends_kt=0.0, note="heavier for its width than anything in the tank data, even at rest")
    R = np.array(rows); v_, D, th = R[:, 0], R[:, 1] + R[:, 2], R[:, 3]; spare = 100 * (th / D - 1); m = v_ > 6; low = m & (v_ < 20); done = v >= voff; h = np.flatnonzero(low)[D[low].argmax()] if low.any() else 0; late = v_ > 20
    return R, dict(kg=kg, day=day, prop_q=q, beam_m=round(beam, 2), load_coefficient_at_rest=round(W / w3, 3), lifts_off=bool(done), tank_data_ends_kt=out and round(out / KT, 1), liftoff_kt=round(voff / KT, 1), hump_kt=round(v_[h] / KT, 1), hump_spare_pct=round(spare[h]), least_spare_pct=round(spare[m].min()) if m.any() else None, least_at_kt=round(v_[m][spare[m].argmin()] / KT, 1) if m.any() else None,
                   least_after_hump_pct=round(spare[late].min()) if late.any() else None, time_s=round(t, 1) if done else None, run_m=round(s) if done else None, run_with_15pct_margin_m=round(1.15 * s) if done else None, share_of_steps_outside_bouncing_limits=round(float(np.mean(np.minimum(R[:, 8], R[:, 9]) < 0)), 2), steps_with_no_stable_trim=round(forced / len(R), 2) if stable else None)


def aircraft(water, **e): d = X.design(**package(water=water / 17000, **e)); p, b, lam = X.shape(d); return d, p, b, lam, X.drag(p, b, lam, d)


def main():
    out = {}; W0 = 13900; d, p, b, lam, f = aircraft(W0); beam = p["planing_beam_m"]; real = hull(lam)["beam"]; keep = {}
    mine = run(W0, d, p, f, b, beam)[1]; K.ENGINES["now"] = (d["engine_kg"], d["cont_kw"], d["kw"]); ref = K.takeoff({**p, "takeoff_kg": W0}, f, b); out["check against AP-018's own function"] = dict(mine=mine, ap018={k: float(v) if v is not None else None for k, v in ref.items()})
    print("generator beam", round(beam, 2), "real width across chines", round(real, 2), "| check: least", mine["least_spare_pct"], round(ref["least_spare"]), "run", mine["run_m"], round(ref["run_m"]))
    def go(n, *a, **k): R, r = run(*a, **k); out[n] = r; keep[n] = R; print(f"{n:78}", {q.split('_pct')[0]: r.get(q) if not isinstance(r.get(q), np.floating) else float(r[q]) for q in ("load_coefficient_at_rest", "tank_data_ends_kt", "liftoff_kt", "hump_spare_pct", "least_spare_pct", "least_at_kt", "time_s", "run_m", "share_of_steps_outside_bouncing_limits", "steps_with_no_stable_trim")})
    for kg in (12000, 13540, 13900, 15100, 17000):
        for day in DAYS:
            for q in (.80, .74): go(f"{kg} kg, {day}, propeller {q}, hull sized for 13.9 t", kg, d, p, f, b, beam, day=day, q=q)
    for w in (15100, 17000):
        d2, p2, b2, l2, f2 = aircraft(w)
        for day in DAYS:
            for q in (.80, .74): go(f"{w} kg, {day}, propeller {q}, hull grown to match", w, d2, p2, f2, b2, p2["planing_beam_m"], day=day, q=q)
    X.shape(d)
    for kg in (13540, 15100):
        for day, q in (("15 C", .80), ("30 C", .74)): go(f"{kg} kg, {day}, propeller {q}, nose held inside the bouncing limits", kg, d, p, f, b, beam, day=day, q=q, stable=True)
    same = lambda ratio: (real * (hull(lam)["fore"] / ratio) ** 2) ** (1 / 3)
    for kg in (13540, 15100, 17000): go(f"{kg} kg, 30 C, propeller 0.74, Savoia tank data, equal width x length2", kg, d, p, f, b, same(37.03 / 14.24), table=SH.savoia_drag, day="30 C", q=.74, dv=.5)
    for kg in (13540,): go(f"{kg} kg, 30 C, propeller 0.74, Savoia tank data, real width", kg, d, p, f, b, real, table=SH.savoia_drag, day="30 C", q=.74, dv=.5)
    go("13540 kg, 15 C, propeller 0.8, S-40 tank data, real width", 13540, d, p, f, b, real)
    save("takeoff.json", dict(aircraft=dict(kw=d["kw"], prop_m=d["prop_m"], drag_m2=f, area_m2=d["area_m2"], span_m=b, generator_beam_m=beam, real_beam_m=real, heaviest_S40_kg_on_this_beam=S40_TOP * 1000 * beam ** 3), runs=out))
    pick = {"13.5 t, 15 °C, factor 0.80": f"13540 kg, 15 C, propeller 0.8, hull sized for 13.9 t", "13.5 t, 30 °C, factor 0.74": "13540 kg, 30 C, propeller 0.74, hull sized for 13.9 t"}
    with open(HERE / "results/takeoff.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow("case speed_m_s water_drag_N air_drag_N thrust_N nose_up_deg load_on_water_N load_coefficient speed_coefficient deg_above_lower_limit deg_below_upper_limit time_s distance_m".split())
        for n, k in pick.items(): w.writerows([[n, *np.round(r, 3)] for r in keep[k]])
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.6)); tc, dc = "#0B5563", "#E8593B"
    A, B = (keep[k] for k in pick.values()); S_ = keep["13540 kg, 30 C, propeller 0.74, Savoia tank data, equal width x length2"]
    ax[0].plot(A[:, 0] / KT, A[:, 3] / 1e3, c=dc, lw=2, label="Thrust, 15 °C, factor 0.80"); ax[0].plot(B[:, 0] / KT, B[:, 3] / 1e3, "--", c=dc, lw=2, label="Thrust, 30 °C, factor 0.74")
    ax[0].plot(B[:, 0] / KT, (B[:, 1] + B[:, 2]) / 1e3, c=tc, lw=2, label="Drag, Sikorsky S-40 tank data"); ax[0].plot(S_[:, 0] / KT, (S_[:, 1] + S_[:, 2]) / 1e3, ":", c=tc, lw=2, label="Drag, Savoia tank data"); ax[0].set(xlabel="Speed through the water, knots", ylabel="Force, kN", ylim=(0, None), title="Leaving the island at 13.5 t"); ax[0].legend(fontsize=8)
    for (n, k), ls in zip(pick.items(), ("-", "--")): R = keep[k]; m = R[:, 0] > 6; ax[1].plot(R[m, 0] / KT, 100 * (R[m, 3] / (R[m, 1] + R[m, 2]) - 1), ls, c=dc, lw=2, label=n)
    ax[1].axhline(25, c="#555", lw=1); ax[1].text(14, 29, "our 25% target", fontsize=8, color="#555"); ax[1].set(xlabel="Speed through the water, knots", ylabel="Spare thrust, % of drag", ylim=(0, 260), title="Spare thrust, S-40 tank data"); ax[1].legend(fontsize=8); [q.grid(alpha=.3) for q in ax]; fig.tight_layout(); fig.savefig(HERE / "takeoff.png", dpi=110)


if __name__ == "__main__": main()
