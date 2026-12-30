# AP-031: is a much better small compressor within reach?

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-30 &nbsp; **Prepared by:** AI &nbsp; **Checked by:** nobody yet

**About half of it is.** [AP-027](../AP-027_heat-saving-turboprop/README.md) found that a compressor as good as NASA's 1986 goal would add about 580 kg of cargo. The best compressors tested at our size would add **about 250 kg, between 150 and 350**. The rest needs a compressor better than any we found at this size.

![Efficiency of published compressors against size. They get worse as they shrink. NASA's 1986 goal lies above all the others of its size](results/size.png)

**Small-stage efficiency** is the share of the effort in each small step of compression that ends up as useful pressure. A compressor's size is given by its **exit flow**: the air leaving it, corrected to sea-level conditions. High pressure packs air tightly, so a 17:1 engine of ours has an exit flow of only about 0.5 kg/s and very short last blades.

## How good can it be?

| Level at 0.48 kg/s, a 17:1 engine | Efficiency | Rests on |
|---|---|---|
| Our model of today's CT7-9C | 0.825 | Set so that the fuel use matches |
| Typical | 0.854 | Trend of 14 published compressors |
| **Best tested at our size** | **0.874** | One wheel of 0.868 at 0.35 kg/s, moved along the trend |
| Large demonstrator, scaled down | 0.888 | [Pratt & Whitney's 18:1 rig](https://www.osti.gov/biblio/6508675) of 1981: 91.5% at 2.8 kg/s |
| NASA's 1986 goal | 0.903 | 0.894 at 0.28 kg/s, never shown in a test we found |

NASA's newest wheel of this kind points the same way. It aimed for 88% and [measured 85.5%](https://ntrs.nasa.gov/citations/20180001471) (reported in 2014). Its designers then expected 83.3 to 87.4% at engine size.

## What that means for cargo

Ecuador to the Galápagos and back, 17 tonnes, expected day, most likely weight. Today's engine carries 2,210 kg.

| Overall pressure ratio | Exit flow | Best tested: efficiency | Gain in cargo | NASA's goal: gain |
|---|---|---|---|---|
| 8:1 | 0.9 kg/s | 0.885 | -170 kg | -70 kg |
| 12:1 | 0.6 | 0.879 | +190 | +310 |
| **17:1** | 0.5 | 0.874 | **+350** | +500 |
| 25:1 | 0.4 | 0.870 | +365 | +580 |

**There is a catch in the starting point.** The table assumes that today's compressor is at 0.825, but this value was never measured. It came from fuel use. Typical compressors of this size reach 0.854. If the CT7's does too, its waste is somewhere else, and a better compressor gains less: **+150 kg** at 17:1 for the best tested level, and +380 for NASA's goal. A figure from the engine's maker would settle it.

One point of efficiency is worth about 80 kg. Going from 17:1 to 25:1 adds almost nothing unless efficiency rises first.

## Which route gives how much?

Points of efficiency for a whole 17:1 compressor. All are estimates and should not simply be added.

| Route | Gain | Why |
|---|---|---|
| **Halve the tip gap,** 0.25 to 0.125 mm | 0.7 (0.4 to 1.2) | Mostly from the axial stages. An [MIT study](https://dspace.mit.edu/handle/1721.1/77107) calculates 1.6 points lost for each 1% of gap there. NASA's centrifugal stages lost about 0.25 ([V-21](../../validation/V-21_small-compressor/README.md)) |
| **Polish the blades,** roughness Ra 0.8 to 0.2 µm | 0.6 (0.3 to 1) | Dense air at the exit makes tiny bumps matter. The last stages gain 1 to 1.5 |
| Print them and leave them rough, Ra 10 µm | **-5 to -7** in the last stages | Friction nearly doubles. Printed parts must be polished |
| Centrifugal last stage | 0 for us | The T700, the CT7's military twin, [already has one](https://armyaviation.tpub.com/AL0993/Compressor-411.htm). It is the right choice: all but one of the compressors in our chart below 0.8 kg/s are centrifugal |
| Better blade shapes | 0 to 1.5 | MIT expects up to 1.6 back in small axial stages. NASA's newest wheel became smaller, but not more efficient |
| Fewer, larger blades | part of 3.5 | The 1981 rig stood 3.5 points above the trend with few, sturdy blades, tight gaps and an adjustable last-wheel gap. We cannot say how much each gave |

## AP-027's size rule

AP-027 let losses grow as exit flow to the power -0.2. Published compressors give **-0.16** below 2.7 kg/s (90% range -0.11 to -0.20) and -0.11 over all sizes. So -0.2 is at the steep end. The change moves AP-027's result by about 1 kg, because its goal was set close to our size.

## What we suggest

1. **Plan with +150 to +350 kg** for a better compressor, and keep it out of the first aircraft. No engine we can buy has it.
2. **Best single step for a project on laptops: tip-gap control.** Calculate how the case and rotor grow and shrink through a whole flight, then find a case that keeps the gap near 0.125 mm. It needs no flow simulation, and it helps every stage.
3. **Test it on open data.** NASA has measured its newest wheel at [four gaps from 2.0 to 4.9%](https://ntrs.nasa.gov/citations/20240007404) and publishes a data archive for it. We have not opened the archive to see whether the gap tests are inside. Predict the slope before reading it.
4. **Add a roughness limit** to any printed or cast compressor part: Ra 0.2 µm in the last stages.

Patents cover some special blade tips, for example US 10,947,851. The open route is a plain flat blade tip, with a case and rotor whose materials and thickness make them grow together, as in published work before 1990. It needs a patent lawyer's check.

## Checks

- With AP-027's inputs, the sum repeats its 2,210 kg and gives 2,791 kg against its 2,790.
- Both starting points burn the CT7-9C's published fuel at takeoff.
- Our own loss method gives a size power of only -0.06 to -0.12 when the gap stays the same in millimetres. It misses some of the small-size loss, so we used the measured trend.

## Limits

- V-21 missed its slope and pressure marks. This report uses the measured slopes instead.
- The chart was read by eye from [NASA CR-198503](https://ntrs.nasa.gov/citations/19970014307), figure 2-6. It mixes single wheels with multi-stage compressors, and the report does not list its sources. Points scatter by 1.5.
- "Best tested" rests on one point. An error of 1 point changes cargo by about 80 kg.
- Scaling the 1981 rig from 2.8 to 0.48 kg/s is a long stretch. With other size powers it gives 0.879 to 0.897.
- We read only the abstract of the MIT study. Its 1.6 is a calculation, not a test.
- Today's gap and roughness are estimates, and so is the split between axial and centrifugal work.
- Engine weight, part power, wear, surge and cost are left out. At the cautious planning weight, the best tested level carries 1,221 to 1,429 kg, against 1,075 today.

**Run it again:** a few seconds.

```bash
source tools/setup/activate.sh
python analysis/AP-031_small-compressor/compressor.py
```
