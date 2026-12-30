# AP-014: cargo first, and watching the waves instead of fighting them

**Class:** A explore &nbsp; **Status:** draft, not checked by a person
**Date:** 2026-12-29, 20:41 to 20:55 CST &nbsp; **Prepared by:** AI agent (see [ai-use.md](ai-use.md)) &nbsp; **Checked by:** nobody yet

**The first Sea Duck puts cargo first. It waits for calm water instead of carrying extra equipment for rough water.** This works well where the landing place is sheltered. It fails in open channels, where a calm enough day may not come for weeks.

**Update, 2026-12-29 21:32 CST: do not choose an engine yet.** One guessed propeller number decides which is best. [See below](#one-number-could-change-the-answer).

Two changes each lift hot-day cargo over 300 nm (nautical miles) from about 730 kg to more than 1,000 kg: stronger engines, or a wing 2 m longer. We suggest the engines, because they leave more margin.

## Can we just watch the weather?

We counted three years of modelled wave heights, hour by hour. A day is usable if the aircraft can leave in daylight, fly 3 hours, and find the water calm enough for the 2 hours it needs there.

We have not yet tested what waves the hull can take. **1.0 m was a working limit, not a result, and it now looks too hopeful.** [AP-020](../AP-020_large-hull-water/README.md) suggests 0.45 m for short waves and 0.8 m for long ones. That cuts usable days at sheltered Santa Cruz from 99% to 53%. "Leave below 0.8 m" keeps 0.2 m in hand for waves that grow during the flight.

| Landing place | Usable days, limit 1.0 m, leave below 0.8 m | Longest wait | Usable days, limit 1.5 m, leave below 1.3 m |
|---|---|---|---|
| Santa Cruz, Galápagos, sheltered north side | **99%** | 2 days | 100% |
| Bahamas bank | **79%** | 14 days | 96% |
| The Minch, Scotland | 34% | 44 days | 63% |
| Santa Cruz to Floreana channel | 25% | 184 days | 90% |
| San Cristóbal to Santa Cruz channel | 2% | 570 days | 51% |
| Cocos Island, north side | 1% | 687 days | 41% |

**Leaving a margin matters.** With no margin, up to 12% of flights would arrive to find waves over the limit. With 0.2 m in hand, that falls below 1%. Waves can still build while the aircraft is unloading: up to 5% of flights in the worst place, Cocos Island.

### The rule we suggest

1. Read the waves **at the landing place**, not only at departure. A forecast alone is not enough.
2. Leave only when they are at least 0.2 m under the limit and not forecast to rise.
3. Carry enough fuel to reach a sheltered backup or a runway. Returning home without refuelling costs a lot of cargo: today's aircraft takes 500 kg about 300 nm and back, or 1,000 kg about 175 nm and back.
4. Choose sheltered water first. **Moving to the calm side of an island helps more than strengthening the aircraft.** Santa Cruz is usable on 99% of days on its north side, and the channel south of it on 25%.

| Problem | Solution | Test |
|---|---|---|
| Remote places have no wave reading | A small drifting or moored buoy. An [open design](https://github.com/jerabaul29/OpenMetBuoy-v2021a) exists | Compare the model with public buoy records for one year |
| Open channels are rarely calm enough | Map a sheltered landing place near each destination | Repeat this count for each mapped place |
| We do not know our real wave limit | Predict hull loads in waves | Match the published Convair Skate wave tests first |

## Which wing and engine carry the most?

We tried 504 mixes of engine, wing area, span, struts and cruise speed. A mix passed if it climbed at 2.0% on one engine at 30 °C, kept 25% spare thrust on the water, and stalled at 65 knots or less. 145 passed.

| | Now | **Stronger engines** | Longer wing | No struts |
|---|---|---|---|---|
| Engine | PT6A-60A | **PT6A-65B** | PT6A-60A | PT6A-65B |
| Wing span | 25 m | **25 m** | 27 m | 23 m |
| Cargo over 300 nm, normal day | 1,115 kg | **1,037 kg** | 1,076 kg | 987 kg |
| Cargo over 300 nm, 30 °C day | 728 kg | **1,037 kg** | 1,076 kg | 987 kg |
| Cargo over 600 nm, normal day | 492 kg | 383 kg | 467 kg | 327 kg |
| Climb on one engine, 30 °C (2.0% needed) | 1.3% | **3.0%** | 2.04% | 2.05% |
| Least spare thrust on the water | 35% | **48%** | 39% | 43% |
| Empty weight | 6,200 kg | 6,235 kg | 6,274 kg | 6,262 kg |

**First suggestion, now on hold: PT6A-65B engines with today's wing.** The longer wing carries 39 kg more, but passes the climb test by only 0.04 points. That is far smaller than our errors, so any growth in weight or drag would fail it. The longer wing remains a good second choice, and it does better on long trips.

A wing area of 61 m², which we already have, came out best. A smaller wing lands faster and needs a heavier hull bottom.

## One number could change the answer

The climb sums compare a real propeller with a perfect one. We guessed that ours gives 0.74 of the perfect thrust in the climb. A free NASA method gives about 0.81 to 0.85 for ordinary blades, and lower values for narrow ones. The [design tools report](../../docs/research/make-or-buy/6-design-tools-data-standards.md) found this, and the [skeptic](../../docs/research/make-or-buy/8-skeptic.md) repeated it.

Cargo over 300 nm on a 30 °C day:

| Propeller factor | PT6A-60A, today's wing | PT6A-65B, today's wing | PT6A-60A, 27 m wing |
|---|---|---|---|
| 0.70 | 457 kg | **1,037 kg** | 801 kg |
| 0.74, our guess | 739 kg | 1,037 kg | **1,076 kg** |
| 0.78 | 1,015 kg | 1,037 kg | **1,076 kg** |
| 0.80 or more | **1,124 kg** | 1,037 kg | 1,076 kg |

These use 120 knots, so they differ slightly from the figures above, which use 130 for today's aircraft.

**If the factor is 0.80 or more, today's engines carry the most and the hot-day problem disappears.** The stronger engines would still climb faster and be the safer guess. The next job is to predict a published propeller test with the NASA method, then use it for our blades.

## The package

1. **Claim.** Watching waves at the landing place is enough in sheltered water, and not in open channels. PT6A-65B engines hold cargo above 1,000 kg on a 30 °C day at any propeller factor from 0.70 to 0.85. **Supported by calculation only.**
2. **Decision.** Cargo first is settled. This package helps choose the engine and landing places. If it is wrong, we lose design time and no hardware.
3. **Requirement.** AC-1 and AC-4, problems P1 and P9.
4. **Design.** Slim aircraft of [AP-011](../AP-011_slim-aircraft/README.md), 8,618 kg (19,000 lb) at takeoff.
5. **Method.** [weather.py](weather.py) counts days. [wing.py](wing.py) reuses the weight, drag, fuel and climb sums of [AP-013](../AP-013_card-gains/README.md) and AP-010.
6. **Inputs.** Wave heights for 2023 to 2025: [Weather data by Open-Meteo.com](https://open-meteo.com/), from public wave models, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We counted days from them. Engine figures come from [EASA's data sheet](https://caa.co.uk/Documents/Download/3939/984aa08e-5352-4da9-824b-309ec7cec37d/2935).
7. **Assumptions.** Daylight is 7:00 to 17:00 local solar time. The model's wave height stands in for a live reading. The cargo table assumes fuel is available at the destination. It includes a reserve to reach a backup.
8. **Verification.** Both scripts run cleanly. The unchanged aircraft gives AP-013's cargo figures.
9. **Validation.** None. We have not compared the wave model with buoys, or these cargo figures with a real aircraft.
10. **Result.** [weather.json](results/weather.json) and [wing.json](results/wing.json) and [propeller.json](results/propeller.json).
11. **Sensitivity.** The wave limit matters most: at 1.5 m instead of 1.0 m, the Floreana channel goes from 25% to 90% of days.
12. **Limits.** Waves only: no wind, storms, fog, currents, or swell period. Grid cells are several kilometres wide, so small bays are not seen. Flutter and dock space for the longer wing are not checked. Not for flight planning, building or flying.

**A correction to AP-013.** It put PT6A-65B cargo on a normal day at 1,048 kg. With the weight model adding 35 kg for the engine and its systems instead of a 20 kg estimate, it is 1,032 kg at the same speed.

**Run it again**

```bash
python3 analysis/AP-014_cargo-first/weather.py    # 8 s, needs internet
source tools/setup/activate.sh
python analysis/AP-014_cargo-first/wing.py        # 7 s
python analysis/AP-014_cargo-first/propeller.py   # 2 s
```
