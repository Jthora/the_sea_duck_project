"""Blind prediction for V-12. Uses inputs.py only, and never opens a measured result.

    python validation/V-12_electric-motor/predict.py torque       about 1 minute
    python validation/V-12_electric-motor/predict.py rest         about 1 minute; the two can run one after the other
"""
import csv, functools, math, multiprocessing, pathlib, sys
sys.dont_write_bytecode = True
import numpy as np
import inputs
from motor import Motor
HERE = pathlib.Path(__file__).resolve().parent; N, FINE = 144, 1.2          # one step = 1.25 electrical degrees
AMPS = (25, 50, 75, 100, 125, 150, 200, 250)
POINTS = [(861, 74.7), (1190, 82.0), (1707, 81.2), (1832, 31.8), (3649, 28.2), (3680, 17.7), (3978, 35.4), (4729, 81.2), (6201, 59.9), (8207, 41.2), (8096, 23.5), (10744, 18.8)]
HOT_MAGNET, HOT_WIRE, BUS = 70, 80, 650         # est C, est C, V
KH, KE, BUILD, RHO = .0173, 6.3e-5, 1.6, 7650   # est: iron loss W/kg = KH f B^2 + KE f^2 B^2, from typical 0.3 mm motor steel; 1.6 for punching and assembly damage
DRAG = lambda rpm: 30 * rpm / 1000 + 1.5 * (rpm / 1000) ** 2                 # est W: bearings, air and oil


@functools.lru_cache(4)
def build(temp): m = Motor(inputs.motor(temp), inputs.steel(), n=N, fine=FINE); m.settle(12); return m
def ready(temp=inputs.TEMPERATURE): m = build(temp); m.f.start = None; return m          # each worker draws the motor once
def standstill(a):
    """Direct current into phase a, back through b and c, with the rotor moved in 5 degree steps. Angle = current direction ahead of the magnets."""
    amps, m = a[0], ready(); rows = []; m.f.start = None
    for deg in range(0, 185, 5):
        k = round((math.radians(-deg) - m.zero) / math.pi * N) % (2 * N); q = m.run(k, dict(a=amps, b=-amps / 2, c=-amps / 2))[0]; rows.append((amps, deg, q))
    return rows


def flux_point(a):
    """Average torque and flux over a quarter of the ripple cycle's full turn, for one pair of currents."""
    i_d, i_q = a; m = ready(HOT_MAGNET); I, ah = math.hypot(i_d, i_q), math.atan2(i_q, i_d); T, D = [], []
    for k in range(0, N // 3, 8): q, lam, _ = m.run(k, m.currents(k, I, ah)); T.append(q); D.append(m.dq(k, lam))
    return i_d, i_q, np.mean(T), *np.mean(D, 0)


def iron(m, i_d, i_q, rpm):
    """Iron loss in W from how the field changes in every steel triangle while the rotor turns half a cycle."""
    f = rpm / 60 * m.d["poles"] / 2; I, ah = math.hypot(i_d, i_q), math.atan2(i_q, i_d); ks = range(0, N, 8); b = np.array([m.f.b(m.run(k, m.currents(k, I, ah))[2]) for k in ks]); s = m.f.region == "steel"; tri = s & (np.arange(len(s)) < len(m.f.parts[0]["tri"])); kg = m.f.area * m.d["stack"] * inputs.STACKING * RHO * m.d["poles"]
    out = 0
    for part, sign in ((tri, -1), (s & ~tri, 1)):
        x = b[:, part]; full = np.concatenate([x, sign * x]); amp = np.ptp(full, 0) / 2; rate = np.diff(np.concatenate([full, full[:1]]), axis=0) * (2 * N / 8) * f; out += (kg[part] * (KH * f * (amp ** 2).sum(1) + KE / (2 * math.pi ** 2) * (rate ** 2).mean(0).sum(1))).sum()
    return BUILD * out


def efficiency(a):
    (rpm, want), table = a; from scipy.interpolate import RectBivariateSpline as S
    D, Q, T, LD, LQ = table; w = rpm / 60 * 2 * math.pi * 4; R = inputs.R21 * (1 + .00393 * (HOT_WIRE - 21)); f = [S(D, Q, x, kx=2, ky=2) for x in (T, LD, LQ)]; best = None
    d, q = np.linspace(D[0], 0, 91), np.linspace(0, Q[-1], 141); t, ld, lq = (g(d, q) for g in f); dd, qq = np.meshgrid(d, q, indexing="ij"); I = np.hypot(dd, qq)
    I = np.where((np.abs(t - want) > 1.0) | (np.hypot(R * dd - w * lq, R * qq + w * ld) > .95 * BUS / math.sqrt(3)), np.inf, I); at = np.unravel_index(I.argmin(), I.shape); best = (I[at], dd[at], qq[at]) if np.isfinite(I[at]) else None      # least current that gives the torque within the voltage limit
    if best is None: return rpm, want, float("nan"), 0, 0, 0
    m = ready(HOT_MAGNET); fe = iron(m, best[1], best[2], rpm); out = want * rpm * math.pi / 30; cu = 1.5 * R * best[0] ** 2; return rpm, want, 100 * out / (out + cu + fe + DRAG(rpm)), best[0], cu, fe


def save(name, head, rows):
    with open(HERE / name, "w", newline="") as fh: w = csv.writer(fh, lineterminator="\n"); w.writerow(head); w.writerows([[round(float(x), 3) for x in r] for r in rows])


if __name__ == "__main__":
    with multiprocessing.Pool(3) as pool:
        if "torque" in sys.argv: rows = [r for q in pool.map(standstill, [(a,) for a in AMPS[::-1]], chunksize=1) for r in q]; save("prediction_torque.csv", ["amps", "electrical_degrees", "torque_nm"], sorted(rows)); [print(a, "A: highest", round(max(r[2] for r in rows if r[0] == a), 1)) for a in AMPS]
        if "rest" in sys.argv:
            m = ready(); lam = np.array([m.run(k)[1]["a"] for k in range(0, 2 * N, 4)]); c = np.fft.rfft(lam) / len(lam) * 2; n = np.arange(len(c)); emf = lambda rpm, most: math.sqrt((((n * abs(c) * rpm / 60 * 4 * 2 * math.pi)[1:most] ** 2) / 2).sum()); save("prediction_voltage.csv", ["rpm", "volts_rms_line_to_neutral", "main_wave_only"], [(r, emf(r, 16), emf(r, 2)) for r in range(1000, 15000, 1000)]); print("volts at 1000 rpm", emf(1000, 16), emf(1000, 2))
            D, Q = np.linspace(-130, 0, 6), np.linspace(0, 140, 6); p = pool.map(flux_point, [(d, q) for d in D for q in Q]); t = [np.array([r[j] for r in p]).reshape(6, 6) for j in (2, 3, 4)]; e = pool.map(efficiency, [(x, (D, Q, *t)) for x in POINTS], chunksize=1); save("prediction_efficiency.csv", ["rpm", "torque_nm", "efficiency_pct", "amps_peak", "copper_loss_w", "iron_loss_w"], e); [print([round(float(x), 1) for x in r]) for r in e]
