# V-14: can we trust our empty-weight sums for a large amphibian?

*2026-12-29, 22:31 to 22:48 CST. Prepared by an AI agent. No person has checked it.*

**Not for any aircraft we pick, no.** Only one of four flying boats of 10 to 30 tonnes came within the pass mark. The misses ran from 18 points too light to 13 points too heavy, where one point is 1% of takeoff weight. The sums do better on postwar twin-engine amphibians with piston engines, usually within 2 points. They were 16 points too light on the one modern turboprop amphibian we tried.

**Empty weight** is the aircraft without fuel, crew or cargo. For the new 17-tonne aircraft we expect about **10,800 kg, and anything from 9,600 to 12,400 kg is believable**. At the heavy end it carries almost nothing to the Galápagos.

## Sealed predictions

The method is [AP-001 version 2](../../analysis/AP-001_empty-weight/README.md), unchanged. The pass mark was 3 points for each aircraft.

| Aircraft | Gross weight | Predicted empty | Published empty | Miss, points | |
|---|---|---|---|---|---|
| Martin PBM-5A, amphibian | 27,352 kg | 16,469 kg | 18,030 kg | -5.7 | Missed |
| Beriev Be-6 | 23,456 kg | 14,509 kg | 18,827 kg | -18.4 | Missed |
| Douglas DF | 12,927 kg | 9,217 kg | 7,484 kg | +13.4 | Missed |
| Dornier Do 24T, three engines | 13,700 kg | 9,132 kg | 9,400 kg | -2.0 | Passed |
| Saro Lerwick | 12,882 kg | 9,048 kg | none found | | Not scored |
| *Sikorsky S-43, below our range* | 8,845 kg | 6,369 kg | 5,783 kg | +6.6 | Missed |
| *Martin P5M-2S, above our range* | 31,751 kg | 18,833 kg | 22,325 kg | -11.0 | Missed |

The method makes light 1930s airliners too heavy and armed patrol aircraft too light. Guns, armour and radar probably explain part of that, but we have no part weights to prove it.

### How blind was it?

A script hid every line containing "empty" while we collected sizes and engines. The predictions were then [sealed](frozen.txt) at 22:43:09 and the weights opened afterwards. Three weaknesses remain:

- The AI may remember published weights from its training.
- The PBM-5's "basic" weight, which is empty weight plus fixed equipment, showed through before sealing. The PBM-5 is the version without wheels.
- Many hull and tail sizes were measured from small drawings, and some inputs are estimates. [inputs.py](inputs.py) marks them.

## Further checks, not blind

These were run after scoring, with rough shapes set once.

| Aircraft | Miss, points | What it tells us |
|---|---|---|
| Albatross UF-1 and UF-2; CL-215 as weighed | +1.4, -0.9, -1.5 | The hull sums suit this class |
| **CL-415**, turboprop version of the CL-215 | **-16.3** | It has lighter engines, yet is about 1,000 kg heavier than the CL-215. We do not know which parts grew |
| C-119, C-82 and Noratlas | -0.9, -1.9, -3.4 | Twin booms and rear doors are covered, slightly light |
| PBM-5 without wheels | +0.1 | The PBM-5A's miss is almost all in the wheels |

**Wheels.** The PBM-5A is 3,134 kg heavier than the same boat without wheels. Our formula gives 1,552 kg. Other changes between the two versions may be included, so treat this as a warning.

**Part weights.** We found no part-by-part list for a flying boat near our size. Two much smaller 1920s aircraft show wings 28 to 33% too heavy, tails 55 to 169% too heavy and hulls 24 to 28% too light. The errors partly cancel, so a good total does not prove good parts.

## What to change in AP-018's extras

Figures are for the 17-tonne case.

| Item | kg | Advice |
|---|---|---|
| Small parts left out | +472 | **Drop.** The list was made for a sum of drawn parts. These formulas were fitted to complete aircraft, which already had such parts |
| Growth | +526 | **Drop from the likely figure**, for the same reason. Keep it in the high figure, because our own design can still grow |
| Measured miss | none now | **Add 1.9 points, about 320 kg.** It is the middle miss of the nine nearest aircraft |
| Carbon wing, booms, tail, engine housings and floats | -601 | **Count half until tested.** Every aircraft that fitted the formulas was metal. The composite Seastar's new version came out 8 points heavier than our sum |
| Transport rules, birds and damage | +361 | Keep. It is still a guess, and the CL-415 suggests it could be low |
| Twin booms, floor and rear door | in the sum | Keep as they are |
| Salt protection, longer legs and ramps | +133 | Keep |
| Heavier wheels in a hull | none now | **Missing.** Up to about 1,100 kg if the PBM-5A is typical. Only the high figure covers most of it |
| Bare cabin, no heating or ice protection | -335 | A design choice. The weight returns if we want them |

