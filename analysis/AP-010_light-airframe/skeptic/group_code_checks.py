"""Questions AP-010's own code can answer but its report does not. After activate.sh:  python group_code_checks.py   (about 10 s)
It imports AP-010's members.py and changes nothing."""
import pathlib, sys
sys.dont_write_bytecode = True; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import members as M
K = M.K

p0 = K.load(); p0["case"] = None; b0 = K.set_shape(p0); g0 = M.by_formula(p0, b0); L0, _ = M.by_loads(p0, b0, None); d = {k: 1.05 * (L0[k] - g0[k]) / 2 for k in M.STRUCT}
print("1. THE '+65 kg CORRECTED' LINE is two large changes that nearly cancel, kg with growth: " + ", ".join(f"{k} {v:+.0f}" for k, v in d.items()) + f"; hull {d['body']:+.0f}, the rest {sum(d.values()) - d['body']:+.0f}")
M.switch(); base = M.params("PROVEN", nose_cut_m=1.0); K.set_shape(base)
print("\n2. BALANCE WITH MORE CARGO THAN 500 kg. Allowed 12 to 27% of wing depth. nose cut = where the wing sits (1.00 m is AP-010's choice)")
for kg in (500, 1000, 1650):
    best = None
    for cut in [.6 + .05 * i for i in range(17)]:
        p = {**base, "nose_cut_m": round(cut, 2), "cargo_kg": kg}; b = K.set_shape(p); g = M.weights(p, b); e = 1.05 * sum(g.values()); lo, hi, want = 99, -99, None
        for which in ("layout", "AP-001"):
            o, lim, _, at = M.balance(p, g, e, 1000, 50, which); v = {n: c["pct"] for n, c in o.items()}; lo, hi = min(lo, *v.values()), max(hi, *v.values()); placed = min(v[n] for n in v if n.startswith("cargo in place")) if which == "layout" else placed
        m = min(lo - 12, 27 - hi)
        if abs(cut - 1.) < .01: print(f"   {kg:5} kg, wing as AP-010 put it: {lo:.1f} to {hi:.1f}% -> {'inside' if m >= 0 else 'OUTSIDE'}; with the load in its best place {placed:.1f}%, the outer figures include a load 1 m too far forward")
        if best is None or m > best[0]: best = (m, cut, lo, hi)
    print(f"         best wing place for this load (nose cut {best[1]:.2f} m): {best[2]:.1f} to {best[3]:.1f}% -> {'inside' if best[0] >= 0 else 'OUTSIDE'} by {abs(best[0]):.1f} points")
print("\n3. TAKEOFF, 8,618 kg, engines at full power"); p = base; b = K.set_shape(p)
for rho, day in ((1.225, "15 C"), (1.225 * 288 / 303, "30 C")):
    K.RHO0 = rho
    for f in (M.drag_area(p, b), 2.6):
        for beam, h, rule in ((2.5, 1.15, "member 1's width"), (2.62, 1.3225, "member 6's rule")):
            t = K.takeoff({**p, "planing_beam_m": beam, "hull_drag_factor": h}, f, b); print(f"   {day}, {f:.2f} m2, {rule:17}: " + ("no answer, it needs speeds beyond the tank data" if t["lifts_off"] is None else f"{t['run_m']:.0f} m, least spare thrust {t['least_spare']:.0f}%" if t["lifts_off"] else "does not lift off"))
K.RHO0 = 1.225
print(f"\n4. SPRAY NUMBER, load / (bottom width x forebody length squared), t/m3: {8.618 / (2.006 * 8.016 ** 2):.3f}. NACA TN 1524 calls 0.103 excessive; member 1 allowed up to 0.081. Lower is better")
