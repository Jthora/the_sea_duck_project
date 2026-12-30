"""V-05: NACA's engineering method for diagonal tension (Kuhn, Peterson, Levin; TN 2661), plain Python.

NOT A BLIND TEST. NACA partly fitted this method to these beams. The constants below are recalled from textbooks that repeat the
method; TN 2661 was not opened. NACA's upright-crushing constants are for design (near the low edge of its tests), so they are raised
by MEAN = 1.2 to aim at the middle, an estimate. Inches and ksi inside.
"""
import math
from fe_model import METAL
MEAN = 1.2
FTU_REF = {"24S-T": 62., "17S-T": 55., "75S-T-clad": 72.}                    # strengths that NACA's web curves refer to
C2_TABLE = [(0, 0), (1, .02), (1.5, .06), (2, .14), (2.5, .27), (3, .44)]       # extra web stress from flanges that bow in
FCY = {"24S-T": 44., "17S-T": 38., "75S-T-clad": 67.}


def interp(tab, x):
    for (a, p), (b, q) in zip(tab, tab[1:]):
        if x <= b: return p + (q - p) * max(0, x - a) / (b - a)
    return tab[-1][1]


def state(b, S):
    """Stresses in the beam under shear force S, kip."""
    E = METAL[b["web"]]["E"]; t, d, h = b["t"], b["d"], b["hu"]; tau = S / (b["he"] * t); r = min(d, h) / max(d, h)
    R = interp([(0, 0), (.6, .2), (1, .75), (1.5, 1.15), (2, 1.35), (3, 1.55), (4, 1.62)], b["tu"] / t)      # how firmly the upright holds the web edge
    kss = (4.83 + 3.61 * r * r); cr = kss * E * (t / min(d, h))**2 * (R + .5 * (1.62 - R) * r**3)
    k = math.tanh(.5 * math.log10(max(1, tau / cr))); al = math.radians(42); ratio = b["Ae"] / (d * t)
    for _ in range(60):                                                      # fold angle that fits the strains
        su = k * tau * math.tan(al) / (ratio + .5 * (1 - k)); e = tau / E * (2 * k / math.sin(2 * al) + math.sin(2 * al) * (1 - k) * 1.33)
        al = .5 * al + .5 * math.atan(math.sqrt(e / (e + su / E)))
    top = 1 + (1 - k) * max(0, .78 - .65 * min(1, d / h)); c1 = 1 / math.sin(2 * al) - 1; c2 = interp(C2_TABLE, b["wd"])
    return dict(tau=tau, k=k, su=su, sumax=su * top, web=tau * (1 + k * k * c1) * (1 + k * c2), alpha=math.degrees(al))


def use(b, S):
    """How much of each limit is used up at shear force S: 1 means failure."""
    s = state(b, S); k = s["k"]; m, u = b["web"], b["upm"]; double = b["kind"] == "double-angle"; E = METAL[u]["E"]
    allow = (28 - 6.5 * math.tanh(3 * k)) * (1 if m != "75S-T-clad" else 1.13) * (1 if m != "17S-T" else 55 / 62) * METAL[m]["ftu"] / FTU_REF[m]
    C = {"24S-T": (21, 26), "17S-T": (21, 26), "75S-T-clad": (26, 32.5)}[u][0 if double else 1]
    crush = MEAN * C * k**(2 / 3) * (b["tu"] / b["t"])**(1 / 3); fcy = FCY[u]
    if crush > .75 * fcy: crush = fcy * (1 - .1406 * fcy / crush * 4 / 3)       # rounds off towards yield
    Le = b["hu"] / math.sqrt(1 + k * k * max(0, 3 - 2 * b["d"] / b["hu"])) if b["d"] < 1.5 * b["hu"] else b["hu"]
    def column(sl): e = math.pi**2 * E / sl**2; return e if e < fcy / 2 else fcy * (1 - fcy / 4 / e)
    col = s["su"] / column(Le / b["rho"]) if double else max(s["su"] / fcy, s["su"] * b["Ae"] / b["A"] / column(b["hu"] / 2 / b["rho"]))
    return {"web": s["web"] / allow, "forced crippling": s["sumax"] / max(crush, .1), "upright column": col}, s


def predict(b):
    lo, hi = .05, 500
    for _ in range(60):
        S = (lo + hi) / 2; lo, hi = (S, hi) if max(use(b, S)[0].values()) < 1 else (lo, S)
    r, s = use(b, S); return dict(load_kip=round(S, 3), failure=max(r, key=r.get), used={k: round(v, 2) for k, v in r.items()}, **{k: round(v, 3) for k, v in s.items()})


if __name__ == "__main__":
    from fe_model import beams
    for n, b in beams().items(): p = predict(b); print(f"{n:11}{p['load_kip']:8.2f} kip  {p['failure']:18} tau {p['tau']:5.1f} ksi  k {p['k']:.2f}  upright {p['su']:.1f}/{p['sumax']:.1f} ksi  {p['used']}")
