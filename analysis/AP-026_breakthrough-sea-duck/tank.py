"""AP-026: weigh a liquid hydrogen tank system from its shape, and check the method on the two tanks that have flown.

    python analysis/AP-026_breakthrough-sea-duck/tank.py       under a second; writes results/tanks.json

Everything is our estimate unless a source is named. Standard Python only.
"""
import json, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
RHO_LH2 = 67.0       # kg/m3, saturated liquid near 2 bar; 70.8 at 1 bar
BOIL = 446e3         # J/kg to boil liquid hydrogen
MAT = dict(al_li_2195=(590e6, 2710), al_2219=(455e6, 2840), inconel_718=(1240e6, 8190))      # room-temperature ultimate strength Pa, density kg/m3 (handbook values; all are stronger when cold)


def vessel(r, length, p_ult, mat, gauge):
    """Mass in kg of a cylinder of radius r and straight length `length` with round ends. length 0 is a sphere."""
    s, rho = MAT[mat]; area = 2 * math.pi * r * length + 4 * math.pi * r * r
    t = max(p_ult * r / s if length else p_ult * r / (2 * s), gauge); return area * t * rho * 1.25, area      # est: +25% for welds, rings, sump and baffles


def tank(h2, d, foam=.08, vacuum=False, p_ult=.4e6, mat="al_li_2195", gauge=1.6e-3, place="pod", fineness=4.0):
    """h2 = usable kg. d = inside diameter, m. p_ult = burst pressure: 2 bar above outside air, times 2 (est).
    Returns the parts in kg, the share of hydrogen in the complete system, heat leak and outside size."""
    v = h2 * 1.04 / RHO_LH2 * 1.03; r = d / 2; length = max(0., (v - 4 / 3 * math.pi * r ** 3) / (math.pi * r * r))      # 4% never used, 3% gas space
    if length == 0: r = (v / (4 / 3 * math.pi)) ** (1 / 3)
    shell, area = vessel(r, length, p_ult, mat, gauge); parts = dict(inner_vessel=shell)
    if vacuum:                                                     # outer shell must hold off one atmosphere: est 6 kg/m2 stiffened aluminium; 30 layers of reflective blanket
        ro = r + .04; parts.update(blanket=1.2 * area, outer_shell=6 * (2 * math.pi * ro * length + 4 * math.pi * ro * ro)); leak = 1.0 * area; ro += .01
    else:                                                          # closed-cell foam 38 kg/m3, 0.015 W/m/K from 20 to 300 K (est), with a sealed skin of 0.6 kg/m2 against salt and moisture
        ro = r + foam; mid = r + foam / 2; amid = 2 * math.pi * mid * length + 4 * math.pi * mid * mid; aout = 2 * math.pi * ro * length + 4 * math.pi * ro * ro
        parts.update(foam=38 * foam * amid, sealed_skin=.6 * aout); leak = .015 * 280 * amid / foam
    parts["valves_pumps_sensors"] = 75 + .03 * h2                  # est: HEAVEN's equipment, which its makers expect to grow little with size
    parts["mounts"] = .03 * (h2 * 1.04 + sum(parts.values()))     # est: straps and fittings for 9 g forward in an emergency landing (14 CFR 25.561)
    out = 2 * ro + .1; long_ = length + 2 * ro + .1
    if place == "pod":                                             # streamlined pod above the wing: nose and tail cones beyond the tank, composite skin 2 kg/m2, short pylon 25 kg
        L = max(long_ + .8 * out, fineness * out); wet = .80 * math.pi * out * L; parts.update(pod_skin=2. * wet, pylon=25.); geo = dict(pod_length_m=L, pod_diameter_m=out, pod_wet_m2=wet)
    elif place == "hull":                                          # inside the top of the hull: a gas-tight bay with vents and fans
        parts["sealed_bay_and_vents"] = 60 + 1.0 * (math.pi * out * long_); geo = dict(bay_length_m=long_, bay_diameter_m=out)
    else: geo = dict(outer_diameter_m=out, outer_length_m=long_)
    total = sum(parts.values()); return dict(h2_kg=h2, inside_d_m=round(d, 2), straight_m=round(length, 2), parts_kg={k: round(x) for k, x in parts.items()}, system_kg=round(total), share=round(h2 / (h2 + total), 3),
                                             heat_leak_w=round(leak), boil_kg_h=round(leak / BOIL * 3600, 1), **{k: round(x, 2) for k, x in geo.items()})


