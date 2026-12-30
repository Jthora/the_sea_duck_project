"""AP-011: do sealed tanks, such as hydrogen tanks, help the aircraft stay afloat?

    source tools/setup/activate.sh
    python analysis/AP-011_slim-aircraft/flotation.py       about 30 s

Uses AP-010's floating code. A sealed volume keeps water out of a flooded space, whatever is inside it.
Fresh water, calm, no wind. "est" marks our own estimate. Screening only.
"""
import json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "AP-010_light-airframe"))
import numpy as np
import members as M
K = M.K; R = dict(status="estimate, not approved for any use")


class Part(K.Float):
    """Flooded spaces that keep a share of their volume dry."""
    keep = 0.
    def at(s, d, tan, xg, lost=()):
        full = s.h; s.h = full.copy()
        for x0, x1, z0, z1 in lost: s.h[np.ix_((s.x > x0) & (s.x < x1), (s.z > z0) & (s.z < z1))] *= s.keep
        try: return K.Float.at(s, d, tan, xg)
        finally: s.h = full
    def volume(s, lost): return sum(2 * s.h[np.ix_((s.x > a) & (s.x < b), (s.z > c) & (s.z < d))].sum() * s.dx * s.dz for a, b, c, d in lost)


# 1. The wide concept, which fails when its tail space floods together with a neighbour
p = K.load(); b = K.set_shape(p); _, Rr, *_ = K.inside(p); walls, hinge = Rr["watertight_bulkheads_x_m"], Rr["ramp_hinge_x_m"]; F = Part(b)
end = K.C.AFT[-1][0] * b; floor = Rr["hold_floor_above_keel_m"]; tail = (walls[-1], end, 0, 99); case = json.load(open(HERE.parent / "AP-005_closure/results/concept.json"))["details"]["balance layout"]["loadings"]["cargo in place, trip fuel"]; xg, zg = case["x"], 2.3
hold = (walls[1], hinge, floor, 99); six = (walls[-2], walls[-1], 0, floor); R["concept"] = {}
for name, other in (("space 6 + tail", six), ("hold + tail", hold)):
    need = None
    for k in np.arange(0, 1.001, .05):
        F.keep = 0; F2 = Part(b); base = F2.h.copy(); m = np.ix_((F2.x > tail[0]) & (F2.x < tail[1]), (F2.z > 0) & (F2.z < 99)); F2.h = base.copy(); F2.h[m] *= k; F2.keep = 0       # sealed share of the tail space only
        q = F2.balance(p["takeoff_kg"], xg, zg, (other,))
        if q and need is None: need = k; R["concept"][name] = dict(tail_space_m3=round(F.volume([tail]), 1), sealed_share_needed=round(float(k), 2), sealed_m3=round(float(k) * F.volume([tail]), 1), floats_at_deg=round(q["deg"], 1)); break
    if need is None: R["concept"][name] = "sealing the whole tail space is not enough"

# 2. The slim aircraft with its whole hull open to the sea
M.switch(); p = M.params("PROVEN"); b = K.set_shape(p); G = Part(b); hull = G.volume([(-1, 99, -1, 99)])
solid = 6200 / 2300 + .5                                   # m3, est: aluminium, steel and carbon average 2,300 kg/m3; 0.5 m3 of seats, tyres and equipment
c, t = p["wing_area_m2"] / p["span_m"], .15; wing = .68 * t * c * c * p["span_m"]       # section area about 0.68 x thickness x chord (est)
need = 8618 / 1000 - solid
R["slim, whole hull open to the sea"] = dict(hull_volume_m3=round(hull, 1), water_to_push_aside_m3=8.62, already_pushed_aside_by_the_materials_m3=round(solid, 1), still_needed_m3=round(need, 1), space_inside_the_wing_m3=round(wing, 1))

# 3. What could supply that volume. kg_per_m3 of outside volume; figures from the propulsion think tank unless marked
def row(what, inner_m3, outer_m3, kg, note): return dict(what=what, outside_m3=round(outer_m3, 2), weight_kg=round(kg), lift_afloat_kg=round(1000 * outer_m3 - kg), share_of_need=round(outer_m3 / need, 2), note=note)
lh = 42 / 70.8 / .9; side = (lh * 6 / math.pi) ** (1 / 3); lho = math.pi / 6 * (side + .16) ** 3
gas = 100 / 24.0; R["sources"] = [
    row("Liquid hydrogen, 42 kg, Shuttle-class tank", lh, lho, 42 + 103, "0.08 m of insulation and shell (est); 103 kg empty for 42 kg"),
    row("Hydrogen gas, 100 kg at 350 bar", gas, gas * 1.2, 100 + 1630, "24 kg/m3 at 350 bar; walls add 20% (est); 1,630 kg of cylinders installed"),
    row("Sealed foam blocks", need, need, 30 * need, "30 kg/m3 closed-cell foam (est)"),
    row("Sealed dry bays in the wing", need, need, .8 * need, "0.8 kg/m3 for sealing (est). The wing must leak nowhere"),
    row("Gas bags that inflate when wet", need, need, 7 * need, "7 kg/m3 with bottle (est)")]
R["hydrogen_gas_lift_in_air_kg_per_kg"] = round(1.225 / .0852 - 1, 1)      # 15 C, sea-level pressure

# 4. The slim aircraft with AP-011's balance: every pair of neighbouring spaces flooded, then the worst pair with sealed foam or tanks under the rear deck
import balance as B                                          # sets nothing by itself
M.WHEEL_LIMIT = 34.5; rows = [q for q in B.run(1.10, 34.5, .20) if q["kg"] >= 8100]; p = M.params("PROVEN", nose_cut_m=1.10); b = K.set_shape(p); Rr = K.inside(p)[1]; F = Part(b)
walls, floor, end = Rr["watertight_bulkheads_x_m"], M.FLOOR, K.C.AFT[-1][0] * b; ed = [0] + walls + [end]
cells = {f"space {i + 1}": (q, r_, 0, floor if q >= walls[1] - 1e-6 and r_ <= M.HINGE + .01 else 99) for i, (q, r_) in enumerate(zip(ed, ed[1:]))}; names = list(cells); cells["hold"] = (walls[1], M.HINGE, floor, 99)
pairs = list(zip(names, names[1:])) + [("hold", n) for n in names[1:]]; cgs = sorted({(q["x"], q["z"]) for q in rows}); cg = cgs[-1]; res = {}
for a, c in pairs:
    for x, z in (cgs[0], cg):
        q = F.balance(8618, x, z, (cells[a], cells[c])); d = None if q is None else round(q["deg"], 1); k = f"{a} + {c}"; res[k] = d if k not in res or d is None else (max(res[k], d, key=abs) if res[k] is not None else None)
worst = max((k for k in res if res[k] is not None), key=lambda k: abs(res[k])); spaces = [cells[n] for n in worst.split(" + ")]; cure = []
for share in (0, .2, .4, .6, .8): F.keep = share; q = F.balance(8618, *cg, spaces); cure.append(dict(sealed_share=share, sealed_m3=round(share * F.volume(spaces), 1), foam_kg=round(30 * share * F.volume(spaces)), rest_deg=round(q["deg"], 1)))
R["slim, two spaces flooded, 8,618 kg"] = dict(walls_x_m=[round(v, 2) for v in ed], pairs=len(res), pairs_that_float=sum(v is not None for v in res.values()), angle_by_pair_deg=res, worst_pair=worst, worst_pair_with_sealed_volume=cure)
(HERE / "results/flotation.json").write_text(json.dumps(R, indent=1, default=float) + "\n"); print(json.dumps(R, indent=1, default=float))
