"""V-18: fuel use of a turboprop with or without a heat exchanger in its exhaust (a recuperator).

A plain engine calculation. Air is squeezed, warmed by the exhaust, heated by burning fuel, and expanded through two turbines:
the first drives the compressor, the second drives the propeller. Standard Python. Pressures are ratios to outside air.
"""
import math
# heat capacity of air, kJ/kg/K, textbook table (Incropera). Exhaust: +1.2 x fuel share (est)
TT = [200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500, 1600, 1800, 2000]
CP = [1.002, 1.005, 1.013, 1.029, 1.051, 1.075, 1.099, 1.121, 1.142, 1.155, 1.173, 1.190, 1.207, 1.230, 1.248, 1.286, 1.337]
R, LHV = .287, 42800.                      # kJ/kg/K; kJ/kg, 18,400 Btu/lb, usual for US engine studies


def _tables():
    h, s, H, S, t = 0., 0., [0.], [0.], 200.
    while t < 2000:
        i = max(j for j in range(len(TT) - 1) if TT[j] <= t); c = CP[i] + (CP[i + 1] - CP[i]) * (t + .5 - TT[i]) / (TT[i + 1] - TT[i]); h += c; s += c / (t + .5); H.append(h); S.append(s); t += 1
    return H, S
HH, SS = _tables()
def look(a, t): i = min(max(int(t - 200), 0), len(a) - 2); return a[i] + (a[i + 1] - a[i]) * (t - 200 - i)
def back(a, v):
    lo, hi = 0, len(a) - 1
    while hi - lo > 1: m = (lo + hi) // 2; lo, hi = (m, hi) if a[m] <= v else (lo, m)
    return 200 + lo + (v - a[lo]) / (a[hi] - a[lo])
def h(t, f=0.): return look(HH, t) * (1 + 1.2 * f)
def T_of_h(x, f=0.): return back(HH, x / (1 + 1.2 * f))
def after(t, pr, f=0., eta=None, poly=None):
    """Temperature after a pressure change pr (over 1 squeezes, under 1 expands). eta: adiabatic; poly: small-stage efficiency."""
    k = R / (1 + 1.2 * f)
    if poly: return back(SS, look(SS, t) + k * math.log(pr) * (1 / poly if pr > 1 else poly))
    ideal = look(HH, back(SS, look(SS, t) + k * math.log(pr))) - look(HH, t); return back(HH, look(HH, t) + (ideal / eta if pr > 1 else ideal * eta))


def engine(pr, t4, comp, ggt, pt, t0=288.15, ram=1., inlet=1., eff=0., air_loss=0., gas_loss=0., burner=.029, duct=.02, exit_p=1.05, cool=(.0416, .0313, .0092, .0092), leak=.01, bleed=0., mg=.985, mp=.98, burn=.999):
    """One steady point. cool: air to the first vane, first rotor, second vane, second rotor, as shares of compressor flow.
    Returns kW per kg/s of air, fuel in kg per kWh, and the main temperatures."""
    t2 = back(HH, look(HH, t0) * 1.) if ram == 1 else after(t0, ram, eta=1.); t3 = after(t2, pr, poly=comp); w_c = h(t3) - h(t2); core = 1 - sum(cool) - leak - bleed; t_in = t3; f = .02 * core
    for _ in range(40):
        far = f / core; f = core * (h(t4, far) - h(t_in)) / (burn * LHV - h(t4, far) + h(298)); g = core + f; far = f / core      # the fuel is heated too
        p = ram * inlet * pr * (1 - air_loss) * (1 - burner)
        H = (g * h(t4, far) + cool[0] * h(t3)); g += cool[0]; x = f / (g - f); t41 = T_of_h(H / g, x)                       # first vane air mixes in before the work
        need = w_c / mg; n = 2 if len(cool) > 2 and cool[2] + cool[3] > 0 else 1; t = t41; pin = p
        for i in range(n):
            w = need / n / g; tout = T_of_h(h(t, x) - w, x); tid = T_of_h(h(t, x) - w / ggt, x); pin *= math.exp((look(SS, tid) - look(SS, t)) * (1 + 1.2 * x) / R)
            extra = cool[1] if i == 0 else cool[3]; nxt = cool[2] if i == 0 and n == 2 else 0; H = g * h(tout, x) + (extra + nxt) * h(t3); g += extra + nxt; x = f / (g - f); t = T_of_h(H / g, x)
        pin *= 1 - duct; pout = exit_p / (1 - gas_loss); t5 = after(t, pout / pin, x, eta=pt); w_pt = g * (h(t, x) - h(t5, x)) * mp
        new = t3 + eff * max(0, t5 - t3)
        if _ > 2 and abs(new - t_in) < .05: break
        t_in = new
    return dict(kw_per_kg_s=w_pt, sfc=f * 3600 / w_pt, t3=t3, t5=t5, t_in=t_in, t41=t41, far=far, p_turbine=pin / pout, fuel=f)
