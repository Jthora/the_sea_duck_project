"""AP-028: does the wing strut pay, and what do the 35.2 m wing and the folding wheels weigh?

    source tools/setup/activate.sh
    python analysis/AP-028_wing-and-wheels/weigh.py       about 15 seconds; writes results/weigh.json

Wing metal: AP-008's sizing with AP-024's 15 load cases, both only read. New here: the strut has the size that is drawn, it stretches under load,
and its joints and drag are counted. Cargo: AP-022's generator. est = our estimate. Not for design: nothing here may be built.
"""
import inspect, json, math, pathlib, sys
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; UP = HERE.parent; ROOT = UP.parent
sys.path[:0] = [str(UP / "AP-024_long-wing"), str(UP / "AP-022_generator-2"), str(UP / "AP-023_part-by-part-weight"), str(ROOT / "validation/V-17_part-weights"), str(UP / "AP-011_slim-aircraft")]
import loads as L, generate2 as G2, method as M, aircraft as KNOWN, legs as LEGS
Z, X = L.Z, G2.X; METAL, CARBON = "metal", "carbon 2026"
DRAWN = dict(strut_split=1, strut_thick=.115)      # models/large/large.py: one strut a side, chord 0.46 m, 25% thick. AP-024 weighed two, 0.07 m thick

# ---------------------------------------------------------------- a strut that stretches
def stretchy():
    t = inspect.getsource(Z.wing)
    for a, b in (('cs["lift_n"] * W * G', 'cs["lift_n"] * cs.get("kg", W) * G'), ('a["fuel_kg"] / 2', 'cs.get("fuel_kg", a.get("fuel_kg", 0)) / 2'), ('if a.get("fuel_kg") and', 'if a.get("fuel_y") and'), ('R = fl(Ms) / fl(unit)', 'R = fl(Ms) / (fl(unit) + a.get("strut_give", 0))')):
        assert t.count(a) == 1, a; t = t.replace(a, b)
    n = dict(vars(Z)); exec(t, n); return n["wing"]
WING = stretchy()


def wing(a, mat, stretch=True, joints=0.):
    """Whole wing in kg. The strut's give is found by repeating the sum with the metal area it ended up with."""
    m = Z.MAT[mat]; give = 0.
    for _ in range(12 if stretch and a.get("strut_y") else 1):
        r = WING({**a, "cases": [dict(c) for c in a["cases"]], "strut_give": give}, m)
        if not a.get("strut_y"): break
        area = r["strut_kg"] / Z.NONOPT / 2 / m["rho"] / r["strut_len"]; new = r["strut_len"] / (m["E"] * area * math.sin(a["strut_angle"]) ** 2)      # one side, m per N at the wing
        if abs(new - give) < .01 * new: break
        give = new
    st = r.get("strut_kg", 0.); return dict(total=r["kg"] + (joints if st else 0), wing=r["kg"] - st, struts=st, joints=joints if st else 0, pull_kN=r.get("strut_tension_kN", 0) / 1.5, push_kN=r.get("strut_push_kN", 0) / 1.5, peak_kNm=r["peak_moment"] / 1e3)


def moved(a, y):
    """The strut's foot stays; its top moves to y."""
    rise = math.tan(a["strut_angle"]) * (a["strut_y"] - a["y_side"]); return {**a, "strut_y": y, "strut_angle": math.atan(rise / (y - a["y_side"]))}
def bare(a): return {k: v for k, v in a.items() if not k.startswith("strut")}


# ---------------------------------------------------------------- cargo, with the wing's weight and the strut's drag swapped
KEEP = dict(weigh=X.weigh, drag=X.drag); SWAP = dict(kg=0., m2=0.); SEEN = {}; EXTRA = None
def _drag(p, b, lam, d): SEEN.update(p=p, b=b, lam=lam); return KEEP["drag"](p, b, lam, d) + SWAP["m2"]
X.drag = _drag
def trip(empty, m2=0.):
    import latest as N
    G2.WHATIF["more_kg"] = 0.; SWAP["m2"] = m2; r = G2.one(17000, G2.named("CT7-9C"), 12, **N.EXTRA); G2.WHATIF["more_kg"] = (empty - r["empty_kg"]) / 17000; r = G2.one(17000, G2.named("CT7-9C"), 12, **N.EXTRA); G2.WHATIF["more_kg"] = 0.; SWAP["m2"] = 0.
    c = G2.cargo(r["trips"]); return dict(empty_kg=r["empty_kg"], expected=c[1], strict=c[0], bad_day=c[2])


def strut_drag(length, chord, tc, jury=False):
    """AP-007's own strut sum, with its fillets and its two allowances for missing parts. A mid-length brace is taken as 0.02 m2 (est)."""
    base = dict(condition=dict(kt=130, alt_m=3048, kg=17000), engines=dict(n=2, kw=1305., type="turboprop", prop_m=3.59), span_m=35.2, wing_area_m2=103.)
    f = lambda s: X.M.D7.drag({**base, "struts": s})[2]; return 2.6 / 2.388 * 1.15 * (f([dict(name="wing struts", n=2, length_m=length, chord_m=chord, tc=tc, ends=2, faired=1)]) - f([])) + (.02 if jury else 0)


