# Building solar cells into the skin

*Research report. Started 2026-12-29 16:40 CST, finished 2026-12-29 16:52 CST. Later corrections are in [decisions](../../decisions.md).*

Yes, cells can be built into the skin. For a first crewed aircraft we recommend removable solar tiles over an unbroken skin, on 4 to 8 m² of hull roof. Nothing solar should sit over a fuel tank.

With middle values, no silicon build pays for its own weight in cruise. A very light one could, narrowly. Others must earn their place through parked charging and emergency power.

[panel-designs.csv](panel-designs.csv) holds every layer and assumption. Numbers without a link are our estimates.

## Four builds

Values are low, **middle** and high, including glue, wiring, controllers and edges.

| Build | Added thickness | kg/m² | Materials, $/m² | Weight of 34 m² |
|---|---|---|---|---|
| **A.** Bought flexible panel, glued inside a tapered border | 2.7 mm | 2.4, **3.4**, 4.8 | 450, **1,300**, 2,400 | 116 kg |
| **B.** Thin cell sheet, glued to finished printed skin | 1.4 mm | 1.2, **2.1**, 3.4 | 400, **900**, 2,500 | 72 kg |
| **C.** Removable tile with a drained air gap | 10 mm, flush in its frame | 2.3, **4.1**, 6.5 | 700, **1,700**, 4,000 | 138 kg |
| **D.** Build B with gallium-arsenide cells (better, very costly) | 0.8 mm | 0.8, **1.3**, 2.1 | 10,000, **21,000**, 40,000 | 45 kg |

