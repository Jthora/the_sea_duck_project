# Does each kilogram of solar earn its place?

*Research report. Started 2026-12-29 17:01 CST, finished 2026-12-29 17:07 CST. Later corrections are in [decisions](../../decisions.md).*

**One square metre does, on any aircraft left at anchor. Eight square metres does if the aircraft often spends days away from shore power. Covering the whole upper surface does not.** A separate battery earns its place as emergency supply, never as a way to fly further.

The group's main answer holds: solar adds kilometres, not hundreds, and cannot hold the aircraft up. But the reports hide how much range panels cost at today's weight, and undersell solar for survival and small drones.

I reran every script on a copy and the result files matched exactly. Figures are middle-case estimates at 115 knots unless marked. Comparison sums are mine, built on [range.py](../../../models/energy/range.py) and [emergency.py](../../../models/energy/emergency.py).

## The same 23 kg, spent six ways

Eight square metres of panel weighs about 23 kg. Each option here replaces 23 kg of cargo on a 556 km (300 nm) flight.

| Option | Extra km, hydrogen / turboprop | In an emergency | At anchor | Cost, upkeep and approval |
|---|---|---|---|---|
| **Panels, 8 m²** | +0.4 / +0.7 | About 760 W in sun, nothing at night | Best after about a day | $14,000 plus approval; may need replacing in 5 to 8 years |
| **Battery** | +1.3 / +1.7, if charged ashore | 3.7 h of essentials with a light pack; 1.0 h with today's approved type | 1.3 or 0.4 days, then flat | Approved types exist; needs capacity tests |
| **Fuel** | **+34 / +28** | 20 kg gives 20 km, if an engine runs | None without a running engine | Cheapest; no new approval |
| **Ram-air turbine, 1 kW** | 0 | Day and night, but only while moving | None | Moving parts to test; must be approved |
| **Fold-out panels, about 1.1 kW** | 0 | None in flight | Similar to built-in, once unrolled | About $8,800; no skin to repair |
| **Nothing: fly lighter** | +1.5 / +1.5 | None | None | Free |