## Likely empty weight

| Takeoff weight | AP-018 today | Low | **Likely** | High |
|---|---|---|---|---|
| 15,000 kg | 10,020 kg | 8,580 kg | **9,660 kg** | 11,010 kg |
| 17,000 kg | 11,218 kg | 9,620 kg | **10,840 kg** | 12,380 kg |
| Cargo at 17,000 kg over 650 nautical miles and back, expected winds | 1,621 kg | 3,334 kg | **2,024 kg** | 370 kg |

- **Low:** the full carbon saving, no allowance for transport rules, and a formula as heavy as it was on the UF-1.
- **High:** no carbon saving, a formula as light as it was on the PBM-5A, and 5% growth.

These are judgements made after seeing the scores. A miss like the CL-415's would go beyond the high figure. **Keep planning with AP-018's 10,020 and 11,218 kg.** They sit inside the range on the careful side, although for partly wrong reasons.

## Next, all free

1. Draw and weigh the retracting wheels, their wells and doors. Compare the result with the PBY-5A's 890 kg.
2. Find a part-by-part weight list for a CL-215, CL-415 or Albatross, and learn where the CL-415's extra weight went. A request to an owner or archive needs a maintainer's approval.
3. Predict the carbon wing of a published aircraft before looking, then decide how much saving to count.

## Run it again

```bash
python3 validation/V-14_flying-boat-weights/predict.py        # the sealed predictions
python3 validation/V-14_flying-boat-weights/score.py          # checks the seal and scores
python3 validation/V-14_flying-boat-weights/more_checks.py    # checks that were not blind
source tools/setup/activate.sh
python validation/V-14_flying-boat-weights/estimate.py        # 15 and 17 tonnes, about 10 seconds
```

Do not add `--write` to `predict.py`, because that replaces the sealed file. The published figures are in [published.csv](published.csv).

## Sources

- **US Navy data sheets:** [PBM-5A](https://www.aahs-online.org/images/Navy_SAC/PBM-5A.pdf), [PBM-5](https://www.aahs-online.org/images/Navy_SAC/PBM-5.pdf), [UF-1](https://www.aahs-online.org/images/Navy_SAC/UF-1.pdf), [UF-2](https://www.aahs-online.org/images/Navy_SAC/UF-2.pdf), [R4Q-2, the Navy's C-119](https://www.aahs-online.org/images/Navy_SAC/R4Q-2.pdf) and [P5M-2S](http://www.ibiblio.org/hyperwar/USN/SAC/P5M-2S_MarlinSAC-621015.pdf). All give actual weights except the PBM-5 and UF-2 sheets, where we saw no such note.
- **Wikipedia tables, with the books they cite:** [Be-6](https://en.wikipedia.org/wiki/Beriev_Be-6), [Lerwick](https://en.wikipedia.org/wiki/Saunders-Roe_A.36_Lerwick), [Douglas DF](https://en.wikipedia.org/wiki/Douglas_DF), [Do 24](https://en.wikipedia.org/wiki/Dornier_Do_24), [S-43](https://en.wikipedia.org/wiki/Sikorsky_S-43), [CL-415](https://en.wikipedia.org/wiki/Canadair_CL-415), [Noratlas](https://en.wikipedia.org/wiki/Nord_Noratlas), [Wal](https://en.wikipedia.org/wiki/Dornier_Do_J_Wal), and engine pages.
- **Drawings we measured and did not copy:** [PBM-5S](https://commons.wikimedia.org/wiki/File:Martin_PBM-5S_Mariner_BuAer_3_side_view.jpg), [S-43](https://commons.wikimedia.org/wiki/File:Sikorsky_S-43_3-view_line_drawing.png), [Be-6](http://www.airwar.ru/enc/sea/be6.html), [Do 24](http://www.airwar.ru/enc/sww2/do24.html) and [Lerwick](https://airpages.ru/eng/uk/saro_lerwick.shtml).
- **Part weights:** Dornier's chart in [NACA TM 378](https://ntrs.nasa.gov/citations/19930090664), figure 24, read by eye, and the S-38 in `data/group-weights.csv`.
- **Already in the project:** the C-82, CL-215 and Arava, from `data/` and AP-001.
