# V-15: checking the aircraft generator against real aircraft

**Status:** draft, not checked by a person. **Date:** 2026-12-29, 22:31 to 22:43 CST. **Prepared by:** AI agent

[AP-018](../../analysis/AP-018_aircraft-generator/) draws, weighs and flies a whole family of Sea Ducks on paper. Its results may decide how big the first aircraft is, so we ran its rules on aircraft that already exist and compared the answers with published figures.

**Result: missed.** The sums are done correctly, but the rules behind them are off in both directions. The errors nearly cancel: the 17-tonne aircraft goes from 1,092 to 1,619 kg of cargo down to about 990 to 1,500 kg. The uncertainty is much larger than that shift, roughly -200 to 2,400 kg.

## How well each part did

| Part | Pass mark | Score | What we saw |
|---|---|---|---|
| Climb on one engine | Slope within 0.8 points | 4 of 9 | Too pessimistic. It gives 1.2 to 1.4 points too little slope for the Do 228 and Twin Otter, and 2.0 to 2.6 too little for the ATR 42's one-engine ceiling. The four passes only show that a certified weight is possible |
| Fuel | Within 10% | 6 of 15 | Good for small turboprops at high power (0 to 4%). It uses 8 to 40% too much for ATR trips and CL-415 ferry flights, and 11 to 23% too little for the C-212, the SkyCourier, Twin Otter loiter and DHC-515 slow cruise |
| Drag | Within 15% | 4 of 5 | Good for the CL-215, PBY-5A, Twin Otter and C-212. About 29% too high for the Albatross, using our estimate of its shape |

[predict.py](predict.py) was frozen at 22:34:17, before the maker's sheets were opened ([fingerprints](results/frozen.txt)). Only the rows marked "frozen" in [score.json](results/score.json) use those numbers. The rest use the generator's untouched formulas with inputs from the same sheet as the answer, so they are not blind. The C-212, PBY and Albatross answers were known beforehand, and an AI may remember others from training.

Two readings need care. The ATR misses depend on an assumed 250 knots at 20,000 ft. The SkyCourier sheet does not state its cruise speed.

[hand_check.py](hand_check.py) repeats one trip and one climb without any AP-018 code. It gives 1,613 kg of cargo against 1,619, and a slope of 2.43% against 2.42%.

## What each error is worth

Change in cargo for the PACKAGE aircraft with strict reserves. The starting point is 858 kg at 15 tonnes and 1,196 kg at 17 tonnes.

| Error | 15 t | 17 t |
|---|---|---|
| Empty weight wrong by 5% of takeoff weight | ±810 | ±920 |
| Fuel use wrong by 10% | ±360 | ±400 |
| Drag 15% higher | -320 | -350 |
| Climb rule matched to real aircraft, so smaller engines | +530 (about 290 of it is the engine-weight jump below) | +240 |
| No ice protection carried, although it cruises at 6,000 m | -140 | -150 |
| Engine pods stay the same size however large the engine | -70 | -80 |
| No unusable fuel or oil counted (our estimate) | -65 | -70 |
| Cruise allowed too close to the stall | -30 | -30 |

| All fixes together | Strict | Expected | Adverse | Plausible range |
|---|---|---|---|---|
| 15 t | 764 | 1,133 | 677 | -370 to 2,260 |
| **17 t** | **1,091** | **1,503** | **994** | **-190 to 2,420** |

The range combines errors of 3% of takeoff weight in empty weight, 5% in fuel and 8% in drag, all in the same direction. AP-001's own weight misses were larger, with a spread of 8.5%, so weight is the number to work on.

## Do the three conclusions hold?

**17 tonnes carries over 1,000 kg in all three conditions, and 15 does not: no.** After the fixes, 17 tonnes falls just short in the adverse case, and the uncertainty is over 1,000 kg either way. The comparison is firmer: 17 tonnes carries about 320 to 370 kg more than 15.

**A hull 4.9 m wide is unaffordable: yes, for this trip.** At 17 tonnes it carries nothing in any condition (-1,730 to -1,130 kg). If the extra weight and drag were only half as large, it would still range from -430 to 130 kg.

**A turboprop Albatross at 13,882 kg carries at most a few hundred kilograms: only with today's engines at 3,000 m.** There it carries from nothing up to about 690 kg. AP-018 gave the Sea Duck better engines and 6,000 m, and the Albatross neither. With the same help, and the lower drag that Grumman's brochure implies, the Albatross carries about 750 to 1,460 kg. That is level with our 17-tonne design at a lower takeoff weight.

## Limits the results do not show

