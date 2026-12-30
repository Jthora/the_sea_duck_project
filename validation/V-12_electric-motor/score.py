"""Compares the saved predictions with the measured results. Written before the results were opened.   python validation/V-12_electric-motor/score.py"""
import csv, json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; read = lambda n: list(csv.DictReader(open(HERE / n)))


def score(torque, volts, eff, measured):
    """measured: dict with volts {rpm: V}, peak {A: Nm}, curve {A: [(deg, Nm)]}, eff {(rpm, Nm): %}."""
    P = {}
    for r in torque: P.setdefault(float(r["amps"]), []).append((float(r["electrical_degrees"]), float(r["torque_nm"])))
    v = {r: 100 * (p / measured["volts"][r] - 1) for r, p in ((float(x["rpm"]), float(x["volts_rms_line_to_neutral"])) for x in volts) if r in measured["volts"]}; k = {a: 100 * (max(t for _, t in P[a]) / m - 1) for a, m in measured["peak"].items()}
    def curve(a, deg, shift, flip):                     # torque repeats with opposite sign on the other half turn
        x = (np.asarray(deg) * flip + shift) % 360; back = x > 180; x = np.where(back, 360 - x, x); return np.where(back, -1, 1) * np.interp(x, *np.array(P[a]).T)
    top = max(measured["peak"].values()); err = lambda s, f: np.concatenate([curve(a, [d for d, _ in c], s, f) - [t for _, t in c] for a, c in measured["curve"].items()]); s, f = min(((s, f) for s in range(0, 360) for f in (1, -1)), key=lambda x: (err(*x) ** 2).mean()); e = err(s, f)
    g = {f"{r:.0f} rpm, {t:.0f} N m": float(x["efficiency_pct"]) - measured["eff"][(r, t)] for x in eff for r, t in [(float(x["rpm"]), float(x["torque_nm"]))] if (r, t) in measured["eff"]}
    R = dict(voltage=dict(average_error_pct=np.mean(np.abs([*v.values()])), errors=v), peak_torque=dict(errors_pct=k), torque_curve=dict(shift_deg=s, direction=f, typical_error_nm=np.sqrt((e ** 2).mean()), share_of_highest_pct=100 * np.sqrt((e ** 2).mean()) / top), efficiency=dict(average_error_points=np.mean(np.abs([*g.values()])), errors=g))
    R["passed"] = dict(voltage=R["voltage"]["average_error_pct"] <= 5, peak_torque=all(abs(x) <= 10 for a, x in k.items() if a >= 50), torque_curve=R["torque_curve"]["share_of_highest_pct"] <= 10, efficiency=R["efficiency"]["average_error_points"] <= 2); R["passed"]["all"] = all(R["passed"].values()); return R


def measured():
    M = dict(volts={}, peak={}, curve={}, eff={})
    for r in read("measured.csv"):
        x, y, k = r["x"], float(r["value"]), r["quantity"]
        if k == "volts": M["volts"][float(x)] = y
        elif k == "peak": M["peak"][float(x)] = y
        elif k == "curve": M["curve"].setdefault(float(x), []).append((float(r["y"]), y))
        elif k == "efficiency": M["eff"][(float(x), float(r["y"]))] = y
    return M


if __name__ == "__main__": R = score(read("prediction_torque.csv"), read("prediction_voltage.csv"), read("prediction_efficiency.csv"), measured()); (HERE / "result.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); print(json.dumps(R, indent=1, default=lambda x: bool(x) if isinstance(x, np.bool_) else round(float(x), 2)))
