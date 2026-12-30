# AP-015: how good must an electric motor be to help the first Sea Duck?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 21:15 to 21:32 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**A small electric boost of about 60 kW per side could win back most of the cargo lost on a hot day. It would be a kit, left ashore on cool days.** Even so, a perfect motor would beat today's by only about 40 to 55 kg of cargo, because the battery weighs more than the motor.

On a 30 °C day the aircraft must still climb on one engine. By our sums that cuts cargo over 300 nm (nautical miles) from 1,115 to 728 kg. A motor on each propeller could help for the nine minutes that matter.

| Choice, 300 nm | Weight added | Cargo at 30 °C | Cargo on a cool day |
|---|---|---|---|
| Nothing | 0 | 728 kg | 1,115 kg |
| Boost with a [certified motor](https://www.easa.europa.eu/sites/default/files/dfu/tcds_e.251_-_engineus100_series_0.pdf)'s weight per kW, today's battery | 120 kg | **988 kg** | **1,115 kg with the kit removed**, 995 kg with it |
| Boost with a very good custom motor (6 kW per kg, everything included) | 88 kg | 1,019 kg | Same, or 1,026 kg |
| Boost with a motor weighing nothing | 74 kg | 1,041 kg | Same, or 1,041 kg |
| Custom motor and the battery hoped for in 2032 | 66 kg | 1,049 kg | Same, or 1,049 kg |
| Stronger PT6A-65B engines ([AP-014](../AP-014_cargo-first/README.md)) | 35 kg | 1,032 kg | 1,032 kg |

**What this tells us**

- **Work on the complete kit, not a record-breaking motor.** Battery, cables, cooling and safety decide the result.
- **About 60 kW is a sensible size for a first open motor design.** It could also serve as a generator.
- An earlier study dropped a 300 kW boost battery because it cost about 450 kg. This one is a fifth of the size.
- **It may not be needed.** If our propeller figure is too low, the hot-day loss disappears. [That check](../AP-014_cargo-first/README.md#one-number-could-change-the-answer) comes first.

| Problem | Solution | Free test |
|---|---|---|
| A battery fire near the wing | Packs in the engine housings, behind a firewall, with a vent overboard | Fault tree: no single failure stops an engine or its boost |
| The boost must work when an engine fails | A self-test before every takeoff, and the lower hot-day weight if it fails | Count failure cases against the climb rule |
| We cannot yet predict a motor well | Find the cause of the [V-12 miss](../../validation/V-12_electric-motor/README.md) | Predict a second motor blind |
| The motor needs a way to turn the propeller | Use the engine's accessory drive or a gear behind the propeller | Read the engine's published drive limits. **We have not checked them, and they could stop this idea** |

## The package

1. **Claim.** A removable boost kit could restore about 260 kg of hot-day cargo. **Supported by calculation only.**
2. **Decision.** What size of motor to design first. If it is wrong, we lose design time.
3. **Requirement.** AC-1 and AC-4, problems P1 and P9.
4. **Design.** Slim aircraft of [AP-011](../AP-011_slim-aircraft/README.md), PT6A-60A engines.
5. **Method.** AP-013's cargo and climb sums, trying each boost from 0 to 200 kW per side in steps of 5.
6. **Inputs.** Motor weights: 2.4 kW per kg for the certified motor, and [3.4 for magniX's 700 kW unit](https://www.emobility-engineering.com/magnix-magni350-650-magnidrive-100/), which includes inverters and cables. Battery 176 Wh/kg today and 300 hoped for, from our [propulsion study](../../docs/research/propulsion-think-tank/README.md).
7. **Assumptions.** Nine minutes of boost, 80% of the battery usable, 1.0 kW per kg from today's pack, and 15% extra for mounts, cables and cooling. All are our estimates. One battery serves both sides.
8. **Verification.** With no boost, it gives AP-013's cargo.
9. **Validation.** None.
10. **Result.** [boost.json](results/boost.json).
11. **Sensitivity.** The battery is about half of the added weight today.
12. **Limits.** No sums for drag, failure cases, battery ageing, salt or approval. The certified motor is rated at 125 kW for only 5 minutes. Small motors usually give less power per kilogram than large ones. Not for building or flying.

**Patents:** hybrid boost has many active patents. We have not searched them. **It needs a patent lawyer's check.**

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-015_motor-boost/boost.py    # 6 s
```
