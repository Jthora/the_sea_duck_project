# Printing plan that keeps a part and its back-up from sharing a printer or powder

| | |
|---|---|
| Disclosure number and version | PA-0005, version 1.0 |
| Authors | Sea Duck project contributors. Drafted by an AI system |
| Written | 2026-12-29 |
| First made public | The date of the Git commit that added this file to docs/prior-art. Archive copies are listed in archive-log.csv |
| Technical field | Production planning for structures with more than one load path |
| Classification codes (to confirm) | B33Y 50/00, G05B 19/418, B64F 5/00 |
| Search words | Fail-safe structure, back-up load path, common-cause failure, powder lot, reused powder, 3D printer, part traceability |
| Licence | Not decided |

## 1. Summary

A fail-safe structure has a second part ready to carry the load if the first one breaks. This plan lists every such pair and gives the two parts different printers, powder and other shared causes of hidden faults. Blended powder counts as related to all of its parent batches. The same rule is checked at assembly and whenever a spare is fitted.

## 2. The problem

Back-up parts help only if they fail for separate reasons. A workshop naturally prints matching parts side by side, from one powder lot. One hidden fault can then weaken both. Years later, a spare may be fitted without anyone knowing which printer made its neighbour.

## 3. What already exists

| Earlier work | What it shows | What differs here |
|---|---|---|
| [NASA paper on common-cause failures](https://ntrs.nasa.gov/citations/20240013164) | Back-ups help less when they share a cause; use diverse makers | A rule for each pair of printed parts, carried into assembly and repair |
| [NASA framework for printed parts that cannot be inspected](https://ntrs.nasa.gov/citations/20240002004) | Ways to judge the risk of hidden flaws | Separates the causes between a part and its back-up |

Records that trace each part and lot are normal aircraft practice.

## 4. Drawings

![Eight parts of a boom joint, with lines joining each back-up pair and a label on each part](PA-0005-fig1.svg)

![Four powder lots, showing their parent batches and which may back up lot K1](PA-0005-fig2.svg)

| Symbol | Meaning |
|---|---|
| F1 to F4 | Quarter arcs of a joint flange |
| S1 to S4 | Straps across the gaps between arcs |
| P1 to P3 | Printers |
| K1 to K4 | Powder lots, as loaded into a printer |
| W, X, Y, Z | Original powder batches from the maker |

## 5. How it is built and how it works

**Records.** Four tables, on paper or in a spreadsheet:

1. *Parts:* part number, serial number, aircraft and position.
2. *Pairs:* part A, part B, and how serious it is if both fail. The structural engineer removes one part at a time from the stress model. Every part whose load then rises by more than a chosen share, such as 20%, is paired with the removed part.
3. *Lots:* every powder lot and the share of each original batch in it, by mass.
4. *Builds:* printer, lot, sieve, build plate, heat-treatment load, operator, print settings version and inspection device for each serial number.

**Powder family rule.** When lots are blended, multiply each lot's shares by its part of the blend and add them up. Two parts conflict if any one original batch makes up more than 5% of both. A sieve, hopper or recovery container used for both lots also counts as sharing, unless it was cleaned and the cleaning was recorded.

**Making the plan.** Each part is printed whole, by one printer. A person can do this with coloured cards:

1. Sort causes into "must differ" and "prefer to differ". Start with printer and powder family as "must".
2. List the parts, those with most pairs first.
3. For each part, cross out every printer and lot already used by its partners. From those left, choose the printer with the least work.
4. If nothing is left, give the part the choice with fewest conflicts and carry on.
5. At the end, take each conflicting part in turn and move it to the choice with fewest conflicts. Repeat until none remain. If this stalls, move one part at random and continue.
6. If conflicts still remain, add a lot or a printer. The number of unrelated lots can never be smaller than the largest group in which every part backs up every other.
7. A named person signs the plan and any exception, in plain words such as "S2 and F3 share printer P3".

**Reprints.** A failed part goes back to step 3 with its partners' real labels. A person chooses the new printer.

**Assembly.** The fitter scans or reads the serial number, and the pair table shows its partners' labels. A conflict stops the fitting until it is resolved.

**Later life.** A spare is compared with the parts really fitted to that aircraft. If a printer or batch is later found faulty, list all its parts, then list pairs with both members affected. Those aircraft are inspected first.

**What could go wrong and the remedy.**

| Failure | Sign | Answer |
|---|---|---|
| Design error common to all copies | Not visible in the records | Separate design checks and tests; this plan does not help |
| Lost label | Serial number cannot be read | Treat the part as sharing every cause until proved otherwise |
| Same fault in two printers, such as a settings file | Different labels, same version | Make the settings version a "must differ" cause for critical pairs |

## 6. Sizes and settings

| Quantity | Unit | Works from | Works to | Preferred | Example value | Basis |
|---|---|---|---|---|---|---|
| Printers | count | 2 | 200 | 4 to 24 | 3 and 12 | At least 2 for a simple pair |
| Unrelated powder lots in use | count | 2 | 12 | 4 to 6 | 3 | Calculated trials |
| Back-up partners per part | count | 1 | 8 | 1 to 4 | 3 | Typical ring joint |
| Shared batch limit | % by mass | 0 | 20 | 1 to 5 | 5 | Estimated |
| Load rise that makes a pair | % | 5 | 50 | 10 to 25 | 20 | Estimated |
| Causes that must differ | count | 1 | 5 | 2 to 3 | 2 | Printer and powder first |
| Extra total printing time accepted | % | 0 | 15 | 0 to 5 | 0 | Target |

## 7. Variations

| What changes | Alternative | How the rest is adapted |
|---|---|---|
| Material | Wire, filament, resin or fibre rolls | Replace "powder batch" with spool, drum or roll |
| Process | Machined or cast part backed up by a printed one | The process itself becomes a cause that differs |
| Printer choice | Two makers or models for the two members | Qualify each with its own test bars |
| Position | Same printer, different builds, for less serious pairs | Record the build and plate position |
| Print direction | The two members printed in different directions | Use the weaker direction's strength for both |
| Solving method | Exact solver, or random plan checked afterwards | The pair rules stay the same |
| Other parts | Bolts, adhesive batches, welds and battery cells | Add their lots to the build table |
| People | Different inspector for each member | Add the inspector as a cause |
| Fleet | A lot may supply the same pair position in only a set share of aircraft | Count by position when planning |
| Records | Coloured paper tags in place of scanning | One colour for each printer and lot combination |

**Combinations that work together:** a shared-batch limit plus sieve records covers both blended and carried-over powder.

## 8. Worked examples

**Example 1 [calculated]. Tail boom joint of an 8,618 kg, 22.9 m span twin-boom aircraft.** The joint has four flange arcs and four straps. Neighbouring arcs back each other up, giving 4 pairs. Each strap backs up the two arcs it crosses, giving 8 more, so there are 12.

Arcs F1 and F3 use printer P1 and lot K1. Arcs F2 and F4 use P2 and K2. The straps have no pairs among themselves, so all four can use P3. The first lot offered for them, K3, holds 12% of batch X. Lot K1 is entirely batch X, so both exceed 5% and K3 is refused. Lot K4 holds 3% of X and is accepted. All 12 pairs now differ in printer and powder family. If P1 is later found faulty, F1 and F3 are suspect, but no pair has two suspect parts.

How a blend is worked out: 30 kg of a lot holding 10% X, mixed with 70 kg of pure W, gives 0.30 x 10% = 3% X and 97% W, which is lot K4.

**Example 2 [calculated]. Why it matters.** Suppose an aircraft has 40 back-up pairs, and each of 12 printers has a 2% chance of a hidden fault that weakens all its parts. These figures are assumptions. This is the chance that at least one pair has two weak parts:

| Plan | Chance |
|---|---|
| Each pair printed together on one machine | about 22% |
| Parts given to printers at random | about 6% |
| Pair members always on different printers | about 1.2% |

The first figure can be checked by hand: 1 - 0.98^12 = 21.5%. The others come from 60,000 simulated aircraft.

**Example 3 [calculated]. A whole airframe.** We made up networks of 240 parts and 480 pairs. When work was shared out evenly without the rule, 36% of pairs shared a printer or lot, with six printers and four lots. Steps 2 to 4 alone rarely removed every conflict: 1 network in 12. Adding step 5 removed them all in 11 of 12, and in 12 of 12 with four printers and four lots. With only three lots none succeeded.

**Example 4 [not yet tried].** Print pairs of plastic links on three printers, using one spool that was deliberately left damp. Pull the pairs until both links break, and compare planned with unplanned sets.

## 9. Test results

No physical tests have been done.

## 10. Summary statements

1. A method of planning printed parts for a structure, comprising listing pairs of parts that back each other up, and assigning each whole part to a printer and material lot so that the two parts of a pair share neither.
2. The method of statement 1, in which a blended lot inherits the original batches of its parents, and two lots conflict if one original batch exceeds a limit between 0 and 20% by mass in both.
3. The method of statement 1 or 2, in which a shared sieve, hopper, heat-treatment load, settings version or inspection device also counts as a shared cause.
4. The method of any earlier statement, in which the rule is checked again at assembly and when a spare is fitted, against the parts really present on that aircraft.
5. The method of any earlier statement, in which a faulty printer or batch leads first to the aircraft where both parts of a pair are affected.
6. A structure whose back-up parts were made by the method of any earlier statement.

## 11. Use of AI

An AI system searched, calculated, drew and wrote this. A named person must check every statement.

## 12. Notice

This document is published so that anyone may read and build on it, and so that patent examiners can find it as earlier work. It is not legal advice, does not promise that use is free of other people's patents, and is not an approved aircraft design. Nothing here has been shown to be airworthy.
