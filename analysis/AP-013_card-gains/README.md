# AP-013: which technology cards would really improve the Sea Duck?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 20:30 to 20:39 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**Most cards would not help this aircraft on short trips, because each gadget adds more weight than the fuel it saves. A few would change what it can do.** We ran 17 options from the [566 cards](../../docs/research/technology-cards/README.md) and two ordinary engine swaps through the slim aircraft's own sums.

Before running anything, we called an option **significant** if it added 100 kg of cargo over 300 nm (nautical miles) on a normal or a 30 °C day, added 10% range, or cut landing speed by 10%.

*Update: with cargo now the priority, [AP-014](../AP-014_cargo-first/README.md) compares engines and wings again. The PT6A-65B's normal-day cargo is 1,032 kg, not 1,048 kg.*

## What makes a real difference

The aircraft now carries 1,115 kg over 300 nm on a normal day. On a 30 °C day that drops to **about 730 kg**, because it must still climb on one engine. All changes below are estimates: likely value first, cautious to hopeful in brackets.

| Option | Cards | What improves | Price |
|---|---|---|---|
| **PT6A-65B engines** instead of PT6A-60A | None. A swap within the same family | **+320 kg on a hot day** (300 to 332). Spare takeoff thrust rises from 35% to 48% | 67 kg less cargo on a normal day |
| **Lighter structure** | STR-007, STR-020, STR-005 | **+260 kg on every trip** (100 to 370), and 125 nm more range | New material tests and approval |
| **GE Catalyst engines** | ENG-026 | **+350 kg on a hot day** (237 to 475). About even on a normal day | Its fuel figure is the maker's claim, and we did not find its weight |
| **Wing 4 m longer, tips that give way in gusts** | AIR-015, AIR-012, AIR-017 | **+331 kg on a hot day** (281 to 371) | 56 kg on a normal day, more flutter risk, a 29 m span at docks |
| **Water injection for takeoff** | ENG-010 | **+300 kg on a hot day** (135 to 319) | Needs very pure water and an engine approved for it |
| **Very strong lift at low speed** | WLD-001, PRP-021, AIR-028 | **Lands at 52 knots instead of 62,** with about 31% less energy to absorb. Water run falls from 760 to 450 m | About 180 kg of cargo. A cautious estimate falls just short of our 10% mark |
| **Closer backup landing places** | WAT-036, AVI-020, AVI-045 | **45 nm more range** and 96 kg more cargo (38 to 134) | The authority must accept sheltered water as a backup |