A [2002 glider bulletin](https://www.alexander-schleicher.de/wp-content/uploads/2015/04/2002_TM01_D.pdf) lists two glued panels at 0.34 kg, or 2.9 kg/m² with their controller. Turin researchers built bare cell sheets of [0.86 to 1.84 kg/m²](https://www.mdpi.com/2673-4591/90/1/57).

At 115 knots and 3,000 m, in daylight:

| Watts per m², middle case | A | B | C | D |
|---|---|---|---|---|
| Panel makes | 92 | 109 | 101 | 140 |
| Carrying it costs | 215 | 133 | 256 | 83 |
| Edge steps cost | 30 | 11 | 19 | 8 |
| **Net in cruise** | **-153** | **-36** | **-174** | **+49** |
| Net, worst to best case | -562 to -8 | -227 to +92 | -475 to +13 | -103 to +177 |

A bare 2.7 mm step would cost about 100 W/m², roughly all that build A makes. Aim for 0.3 mm or less, behind the front spar (the wing's main beam).

## What cracks the cells

In [published tests](https://infoscience.epfl.ch/record/139048), thin cells broke at 221 MPa on average, and one in 20 at 136 MPa. That is about 0.13% and 0.08% stretch. For one break in 1,000 cells, we calculate about 0.03%.

Flight mostly squeezes an upper wing skin, which cells tolerate better. Stretch comes from downward loads and hot skin growing faster than silicon.

| Skin, 60 °C above bonding temperature | Heat | Downward limit load | Total stretch |
|---|---|---|---|
| Carbon composite | 0.002% | 0.108% | 0.11% |
| Glass composite | 0.056% | 0.108% | 0.16% |
| Printed aluminium | 0.110% | 0.068% | 0.18% |

Plain printed plastic exceeds 0.34% from heat alone. Rigid gluing would break many cells, and soft glue helps only when tiles are short:

| Tile length and glue thickness | Share of skin stretch reaching the cells |
|---|---|
| 1 m, 0.3 mm | 85, **95**, 99% |
| 0.3 m, 1 mm | 8, **16**, 28% |

Use tiles of 0.3 m or less along the span, on about 1 mm of soft silicone. For build B, that adds about 0.8 kg/m². Turin's lighter answer lets the cells slide.

## Problems, solutions and tests

| Problem | Solution | Test that would prove it |
|---|---|---|
| **Heat.** Parked panel skin reaches 47, **77**, 101 °C; clean white paint 30, **47**, 68 °C (calculated) | Air gap in build C. The glider bulletin heat-cures carbon skins, for example 3 hours above 100 °C | Load a sample at 100 °C |
| **Printed parts age or soften.** Five hours at 160 °C cut one aluminium alloy's [stretch before breaking by 60%](https://www.osti.gov/biblio/22804926). PLA plastic softens near 50 °C | Heat-treat metal; high-temperature plastic for tiles only | Pull samples after 1,000 hours at 100 °C |
| **Fuel vapour** warms under dark skin | No panels or wire holes over tanks | Heat a mock tank |
| **Slots weaken skin.** Cutting 1 mm from 3 mm raises stress 1.5 to 3.8 times | Build a border upward; keep structural skin whole | Bend cut and uncut samples to failure |
| **Salt water** enters edges | Sealed edges, drains, no aluminium touching copper | 1,000 hours of salt mist, then peel |
| **Spray slam and suction.** About 20 kPa from solid water at 70 knots on a 10° slope; 13 kPa suction at 200 knots | Fasteners plus seal, not glue alone | Water jet and vacuum pull at 1.5 times load |
| **Hail.** Flexible samples [lost 21 to 41% of power](https://www.energy.gov/sites/default/files/2014/01/f7/pvmrw13_ps2_westpak_brown.pdf) in a hail test | Stiff tile, thin layer behind cells, spare tiles | 25 mm ice at 23 m/s, then 33 m/s for flight |
| **Lightning** | Keep metal mesh; surge protection; avoid wing tips and nose | Laboratory strikes |
| **Fire and arcs.** Bendable panels with too few bypass diodes were [recalled after 11 overheating reports](https://recalls-rappels.canada.ca/en/alert-recall/rng-group-inc-recalls-100w-monocrystalline-bendable-solar-panel) | More diodes, under 60 V, cut-off at each tile, nonburning layer beneath | Shade one cell in full sun; force an arc |
| **Static and walking** | Clear drain coating or metal border; cell-free walkway | Measure charge in blown dust; 100 kg on one heel |
| **Hidden damage and repair** | Removable tiles, none over joints | Swap one in 15 minutes and find a planted crack |

A bypass diode carries current around a shaded cell. In a crack photo, sound cells glow.

## What others learned

- **Gliders:** the bulletin allows a moulded recess in new fuselages and treats panels as a major change.
- **Solar aircraft:** SolarStratos has [flown over 100 hours](https://www.csem.ch/en/annual-report/2025/reaching-the-stratosphere-on-solar-power/) on over 20 m² of flexible modules. A wing broke in a 2018 ground test; we found no cause.
- **Small drones:** cells [cracked over a joint inside the wing](https://www.icas.org/icas_archive/icas2024/data/papers/icas2024_1132_paper.pdf).
- **Boats:** one tester's panels [lost over half their output in three years](https://www.practical-sailor.com/marine-electronics/testing-cigs-solar-panels-are-most-of-us-holding-onto-an-inferior-technology/). A reader's roof cracked under glued panels.
- **Cars:** Sono's car, with cells moulded into plastic body panels, was cancelled.

## Patents

[US 10,573,772](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10573772) claims an uncrewed aircraft with cells cured together with the composite under a directly applied clear coating. Builds B and C avoid the shared cure by gluing a finished sheet to finished skin. [US 9,595,910](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9595910) requires rotating cells; ours are fixed.

We could not read the claims of US 9,957,037, 10,407,153, 10,411,642 or 9,650,148. A patent lawyer should check them before step 4.

## Test plan

| Step | Budget | Work | Pass mark |
|---|---|---|---|
| 1. Kitchen bench | About $245 | 12 cells, film, three glues, skin strips, thermometer, lamp. Bend, heat to 90 °C, soak in salt water, drop a 100 g ball from 2 m | Under 5% power loss at 0.18% skin stretch |
| 2. Real tiles | $1,000 to 3,000 | Tiles of A, B and C on printed skin. A year by the sea; walking, hose and shading | Under 5% loss; weight within 10% |
| 3. Laboratory | $5,000 to 20,000 | Hail, lightning, fire and hot strength | No hole, flame or lost strength beneath |
| 4. Uncrewed seaplane | $3,000 to 8,000 | 0.3 m² on one wing, dummy on the other. 50 flights, 20 water landings, under local rules | Under 5% loss; no loose edge; measured drag |

## Changes for the shared inputs

- **Panel weight:** use 3.4 kg/m² (2.4 to 4.8) for glued panels, or 2.9 (1.2 to 4.0) for build B with thicker glue. The current low of 0.6 is a bare sheet. Use at least 0.8, only with gallium arsenide.
- **Efficiency:** 0.17 to 0.20 for silicon, 0.25 for gallium arsenide.
- **Edge drag:** add 0.0001 to 0.0002 m² per m² of panel.

## Still uncertain

Glue stiffness, skin stretch, controller weight and step drag matter most; all are estimates. Load-rule and textbook values need checking. Costs exclude labour and approval. We found no lightning test of solar skin. Gallium-arsenide weights, PLA temperature, the wing failure and Sono came from search excerpts.

## Run the numbers

From the project folder:

```bash
sed -n '/^```python/,/^```$/p' docs/research/solar-think-tank/2-skin-and-structure.md | sed '1d;$d' | python3 -
```

```python
import csv, json, math
P = "docs/research/solar-think-tank/panel-designs.csv"
I = json.load(open("models/energy/inputs.json")); C = ("low", "middle", "high")
rows = list(csv.DictReader(open(P)))
def a(item, c="middle", d="all"):
    return next(float(r[c]) for r in rows if r["item"].startswith(item) and r["design"] == d)
v = lambda n: I[n]["value"]
V, rho, g = 115 * 1852 / 3600, 0.909, 9.81          # 115 knots at 3,000 m
q = rho * V * V / 2; eff = v("propeller_efficiency") * v("electric_drive_efficiency")
carry = 2 * v("mass_kg") * g / (q * math.pi * v("span_m")**2 * v("span_efficiency")) * g * V / eff
drag = q * V / eff                                   # electrical W per m2 of drag area
print(f"Carrying 1 kg costs {carry:.0f} W; 1 m2 of drag area costs {drag/1000:.0f} kW")
for d in "ABCD":
    m = [sum(float(r[c]) for r in rows if r["record"] == "layer" and r["design"] == d) for c in C]
    make = [a("power eff", c, d) * a("sunlight in", c) * a("solar system", c) for c in C]
    step = [a("step left", c, d) / 1000 * a("drag of", c) * a("width of", c) * drag for c in C]
    net = [make[i] - m[2-i] * carry - step[2-i] for i in range(3)]   # worst, middle, best for solar
    print(d, "kg/m2 %.1f %.1f %.1f" % tuple(m), f"| makes {make[1]:.0f}, carry {m[1]*carry:.0f}, step {step[1]:.0f} W/m2",
          "| net %.0f %.0f %.0f" % tuple(net), f"| {v('usable_panel_area_m2')} m2 weighs {m[1]*v('usable_panel_area_m2'):.0f} kg")
def hot(absorb, c, take=0, h=None, ta=None):         # heat balance, insulated underneath
    ta = a("air temp", c) if ta is None else ta; h = h or 5.7 + 3.8 * a("wind", c); lo, hi = ta - 30, 200
    for _ in range(60):
        t = (lo + hi) / 2
        out = h * (t - ta) + .88 * 5.67e-8 * ((t + 273)**4 - (ta + 261)**4)
        lo, hi = (t, hi) if out < (absorb - take) * a("noon", c) else (lo, t)
    return t
for n, take in (("solar panel", .15), ("clean white paint", 0)):
    print(n, "parked:", *(f"{hot(a('sunlight absorbed, ' + n, c), c, take):.0f}" for c in C), "C")
print(f"solar panel in flight, 15 C air: {hot(a('sunlight absorbed, solar'), 'middle', .15, 100, 15):.0f} C")
E, s0, k = a("silicon st") * 1000, a("cell strength in tension, scale"), a("cell strength in tension, scatter")
crack = lambda p: s0 * (-math.log(1 - p)) ** (1 / k) / E * 100
print("Cell strain, %: half crack {:.3f}; 1 in 20 {:.3f}; 1 in 1,000 {:.3f}".format(crack(.5), crack(.05), crack(.001)))
for s, load in (("carbon composite", "composite"), ("glass composite", "composite"), ("printed aluminium", "printed aluminium"), ("unfilled printed plastic", None)):
    heat = (a("expansion, " + s) - a("expansion, silicon")) * 60e-4
    down = a("wing skin strain at limit load, " + load) * a("downward") if load else 0
    print(f"{s}: heat {heat:.3f} + downward load {down:.3f} = {heat + down:.3f} %")
for L, t in ((1, .3), (1, 1), (.5, .5), (.5, 1), (.3, .5), (.3, 1)):
    print(f"tile {L} m, glue {t} mm:", *(f"{100*(1-1/math.cosh(L/2*math.sqrt(a('glue sh', c)/(t/1000*a('cell sheet st')))))
          :.0f}%" for c in C), "of skin strain reaches the cells")
for t, d in ((2, .3), (3, 1), (4, 2.5)):
    print(f"cut {d} mm into {t} mm skin: stress x{t/(t-d) + 3*t*d/(t-d)**2:.1f} if free to bend, x{t/(t-d):.1f} if held flat")
```
