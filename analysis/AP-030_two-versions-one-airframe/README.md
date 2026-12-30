# AP-030: do the kerosene and hydrogen versions fit one airframe?

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-30 &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**Kerosene and fuel cells: yes. Hydrogen turboprops: not without moving the engines.**

Move the wing 0.20 m and the main wheels 0.29 m further back than in today's drawing, and set the wheels 0.10 m further apart. The kerosene version (K1) and the fuel cell version (F2) then balance in all 60 loadings we tried for each. The hydrogen tank of F2 fits above the wing, clear of broken propeller blades, and the rear cover still opens far enough to load.

The hydrogen turboprop (H1) has turbines as well as propellers. Its larger tank must start behind them, and that puts too much weight at the back. It would need its engines 1.2 m further forward, which makes it a different aircraft from the wing beams outward.

The hardest thing left for F2 is **room for the fuel cells**. They must be four to five times more compact than a packaged fuel cell module of 2021.

![Side and front views of three aircraft with the same hull and wing. The first has no pod, the second a slim pale blue pod above the wing, and the third a much fatter and longer one.](results/versions.png)

## Balance

An aircraft's balance point must stay inside limits as fuel burns and cargo moves. We give it as a percentage of the wing's average chord (its front-to-back width, 2.98 m), counted from the front edge. It should stay behind 12%. On the ground it should also stay ahead of a line 15° forward of the main wheels, or the aircraft may sit down on its tail. That line falls at 35 to 42% here, depending on how high the weight sits.

![Three charts of weight against balance point. The kerosene and fuel cell loadings all lie inside the allowed band. Hydrogen turboprop loadings without cargo lie outside it, towards the tail.](results/balance.png)

| Wing moved back by | K1: front to rear, spare | F2: front to rear, spare | H1: front to rear, spare |
|---|---|---|---|
| 0 m | 19.5 to 35.3%, 2.6 | 17.8 to 37.0%, 0.5 | 16.7 to 48.2%, **-13.0** |
| **0.20 m, chosen** | **17.3 to 33.3%, 4.6** | **17.5 to 34.7%, 2.8** | 16.7 to 46.0%, **-10.8** |
| 0.40 m | 13.7 to 31.3%, 6.6 | 13.8 to 32.4%, 5.1 | 16.7 to 43.9%, **-8.7** |
| 0.60 m | **10.2** to 29.4%, 8.5 | **10.2** to 30.1%, 7.4 | 16.7 to 41.7%, **-6.5** |

"Spare" is the smallest distance to the ground line, in % of the chord. One percent is 3 cm. Bold figures outside the chosen row are misses. All rows use the new wheel places, 40% of the chord instead of 37%.

- **Today's drawing just misses.** Parked with a full tank and nobody aboard, K1 is 0.2% past the line and F2 is 2.2% past it. AP-024 had not tried that loading.
- **F2 hardly moves the balance point.** Its fuel cells, motors and radiators weigh about 230 kg more than the engine parts they replace, and they sit ahead of the wing. That offsets the tank, whose middle is 1.25 m behind the wing's reference line.
- **The stability limit is not close.** By a slender-body sum, the pod moves it forward by about 3% of the chord, from 47% to about 44%. The same sum takes about 14% off the aircraft's steadiness in yaw (nose left and right) for F2.
- **Still missed:** the nose wheel carries 14 to 21% of the weight, and the guide is 8 to 15%. AP-024 already had 14 to 18%.

### On the water

| | K1 | F2 |
|---|---|---|
| Nose up at rest, every loading | 4.0 to 4.5° | 4.1 to 4.5° |
| Rear edge above water, lightest to heaviest | 0.52 to 0.23 m | 0.46 to 0.28 m |
| Propeller tips above water | 1.48 to 1.68 m | 1.53 to 1.65 m |
| Tip float needed / drawn | 0.19 / 1.14 m³ | 0.18 / 1.14 m³ |
| Full tank and full cargo | Too heavy for water | Too heavy for water, even with 2,854 kg of cargo |