Panels lose to flying lighter by about 1 km, the small loss the group found. [The US rule](https://www.law.cornell.edu/cfr/text/14/23.2525) asks for enough backup to feed essential loads until a safe landing. Solar fails at night, so it cannot replace any of that battery.

## Three results checked by hand

1. **Carrying cost, 63 W per kilogram.** Lift-related drag is 3,408 N. 2 x 3,408 / 8,618 kg x 59.2 m/s / 0.744 efficiency = 62.9 W. Correct.
2. **Glide on sunlight, 186 m.** 2.6 kW x 672 s x 0.744 = 1.30 MJ, against 7,000 N of drag. Correct, but see fault 5.
3. **Range at 7,220 kg empty, 294 km on hydrogen.** 198 kg of hydrogen and tank gives 742 kWh, or 1.38 hours. Correct, and it leads to fault 1.

**Energy balance:** 27.3 m² x 5.71 kWh x 17% x 65% is 17.2 kWh a day, as reported. I found no energy created from nothing.

## Faults, worst first

| # | Fault | Effect | Fix |
|---|---|---|---|
| 1 | **The same 198 kg is spent twice.** The integration report leaves 198 kg for energy, then lists a 3.7 km loss as if 79 kg of panels fitted as well | With cargo fixed, full panels cut hydrogen range from **294 to 177 km**, turboprop from 239 to 143. Eight square metres cuts them to 259 and 211. The electric aircraft's weekly 11 km becomes 6.6 | Print this beside the existing table |
| 2 | **"Low" and "high" are not the ends of the range.** "Low" pairs bad panels with a small area, which reduces the harm. "High" needs every input to be lucky | In 20,000 random draws, full panels on hydrogen gave -6.5 / -3.5 / -1.2 km (1 in 10, middle, 9 in 10). One draw in five was worse than "low". None reached the "high" +11 km | Report random draws, and fix the area first |
| 3 | [Report 3](3-electrical-system.md) credits sunlight during taxi, climb and approach but charges for weight only in cruise | With cruise only, 8 m² goes from -0.2 to -0.6 km on the turboprop, and -0.8 to -1.1 on hydrogen | Use the same hours for both |
| 4 | **The separate battery is compared unfairly both ways.** `range.py` adds 57 kg without removing the batteries it replaces. Report 3 swaps heavy approved batteries for a light unapproved pack and calls the saving a benefit | Using light packs on both sides, report 3's 0.26 kg hydrogen gain becomes a 0.05 kg loss. A shore-charged pack saves hydrogen only on flights under about 2.3 hours | Compare like with like |
| 5 | The emergency script gives panels thrust but no drag | The drag guesses cost 33 to 269 m of glide, day or night, against 186 m gained in sun | Subtract drag; claim no glide benefit |
| 6 | The best case is never priced in full. 53.7 m² at $21,000 is **$1.1 million**; the script says $134,000 | Hydrogen saved is worth about $10,800 a year at the highest price. The 0.8 kg/m² also leaves out crack-safe glue; at 1.6 kg/m², +11 km becomes +8 | Price it, and weigh a glued sample |
| 7 | "No limit" afloat rests on a 4% margin and average sun | On a poor St. Louis winter day, 5 kWh and 8 m² last 2.3 days, against 1.6 without panels | Say "days, not forever"; carry a hand pump and beacon |
| 8 | Report 3 lists less engine idling as a solar benefit | The battery saves the 33 kg. Refilling it from the generator costs only 0.2 kg | Credit the battery |

## Sources behind the bold claims

- **Feathering, worth 21 km.** The [Caravan article](https://www.aopa.org/news-and-media/all-news/2016/september/pilot/glide-performance) reports 500 ft/min at 95 knots, which means a 19:1 glide. It also quotes 14:1, which makes feathering worth about 19 km. The engine was idling, not stopped. The conclusion survives.
- **Beaver seaplane, 86% of flights.** The [study](https://www.mdpi.com/2226-4310/12/3/164) says "86% of the mission in one season" in one place and "86% of the missions" in another. It also finds that solar *lowers* fuel burn, using 25 to 29% cells. Report 3 mentions neither. Reproduce that result with our script.
- **Hail, 21 to 41% loss.** [Confirmed](https://www.energy.gov/sites/default/files/2014/01/f7/pvmrw13_ps2_westpak_brown.pdf), but each sample was a single cell hit once in the centre. That describes a struck cell, not a whole roof.

## Where solar is better than the group said

- **Against batteries we can buy.** Report 5 says a battery of equal weight wins for 13 hours, using a light 176 Wh/kg pack. Against the approved 49 Wh/kg type, 8 m² wins after about **one hour** of sun.
- **At anchor.** One square metre weighs 2.9 kg and makes about 0.63 kWh on a tropical day. The same weight of light battery holds 0.37 kWh once. Flying that panel costs about 9 kg of hydrogen over 400 flights, a fair price for never finding dead bilge pumps.
- **Eight good square metres can break even.** With flush 20% cells at 2.1 kg/m² and report 1's stronger sunlight, the turboprop gains 0.4 km.
- **Small drones.** Report 4's 120 kg drone gets 162% of its flight power from the sun, yet the integration report leaves it out. A real 6.8 kg aircraft [flew 81.5 hours](https://robohub.org/solar-powered-flight-for-81-hours-a-new-endurance-world-record), needing 35 to 46 W and collecting up to 260 W. This is solar's strongest case.

## What I would fit

| Item | Verdict | Test that would change my mind |
|---|---|---|
| 1 m² on the hull roof | **Yes**, on every version | A month moored with batteries never below half |
| 8 m² | **Optional kit** for remote work | Under 3 kg/m² wired, with no measurable drag |
| Full coverage | **No** | Under 1.5 kg/m², flush, at a price we can pay |
| About 5 kWh of separate emergency battery | **Yes**, for safety | Full load, cold, aged and dark |
| Fold-out panels | **Yes**, when the mission needs them | Timed set-up on a beach |

## Not verified

Panel drag is still a guess. The random draws treat inputs as unrelated, within the group's estimated ranges. I read most of the Beaver study, but no C-17 formation paper, gallium-arsenide data sheet or patent. The 81-hour flight's own paper was too large to open, so I used a news article. Turbine and battery prices were not checked.
