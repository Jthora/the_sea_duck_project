# AP-026: a hydrogen Sea Duck designed for the breakthroughs, beside a kerosene one

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-30 &nbsp; **Prepared by:** AI &nbsp; **Checked by:** nobody yet

This study assumes that the breakthrough parts in [AP-025](../AP-025_propulsion-crossover/README.md) will exist, and designs the aircraft around them. It also keeps a kerosene version on the same 17-tonne airframe, so that the two can be compared at every step.

One of the breakthroughs is ours to make: the hydrogen tank. A single foam-insulated tank, filled shortly before takeoff, comes to about 56% hydrogen by weight at our size. That includes its valves, mountings and streamlined pod, and it is our cautious figure, while our own sums give 61%. Today's small flown tanks reach about 21%, and AP-025 assumed 50% for a breakthrough. With this tank, every hydrogen version carries more than kerosene on the benchmark trip.

![Cargo against distance for four versions. The breakthrough fuel cell version carries about 3,900 kg to the Galápagos and back, the hydrogen turboprop about 3,000, and kerosene 2,200 to 2,600](results/range.png)

## The six versions

All have the same airframe, weather, climb rules and 650 nautical miles each way without refuelling. Cargo is for an expected day at the most likely weight, unless the column says otherwise.

| Version | Cargo | Strict and bad day | At planning weight | Landing and leaving on island water | 1,000 nm each way | Fuel per round trip | CO2 in flight |
|---|---|---|---|---|---|---|---|
| **K1** Kerosene, today's engines | 2,210 kg | 1,764 / 1,658 | 1,075 | 2,210 | 448 | 3,844 kg kerosene | 12.1 t |
| **K2** Kerosene, turboprops using 10% less fuel | 2,589 kg | 2,188 / 2,093 | 1,460 | 2,477 | 1,005 | 3,465 kg kerosene | 10.9 t |
| **H1** Hydrogen burned in the turboprops, our tank | 3,028 kg | 2,744 / 2,677 | 1,908 | 2,302 | 1,732 | 1,431 kg hydrogen | none |
| **F1** Fuel cells at 2032 targets, our tank | 3,082 kg | 2,920 / 2,881 | 1,961 | 2,053 | 2,273 | 892 kg hydrogen | none |
| **F2** Breakthrough fuel cells, our tank | **3,886 kg** | 3,774 / 3,739 | 2,770 | 2,854 | 3,184 | 821 kg hydrogen | none |
| **F3** F2 with superconducting motors | 3,978 kg | 3,872 / 3,838 | 2,865 | 2,947 | 3,322 | 795 kg hydrogen | none |

At 300 nm each way the six versions carry between about 3,600 and 4,400 kg, so kerosene stays competitive on short trips. The longer the trip, the more hydrogen gains, because its fuel is light and only the tank grows. Every row, including the parts lists and weights, is in `results/variants.json`.

What the numbers mean in practice:

- **Water.** Hydrogen versions land on the island heavy, because they burn so little weight on the way out. To land on water within its limit of 15,100 kg, F2 must start lighter and carries about 2,850 kg instead of 3,890.
- **Heat.** F2's fuel cells give 2,308 kW and shed about 1,900 kW of heat at full power. Kerosene engines throw their heat out with the exhaust.
- **Volume.** F2 needs 13 m³ of liquid hydrogen. H1 needs 23 m³, so its pod is longer and wider.

## What each breakthrough has to be

This is what each part must do in F2. The last column shows how much cargo is lost if that one part arrives only at its 2032 target. With our tank, no single part decides the result.