# ---------------------------------------------------------------- AP-001's wing formula, with no saving for a strut
def formula(kg, span, S, kt, taper, tc, fuel, n_ult):
    W, B, S = kg / Z.LB, span / Z.FT, S / Z.FT ** 2; return .036 * S ** .758 * (fuel / Z.LB) ** .0035 * (B * B / S) ** .6 * (kt * kt / 295) ** .006 * taper ** .04 * (100 * tc) ** -.3 * (n_ult * W) ** .49 * Z.LB
REAL = {  # published wing kg; braced; formula inputs. V-14, V-17 and V-19. Speed and fuel barely matter to this formula. The Do X is without its small upper wing
 "PBY-5A": (2060.8, True, (13263, 31.7, 130.06, 105, .667, .18, 4763, 4.07)), "Do X": (7559.4 - 18 * 30.2, True, (46000, 48, 456, 95, 1, .135, 450, 5)),
 "CV-600": (1845.1, False, (20956, 27.97, 75.9, 215, .35, .15, 4711, 3.79)), "C-130A": (4804.9, False, (48988, 40.36, 168, 230, .44, .147, 17000, 4.5)), "C-130E": (5283., False, (70307, 40.36, 168, 230, .44, .147, 28000, 3.75))}


def main():
    G2.ready(); out = dict(status="estimate, not approved for any use"); _, a, _ = L.setup("long"); D = {**a, **DRAWN}
    # 1. the PBY-5A's struts weigh 225.4 lb. Its struts were 0.07 m thick in our file, which was an estimate
    k = dict(KNOWN.KNOWN["PBY-5A"]["wing"]); vc, vd, n = k.pop("VC_kt"), k.pop("VD_kt"), k.pop("limit_n"); k["cases"] = [dict(lift_n=n, inertia_n=n, VD=vc, cm=.05), dict(lift_n=1, inertia_n=1, VD=vd, cm=.05), dict(lift_n=.67, inertia_n=k.pop("landing_n"))]
    out["PBY_5A"] = dict(published_struts_kg=102.2, published_wing_kg=2060.8, by_strut_thickness_m={t: {q: round(v) for q, v in wing({**k, "strut_thick": t}, "metal 1941", s).items()} for t, s in ((.07, False), (.10, False), (.12, True))}, without_struts=round(wing(bare(k), "metal 1941")["total"]))
    # 2. our wing
    pull = 560e3 * 1.5; tie = pull / Z.MAT[METAL]["ten"] * 2.1 * 2780 * Z.NONOPT; J = round(tie + 24)      # a tie across the 2.1 m hull floor for the struts' outward pull, and 24 kg of rib and frame reinforcement (est)
    cases = {"AP-024: two thin struts a side, 0.07 m, stiff": (a, False, 0), "As drawn, 0.115 m, stiff": (D, False, 0), "As drawn, stretches": (D, True, 0), "As drawn, stretches, with joints": (D, True, J), "No strut": (bare(a), False, 0), "No strut, wing 17% thick": ({**bare(a), "tc": .17}, False, 0),
             **{f"Strut meets the wing at {y} m": (moved(D, y), True, J) for y in (5.5, 7.5, 8.5, 9.5)}, "Strut at 8.5 m, 0.16 m thick": ({**moved(D, 8.5), "strut_thick": .16}, True, J)}
    R = out["wing_kg"] = {}
    for n, (x, s, j) in cases.items(): me, ca = wing(x, METAL, s, j), wing(x, CARBON, s, j * .75); R[n] = dict(metal={q: round(v) for q, v in me.items()}, carbon={q: round(v) for q, v in ca.items()}, half_of_carbon_saving=round((me["total"] + ca["total"]) / 2))
    out["joints_kg"] = dict(total=J, tie_across_hull=round(tie))
    # 3. drag
    ln = (a["strut_y"] - a["y_side"]) / math.cos(a["strut_angle"]); in_gen = strut_drag(3.8 * 1.1839, .40, .25); real = strut_drag(ln, .46, .25, True); out["strut_drag_m2"] = dict(in_generator=round(in_gen, 3), as_drawn_with_mid_brace=round(real, 3), length_m=round(ln, 2))
    # 4. cargo: strut against none, at the most likely and the planning weight
    w = R["As drawn, stretches, with joints"]["half_of_carbon_saving"]; bare_w = R["No strut"]["half_of_carbon_saving"]; T = out["cargo"] = {}
    for n, e in (("most likely", 10563.), ("planning", 11640.)): T[n] = dict(strut_as_drawn=trip(e, real - in_gen), no_strut=trip(e + (bare_w - w) * 1.09, -in_gen))      # 1.09: the generator's own growth and transport-rule shares
    far = moved(D, 8.5); fl = (8.5 - a["y_side"]) / math.cos(far["strut_angle"]); fd = strut_drag(fl, .64, .25, True); fw = R["Strut at 8.5 m, 0.16 m thick"]["half_of_carbon_saving"]; out["strut_drag_m2"]["at_8.5_m"] = round(fd, 3); T["most likely"]["strut_at_8.5_m"] = trip(10563. + (fw - w) * 1.09, fd - in_gen)
    thick = R["No strut, wing 17% thick"]["half_of_carbon_saving"]; T["most likely"]["no_strut_17_percent_thick, extra wing drag not counted"] = trip(10563. + (thick - w) * 1.09, -in_gen)
    for n, me, ca in (("metal", "metal", "metal"), ("carbon", "carbon", "carbon")): T["most likely"]["no_strut, all " + n] = trip(10563. + (R["No strut"][me]["total"] - R["As drawn, stretches, with joints"][me]["total"]) * 1.09, -in_gen)
    x, y = trip(10563., .1), trip(10563.); T["worth_of_0.1_m2"] = y["expected"] - x["expected"]; T["worth_of_100_kg"] = y["expected"] - trip(10663.)["expected"]
    # 5. the formula on real wings
    out["published_over_formula"] = {n: dict(braced=b, ratio=round(kg / formula(*v), 2)) for n, (kg, b, v) in REAL.items()}; f = formula(17000, 35.162, 103.03, 130, .6553, .15, 4800, 1.5 * 2.605); out["formula_for_our_wing"] = dict(no_correction=round(f), generator_with_strut=round(f * X.K.FACTORS["wing"] * .82 * X.M.multiplier("PROVEN", "wing")), generator_without=round(f * X.K.FACTORS["wing"] * X.M.multiplier("PROVEN", "wing")), factor=round(X.K.FACTORS["wing"], 3), carbon=round(X.M.multiplier("PROVEN", "wing"), 3))
    # 6. arms of the folding wheels, sized from loads: the PBY-5A's against its published weight, then ours
    def arms(kg, track, steel): LEGS.W, LEGS.TRACK_A, LEGS.STEEL = kg, track, steel; r = LEGS.arms(); return dict(arm_m=round(r["arm_m"], 2), both_sides_kg=round(2 * r["side_kg"]["arms, shock absorber, upright"]))
    out["arms"] = dict(PBY_5A=dict(**arms(13263, 5.1, 1.24e9), published_kg=round(1490.8 * Z.LB - .0165 * 13263)), ours=arms(17000, 4.3, 1.79e9), ours_from_PBY_share=round(.0215 * 17000 * 1.28))
    # 7. the whole aircraft: AP-023's table with this wing in it, then where the planning weight really differs
    del sys.modules["loads"]; sys.path.insert(0, str(UP / "AP-020_large-hull-water"))      # AP-020 and AP-024 both call a file loads.py
    import weigh17 as W; rows, _, mat = W.table(35.162); now = R["As drawn, stretches, with joints"]; old = rows["Wing with struts"]; out["AP_023_wing_kg"] = dict(carbon=round(mat["wing_carbon"]), metal=round(mat["wing_metal"]), likely=round(old["likely"])); STRIPS = 31      # AP-022 latest.py: spray strips and hull frames
    groups = {k: round(v["ap022"] - v["likely"]) for k, v in rows.items()}; groups["Wing with struts"] = round(old["ap022"] - now["half_of_carbon_saving"]); out["planning_minus_likely_kg"] = groups; before = W.total(rows)
    old.update(low=now["carbon"]["total"] / 1.12, likely=now["half_of_carbon_saving"], high=now["metal"]["total"] * 1.15)      # low: as heavy a sum as on the Do X, all carbon counted. high: no carbon saving, and the 15% pass mark
    n, lo, hi = W.total(rows); out["whole_aircraft_kg"] = dict(before=[round(q + STRIPS) for q in (before[1], before[0]["likely"], before[2])], now=[round(q + STRIPS) for q in (lo, n["likely"], hi)], order="low, most likely, high; with spray strips"); out["wing_range_kg"] = [round(old[q]) for q in ("low", "likely", "high")]
    out["cargo_at_new_weights"] = {q: trip(kg + STRIPS, real - in_gen) for q, kg in (("low", lo), ("most likely", n["likely"]), ("high", hi))}
    wh = rows["Folding wheels, all of it"]; out["wheels_range_kg"] = [round(wh["likely"] - out["arms"]["ours_from_PBY_share"] + 1.0 * out["arms"]["ours"]["both_sides_kg"] * out["arms"]["PBY_5A"]["published_kg"] / out["arms"]["PBY_5A"]["both_sides_kg"]), round(wh["likely"]), round(wh["high"])]
    (HERE / "results").mkdir(exist_ok=True); (HERE / "results/weigh.json").write_text(json.dumps(out, indent=1, default=float) + "\n"); print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__": main()