The tank is 2.6 m above the aircraft's usual balance point, but the tip floats have room to spare. Radiators under the nacelles stay about 1.9 m above still water. We did not calculate spray into them.

## Room in 3D

| Question | F2 | H1 as drawn |
|---|---|---|
| Hydrogen, tank | 821 kg, 5.9 × 2.0 m | 1,431 kg, 5.3 × 2.8 m |
| Pod | 8.2 × 2.1 m, from 6.5 to 14.8 m behind the nose | 11.4 × 2.9 m, from 6.7 to 18.1 m |
| Broken propeller blades, 5° | Tank clear by 0.82 m | Clear by 2.35 m |
| The same, 15° | Tank just clear. 5% of the pod is inside | Clear by 1.44 m |
| Third of a turbine disc, 3° | No turbines | Clear by 0.16 m |
| Middle-sized disc piece, 5° | No turbines | Just clear |
| Small turbine pieces, 15° | No turbines | **10% of the tank is inside.** Needs a shield |
| Pilots outside every zone | By 1.9 m or more | By 1.9 m or more |
| Rear cover opens to | 45° | 35° |
| Height for cargo under the cover | 2.04 m | 2.03 m |
| Pod to propellers / tailplane | 2.2 / 5.3 m | 2.3 / 2.3 m |

![Two plans seen from above. Shaded wedges show where broken parts could fly from each propeller and turbine. The fuel cell version's tank starts just behind the wedges, and the turboprop version's tank is still crossed by the widest one.](results/zones.png)

**Where the angles come from.** The FAA asks for 5° each side of the propeller for straight blades ([AC 25.905-1](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_25_905-1.pdf)). The same page warns that wide, swept composite blades have flown up to 25° *forward*. By a hand sum, the pilots are still about 0.9 m clear of that. For turbines, [AC 20-128A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-128A.pdf) uses 3°, 5° and 15°, by size of piece.

**One blade can reach the other side.** In F2, the 5° zone of one propeller crosses 84% of the motor on the other side, and the 15° zone crosses 82% of the fuel cells there. Kerosene twins have the same problem with the opposite engine. For shared fuel cells it belongs in the search for single failures (job L1).

**Loading.** We expected the pod to block the lifting rear cover. It does not: a load 1.65 m high needs only 23°, and beyond that the hinge sets the height. A stop at 45° keeps 0.19 m to the pod.

**Wake.** The pod's tail is level with the middle of the fins but 4 m to the side. A wake as wide as the pod would reach a fin only at 33° of sideslip. The tailplane is the more likely problem: the lower edge of that wake passes about 0.05 m above it in level flow. These are straight-line sums, and only a test or a flow calculation can settle it (job B4).

**Lifting the tank out.** Nothing sits above the pod. A crane needs its hook about 9.1 m above the ground, including 2 m of slings (est). The pod passes 1.4 m from each propeller circle.