**The best hot-day fix is not a card.** The [certificate sheet](https://caa.co.uk/Documents/Download/3939/984aa08e-5352-4da9-824b-309ec7cec37d/2935) says that the PT6A-60A holds full power up to 25 °C. The PT6A-65B holds 12% more power up to 43 °C, and weighs 225 kg against 221 kg.

## What does not pay here

| Option | Change in cargo over 300 nm | Why |
|---|---|---|
| Resting one engine, with a joining shaft (ENG-031, WLD-005) | +9 kg | The 120 kg shaft uses up the fuel saving. It is worth +88 kg at 600 nm |
| Better propeller blades (PRP-039, PRP-011) | +9 kg | Free if new blades are bought anyway |
| Small turbine run by exhaust heat (ENG-015) | +10 kg | One study with ideal parts |
| Smoother skin and hull step (AIR-010, AIR-020, AIR-021) | 0 kg, but +97 kg on a hot day | Less drag helps the climb more than the fuel |
| Winglets (AIR-011, AIR-014) | -34 kg | The wing is already long and thin |
| Trim blades under the hull (WAT-017) | -20 kg | We already leave the water with thrust to spare |
| Exhaust heat fed back into the engine (ENG-013) | -105 kg | The heat exchanger is too heavy |
| Four aviation diesels (ENG-035) | -830 kg | They burn about 40% less fuel but weigh over a tonne more |
| Water ski that takes the first hit (WAT-008) | -90 kg | It could pay later, if a test lets us thin the hull |

## The exchange rates

An idea must weigh less than it earns. This is what each step is worth in cargo:

| Step | 200 nm | 300 nm | 600 nm | 1,000 nm |
|---|---|---|---|---|
| 100 kg less empty weight | 100 kg | 100 kg | 100 kg | 100 kg |
| Engines burn 10% less | 79 kg | 100 kg | 159 kg | 234 kg |
| 0.1 m² less drag area | 13 kg | 17 kg | 27 kg | 40 kg |
| Propeller 1% better | 5 kg | 6 kg | 9 kg | 14 kg |

**So fuel-saving cards belong on a later, longer-range aircraft.** The first Sea Duck should spend its effort on weight and power.

## Good combinations

"Hot" is a 30 °C day. The spread covers 80% of 150 random draws, including our uncertainty about empty weight.

| | Now | A. Order today | B. After tests | C. B, plus rough water |
|---|---|---|---|---|
| Added | | PT6A-65B, smoother skin, closer backups | Catalyst, one engine rested, smoother skin, better blades, closer backups, lighter structure | B with strong lift and the water ski |
| Cargo, 300 nm, normal and hot | 1,115 and 728 kg | **1,146 and 1,146 kg** | **1,403 and 1,403 kg** | 1,131 and 1,131 kg |
| Spread, normal day | | 680 to 1,500 kg | 920 to 1,810 kg | 580 to 1,480 kg |
| Cargo, 600 nm | 492 kg | 507 kg | **887 kg** | 612 kg |
| Range with 1,000 kg | 355 nm | 368 nm | **534 nm** | 375 nm |
| Water run | 764 m | 592 m | 488 m | **308 m** |
| Landing stall speed | 62 kt | 62 kt | 62 kt | **52 kt** |

**C is the most interesting.** It carries about what the aircraft carries now, and spends all the savings on landing slower and in rougher water. Few aircraft can do that. With cautious values it falls to 519 kg, so it must follow B.

We also tried every combination of 13 options. With cautious values, only lighter structure, closer backups and one pilot (AVI-016, AVI-017) help on a normal day.

## New jobs without a better aircraft

- **Supply drops** ([MIS-001, MIS-002](../../docs/research/technology-cards/README.md)): fly 500 kg out 300 nm, drop it, and return with full reserves and no fuel there. Rough water at the far end no longer stops the delivery.
- **Firefighting** (MIS-007): about 1,650 kg of water within 50 nm of base, or 1,250 kg on a hot day. The tanks and scoops must come out of that.

## What to do next, all free

| Step | Test | Change course if |
|---|---|---|
| 1. Put PT6A-65B engines in the model | Rerun balance, takeoff and noise. Ask whether a 2.69 m propeller is approved for 875 kW | No approved propeller fits |
| 2. Find the lightest wing box | Size it part by part with the TACS solver (STR-040), then compare with a published wing | Less than 100 kg is saved |
| 3. Predict NASA's twin-boom YOV-10A with strong lift | Save our predicted lift and drag, then open [NASA's flight report](https://ntrs.nasa.gov/citations/19740005607) | Lift is missed by over 15% |
| 4. Reserve space for strong lift in the wing's rear edge | Draw the tube, motor and drive, and weigh them | It weighs over 250 kg |

## The package

1. **Claim.** For a 300 nm trip, power on hot days and empty weight matter more than fuel-saving devices. **Supported by calculation only.**
2. **Decision.** Which ideas get design time next. If it is wrong, we lose time and no hardware.
3. **Requirement.** AC-1 and AC-4, problems P1, P5 and P9.
4. **Design.** Slim aircraft of [AP-011](../AP-011_slim-aircraft/README.md): 6,200 kg empty, 8,618 kg (19,000 lb) at takeoff, 2.6 m² of drag area.
5. **Method.** AP-010's fuel, climb and takeoff sums with cautious, likely and hopeful inputs. Every value and its reason is in [gains.py](gains.py).
6. **Inputs.** Card figures, reduced where the source is a maker or one study. Added weights are mostly estimates.
7. **Assumptions.** The takeoff limit stays at 8,618 kg. Climb on one engine must reach 2.0%. The PT6A-60A loses 5% of its power between 25 and 30 °C (estimate). Fuel used while idling grows with engine size.
8. **Verification.** With nothing changed, our fuel sum gives 1,096.9 kg and AP-010's gives 1,097.3 kg.
9. **Validation.** None. No option has been compared with a real aircraft that has it.
10. **Result.** [gains.json](results/gains.json) and [combine.json](results/combine.json).
11. **Sensitivity.** Hot-day engine power comes first: at 760 kW instead of 744, hot-day cargo rises from 729 to 840 kg.
12. **Limits.** No sums for noise, cost, flutter, salt or approval time. Rough-water ability is judged from landing speed only. Not for building or flying.

**Patents:** 244 of the 566 cards have unknown rights. Every option here **needs a patent lawyer's check** before it is built.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-013_card-gains/gains.py      # 6 s
python analysis/AP-013_card-gains/combine.py    # 10 s
```
