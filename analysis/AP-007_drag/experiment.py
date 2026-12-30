"""Predicted force on a 1:12 hull model in 25 m/s of air: something a printer, a leaf-blower-sized fan tunnel or a car roof rig can check. python3 experiment.py"""
import copy, json, math
import drag as D
SCALE, V = 12, 25.; rho, mu, _ = D.air(0); q = .5 * rho * V * V
def force(h, edge):
    h = copy.deepcopy(h)
    if edge: h["base_m2"] *= .3; h["wet_m2"] += 6; h["length_m"] += .8
    A, L = h["frontal_m2"] / SCALE ** 2, h["length_m"] / SCALE; re = rho * V * L / mu
    plain = h["wet_m2"] / SCALE ** 2 * D.cf(re) * D.body_ff(L / math.sqrt(4 * A / math.pi))
    cda = plain * (1 + D.k("step") + D.k("chines")) + D.k("upsweep") * math.atan(h["rise_m"] / h["aft_m"]) ** 2.5 * A + D.k("base") * h["base_m2"] / SCALE ** 2 + h["windscreen_m2"] * h["windscreen_cd"] / SCALE ** 2
    return q * cda, re, L, A
for n in ("concept", "best_candidate"):
    h = next(b for b in json.load(open(D.HERE / f"inputs/{n}.json"))["bodies"] if b["name"] == "hull"); (a, re, L, A), (b, *_) = force(h, 0), force(h, 1)
    print(f"{n}: model {L:.2f} m long, frontal {1e4 * A:.0f} cm2, Reynolds {re / 1e6:.1f} million (full size about {3.58 * h['length_m']:.0f}). Hull alone, sand strip near the nose, level:\n"
          f"   as drawn {a:.2f} N (range {.8 * a:.1f} to {1.25 * a:.1f}); rear end drawn to an edge {b:.2f} N; saving {a - b:.2f} N or {100 * (a - b) / a:.0f}% (range {50 * (a - b) / a:.0f} to {200 * (a - b) / a:.0f}%)")
