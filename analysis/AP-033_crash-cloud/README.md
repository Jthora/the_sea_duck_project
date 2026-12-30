# AP-033: after a crash, where does the hydrogen go?

**Class:** A explore &nbsp; **Status:** draft
**Date:** 2026-12-30 &nbsp; **Prepared by:** AI &nbsp; **Checked by:** nobody yet

**Yes, gas can collect, and the dangerous places are closed ones.** They are the hold with doors open at both ends, and the thin space inside the pod's skin. The open gap between pod and wing clears within about 20 seconds once a leak stops.

The pod can stay above the wing for now. It needs valves that shut by themselves, no closed space for gas, and exits ahead of the spill. This study does not show that a hydrogen crash is survivable.

![Hydrogen in the pod's skin space against opening size. In still air a leak of 1 gram a second needs two openings of about 0.6 square metres to stay below 4 percent](results/openings.png)

## Where gas collects

Hydrogen burns above 4% in air. Above about 15% (est) it can burn fast enough to do serious damage. Shares below are averages, so parts of each space are richer.

| Place | Case | Hydrogen share | How long after the source stops | Amount |
|---|---|---|---|---|
| **Hold, 36 m³** | Pod torn open, 20 s cloud, both ends open, wind 5 m/s | **32%** | above 4% for 43 s, above 15% for 16 s | 1.0 kg |
| | The same, one door open | 6% | above 4% for 60 s | 0.2 kg |
| | 60 s cloud, both ends open, wind 1 m/s | 23% | above 4% for 3 min, above 15% for 44 s | 0.7 kg |
| **Pod skin space, 3.9 m³** | 1 g/s leak, two openings of 0.02 m², still air | **31%** | above 4% for 9 min, above 15% for 2 min | 0.1 kg |
| | 1 g/s, openings of 0.1 m² | 12% | above 4% for about 1 min | 0.04 kg |
| | 10 g/s, openings of 0.1 m² | 43% | above 4% for about 2 min | 0.14 kg |
| **Nacelle bay, 3 m³ (est)** | 1 g/s, openings of 0.02 m², still air | 36% | above 4% for 9 min | 0.09 kg |
| **Gap under the pod, 0.35 m (est)** | 25 mm pipe broken, wind 1 m/s | 87% | about 17 s | 0.05 kg when 30% |
| | 1 g/s leak, wind 1 m/s | 1% | | |

The hold figures assume 52% hydrogen outside the door, which [NASA measured](../../validation/V-23_hydrogen-spill/README.md) near the ground out to 10 m.

**Blow-out panels alone do not save a filled bay.** In [FFI's test 14](https://www.ffi.no/en/publications-archive/large-scale-leakage-of-liquid-hydrogen-lh2-tests-related-to-bunkering-and-maritime-use-of-liquid-hydrogen), hydrogen in a 24 m³ room exploded at more than 2 bar, although a 3.7 m² side was closed only by thin plastic. Our sum says that the pod needs 2 to 7 m² of skin that opens at once. The hold would need 8 to 31 m², which is not practical, so gas must be kept out of it.

## The cloud outside

The case is F2 with all 821 kg aboard, in air at 27 °C and 80% humidity. A torn tank is taken to empty in 10 s (est).

| Case | Wind | Boils off in | Burnable gusts reach | Above 15% reaches |
|---|---|---|---|---|
| Torn open on a runway | 1 m/s | 20 s | 16 to 43 m | 19 to 41 m |
| | 5 | 20 s | 47 to 250 m | 67 m |
| | 12 | 20 s | 330 to 500 m | 100 m |
| Torn open on water | 1, 5, 12 | 19 s | within 5% of the runway | |
| 400 kg, on the way home, runway | 5 | 18 s | 41 to 200 m | 54 m |
| Pipe of 25 mm, 0.8 kg/s | 5 | 18 min to empty | 44 m, at wing height | 13 m |
| Pipe of 50 mm, 3.1 kg/s | 5 | 4.5 min to empty | 81 m | 23 m |

The ranges come from two pictures of the cloud: one that lifts off, and one that stays low. A torn pod leaves burnable gas nearby for roughly 50 to 110 seconds. **These spills are up to 50 times faster than the ones our model was tested on, and its times are untested.** On water, [60 of 75 German releases caught fire](../AP-012_hydrogen-flotation/README.md), so plan for fire there.

A valve that shuts in 2 seconds changes a broken pipe from 821 kg to about 2 kg (25 mm) or 7 kg (50 mm).

## Beside kerosene

| | Hydrogen, F2 | Kerosene, K1 |
|---|---|---|
| Trip fuel | 821 kg, 99 GJ | 3,844 kg, 165 GJ |
| Burning time of the spill | about 20 s, longer if it leaks slowly | 1 min in a 3 mm sheet, 10 min in a 30 mm pool |
| Average heat | about 4,900 MW | 270 to 2,700 MW |
| 5 kW/m², which hurts bare skin, reaches | 60 to 110 m | 20 to 110 m |
| Blast in a closed space | **Serious** | Less likely, because cool kerosene gives little vapour |
| Before it catches fire | Burnable at once, everywhere in the cloud | Harder to light, except as a fine spray |

Hydrogen's fire is shorter and fiercer. Kerosene's lasts through the whole escape. We cannot say that one is safer overall. FFI's radiometers also read 110 kW/m² 10 m from a spill of only 0.7 kg/s, because the wind laid the flame over them. Simple heat sums miss that.

## Design rules to carry forward

1. **Leave no closed space around the tank.** Fix the skin to the foam, and fill or open the nose and tail cones. Otherwise 1 g/s needs a fan moving 1.2 m³/s to stay below 1%, or two openings of 4.9 m² in still air.
2. **Shut every pipe at both ends, within 2 seconds,** on impact, low pressure, high flow or lost power. Detect 0.1 g/s in any bay.
3. **Keep a gap of at least 0.35 m under the pod,** open on all sides, without ribs or lips that hold gas. More gap helps little once a leak stops.
4. **Make the pod's upper skin light and quick to open,** about 7 m², as the last defence. Keep wing bays below it sealed.
5. **Move the escape forward.** The pod starts 7.2 m from the nose and the side door is at about 6.8 m, so liquid would fall beside that door. The roof hatch is at 3.1 m. Add usable exits on both sides ahead of 5 m (est).
6. **Never open both ends of the hold during a spill.** Doors should open one side at a time, away from the liquid. Hold air intakes and fans shut on impact.
7. **Put vents at the highest point,** and lead spilled liquid off behind the wing.

**Move the tank if** a test or a better calculation shows more than 4% hydrogen in the hold with the forward exits open and everything else shut.

## Evidence a regulator would still need

| Question | What would answer it |
|---|---|
| Does the tank stay whole at survivable crash loads? | Crash calculation, then a drop test of a filled tank |
| Do the valves shut when the pod tears off? | Repeated tests at 20 K |
| How much gas enters the hold? | A flow simulation of the whole aircraft, checked against a published spill beside a building |
| Does the hull wall outlast the fire? | A burn-through test with a hydrogen flame |
| Can everyone leave in time? | An evacuation test with the rear and side doors blocked |
| Which rules apply? | Special conditions agreed with the authority. We know of none for a crewed liquid hydrogen aircraft |

A fire program was not needed for these answers. It is the right next tool for the hold. A free one, FDS, with half-metre cells in a 60 x 40 x 30 m space has about 0.6 million cells. That needs about 1 GB and several hours (est). No input file has been prepared.

## Method and checks

- The cloud comes from [V-23](../../validation/V-23_hydrogen-spill/README.md). Its distances agreed with seven spills within a factor of 2 where the edge could be located, but its full pass mark was missed.
- Each closed space is one well-mixed volume with a low and a high opening. Lighter gas and wind drive the flow.
- The blast sum balances gas made by the flame against gas leaving. It gives 26 to 417 kPa for FFI's room, depending on how rough the flame is. The test gave over 200 kPa. We compared this afterwards, so it is not a blind test.

| Input | Value | Source or range |
|---|---|---|
| Fuel and pod size | 821 kg; 8.2 x 2.1 m | [AP-026](../AP-026_breakthrough-sea-duck/README.md) |
| Hold and exits | 36.1 m³; side door 6.8 m from the nose | [AP-019](../AP-019_large-aircraft/README.md) |
| Open door | 1.5 m² | est |
| Time to empty a torn tank | 10 s | est, 3 to 60. At 60 s the 5 m/s cloud above 15% reaches 45 m instead of 67 |
| Push behind a broken pipe | 1 bar, 70% of full liquid flow | est, 30 to 100% |
| Wind pressure across a bay or the hold | 0.3 of the wind's full pressure | est, 0.1 to 0.6. The 32% in the hold becomes 22 to 39% |
| Burning rate of a kerosene pool | 0.039 kg/m² each second | recalled from fire handbooks |
| Share of the fire's heat sent out as radiation | hydrogen 5 to 15%, kerosene 10 to 30% | est. FFI suggests 5 to 10% for hydrogen |

**What matters most:** whether both ends of the hold are open, how fast the valves shut, and the size of the leak.

## What this does not prove

- That anyone survives. Injury, smoke, cold burns, lack of oxygen and panic are left out.
- That the tank or the hull holds in a crash.
- How long a real cloud lasts, or what it does around a wing and hull. The cloud model has no aircraft in it.
- The strength of an explosion outdoors. FFI measured at most 0.03 bar in the open, from much smaller spills.

**Run it again:** about 10 seconds.

```bash
source tools/setup/activate.sh
python analysis/AP-033_crash-cloud/crash.py
```
