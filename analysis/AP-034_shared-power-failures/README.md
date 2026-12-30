# AP-034: can one failure stop both propellers?

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-30 &nbsp; **Prepared by:** AI &nbsp; **Checked by:** nobody yet

In the fuel cell version, both propellers draw on one shared supply. That saves weight, but one fault could then stop them both. This study removed every part of six layouts, one at a time, and then everything in one place at a time, as a fire or a broken propeller blade might.

**Put at least one section of fuel cells away from the engine housings (nacelles).** With three equal sections, one in each nacelle and one elsewhere, no single part or place stops the climb, except the hydrogen tank and its pod. A broken blade that crosses to the far motor would also do it, so the motors must sit out of its path. Four sections with two in each nacelle fail that test, although there are more of them.

![Four layouts. Two halves and four sections that all sit in the nacelles need 3,024 kW. Three or four sections with some away from the nacelles need 2,268 and 2,016 kW, less than the 2,308 kW in our design](results/places.png)

## Results

Our design carries 2,308 kW of fuel cells. After a failure the aircraft must still climb as the [transport rules](https://www.ecfr.gov/current/title-14/section-25.121) ask of a twin.

| Layout | Single parts that stop the climb | Places that stop it | Fuel cells needed |
|---|---|---|---|
| Two halves that share software, tank outlet and coolant | 21 | both nacelles, pod | 3,024 kW |
| Two halves that share only the tank | 17 | both nacelles, pod | 3,024 kW |
| **Three sections, one away from the nacelles** | **tank only** | **pod only** | **2,268 kW** |
| Four sections, two in each nacelle | tank only | both nacelles, pod | 3,024 kW |
| Four sections, two away from the nacelles, in separate bays | tank only | pod only | 2,016 kW |
| Four sections in one bay | tank only | that bay, pod | none works |

**Why the nacelle matters.** Losing a nacelle takes away its motor and its fuel cells together. The other propeller must then lift the aircraft alone, which needs 1,394 kW at the shaft. Half of our fuel cells give only 1,063.

**Shared items matter as much.** In the first layout, one tank outlet, one pressure control, one coolant loop or one mistake in shared software stops everything.

## One blade can reach the far side

The [3D drawing](../AP-030_two-versions-one-airframe/README.md) shows that a blade from one propeller can cross to the other nacelle. We added that case to the search.

| A left blade breaks off and also cuts | Shaft power left |
|---|---|
| the fuel cells in the right nacelle | 1,394 kW, enough to climb |
| **the motor on the right** | **none** |
| one of the two inverters on the right | 697 kW, too little to climb |

No arrangement of fuel cells helps in the second case. **Set each motor and its inverters at least 0.75 m behind its propeller, on a shaft.** At the far nacelle, 8.4 m away, the usual 5° blade path is 0.74 m wide on each side. The far propeller itself stays in the path, as on every twin with propellers side by side.

## A useful side result

If a failure only halves the power and both propellers keep turning, the aircraft needs less to climb: **1,179 kW instead of 1,394.** No stopped propeller drags, and no rudder is needed. The [breakthrough card](../../data/breakthroughs/roster.md) on network sections (EN-025) assumed the higher figure for every failure.

Two halves would still fall short by about 120 kW after losing one. A small battery could cover that for a few minutes, but it would not help when a whole nacelle is lost.

## What to draw

| Rule | Reason | Test |
|---|---|---|
| Three sections: left nacelle, right nacelle, and one behind a fire wall near the wing centre | No place holds two sections | The search in this folder, repeated on the real drawing |
| Each section has its own air, coolant, controller, converter and feed valve | Any shared one stops several | Remove each in the search |
| Two tank outlets and two pressure controls, each able to feed all sections | They are the shortest list of pairs that stop everything | Same |
| The blade path of each propeller must miss the pod, the centre section and the other side's cables | A blade in the pod stops both propellers | The 3D check in job A3 |
| Different software, or a simple backup controller, for one section | The same mistake would sit in all three | Exhaustive check of the control logic |
| Guards such as fuses and switches tested before each flight | A stuck guard is unnoticed until it is needed | List every guard and how the crew would see it |

The third section should stay out of the cabin, because it needs hydrogen. Behind the pod's pylon is one candidate. Its cooling air and weight are not yet worked out.

## What remains

- **The tank stops everything.** No layout removes that. The tank must be shown not to fail, as a wing is, and the pod must be out of the way of blades. If power is lost, the aircraft glides and lands on water.
- **Three pairs still stop both propellers** in the chosen layout: both outlets, both pressure controls, or both motors.
- **199 of 1,081 pairs** leave too little power to climb, though not zero. Such pairs must be shown to be rare, and we have no failure rates for these parts.

## Limits

- The search sees only what the list of parts contains. It does not see dirty hydrogen, salt or ash in every air intake, a flock of birds, lightning, wrong maintenance, or a software mistake that nobody listed.
- The climb sums are AP-018's. They come from a method that [missed one real aircraft](../../validation/V-16_cn-235/README.md), on the pessimistic side.
- The need for uneven power is a straight line between two calculated cases (est).
- Three sections leave a margin of only 40 kW. The motor alone is sized exactly to its need, with nothing to spare.
- No current rule covers a shared supply like this. The FAA would write special conditions, and might ask for more.

The blade cases are in `far_blade.py`.

## Method and checks

[need.py](need.py) finds the power needed under four climb rules, at 16,585 kg and 30 °C. [search.py](search.py) describes each layout as parts, their places and what each needs, and then removes them. Ten cases worked out by hand are in [test_search.py](test_search.py), and all agree.

```bash
source tools/setup/activate.sh
python analysis/AP-034_shared-power-failures/need.py
python analysis/AP-034_shared-power-failures/search.py
python analysis/AP-034_shared-power-failures/plot.py
python analysis/AP-034_shared-power-failures/test_search.py
```