**Vent and lightning.** We propose one outlet on top of the pod's tail, 7.5 m from the propellers, 7.6 m from the radiator outlets and 12 m from the pilots. The fin tips stand 1.1 m higher. On the ground they and the pod itself shield it in all 660 positions of the rolling-ball test used for buildings. That is not the aircraft method, and in flight the pod's nose becomes a new place for lightning to strike. [14 CFR 25.954](https://www.ecfr.gov/current/title-14/section-25.954) asks that lightning cannot ignite fuel vapour. Outlet, valves and pod skin need a lightning test.

**Exits.** The roof hatch is 2.7 m ahead of the pod and 3.6 m ahead of the tank. The rear exit lies under the pod for 3.9 m, so it should not be the only way out after a hard landing. The side door sits just behind the plane of the propellers, as it does today.

### Inside F2's nacelles

| | Needed | Today, or available |
|---|---|---|
| Fuel cells, each side | 1,154 kW in 1.11 m³: **1.04 kW per litre** | Toyota's packaged modules: [0.21 to 0.24 kW per litre](https://global.toyota/en/newsroom/corporate/34799439.html) (target values, 2021) |
| With a nacelle 0.75 m in radius instead of 0.59 | 0.60 kW per litre | the same |
| Weight | 384 kg in that space, or 350 kg/m³ | The modules weigh 650 to 730 kg/m³, so weight is not the limit |
| Radiator facing the air, 160 °C coolant | 0.9 m² each side (0.6 to 1.6) | Drawn: 1.16 × 0.76 m. The nacelle's own front is 1.1 m² |
| The same, 90 °C coolant | 1.9 m² each side (1.2 to 3.4) | Does not fit under the nacelle as drawn |

AP-026 put the value of hot coolant at 107 kg of cargo. It is worth more than that, because cooler radiators need twice the area, and their drag has not been counted.

## What the kerosene aircraft must carry from the start

These parts are hard to add later. The rest of the conversion (tank, pod, pylon, radiators, cables and sensors) comes off or goes on with the power system.

| Part | kg | Range | Basis |
|---|---|---|---|
| Wing strong enough with no fuel inside it | 32 | 0 to 100 | Our load sum. 52 kg if the wing is metal |
| Four pod mounts, two hull frames and the front wing beam strengthened | 36 | 20 to 60 | est, for the forces below |
| Wheels further back and apart | 5 | 0 to 15 | est |
| Nacelle front that takes an engine or a motor, with a closed duct opening | 10 | 5 to 20 | est |
| Sleeves for pipes, cables and vent, and a gas-tight hold roof | 10 | 5 to 20 | est |
| **Total** | **93** | **30 to 215** | |

In an emergency landing at 9 g, the full tank and pod push forward with 129 kN. That force pulls up on the front mounts and down on the rear ones with 64 kN per pair.

**A useful surprise.** AP-025 allowed 100 kg for a wing without the relief of fuel inside it. Our load sum gives 32 kg in carbon. The highest bending is where the strut meets the wing, and the fuel sits almost entirely inboard of that point. The strut's pull rises by 13 to 14%.

## Effect on cargo

650 nautical miles each way without refuelling, expected day.

| | Before | With these parts | Range |
|---|---|---|---|
| K1, most likely weight | 2,210 kg | **2,113 kg** | 1,984 to 2,180 |
| K1, planning weight | 1,075 kg | **977 kg** | 848 to 1,040 |
| F2, most likely weight | 3,886 kg | **3,823 kg** | 3,767 to 3,920 |
| F2, planning weight | 2,770 kg | **2,707 kg** | 2,651 to 2,810 |
| H1, most likely weight, fatter tank and engines moved | 3,028 kg | 2,806 kg | not studied |

The upper ends are scaled by hand from the lowest part weights. F2's middle figure keeps AP-026's 100 kg for the wing, and its upper end counts our lighter sum instead. Nothing here includes the drag of the radiators or the pod's wake.

## Problems, solutions and tests

| Problem | Solution | Free test |
|---|---|---|
| Fuel cells four to five times too bulky | Widen the nacelles to 0.75 m radius, or put part of the cells in the front of the booms and balance again | Find the volume of the most compact published aircraft system, then redraw |
| 90 °C radiators do not fit | Lay the radiator at an angle along the nacelle, or use the wing's front edge between hull and nacelle | Predict a published ducted radiator test (job B4) |
| H1 does not balance | Engines 1.2 m further forward with a 2.6 m tank: 1.5% to spare. Or a 2.2 m tank with engines 1.6 m forward | Flutter search with the engines moved. More weight far ahead of the wing changes it |
| Small turbine pieces reach H1's tank | Shield plate at the front of the tank | Penetration sum from a published fragment test |
| Pod wake near the tailplane | Raise the pod, or droop its tail | Flow calculation of pod, wing and tail in cruise |
| The swing arm of the wheels passes the floor beams with only 14 mm to spare, against 28 mm before | Search for new hinge places, or accept a sideways tip-over angle slightly above the 63° guide | Rerun the arm search in `large.py` |
| One blade can reach the other nacelle | Split pumps, controls and cables so that each side runs alone | Job L1 |

## The package

1. **Claim.** One wing and wheel position keeps K1 and F2 inside the balance limits in every loading listed, with F2's tank outside the 15° blade zone. **Supported by calculation only.**
2. **Decision.** Where the wing and wheels go in the next frozen design, and which hydrogen version the kerosene aircraft prepares for.
3. **Requirement.** GOAL-4. The rules used are 14 CFR 25.561, 25.903(d), 25.905(d) and 25.954.
4. **Design.** [large.py](../../models/large/large.py) and [versions.py](../../models/large/versions.py). Weights from [AP-026](../AP-026_breakthrough-sea-duck/README.md).
5. **Method.** AP-019's and AP-024's balance and floating sums. Solids and zones in build123d. AP-024's wing loads with four cases added, and AP-025's trip sums. AP-003's AVL run for stability.
6. **Inputs.**

   | Input | Value | Unit | Source | Range |
   |---|---|---|---|---|
   | Zone angles | 5; 3, 5, 15 | degrees | AC 25.905-1 section 6a; AC 20-128A section 9 | 25 forward for swept blades |
   | Power turbine, share of the core's length from its front | 0.83 to 0.91 | | Read by eye from figure 1 of [NASA CR-159586](https://ntrs.nasa.gov/citations/19790017221), a T700 | ±0.03, or ±4 cm |
   | Core length, at the rear of the CT7-9C | 47 | in | T700 length in a [public training text](https://armyaviation.tpub.com/AL0993/Chapter-10-General-Electric-T700-Ge-700-405.htm), seen only as a search result. That the CT7-9C matches it is our assumption | |
   | Gap between pod and wing | 0.30 | m | est | 0.15 to 0.5 |
   | Usable share of the nacelle for fuel cells | 85 | % | est | 60 to 90 |
   | Radiator: share of possible air heating; air speed at its face | 0.6; 12 | -; m/s | est | 0.5 to 0.7; 8 to 16 |
   | Heat of F2 at full power | 1,917 | kW | AP-026 | |

7. **Assumptions.** Liquid hydrogen does not slosh along the tank. Shared parts keep AP-019's places. The hydrogen left at "empty" is 4%.
8. **Verification.** With the old settings our sums repeat AP-024: empty balance point 8.992 m, nose-up angle 3.9° and draft 1.02 m on the water. Zones were checked twice, with solids and with points, and agree within 5 cm. The default drawing is unchanged: 1,042 numbers, 78 solids and the STEP file match the older program exactly ([same_as_before.json](results/same_as_before.json)). All parts of both hydrogen versions are valid solids.
9. **Validation.** None. There is no blind test in this job.
10. **Result.** [balance.json](results/balance.json), [space.json](results/space.json), [convert.json](results/convert.json).
11. **Sensitivity.** Where the equipment sits (about 6% of the chord between our two guesses), tank diameter for H1, and turbine position for H1.
12. **Limits.** Not for building or flying. Sloshing, crash of the pod mounts, radiator drag, pod wake, leaks and flutter with the pod are not covered. H1 was not floated. The balance point is now as little as 0.32 m ahead of the hull's step (0.56 m in AP-024, which left out the parked cases), so takeoff from water needs a check with the wing in its new place.

**Run it again**

```bash
source tools/setup/activate.sh
python analysis/AP-030_two-versions-one-airframe/both.py             # balance, then 3D checks, about 2 min, 2.5 GB
python analysis/AP-030_two-versions-one-airframe/convert.py          # 10 s
python analysis/AP-030_two-versions-one-airframe/pictures.py         # 1 min
python analysis/AP-030_two-versions-one-airframe/same_as_before.py   # 1 min
```

**Patents.** No patent was read for this job. A pod above the wing, its mounts and the convertible nacelle **need a patent lawyer's check**.