def pod_drag(g, q=1.3, v=85., nu=2.35e-5):
    """Drag area in m2: skin friction times a shape factor times interference (Raymer's method). Cruise at 5,400 m, 85 m/s true."""
    f = g["pod_length_m"] / g["pod_diameter_m"]; cf = .455 / math.log10(v * g["pod_length_m"] / nu) ** 2.58 * 1.1; ff = 1 + 60 / f ** 3 + f / 400
    return round(cf * ff * g["pod_wet_m2"] * q, 3)


def checks():
    """Known answers. Both figures were read before this was written, so neither is a blind test."""
    pe = tank(431, 2.44, foam=.13, mat="al_2219", place="none"); pe_v = pe["parts_kg"]["inner_vessel"] + pe["parts_kg"]["foam"] + pe["parts_kg"]["sealed_skin"]
    sh = tank(42, 1.05, vacuum=True, p_ult=3.0e6, mat="inconel_718", gauge=.5e-3, place="none"); sh_v = sh["parts_kg"]["inner_vessel"] + sh["parts_kg"]["blanket"] + sh["parts_kg"]["outer_shell"]
    return {"Phantom Eye tank, 2.44 m sphere, foam, no vacuum": dict(measured_kg=279.5, predicted_kg=round(pe_v), miss_pct=round(100 * (pe_v / 279.5 - 1)), measured_heat_w=620, predicted_heat_w=pe["heat_leak_w"], miss_heat_pct=round(100 * (pe["heat_leak_w"] / 620 - 1))),
            "Space Shuttle hydrogen tank, 42 kg, vacuum": dict(measured_kg=100, predicted_kg=round(sh_v), miss_pct=round(100 * (sh_v / 100 - 1)))}


def designs(h2=900):
    rows = {"Pod above the wing, foam (our design)": tank(h2, 1.8), "Pod above the wing, vacuum": tank(h2, 1.8, vacuum=True), "Two pods side by side, foam": tank(h2 / 2, 1.3),
            "Inside the top of the hull, foam": tank(h2, 1.5, place="hull"), "Lightest we can justify: 1.0 mm wall, 5 cm foam": tank(h2, 1.8, foam=.05, gauge=1.0e-3)}
    for k, r in rows.items():
        if "pod_length_m" in r: r["drag_m2"] = pod_drag(r) * (2 if "Two" in k else 1); r["drag_per_210kg_m2"] = round(r["drag_m2"] / (h2 / 210) ** (2 / 3), 3)
    c = checks(); miss = max(-v["miss_pct"] for v in c.values() if "miss_pct" in v) / 100      # the method weighed light; carry the larger miss as a heavier case
    k = "Pod above the wing, foam (our design)"; r = rows[k]; vessel_kg = sum(v for n, v in r["parts_kg"].items() if n in ("inner_vessel", "foam", "sealed_skin"))
    heavy = r["system_kg"] + miss / (1 - miss) * vessel_kg; rows[k + ", vessel as heavy as the checks suggest"] = dict(r, system_kg=round(heavy), share=round(h2 / (h2 + heavy), 3), note=f"vessel and foam +{100 * miss / (1 - miss):.0f}%")
    return rows, c


if __name__ == "__main__":
    rows, c = designs(); print(json.dumps(c, indent=1))
    for k, r in rows.items(): print(f'{k:62s} share {r["share"]:.3f} system {r["system_kg"]} kg heat {r["heat_leak_w"]} W boil {r["boil_kg_h"]} kg/h drag {r.get("drag_m2")} {r.get("pod_length_m")} x {r.get("pod_diameter_m")}')
    (HERE / "results/tanks.json").write_text(json.dumps(dict(status="estimate, not approved for any use", checks=c, designs=rows), indent=1) + "\n")