- **The cargo can only arrive by runway.** The 17-tonne aircraft reaches the islands at about 15 tonnes, but its water limit is 13.6. If it had to land on water, it would carry between nothing and 106 kg.
- **It is too heavy to leave from the water in the strict and adverse cases,** by 133 and 237 kg. AP-018 reports a pass because it checks only the expected case.
- **It cruises unpressurised at 19,700 ft for about nine hours.** The FAA warns of [decompression sickness](https://www.faa.gov/pilots/safety/pilotsafetybrochures/Altitude-Induced_Decompression_Sickness.pdf) above 18,000 ft. In the tropics that height is also usually below freezing (recalled, to be checked against the San Cristóbal balloon records). Cruising at 4,500 m costs about 350 to 420 kg of cargo.
- **The 555% spare buoyancy counts the whole hull up to the roof.** Below the cargo floor it is 154%. The 80% rule, [14 CFR 25.751](https://www.law.cornell.edu/cfr/text/14/25.751), is for separate floats. The hull rule is [25.755](https://www.law.cornell.edu/cfr/text/14/25.755).
- **The flooding check never looks at rolling over.** The hull alone is unstable sideways, as on most flying boats, so the wing-tip floats must be part of the check.

## Proposed changes to AP-018

None of these has been applied to AP-018. We ran them on a separate copy, except the `levers.py` rows, and they give the same cargo as the table above to within 6 kg.

| File and line | Now | Proposed |
|---|---|---|
| `generate.py` 96 | `.06 * disc + extra_m2) * 1.03` | `.012 * disc + extra_m2) * 1.08`, with `prop_q=.85` in `levers.py` and `candidates.py` |
| `generate.py` after 62 | nothing | `s = max(1, (d["kw"] / 783) ** .7); n = next(q for q in x["bodies"] if q["name"] == "nacelles"); n["wet_m2"] *= s; n["frontal_m2"] *= s` |
| `generate.py` 132 | `d["engine_kg"] or M.engine_kg(d["kw"])` | `d["engine_kg"] or (M.engine_kg(d["kw"]) if d["kw"] <= 1268 else .27 * d["kw"])` |
| `candidates.py` 17 | `if c["kw"] > 1300` | `if c["kw"] > 1268` |
| `generate.py` 48 | `air_and_ice=M.EQ["air_and_ice"]` | `air_and_ice=max(M.EQ["air_and_ice"], g["air_and_ice"]) if d["air"] < AIR else M.EQ["air_and_ice"]` |
| `generate.py` 48 | `small_parts_left_out=300 * k23)` | `small_parts_left_out=300 * k23, trapped_fuel_and_oil=.0027 * d["run_kg"] + 20)` |
| `generate.py` 80 | `> 1.05` | `> .77` |
| `generate.py` 142 | `out["expected"]` | `{k: max(t.get(k, 1e9) for t in out.values()) for k in ("fuel_kg", "arrive_kg", "leave_island_kg")}` |
| `generate.py` 121 | no such check | add `n["lands on island water, kg"] = (d["water_kg"] - trip["arrive_kg"], 0)` |
| `generate.py` 117 | `fl.at(99, 0, 0)[0]` | `fl.at(99, 0, 0, [(-1, 99, M.FLOOR * lam, 99)])[0]` |
| `levers.py` 47 | Albatross at 3,000 m with today's fuel use only | also run it with `air=.66, sfc=.9` and a drag area of 2.5 m² |

The engine-weight line matters most in `levers.py`. Above 1,268 kW it uses 0.20 kg per kW, while `candidates.py` uses 0.27. That adds 310 to 350 kg to the PACKAGE cargo in `levers.json`.

The climb values were chosen after seeing the answers, to fit four real aircraft. They need a fresh aircraft as a test. The Dash 8-300 or CN-235 flight manual would do.

## Run it again

```bash
source tools/setup/activate.sh
python validation/V-15_generator-vs-real-aircraft/predict.py       # seconds; do not add --write
python validation/V-15_generator-vs-real-aircraft/score.py         # seconds
python validation/V-15_generator-vs-real-aircraft/corrected.py     # about 35 s
python3 validation/V-15_generator-vs-real-aircraft/hand_check.py   # instant
```

## Sources

- [ATR 42-320 sheet](https://www.atr-aircraft.com/wp-content/uploads/2020/07/42-320.pdf): fuel, cruise, one-engine ceiling
- [Dornier 228 facts and figures](https://dh0f9za0kua5m.cloudfront.net/uploads/2019/07/Fixed-wing-Dornier-228.pdf): 400 ft/min on one engine
- [Twin Otter 400](https://dehavilland.com/twin-otter/): fuel and payload. [GlobalAir](https://www.globalair.com/aircraft-specifications/viking-air-ltd/twin-otter-dhc-6-400-specifications/1567): 340 ft/min on one engine, conditions not stated
- [DHC-515 sheet](https://dehavilland.com/wp-content/uploads/2026/07/DHC-515_Spec_Sheet_v16-DIGITAL.pdf): weights, fuel, range
- [SkyCourier brochure](https://cessna.txtav.com/-/media/cessna/files/brochures/turboprop/skycourier_passenger_brochure.pdf): 920 nm with reserves
- [Grumman G-111 brochure](https://www.antillesairboats.com/_files/ugd/82271a_7d9e9c181d3a460e8e48cde913d161ad.pdf): weights and range. [Plane & Pilot](https://planeandpilotmag.com/article/grumman-g-111-albatross): 110 gallons an hour
- Wikipedia pages named in [inputs.json](inputs.json), [14 CFR 25.121](https://www.law.cornell.edu/cfr/text/14/25.121), and AP-007's drag cases
