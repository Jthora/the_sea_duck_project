"""AP-032: how long can our sealed hydrogen tank wait on the island, and what should it carry?

    python analysis/AP-032_island-stop/hold.py          about a minute; writes results/hold.json and results/wait.png

The layered tank is V-22's model. V-22 showed that real tanks reach a pressure sooner than the model says, so every layered time here is also given
as a planning time: 0.75 x model, range 0.5 to 1.0 x model. Needs numpy and matplotlib. Everything is an estimate unless a source is named.
"""
import json, math, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / "validation/V-22_sealed-hydrogen-tank"))
from tankmodel import Tank, lying_pod, mixed_rate, sat, tsat, gas
HEAT, LIMIT, FULL, HALF, LHV, FC = 1964., 3.0e5, .88, .46, 120e6, .55          # W and bar from AP-026; fills by volume (HF-007; half of the hydrogen used); fuel cell efficiency at low load (HF-012, est)
SHAPE = lying_pod(1.8, 4.22)                                                   # inside 1.8 m across with round ends, 13.8 m3
PLAN = (.75, .5, 1.0)
kg_h = lambda watts, p=2.8e5: watts / float(sat("h_v", tsat(p)) - sat("h_l", tsat(p))) * 3600

def pod(fill, p0, heat=HEAT):
    t = Tank(SHAPE, fill, p0, 1., wall_kg_m2=1.6e-3 * 2710 * 1.25, wall_t=1.6e-3); t.q[:] = heat / t.S
    for i in range(120): t.step(30, vent=True)                                 # an hour at steady pressure first, as in cruise
    return t
def layered(fill, p0, heat=HEAT, draw_kg_h=0., limit=LIMIT, hmax=60., curve=False):
    t = pod(fill, p0, heat); t0 = t.t; c = [(0., p0 / 1e5)]; dt = 15 if heat > 500 else 300
    while t.P < limit and t.t - t0 < hmax * 3600: t.step(dt if t.t - t0 < 7200 else 4 * dt, draw=draw_kg_h / 3600); c.append(((t.t - t0) / 3600, t.P / 1e5))
    h = (t.t - t0) / 3600; return (h, c) if curve else h
def stirred(fill, p0, heat=HEAT, pump=100., offset=.3, draw_kg_h=0., limit=LIMIT, V=13.79):
    """Hours with all liquid at one temperature and the surface `offset` K warmer. NASA's jets ended 0.2 to 0.6 K apart (TM-106629, figure 4)."""
    end = float(np.interp(tsat(limit) - offset, np.linspace(14, 30, 65), np.array([float(sat("p", x)) for x in np.linspace(14, 30, 65)])))
    if end <= p0: return 0.
    q = heat + pump - draw_kg_h / 3600 * float(sat("h_v", tsat(p0)) - sat("h_l", tsat(p0))); return (end - p0) / mixed_rate(V, fill, p0, q, p0, end) / 3600 if q > 0 else float("inf")
def gas_used(fill, p0, hours=(2, 6, 12), heat=HEAT):
    """kg taken from the top of a layered tank that is held at 3 bar once it gets there, up to each hour. Also a heat balance: 1.00 means no heat was lost by the sums."""
    t = pod(fill, p0, heat); t0 = t.t; lost = took = 0.; e0 = t.energy(); r = []
    while len(r) < len(hours):
        if t.P < LIMIT - 1: t.step(15); t.P = min(t.P, LIMIT)
        else: t.step(15 if t.t - t0 < 7200 else 60, vent=True); lost += t.out; took += t.out * float(gas("h", t.T[-1], t.P)[0])
        if t.t - t0 >= hours[len(r)] * 3600: r.append(round(lost, 1))
    return r, round((t.energy() - e0 + took) / (heat * (t.t - t0)), 2), round(float(t.T[-1]))
def gas_used_stirred(fill, p0, hours=(2, 6, 12), heat=HEAT): h = stirred(fill, p0, heat, pump=0); return [round(float(max(0, x - h) * kg_h(heat)), 1) for x in hours]