| Part | Assumed in F2 | Best shown so far | What physics allows | Cargo lost if it stays at the 2032 target |
|---|---|---|---|---|
| Fuel cell system, without radiators or tank | 3.0 kW/kg | No complete aircraft system weighed. Toyota's second Mirai stack gives [128 kW from 24 kg](https://www.jsme.or.jp/english/about/awards/2021-2/award2021-nt2/), about 5.3 kW/kg for the stack alone at peak power (our arithmetic) | No fixed limit. It is set by the weight of the plates and membranes, and of the air supply | 398 kg at 2.0 kW/kg |
| Fuel cell efficiency at full power | 52% | About 47% is usual (our estimate) | 52% needs about 0.72 V per cell at full power (our sum). The ceiling from thermodynamics is about 94% | 47 kg at 50% |
| Coolant temperature | 160 °C | High-temperature cells tested at 20 kW, with lower efficiency | No limit found that rules out both at once | 107 kg at 90 °C |
| Motor with inverter | 12 kW/kg | [10.7 kW/kg for a 200 kW motor](https://www.emobility-engineering.com/h3x/) (maker's figure) | Superconducting motors are [projected at up to 40 kW/kg](https://spectrum.ieee.org/amp/electric-aircraft-motor-hinetics-2672359086) (maker's projection) | 120 kg at 8 kW/kg |
| Power lost between fuel cell and propeller | 5% | About 8% (our estimate) | Less with cold cables and inverters | 22 kg at 6% |
| Power spent on cooling | 3% | 4 to 11% (our earlier estimate) | Ducted radiators that recover part of their drag, a 1930s method | 44 kg at 5% |
| **Tank, our design** | 56% hydrogen | 21% for small flown tanks today (our estimate) | Our lightest justified version is 66% | 191 kg at 50% |
| **Pod drag, our design** | half of AP-012's | | | 292 kg with AP-012's pod |

The fuel cell weight matters most. Even at 2032 targets (F1), the aircraft still carries about 3,080 kg. Hot coolant is the hardest combination to believe in, because today's hot cells are less efficient, and it is worth only 107 kg. We can design without it.

The hydrogen turboprop (H1) needs no fuel cells at all. It needs a turboprop that burns hydrogen and our tank. If that engine uses no less energy than today's, H1 still carries about 2,730 kg.

## Our tank

| Design, for 900 kg of hydrogen | Hydrogen share | System weight | Heat leak | Boil-off | Pod drag area |
|---|---|---|---|---|---|
| **One pod above the wing, foam, cautious** | **56%** | 698 kg | 1,964 W | 16 kg/h | 0.30 m² |
| The same, by our sums alone | 61% | 582 kg | 1,964 W | 16 kg/h | 0.30 m² |
| One pod, vacuum insulated | 56% | 711 kg | 35 W | 0.3 kg/h | 0.28 m² |
| Two smaller pods side by side | 52% | 838 kg in all | 2,702 W | 22 kg/h | 0.34 m² for both |
| Inside the top of the hull | 59% | 634 kg | 2,273 W | 18 kg/h | none outside, but it takes hold space |
| Thinnest wall and foam we can justify | 66% | 458 kg | 3,078 W | 25 kg/h | 0.28 m² |

The pod is about 8.2 m long and 2.1 m across. Its parts, in kg, are an aluminium-lithium vessel (192), foam (114), a sealed outer skin against salt and damp (24), valves, pumps and sensors (102), mountings for an emergency landing (41), pod skin (85) and pylon (25).

It is lighter than today's tanks for three reasons:

- **Size.** A tank eight times larger needs only about four times the wall area.
- **No vacuum jacket.** Foam is enough when the tank is filled shortly before takeoff. The fuel cells use the boil-off gas in flight.
- **Fixed equipment.** Valves and sensors weigh about the same on a large tank as on a small one.

**Checks on the method.** Both answers were known before the program was written, so these are not blind tests.

| Tank | Measured | Our method | Miss |
|---|---|---|---|
| Phantom Eye, 2.44 m sphere with foam (uncrewed aircraft, flown 2012 to 2014) | 279.5 kg | 208 kg | **-26%** |
| Phantom Eye heat leak | 620 W | 630 W | +2% |
| Space Shuttle hydrogen tank, 42 kg, vacuum | about 100 kg | 78 kg | **-22%** |

The method weighs tanks too light, so the design figure of 56% adds 35% to the vessel and foam. The cause of the miss is not known. A third tank, predicted before its weight is read, would show whether the allowance is enough.

**A limit for operations.** At 16 kg/h of boil-off, the 4% spare hydrogen lasts about two hours on the ground. The stop on the island must stay within that, or the boil-off must be used for ground power.

## What we prepare now

| Work on our side | Why | Test that proves it |
|---|---|---|
| Draw the pod, its pylon and the wing-top structure on the 17-tonne model, for both versions | The kerosene aircraft can then be converted later | Emergency landing loads of 9 g forward on the mountings, in our structure program |
| Keep the tank clear of broken propeller blades | The pod nose at 7.2 m clears the 15° zone each side of the propellers by about 0.25 m, and the tank by about 1 m (our sums). Hydrogen turboprops also need their turbine zones cleared, which moves the tank about 0.4 m back | Draw the zones on the model, for blades and turbine discs |
| Balance | The pod sits behind the wing. It moves the balance point back by about 5% of the wing chord in F2 and 8% in H1 (rough estimate). Fuel cells ahead of the wing offset part of it | A balance chart for every load, then a wing position that suits both versions |
| Shared fuel cells with separate halves | One fault must never stop both propellers | A list of every single failure, showing enough power to climb after each |
| Nacelles with room for fuel cells and radiators | About 2.3 MW of fuel cells and 1.9 MW of heat | A layout drawing, then radiator size from published radiator tests |
| A blind test of the tank method | The method weighed both known tanks too light | Predict a third published flight tank before reading its weight |
| A blind test of pod drag | The design figure halves AP-012's drag by shape alone | Predict the measured drag of a published pod or store on a wing, then compare |

The tank uses methods that were already public in the 1960s: aluminium hydrogen tanks insulated with foam flew on the Saturn V and the Space Shuttle. This needs a patent lawyer's check.

## Limits

- The tank has not been drawn in 3D, and nothing in it has been weighed. The two checks are known answers, and both missed.
- Crash, fire, lightning and leak safety of a crewed hydrogen tank are not designed. There are no certification rules for one yet, so the FAA would have to write special conditions.
- The pod's drag uses a textbook method with an interference factor of 1.3 (our choice, range 1.0 to 1.5). It has not been compared with a test.
- The hydrogen parts of the model have not been compared with any real aircraft, as in AP-025.
- The balance figures are rough estimates of where parts sit.
- A hydrogen aircraft can fly only once its assumed parts exist and pass their own tests. This study prepares the design. It does not show that the aircraft is safe.
- Hydrogen must be at the departure airport. The island refuelling case is in AP-025.

**Run it again:** a few seconds, then about 10 seconds.

```bash
source tools/setup/activate.sh
python analysis/AP-026_breakthrough-sea-duck/tank.py
python analysis/AP-026_breakthrough-sea-duck/variants.py
```
