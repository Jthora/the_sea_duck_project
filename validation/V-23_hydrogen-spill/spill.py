"""A small open model of a liquid hydrogen spill: pool, boiling, then a cold cloud carried by the wind.

Three parts: mix() finds temperature and density when cold hydrogen meets damp air. pool() spreads and boils the liquid.
plume() follows a steady cloud downwind, and puff() a cloud released all at once. Seconds on a laptop; needs numpy only.
Coefficients come from general textbook practice and were set before any result was opened. None was fitted to a hydrogen test.
"""
import numpy as np
G, P, R = 9.81, 101325., 8.314; MH, MA, MW = 2.016e-3, 28.96e-3, 18.015e-3
LATENT, RHO_L = 446e3, 70.8                     # J/kg and kg/m3, liquid hydrogen at 1 atm (handbook)
_T = np.array([20.4, 50, 75, 100, 150, 200, 250, 300, 400.]); _C = np.array([20.8, 20.8, 21.1, 22.6, 25.3, 27.3, 28.35, 28.85, 29.2]) / MH      # J/kg/K, normal hydrogen gas (handbook, rounded)
_tt = np.linspace(20.4, 400, 3797); _hh = np.concatenate([[0], np.cumsum(np.interp((_tt[1:] + _tt[:-1]) / 2, _T, _C) * np.diff(_tt))])      # J/kg above cold gas at 20.4 K


def h_gas(t): return np.interp(t, _tt, _hh)
def p_sat(t): return np.where(t > 273.15, 610.9 * np.exp(17.625 * (t - 273.15) / (t - 30.11)), 611.2 * np.exp(22.46 * (t - 273.15) / (t - .53)))      # Pa, over water or ice (Magnus)


class Air:
    """Damp air at temperature t (K) and relative humidity rh (0 to 1)."""
    def __init__(s, t, rh):
        pv = rh * float(p_sat(t)); s.t, s.rh, s.w = t, rh, .622 * pv / (P - pv); s.rho = P / (R * t) / ((1 / MA + s.w / MW) / (1 + s.w))      # w = kg of water for each kg of dry air


def mix(mh, ma, heat, air, liquid=True):
    """mh kg of hydrogen and ma kg of damp air, plus heat in J. Hydrogen starts as liquid at 20.4 K, or as cold gas.
    Returns temperature K, density kg/m3 and hydrogen share by volume. Water condenses when it must; frozen air is ignored."""
    dry = ma / (1 + air.w); wat = ma - dry; nh, na = mh / MH, dry / MA; lo, hi = 20.4, 400.
    target = heat - (LATENT * mh if liquid else 0) + dry * 1005 * air.t + wat * (1860 * air.t)
    for _ in range(38):
        t = (lo + hi) / 2; pv = min(float(p_sat(max(t, 120.))) / P, .99); nv = min(wat / MW, pv / (1 - pv) * (nh + na)); cond = wat - nv * MW
        e = mh * float(h_gas(t)) + dry * 1005 * t + nv * MW * 1860 * t + cond * (1860 * t - (2.83e6 if t < 273 else 2.5e6)); lo, hi = (t, hi) if e < target else (lo, t)
    n = nh + na + nv; return t, (mh + ma) / (n * R * t / P), nh / n


def film_flux(dt=270.):
    """W/m2 through the gas film under boiling hydrogen on a warm flat surface (Berenson's film boiling formula, gas taken at 155 K)."""
    k, rv, mu, hp, sig = .105, .158, 5.7e-6, LATENT + .5 * float(h_gas(20.4 + dt)), 1.9e-3; lam = (sig / (G * RHO_L)) ** .5
    return .425 * (k ** 3 * rv * RHO_L * G * hp / (mu * dt * lam)) ** .25 * dt


def pool(kg, seconds, ground="concrete", dt=.02, r_max=1e9, flash=0.):
    """Liquid poured at a steady rate on a flat surface. ground: concrete, sand, soil, macadam, steel, aluminium or water. Returns time s, radius m, boil rate kg/s and liquid left kg."""
    prop = dict(concrete=(1.4, 7e-7), sand=(.6, 4e-7), soil=(1., 5e-7), macadam=(.75, 4e-7), steel=(45, 1.2e-5), aluminium=(150, 6e-5)).get(ground); cap = film_flux(); m = r = t = 0.; r = .05; ages = []; out = []      # conductivity W/m/K, diffusivity m2/s: handbook
    floor = .002 if ground == "water" else .005                 # est: thinnest sheet that still spreads, m
    while t < 3600:
        rate = kg * (1 - flash) / seconds if t < seconds else 0.; m += rate * dt; h = m / RHO_L / (np.pi * r * r)
        if h > floor and r < r_max: r2 = min(r + 1.4 * (G * (.93 if ground == "water" else 1) * h) ** .5 * dt, r_max); ages.append([np.pi * (r2 * r2 - r * r), t]); r = r2
        a = np.array(ages) if ages else np.array([[np.pi * r * r, 0.]]); age = np.maximum(t - a[:, 1], dt)
        q = np.full(len(a), cap) if prop is None else np.minimum(cap, prop[0] * 270 / np.sqrt(np.pi * prop[1] * age))
        e = min(float((q * a[:, 0]).sum()) / LATENT, m / dt); m -= e * dt; t += dt
        if m < floor * RHO_L * np.pi * r * r and t > seconds:        # thin sheet: it breaks up and the wet area shrinks
            k = max(m / (floor * RHO_L * np.pi * r * r), 1e-6); r *= k ** .5; ages = [[x[0] * k, x[1]] for x in ages]
        out.append((t, r, e, m))
        if t > seconds and m < .05 * kg: break              # boiled off means 95% gone
        if len(ages) > 400: ages = [[ages[i][0] + ages[i + 1][0], (ages[i][1] + ages[i + 1][1]) / 2] for i in range(0, len(ages) - 1, 2)] + (ages[-1:] if len(ages) % 2 else [])
    return np.array(out)