def warm_stream(q, H, width):
    """m3/h of warm liquid climbing the walls to the surface, formula 2 of NASA TM-106629 written per metre of wall."""
    T = 20.6; nu = float(sat("mu_l", T) / sat("rho_l", T)); k = float(sat("k_l", T)); pr = float(sat("mu_l", T) * sat("cp_l", T) / k); return .2927 * width * nu * (9.81 * float(sat("beta_l", T)) * q * H ** 4 / k / nu ** 2 / pr) ** (2 / 7) * 3600
def slosh():
    """First sideways and lengthwise sloshing of the half-full pod. Sideways: 1.36 g/R for a half-full lying cylinder. Lengthwise: box of the same length and mean depth."""
    R, L, h = .9, 4.22 + 1.2, .9 * math.pi / 4; a = math.sqrt(1.36 * 9.81 / R); b = math.sqrt(9.81 * math.pi / L * math.tanh(math.pi * h / L)); return dict(sideways_s=round(2 * math.pi / a, 1), lengthwise_s=round(2 * math.pi / b, 1))
def vent(flux_kW_m2, area, p=3.3e5, T=30., cd=.6):
    """Opening for the gas boiled off by a sudden heat flow, choked flow of cold gas."""
    g, R = 1.67, 4124.; m = flux_kW_m2 * 1e3 * area / float(sat("h_v", tsat(p)) - sat("h_l", tsat(p))); per = cd * p * math.sqrt(g / R / T) * (2 / (g + 1)) ** ((g + 1) / 2 / (g - 1)); return dict(heat_kW=round(flux_kW_m2 * area), gas_kg_s=round(m, 2), hole_mm=round(1000 * math.sqrt(4 * m / per / math.pi)))

def chart(path):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    p0, ink, soft = 1.5e5, "#191919", "#666666"; _, still = layered(HALF, p0, curve=True); _, draw = layered(HALF, p0, draw_kg_h=5., hmax=5., curve=True); st, sp = np.array(still).T; dt, dp = np.array(draw).T; mp = np.linspace(p0, LIMIT, 30); mt = [0] + [(x - p0) / mixed_rate(13.79, HALF, p0, HEAT, p0, x) / 3600 for x in mp[1:]]
    f, a = plt.subplots(figsize=(8, 4.4), dpi=130); a.axhline(3, color=soft, lw=1); a.text(5, 3.03, "tank limit, 3 bar", color=soft, ha="right", fontsize=9)
    a.fill_betweenx(sp, st * .5, st, color="#f47230", alpha=.18, lw=0); a.plot(st * .75, sp, color="#f47230", lw=2); a.plot(mt, mp / 1e5, color="#257de0", lw=2); a.plot(dt, dp, color="#00b894", lw=2)
    a.text(.12, 3.12, "closed and still: about 40 minutes\n(band: 27 to 53)", color=ink, fontsize=9); a.text(2.12, 2.42, "closed and well mixed,\nour old sum: 2.6 hours", color=ink, fontsize=9); a.text(3.2, float(np.interp(3.2, dt, dp)) - .17, "still, with 5 kg/h of gas\nfeeding a fuel cell", color=ink, fontsize=9, va="top")
    a.set(xlim=(0, 5), ylim=(1.4, 3.4), xlabel="Hours on the island", ylabel="Tank pressure, bar"); a.grid(color="#e6e6e6", lw=.6); a.set_axisbelow(True); [a.spines[k].set_visible(False) for k in ("top", "right")]; a.tick_params(colors=soft); f.suptitle("A still tank reaches its limit early. A small gas flow prevents that", x=.02, ha="left", fontsize=12, color=ink); a.set_title("Half-full tank arriving at 1.5 bar, 1,964 W of heat. Estimates", loc="left", fontsize=9, color=soft); f.tight_layout(); f.savefig(path); plt.close(f)

