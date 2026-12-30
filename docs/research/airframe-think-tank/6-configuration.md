# Is this the right shape?

*Research report. Started 2026-12-29 17:18 CST, finished 2026-12-29 17:28 CST. Later corrections are in [decisions](../../decisions.md).*

**The very wide hull was chosen too early. The twin booms were not, but they need a rival.** Narrowing the hull to fit its cargo saves about 680 kg. Swapping the booms and rear ramp for an ordinary tail and a side door saves roughly 400 kg more. That aircraft would carry about 1,650 kg over 200 nautical miles (nm), against 1,230 kg with booms.

All results are **calculated** unless marked. Every shape has the same hold, wing, engines and 8,618 kg takeoff limit. Run it from [AP-009](../../../analysis/AP-009_configurations/README.md) with `python analysis/AP-009_configurations/configs.py`.

## How far to trust it

The drag sum made six real aircraft 4 to 12% too fast, so real drag is probably about 20% higher. Columns marked * include that. The takeoff sum failed its test: it says a 1948 NACA flying boat cannot leave the water, while NACA calculated 22 seconds from tank tests.

Trust the differences more than the totals: the weight method can be wrong by about 730 kg in every row at once.

## Cargo by distance

Cargo in kg, with full reserves. Drag area is the flat plate with the same drag.

| Shape | Empty, kg | Drag, m² | 200 nm | 300 nm | 600 nm | 200 nm* | 600 nm* |
|---|---|---|---|---|---|---|---|
| As drawn | 7,222 | 2.43 | 300 | 88 | none | 236 | none |
| Twin boom, ramp, narrow hull | 6,359 | 2.11 | 1,231 | 1,037 | 464 | 1,176 | 351 |
| Twin boom, side door | 6,239 | 1.90 | 1,379 | 1,191 | 639 | 1,329 | 538 |
| Single body, rear ramp | 6,113 | 1.93 | 1,501 | 1,313 | 758 | 1,451 | 654 |
| Single body, H-tail, side door | 6,010 | 1.74 | 1,628 | 1,446 | 910 | 1,583 | 817 |
| Single body, side door | 5,993 | 1.72 | 1,648 | 1,467 | 933 | 1,603 | 841 |
| **Real:** Twin Otter on floats, 5,670 kg | 3,888 | 2.46 | 914 | 754 | 282 | | |
| **Imagined:** SkyCourier on floats | 6,166 | 2.86 | 1,268 | 1,034 | 347 | | |

The last two use drag worked out from [published speeds](https://dehavilland.com/wp-content/uploads/2026/07/DHC_Twin_Otter_300-G_FLOATS_V2_Digital.pdf), so compare them with the * columns. A smaller certified aircraft on floats already carries three times what our drawing does. Ours must offer a better hold, rougher water, or both.

## What the booms cost and buy

**They cost** 280 kg (190 to 400) and 0.19 m² (0.16 to 0.22). That is about 300 kg of cargo at 200 nm. The rear ramp costs another 120 kg and 0.2 m². Real aircraft do not settle it: five twin-boom freighters average 58% empty weight and three single-body ones 55%.

**They buy** a straight path into the full-size hold with no tail overhead. We are not collecting that benefit yet: AP-005 found the built-in ramp too steep, or too short to reach the ground. A 1.8 m side door still admits a stiff box 0.6 m wide and about 3.6 m long.

## Savings in the three technology cases

Each row is measured from the fitted twin boom. **Do not add these to the hull or wing reports.**

| Case | Change | Weight, kg | Drag, m² | Penalty |
|---|---|---|---|---|
| Proven | Single body, side door | -397 (-519 to -303) | -0.39 (-0.45 to -0.33) | Slower loading, less of the show's look |
| Improved | The same, with a 47 m² wing and stronger flaps | -381 (-511 to -255) | -0.63 (-0.69 to -0.56) | Engine-failure handling; almost no extra cargo |
| Radical | The same, with a 40 m² wing and electric fans | -213 (-352 to -58) | -0.74 (-0.81 to -0.68) | Loses cargo to fan and battery weight |

Narrowing the hull is separate: -683 kg and -0.44 m². A cross-check using the PBY-5A's weight per square metre gives a quarter less saving on the shell. [NACA found](https://ntrs.nasa.gov/citations/19930081937) that hulls with equal length² × width behave alike on water. We need 330 m³ and have drawn 505. A hold for a 2.24 m military pallet would add back about 500 kg.

## Smallest useful aircraft

Takeoff weight in kg, drag as summed to 20% higher.

| Mission | Twin boom, ramp | Single body, side door |
|---|---|---|
| 500 kg over 200 nm | 6,120-6,240 | 5,270-5,360 |
| 1,000 kg over 300 nm | 8,520-8,700 | 7,390-7,530 |
| 1,000 kg over 600 nm | 10,130-10,540 | 8,790-9,040 |

The full mission crosses 8,618 kg in every layout we sized. Above it, US [Part 25](https://www.ecfr.gov/current/title-14/section-25.121) airliner-type rules apply, including a 2.4% climb on one engine. Allowing 5% more empty weight for those rules (estimate) gives about 9,900 kg for the single body and 11,900 kg for the twin boom. Better to stay below and fly 1,000 kg over 300 nm.

## Rejected for now

| Idea | Why | What would reopen it |
|---|---|---|
| Nose door | 160 kg heavier than a side door, and a leak at the bow | A door that stays dry in a wave-tank slamming test |
| Push-pull engines above the hull | 80 kg heavier | A maker's data showing no rear-propeller loss |
| Sponsons (stub floats on the hull) | No net saving; more drag | Tank tests showing safer handling in waves |
| Electric fans | 135 kg less cargo than the plain single body | Fans, wiring and battery under 100 kg |
| Box wing | Wing may weigh 1 to 2 times normal | A stress model under 1.1 times |
| Hydrofoils | Cargo sets the hull width, so foils cannot slim it. Water boils at the foil near takeoff speed | A tank test showing half the landing load |
| SkyCourier on floats | Matches our twin boom, but is only an idea | A float maker's written weight |

Recent blown-wing and foil patents exist. Ordinary slotted flaps behind the propellers are an open route, but need a patent lawyer's check.

Our judgement scores choose no clear winner. With random weights, single bodies with side doors won 51% of the time and twin booms 48%. If the show's look counts for 30%, the twin boom with a ramp comes first.

## Problem, solution and test

**Problem:** we may be paying for a rear opening nobody needs. **Solution:** narrow the hull now, and develop a single body with an H-shaped tail as a rival until two cheap tests are done.

1. **Loading trial.** Mark out both doors with timber and tape, then load three pallets and long boxes. Prediction: 0.6 m wide boxes up to 3.6 m go through the 1.8 m side door. If they jam, or real cargo is longer, the ramp earns its place.
2. **Swap-tail model.** Print one 1:8 hull with two rear ends, no wing, and measure drag at 25 m/s. Prediction: the single body has **0.65 times** the drag (0.62 to 0.69), a gap of about 2.4 N. Above 0.85, our drag case against the booms fails.

## Not verified

Balance, floating angle, flooding and flutter of the narrow shapes. The rates for doors, tail cones, fans and foils are estimates. The C-130 drag share behind our ramp figure came from a search extract.
