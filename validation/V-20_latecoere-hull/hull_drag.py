"""Best-nose-angle water drag of one flying-boat hull, from its shape alone. Chosen before the Latecoere 521 results were opened.

Everything is scaled by hull width b. cd = load / (water weight x b^3). cv = speed / sqrt(g b). r = drag / load.

1. Hump (cv 2 to 3.5): the mean of two estimates that need no fitting to the new hull:
     a. the Sikorsky S-40 tank data at its best nose angle, with the load converted by equal width x front length^2
     b. planing formulas (OpenPlaning) for the front hull at their best nose angle, inside their own limits
2. Faster: planing formulas for the front hull, plus skin friction on the part of the rear hull that is wet.
     The S-40 needs an extra wet area that depends on k = sqrt(cd)/cv only: none above k = 0.155, then rising in a straight
     line to a plateau at k = 0.09. The plateau shrinks a little at light loads: 0.68 b^2 x (cd / 0.13)^0.22. We read these
     values from the S-40 data in V-09.
     The plateau of a new hull is our judgement of how wet its rear stays; see REAR below.
The two estimates are joined by k, so there is no jump: the wet area grows from zero.
"""
import math, pathlib, sys, warnings
warnings.filterwarnings("ignore"); sys.dont_write_bytecode = True
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "V-09_savoia-hull"))
import method as M                                                  # V-09's S-40 smoother and OpenPlaning wrapper, unchanged
G = 9.80665; S40_RATIO = 50.42 / 17.86; K0, K1 = .155, .09; S40_PLATEAU = .68
_tank = None


def s40(cd, cv, ratio):
    """S-40 drag/load at its best tested nose angle, load converted for a longer or shorter front hull."""
    global _tank
    if _tank is None: _tank = M.Tank()
    s = (ratio / S40_RATIO) ** (2 / 3); c, v = cd / s ** 3, cv / math.sqrt(s)      # equal b x L^2: equivalent width is s x b
    return min((_tank(t, c, v)[0], t) for t in (3., 5., 7., 9., 11.)), c


def front(cd, cv, b, deadrise, ratio, nu, lowest=3.):
    """Planing formulas for the front hull: least drag/load over nose angles where the formulas' own limits hold."""
    o = [(f[0], t) for t in np.arange(lowest, 12.1, .5) if (f := M.formula(b, deadrise, t, cd, cv, nu, ratio * b)) and f[2]]
    return min(o) if o else None


def friction(cv, b, nu):
    v = cv * math.sqrt(G * b); return .075 / (math.log10(max(v * 1.5 * b / nu, 1e5)) - 2) ** 2      # ITTC 1957 line


def rear(cd, cv, b, nu, plateau):
    """Drag/load from the wet rear hull."""
    k = math.sqrt(cd) / cv; wet = plateau * (cd / .13) ** .22 * min(1, max(0, (K0 - k) / (K0 - K1))); return .5 * cv * cv * friction(cv, b, nu) * wet / cd


def drag(cd, cv, b, deadrise, ratio, nu, plateau):
    """One number: drag/load at the best nose angle, with its parts."""
    (tank, tt), c = s40(cd, cv, ratio); f = front(cd, cv, b, deadrise, ratio, nu, 4. if cv > 3.5 else 3.); w = rear(cd, cv, b, nu, plateau)
    if cv < 1.75 or f is None: r, how = tank, "tank only"
    else:
        a = min(1, max(0, (4 - cv) / .5)); planing = f[0] + w; r, how = a * .5 * (tank + planing) + (1 - a) * planing, "mean" if a == 1 else "formulas + wet rear" if a == 0 else "blend"
    return dict(r=r, how=how, s40=tank, s40_trim=tt, s40_cd=c, front=f and f[0], front_trim=f and f[1], rear=w)
