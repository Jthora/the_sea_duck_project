# What is wrong with the lighter aircraft?

*Research report. Started 2026-12-29 18:10 CST, finished 2026-12-29 18:20 CST. Later corrections are in [decisions](../../decisions.md).*

**The new shape is a real improvement, but today's-technology version (PROVEN) is probably about 300 kg heavier than [report 7](7-integration.md) says.** I expect about 6,200 kg empty (5,550 to 6,850, estimate). It should still carry 1,000 kg over 300 nautical miles (nm), with little to spare, but probably not over 600 nm.

Report 7's main script gave identical results on a copy. I then recalculated cargo, climb and floating with new code, and estimated weight from real aircraft. Everything is calculated; no person has checked it.

```bash
python3 analysis/AP-010_light-airframe/skeptic/recheck.py            # plain Python, 5 seconds
source tools/setup/activate.sh
python analysis/AP-010_light-airframe/skeptic/group_code_checks.py   # 5 seconds
```

## Three key results

| PROVEN | Report 7 | My code, same inputs | My code, my inputs |
|---|---|---|---|
| Empty weight | 5,897 kg | | **6,197 kg** |
| Cargo, 200 / 300 / 600 nm | 1,656 / 1,452 / 848 kg | 1,657 / 1,452 / 849 kg | **1,329 / 1,118 / 493 kg** |
| One-engine climb, 15 °C (needs 2.0%) | 2.3% | 2.3% | **2.0%** |

So the arithmetic is sound, and the doubt is in the inputs. I use 2.6 m² of drag area instead of 2.39.

My cargo sum also came within 16 kg of the [maker's figures](https://dehavilland.com/wp-content/uploads/2026/07/DHC_Twin_Otter_300-G_FLOATS_V2_Digital.pdf) for a Twin Otter on amphibious floats, using drag worked out from its top speed.

## Against real amphibians

| Aircraft | Empty share of takeoff weight |
|---|---|
| Report 7, RADICAL / IMPROVED | 57% / 62% |
| CL-215, weighed, land / water limit | 65% / 75% |
| Goose | 68% |
| **Report 7, PROVEN** | **68%** |
| Twin Otter on amphibious floats | 69% |
| PBY-5A at design weight | 70% |
| **My estimate for PROVEN** | **72%** |
| Seastar (composite), civil Albatross, Mallard | 72 to 75% |

IMPROVED would beat them all. Lower published figures are 53% for the Turbo Goose, from one secondary source, and about 60% for heavily loaded military aircraft.

My weight averages four overlapping routes: real amphibians (6,098 kg), a SkyCourier put on floats (6,256), our formulas' usual miss on aircraft designed after 1960 (6,127), and report 7 corrected item by item (6,305).

## Faults, largest first

These overlap, so do not add them up.

| Fault | Effect | Fix |
|---|---|---|
| At 30 °C it climbs too slowly at full weight, with my drag | 120 to 410 kg less load | 3.0 m propellers, or a hot-day weight limit |
| Parts left out: wide wheel legs 100, ramps and kneeling 45, stern cover 45, stiffer booms 40, tail edge 38, unusable fuel and oil 35 | 300 kg (est) | Draw and weigh each |
| Growth allowance is only 5% | 280 kg (est) | Plan with 10% |
| "+65 kg corrected" hides hull +313 and wing, booms and tail -248. The method behind the -248 was up to 45% light on real parts | up to 248 kg | Predict a small twin's itemised weights unseen |
| Heating and ice approval given up, but listed as "real" savings | 131 kg returns with them | Label it "given up" |
| The cargo table is kinder than report 7's own middle draw (5,985 kg, 2.57 m²) | 111 kg at 200 nm, 136 kg at 600 nm | Quote the middle draw |
| Drag was raised 15%, but four real aircraft missed by 26% | 0.22 m²: 59 kg at 600 nm | Use 2.6 m² until a model is tested |
| Balance was checked with 500 kg only. With 1,000 kg placed 1 m too far forward it reaches 11.0% (limit 12%) | loads above 1,000 kg not shown usable | Move the wing 5 cm; mark load positions |

I found no saving counted twice.

### Faults without a weight

- **The pool test would mislead.** Its 34 mm deck height includes a 10 mm lip that the instructions leave out. The bare deck should sit at **24 mm**, which report 7 would read as "redraw the rear". Correct this before anyone prints it.
- **Loading afloat.** With 1,000 kg at its edge, the deck is only 0.07 m above still water. Limit this to 500 kg (0.17 m) or add buoyancy, and test it on the same model.
- **Takeoff.** At 30 °C the main method runs out of tank data. The stricter one gives 14% spare thrust; the target is 25%.
- **Spray and bouncing.** My spray number is 0.067, and [NACA TN 1524](https://ntrs.nasa.gov/citations/19930082208) calls 0.103 excessive (search extract). That is encouraging, but bouncing needs a tank test.
- **Flutter.** Carbon booms shake at about 5.3 Hz and the wing at 2.0 Hz. A whole-aircraft calculation is still needed.
- **Salt and insects.** If half the gain from seals, fillets and cooling fades, drag rises 0.08 m². IMPROVED also loses 0.07 m² without its smooth wing.
- **Cost is missing.** Carbon wing, kneeling wheels, lifting stern and slim hull all need approval at once. The [certification report](../certification-path.md) lists €150 million for the Seastar's relaunch. A metal first wing would remove one approval, but gives back much of the 438 kg carbon saving.

## Where the group was too timid

| Chance | Gain |
|---|---|
| One body with a side door, designed as a full rival | about 450 kg of cargo over 200 nm |
| 45 minutes of reserve only, where rules and nearby airports allow | 225 kg over 200 nm |
| Lighter wheels (half of member 5's 180 kg) and data-sheet propeller weight | 175 kg, already in my estimate |
| The floor at the inner door is 0.46 m above water, not 0.21 m; the check used an old door position | room to lower the floor |
| A smaller aircraft | cheaper to build and approve |

The 5,670 kg Twin Otter on floats carries 1,038 kg over 250 nm with 45 minutes in reserve. That is 18% of its takeoff weight, against 17% for my version of ours. **Our case must rest on the hold, rear loading and rough water.**

## My chances

These say whether the design could do the job, not whether it gets funded or approved. I cut each by 15% (estimate) for spray, takeoff, flutter and wheel legs.

| Goal | Report 7, PROVEN | Mine, PROVEN | Mine, IMPROVED if its technology arrives |
|---|---|---|---|
| (a) 500 kg, 200 nm | 90% | **81%** | 84% |
| (b) 1,000 kg, 300 nm | 65% | **50%** | 71% |
| (c) 1,000 kg, 600 nm | 36% | **13%** | 35% |

## Next

1. Promise (a), aim for (b), and drop (c) for the first aircraft.
2. Correct the pool test, then add a weight at the deck edge.
3. Draw and weigh the wheel legs and stern cover.

## Not verified

My missing-item weights, hot-day power loss and 500 kg spread are estimates. I did not recalculate flooding, stability or structure. I searched for typical growth figures and found none.