SIGMA = {"A": (.22, .20, 0), "B": (.16, .12, 0), "C": (.11, .08, .0002), "D": (.08, .06, .0015), "E": (.06, .03, .0003), "F": (.04, .016, .0003)}      # Briggs open-country spread of a cloud, by weather class


def spread(x, cls):
    """Rate at which outside turbulence widens the cloud, db/dx, with b = 2 sqrt(sigma_y sigma_z)."""
    def b(x):
        a, c, d = SIGMA[cls]; sy = a * x / (1 + 1e-4 * x) ** .5; sz = c * x / (1 + d * x) ** (1 if cls in "EF" else .5); return 2 * (sy * sz) ** .5
    return (b(x + 1) - b(max(x, 0.))) / 1.


def wind(z, u10, z0): return u10 * np.log(max(z, 5 * z0) / z0) / np.log(10 / z0)


def plume(e, air, u10, cls="D", z0=.01, r0=1., thrust=0., along=False, height=0., ground_t=None, liquid=True, alpha=.11, beta=.6, x_end=600., cold_ground=True, floor=.02):
    """Steady cloud from e kg/s of hydrogen. thrust = jet push in N; along = jet points downwind, otherwise it hits the ground and only stirs air in.
    Returns columns: distance m, centre height m, radius m, mean and peak share by volume, temperature K, density kg/m3, speed m/s. "Peak" is the middle of the cloud, averaged over time."""
    tg = ground_t or air.t; ug = wind(max(.5, height), u10, z0)
    if along and thrust: ma = 0.; mx = thrust
    else: ma = max(thrust / ug - e, .2 * e); mx = ma * ug * (1. if height or thrust else .7)         # the ground jet stirs in air until it is as slow as the wind
    mz = 0.; q = 0.; zc = height; x = s = 0.; rows = []
    while x < x_end:
        m = e + ma; u, w = mx / m, mz / m; v = max((u * u + w * w) ** .5, .05); t, rho, c = mix(e, ma, q, air, liquid); a = m / (rho * v); b = (a / np.pi) ** .5
        for _ in range(4): g = (1 + min(max(zc / b, 0), 1)) / 2; b = (a / (np.pi * g)) ** .5
        sg = b / 2; pk = 2 * c / (1 + c); c0 = pk * g * (1 + np.exp(-2 * min(zc / sg, 9) ** 2)) if zc else pk; low = min(1., pk * 2 * g * np.exp(-.5 * (zc / sg) ** 2)) if zc > 0 else pk
        rows.append((x, zc, b, c, max(min(c0, 1), c), t, rho, v, low)); ds = max(.02, min(.05 * b + .01, 2.)); ua = wind(max(zc, .4 * b), u10, z0); cth, sth = u / v, abs(w) / v
        ue = alpha * abs(v - ua * cth) + beta * ua * sth + spread(x, cls) * ua; dm = air.rho * 2 * np.pi * b * g * ue * ds
        if zc < b and cold_ground: q += max(1.4 * abs(tg - t) ** (1 / 3), air.rho * 1005 * .003 * ua) * (tg - t) * 2 * b * (1 - max(zc, 0) / b) * ds / v
        ma += dm; mx += ua * dm; mz += G * (air.rho - rho) * a * ds / v
        if zc <= 0 and mz < 0: mz = 0.
        x += max(u, .02) / v * ds; zc = max(0., zc + w / v * ds); s += ds
        if pk < floor / 4 and x > 5: break
    return np.array(rows)


def puff(kg, air, u10, cls="D", z0=.01, dilution=1., heat=0., height=0., t_end=400., floor=.02, liquid=True, alpha=.25):
    """All the hydrogen in one round cloud. dilution = kg of air stirred in at the start for each kg of hydrogen (est)."""
    ma = kg * dilution; w = 0.; z = height; x = t = 0.; dt = .02; mz = 0.; rows = []
    while t < t_end:
        m = kg + ma; te, rho, c = mix(kg, ma, heat, air, liquid); vol = m / rho; f = .5 if z <= 0 else 1.; r = (vol / (4 / 3 * np.pi * f)) ** (1 / 3); f = .5 + .5 * min(z / r, 1.); r = (vol / (4 / 3 * np.pi * f)) ** (1 / 3)
        pk = 2.8 * c / (1 + 1.8 * c); ua = wind(max(z, .4 * r), u10, z0); rows.append((t, x, z, r, c, pk, te, rho)); ue = alpha * abs(w) + spread(x, cls) * ua
        ma += air.rho * 4 * np.pi * r * r * f * ue * dt; mz += G * (air.rho - rho) * vol * dt; w = mz / (m + .5 * air.rho * vol)
        if z <= 0 and w < 0: w = mz = 0.
        z = max(0., z + w * dt); x += ua * dt; t += dt; dt = min(.2, .01 * r / max(abs(w) + spread(x, cls) * ua, .05) + .005)
        if pk < floor: break
    return np.array(rows)


def calm(kg, boil_s, air, **kw):
    """Still air. A pool that boils slowly feeds the cloud while its top thins out, so one cloud holds only what boils during its own life. Returns that life in s and the rows of puff()."""
    m = kg
    for _ in range(25): f = puff(m, air, 0., **kw); m = .5 * m + .5 * min(kg, kg / boil_s * float(f[-1, 0]))
    return float(f[-1, 0]), f


def reach(rows, level, col=4):
    """Farthest distance at which the cloud holds at least `level`."""
    ok = rows[rows[:, col] >= level]; return float(ok[-1, 0]) if len(ok) else 0.