if __name__ == "__main__":
    out = dict(status="estimate, not approved for any use", tank=dict(volume_m3=round(pod(HALF, 1.5e5).V, 2), wall_m2=round(pod(HALF, 1.5e5).S, 1), heat_W=HEAT), waits={}); r2 = lambda x: round(float(x), 2)
    for name, f in (("full, before departure", FULL), ("about half full, on the island", HALF)):
        for p in (1.2e5, 1.5e5, 2.0e5):
            h = layered(f, p); out["waits"][f"{name}, from {p / 1e5} bar"] = r = dict(mixed_sum_h=r2(stirred(f, p, pump=0, offset=0)), layered_model_h=r2(h), layered_planning_h=[r2(h * x) for x in PLAN], stirred_h=r2(stirred(f, p)), stirred_range_h=[r2(stirred(f, p, offset=.6)), r2(stirred(f, p, offset=.1))],
                still_5_kg_h_drawn_h=r2(layered(f, p, draw_kg_h=5.)), still_5_kg_h_drawn_heat_30pct_up_h=r2(layered(f, p, HEAT * 1.3, draw_kg_h=5.)), stirred_5_kg_h_drawn_h=r2(stirred(f, p, draw_kg_h=5.)),
                gas_kg_by_2_6_12_h_still=gas_used(f, p)[0], heat_balance=gas_used(f, p)[1], gas_kg_by_2_6_12_h_still_heat_30pct_up=gas_used(f, p, heat=HEAT * 1.3)[0], top_gas_K=gas_used(f, p)[2], gas_kg_by_2_6_12_h_mixed_by_waves=gas_used_stirred(f, p)); print(name, p, r)
    out["vacuum tank, 35 W, half full from 1.5 bar, still: hours (60 = more than 60)"] = r2(layered(HALF, 1.5e5, heat=35.))
    out["steady balance at 2.8 bar"] = dict(gas_kg_h=round(kg_h(HEAT), 1), with_stirrer_kg_h=round(kg_h(HEAT + 100), 1), electricity_kW=round(kg_h(HEAT + 100) / 3600 * LHV * FC / 1e3), waste_heat_kW=round(kg_h(HEAT + 100) / 3600 * LHV * (1 - FC) / 1e3), kW_from_5_kg_h=round(5 / 3600 * LHV * FC / 1e3))
    nasa = warm_stream(4.2, 1.46, math.pi * 1.87); q = HEAT / 34.; W = lambda s: 2 * 4.22 + math.pi * s; full, half = warm_stream(q, 1.53, W(1.29)), warm_stream(q, .87, W(1.8)); jets, d = 8, .022
    need = {k: (3 * v * d / .456 / hj / jets) for k, v, hj in (("full", full, 1.3), ("half", half, .65))}      # each jet carries 0.456 Q x/d to the surface (Schlichting, in TM-106629). Aim: 3 times the warm stream
    Q = max(need.values()) * jets; u = max(need.values()) / 3600 / (math.pi * d * d / 4); dp = .5 * 68 * u * u * 1.5 + 5e3
    out["stirrer"] = dict(check_formula_against_NASA_m3_h=[round(nasa, 1), 20.0], warm_stream_m3_h=dict(full=round(full), half=round(half)), jets=jets, nozzle_mm=22, pump_flow_m3_h=round(Q, 1), jet_speed_m_s=round(u, 2), pressure_kPa=round(dp / 1e3, 1), electricity_W_at_25_pct=round(Q / 3600 * dp / .25))
    out["sloshing periods, half full"] = slosh(); out["insulation lost"] = {"all foam gone, 38 kW/m2 (helium tests, bare metal)": vent(38, 34), "all foam gone, 20 kW/m2 (est)": vent(20, 34), "a fifth of the foam gone, 38 kW/m2": vent(38, 6.8), "foam cracked and soaked, 4.5 kW/m2": vent(4.5, 34)}
    out["gas left in an empty tank at 1.5 bar, kg"] = dict(just_boiled=round(13.79 * float(sat("rho_v", tsat(1.5e5))), 1), at_60_K=round(13.79 * float(gas("rho", 60., 1.5e5)[0]), 1))
    chart(HERE / "results/wait.png"); json.dump(out, open(HERE / "results/hold.json", "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "waits"}, indent=1))
