"""The sums behind frontier.md: how big is each unsolved problem? Standard Python, under a second.

    python3 docs/research/breakthrough-think-tank/frontier_sums.py      prints and writes frontier_sums.json

Every input is an estimate or a textbook value unless a source is named. These are first sums that set targets, not designs.
"""
import json, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent; R = 8.314; F = 96485; out = {}
def say(k, v, unit, note): out[k] = dict(value=float(f"{v:.3g}"), unit=unit, note=note)

# 1 carbon tank: energy that opens a crack in one ply when it is cooled to 20 K
E2, strain, tough = 10e9, .0065, 100.      # sideways stiffness Pa, sideways stretch forced by the other plies, energy a crack needs J/m2 (all est)
for t in (.13, .05): say(f"crack energy, {t} mm ply", 1.12 ** 2 * math.pi * (E2 * strain) ** 2 * t / 2e3 / E2, "J/m2", f"a crack grows above about {tough:.0f} (est)")
say("ply thickness where cracks start", 2e3 * tough * E2 / (1.12 ** 2 * math.pi * (E2 * strain) ** 2), "mm", "from the same sum")
# 2 sealed island stop
say("closed hold, 821 kg, from 1.2 to 3 bar", 821 * 44e3 / 1964 / 3600, "h", "44 kJ/kg (CoolProp, card HF-007), 1,964 W (AP-026), perfectly mixed")
# 3 aluminium plates: metal ions against the membrane's acid sites
ions = 1e-6 * 5000 * 3600 / F; sites = 10e-4 * 2.0 * 1e-3       # 1 uA/cm2 for 5,000 h; membrane 10 um, 2 g/cm3, 1 mmol acid per g (est)
say("aluminium charge released / acid sites", ions / sites, "times", "if every ion stayed in the membrane, at the usual 1 uA/cm2 target for 5,000 h")
# 4 cells: voltage and efficiency
say("cell voltage for 52% net", .52 / .98 / .92 * 1.253, "V", "98% of the hydrogen used, 8% of the power spent on pumps and compressors (est)")
# 5 evaporative cooling
h2 = 2308 / .52 / 120000; water = 9 * h2; heat = 1900
say("water made at full power", water * 3600, "kg/h", "9 kg per kg of hydrogen"); say("water to boil for all the heat", heat / 2300 * 3600, "kg/h", "2,300 kJ/kg near 80 C"); say("share of heat its own water can carry", 100 * water * 2300 / heat, "%", "if all of it evaporates")
# 6 air supply at height
p0, T0, cp, g = 51e3, 268., 1005., .2857
air = 1700 / .52 / 120000 * 8 * 2 / .232
def comp(p, eta=.76): return air * cp * T0 * ((p / p0) ** g - 1) / eta / 1000
def turb(p, T, eta=.80): return air * 1080 * T * (1 - (p0 / (.93 * p)) ** .27) * eta / 1000
for T in (353, 430): say(f"compressor less turbine at 2 bar, exhaust {T - 273} C", comp(2e5) - turb(2e5, T), "kW", f"compressor alone {comp(2e5):.0f} kW; 1,700 kW of cruise power, twice the air needed")
# 7 radiator: what flight speed can give back
M = 78 / math.sqrt(1.4 * 287 * T0); say("largest share of heat that ram air can turn into push", 100 * (1 - (1 + .2 * M * M) ** -1), "%", f"Mach {M:.2f}")
say("cooling air at 1,000 kW, 60 C rise", 1000 / 1.005 / 60, "kg/s", ""); say("cooling air at 1,000 kW, 120 C rise", 1000 / 1.005 / 120, "kg/s", "needs coolant near 160 C")
# 8 motor
say("heat in one 12 kW/kg motor at 1,394 kW", 1394 * (1 / .965 - 1), "kW", "at 96.5% with inverter (est)"); say("mass of that motor", 1394 / 12, "kg", "")
# 9 superconducting stator: cold on offer
flow = 821 / 9 / 3600; say("cold on offer at 20 K in cruise", flow * 446, "kW", "boiling 91 kg/h"); say("largest loss at 20 K, both motors", 100 * flow * 446 / 1600, "% of 1,600 kW", ""); say("cold on offer up to 300 K", flow * 4400, "kW", "4.4 MJ/kg (est)")
# 10 sparks in small voids: Paschen's law for air
def paschen(p_torr, d_cm): return 365 * p_torr * d_cm / (math.log(15 * p_torr * d_cm) - math.log(math.log(1 + 1 / .01)))
for n, p in (("sea level", 760), ("5,400 m", 383)): say(f"voltage that sparks a 0.1 mm void, {n}", paschen(p, .01), "V", "Paschen's law, textbook constants")
# 11 shared network
for n in (2, 3, 4): say(f"power left after losing one of {n} sections", 2308 * (n - 1) / n, "kW", "a one-engine climb needs about 1,450 to 1,500 (card EN-025)")
# 12 recuperated turboprop: plain gas-cycle sum at cruise
def cycle(pr, eps, T4=1350., loss=.0):
    t2 = T0 * (1 + (pr ** g - 1) / .82); T5 = T4 * (1 - .87 * (1 - (1 / (pr * .95 * (1 - loss))) ** .245)); t3 = t2 + eps * max(0, T5 - t2)
    w = 1148 * (T4 - T5) - cp * (t2 - T0); return w / (1148 * (T4 - t3)), t2, T5
plain = max((cycle(p, 0)[0], p) for p in range(4, 31)); now = cycle(17, 0)[0]; rec = max((cycle(p, .85, loss=.05)[0], p) for p in range(3, 31))
say("fuel saved by a recuperator, against a 17:1 engine", 100 * (1 - now / rec[0]), "%", f"best at {rec[1]}:1, 85% effective, 5% pressure loss, same turbine temperature, no weight or drag counted")
say("fuel saved by adding it to a 17:1 engine", 100 * (1 - now / cycle(17, .85, loss=.05)[0]), "%", f"compressor air {cycle(17, 0)[1]:.0f} K, exhaust {cycle(17, 0)[2]:.0f} K")
# 13 salt on a laminar wing
k = (.035 * 1.025 / 2.17) ** (1 / 3)
for h in (.1, .3): say(f"sea drop that dries to a {h} mm crystal", h / k, "mm", "3.5% salt; a crystal this tall trips the smooth flow (card AF-008)")
# 14 crash fire
say("hydrogen vapour from the whole tank at 290 K", 821 / 2.016e-3 * R * 290 / 101325, "m3", "burns when mixed at 4 to 75% with air")
# 15 many printers
def low(sd, n): return 1 - (1.282 + 1.645 / math.sqrt(n)) * sd                           # rough B-basis: 90% of parts, 95% sure, spread known
say("design strength with 5% spread", 100 * low(.05, 30), "% of average", "30 bars, one printer"); say("design strength with 15% spread", 100 * low(.15, 30), "% of average", "30 bars over many printers (spread est)")
for k, v in out.items(): print(f'{k:62s} {v["value"]:>9g} {v["unit"]:16s} {v["note"]}')
(HERE / "frontier_sums.json").write_text(json.dumps(dict(status="estimate, not approved for any use", sums=out), indent=1) + "\n")
