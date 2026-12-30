# Structure from loads: where the weight really is

*Research report. Started 2026-12-29 17:18 CST, finished 2026-12-29 17:35 CST. Later corrections are in [decisions](../../decisions.md).*

**The hull is the problem, and its bottom is the first thing to redraw.** Sized from loads in metal, our wing, booms, tail and hull weigh about 3,580 kg, slightly more than the 3,382 kg our formulas gave. The wing, booms and tail come out lighter. The hull comes out about 670 kg heavier, because the formulas never see how hard water hits a wide, shallow bottom at our landing speed.

Some savings below exist only against this heavier hull.

Everything is in [AP-008](../../../analysis/AP-008_structure-weight/README.md). Run `python3 ours.py` there with plain Python.

## Results for the concept

| Group | Formula, kg | Sized in metal, kg |
|---|---|---|
| Wing | 1,264 | 941 |
| Booms | 398 | 290 |
| Tail | 296 | 255 |
| Hull | 1,424 | 2,096 |
| Total | 3,382 | 3,582 (calculated) |

Each part is as thick as its load, buckling, water pressure or the thinnest practical sheet demands. The sum is then multiplied by 1.35 for joints, cutouts and fasteners, a ratio [NASA measured on eight airliners](https://ntrs.nasa.gov/citations/19960025262).

The largest loads, from public US rules, are a 2.9 g pull-up or gust, a 3.5 g water landing, and 188 kPa (27 psi) on the bottom near the keel.

## Does the method work on real aircraft?

Partly. I froze the prediction before opening the detailed PBY-5A weights and sheet sizes.

| Real part | Miss |
|---|---|
| Wings: PBY-5A, CV-600, Metro II | +10%, +6%, **-43%** |
| Tails: PBY-5A, CV-600, Metro II | +3%, **-35%**, **-45%** |
| PBY-5A hull structure | +22% first, +12% after two corrections |

The hull corrections came after I saw the answer. If our parts miss by the same average amounts, the four groups weigh about 3,680 kg, with 3,270 to 4,550 kg at the extremes.

## What each choice costs (calculated)

| Choice | Weight | Drag area |
|---|---|---|
| Landing on water at all | +726 kg of hull | not studied here |
| Bottom as wide as drawn, instead of 20% narrower under the same body | +361 kg | water drag and spray not studied |
| Landing flaps no better than lift 2.2, instead of 2.6 | +139 kg | |
| Two thin booms, instead of one 0.9 m boom of equal bending stiffness | +71 kg | +0.09 m² |
| Wing struts | +10 kg: **no saving** | +0.17 m² |
| Span 25 m instead of 22.9 m | +95 kg | -0.23 m² of lift-related drag |
| Span 27 m instead of 22.9 m | +212 kg | -0.40 m² |

**Struts.** Our earlier estimate said struts save 240 kg. They do relieve the wing in flight, but a hard water landing pushes on them with 123 kN, so they must be thick. My method made the PBY-5A's struts 40% too heavy. Correcting for that turns a 10 kg loss into a 10 kg gain, still a poor trade for the drag.

**Span.** With full reserves, 22.9 m carries the most over 200 nm. For 600 nm, 23 to 25 m is about equal.

**Booms.** Two booms twist the wing when the tail pushes, which costs about 50 kg of wing. Each boom shakes at about 4.3 Hz, a single one at 4.1 Hz and the wing at 2.4 Hz. This is not a flutter calculation, and the single boom's twisting is unchecked. The show's twin booms are affordable.

## Better materials, and where they stop helping

About 40% of these groups' metal weight is held up by minimum thickness: hull sides and roof, ribs, flaps, tail skins. Stronger metal cannot thin these parts. **Metal of unlimited strength, in the same thin sheets, would remove only 27% of the weight.** A less dense material still helps.

Carbon gains almost nothing on the hull bottom plate, because carbon cannot stretch and recover like metal. It needs 3.3 mm against 1.8 mm, for the same weight.

| Calculated case, best-candidate hull, 22.9 m span, no struts | Four groups, kg | Saved, kg (range) | Whole aircraft empty, kg |
|---|---|---|---|
| Metal reference | 3,391 | 0 | 7,205 |
| PROVEN: carbon wing, booms and tail; metal hull | 3,016 | 375 (190 to 410) | 6,811 |
| PROVEN, with the bottom 20% narrower | 2,770 | 621 (310 to 680) | 6,553 |
| IMPROVED: tougher carbon, carbon hull above the water, better flaps | 2,404 | 987 (490 to 1,090) | 6,168 |
| RADICAL: carbon at 0.65% strain, thinnest skins, gust control | 1,603 | 1,788 (890 to 1,970) | 5,327 |

The rows are alternatives. The ranges are judgement: half to 1.1 times the calculated saving. As a cross-check, a [NASA review](https://ntrs.nasa.gov/citations/20040086015) reports 20% off the C-17's carbon tail. Mine saves 14%, because small tails hit minimum thickness sooner.

Structure saves no parasite drag. Removing the struts saves 0.12 to 0.18 m² against the best candidate, but its shorter span gives back 0.23 m² of lift-related drag.

**Penalties.** Carbon needs lightning mesh (included), glass layers against metal to stop corrosion, moisture and damage tests, harder repairs and costlier approval. The narrower bottom sits deeper and may throw more spray. RADICAL has no certified example, and its 0.6 mm skins would dent easily.

## Predicted measurement

A 150 x 500 mm bay of 1.8 mm 2024-T3 sheet, clamped on all edges, will bulge **2.4 mm at 165 kPa (range 2.2 to 3.2)** and spring back to within 0.1 mm. A 1.0 mm sheet will bulge about 3.4 mm (3.1 to 4.5) and also spring back.

**Cheapest experiment:** bolt the sheet over a shallow steel tray, fill it with tap water at 1.65 bar and read a dial gauge. A lasting bulge above 0.5 mm proves this wrong. If the thin sheet passes, about 90 kg may come out of the bottom. My first guess for the thin sheet was wrong: I expected a 1.5 mm lasting bulge and CalculiX found none.

## Problems, solutions and tests

| Problem | Solution | Test |
|---|---|---|
| Wide bottom is too heavy | Narrower planing surface under the same body, steeper V | Tow-tank model for spray and drag, then rerun `ours.py` |
| Wing and tail may be 40% too light | Itemised weights of a small unpressurised twin | Predict it before looking, within 10% |
| Boom weight has no check | Build one stiffened boom bay | Bend it until it buckles |

## Rejected for now

| Option | Reconsider if |
|---|---|
| Struts | A strut can be held at mid-length without much drag, or landings are gentler |
| Carbon hull bottom | A tested sandwich panel survives repeated slamming at under 5 kg/m² |
| 27 m span | Trips are longer than 600 nm, or cruise is slower |
| Smaller 50 m² wing | Better flaps hold the landing speed. Otherwise the hull gains 212 kg |

## Not verified

Metal strengths are recalled textbook values. Carbon limits, flap lift, float volume and body details are estimates. Fatigue, flutter, corrosion and printed metal are left out. No patent was met. Nobody has checked this work.
